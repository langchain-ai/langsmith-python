import re  # noqa
import inspect
import os
import threading
from abc import abstractmethod
from hashlib import sha256
from collections import OrderedDict, defaultdict, deque
from typing import Any, Callable, Optional, TypedDict, Union

from langsmith.secret import LangSmithSecret


class _ExtractOptions(TypedDict):
    max_depth: Optional[int]
    """
    Maximum depth to traverse to to extract string nodes
    """


class StringNode(TypedDict):
    """String node extracted from the data."""

    value: str
    """String value."""

    path: list[Union[str, int]]
    """Path to the string node in the data."""


def _extract_string_nodes(data: Any, options: _ExtractOptions) -> list[StringNode]:
    max_depth = options.get("max_depth") or 10

    # deque, not a list: `list.pop(0)` is O(n), and this walk runs inline on the
    # caller's event loop, so a quadratic drain stalls unrelated requests.
    queue: deque[tuple[Any, int, list[Union[str, int]]]] = deque([(data, 0, [])])
    result: list[StringNode] = []

    while queue:
        value, depth, path = queue.popleft()

        if isinstance(value, (dict, defaultdict)):
            if depth >= max_depth:
                continue
            for key, nested_value in value.items():
                queue.append((nested_value, depth + 1, path + [key]))
        elif isinstance(value, list):
            if depth >= max_depth:
                continue
            for i, item in enumerate(value):
                queue.append((item, depth + 1, path + [i]))
        elif isinstance(value, str):
            # A replacer would rewrite a secret back to a plain `str`.
            if isinstance(value, LangSmithSecret):
                continue
            result.append(StringNode(value=value, path=path))

    return result


class StringNodeProcessor:
    """Processes a list of string nodes for masking."""

    @abstractmethod
    def mask_nodes(self, nodes: list[StringNode]) -> list[StringNode]:
        """Accept and return a list of string nodes to be masked."""


class ReplacerOptions(TypedDict):
    """Configuration options for replacing sensitive data."""

    max_depth: Optional[int]
    """Maximum depth to traverse to to extract string nodes."""

    deep_clone: Optional[bool]
    """Deep clone the data before replacing."""


class StringNodeRule(TypedDict):
    """Declarative rule used for replacing sensitive data."""

    pattern: re.Pattern
    """Regex pattern to match."""

    replace: Optional[str]
    """Replacement value. Defaults to `[redacted]` if not specified."""


class RuleNodeProcessor(StringNodeProcessor):
    """String node processor that uses a list of rules to replace sensitive data."""

    rules: list[StringNodeRule]
    """List of rules to apply for replacing sensitive data.

    Each rule is a StringNodeRule, which contains a regex pattern to match
    and an optional replacement string.
    """

    def __init__(self, rules: list[StringNodeRule]):
        """Initialize the processor with a list of rules."""
        self.rules = [
            {
                "pattern": (
                    rule["pattern"] if isinstance(rule["pattern"], re.Pattern) else re.compile(rule["pattern"])
                ),
                "replace": (rule["replace"] if isinstance(rule.get("replace"), str) else "[redacted]"),
            }
            for rule in rules
        ]

    def mask_nodes(self, nodes: list[StringNode]) -> list[StringNode]:
        """Mask nodes using the rules."""
        result = []
        for item in nodes:
            new_value = item["value"]
            for rule in self.rules:
                new_value = rule["pattern"].sub(rule["replace"], new_value)
            if new_value != item["value"]:
                result.append(StringNode(value=new_value, path=item["path"]))
        return result


class CallableNodeProcessor(StringNodeProcessor):
    """String node processor that uses a callable function to replace sensitive data."""

    func: Union[Callable[[str], str], Callable[[str, list[Union[str, int]]], str]]
    """The callable function used to replace sensitive data.
    
    It can be either a function that takes a single string argument and returns a string,
    or a function that takes a string and a list of path elements (strings or integers) 
    and returns a string."""

    accepts_path: bool
    """Indicates whether the callable function accepts a path argument.
    
    If True, the function expects two arguments: the string to be processed and the path to that string.
    If False, the function expects only the string to be processed."""

    def __init__(
        self,
        func: Union[Callable[[str], str], Callable[[str, list[Union[str, int]]], str]],
    ):
        """Initialize the processor with a callable function."""
        self.func = func
        self.accepts_path = len(inspect.signature(func).parameters) == 2

    def mask_nodes(self, nodes: list[StringNode]) -> list[StringNode]:
        """Mask nodes using the callable function."""
        retval: list[StringNode] = []
        for node in nodes:
            candidate = (
                self.func(node["value"], node["path"])  # type: ignore[call-arg]
                if self.accepts_path
                else self.func(node["value"])  # type: ignore[call-arg]
            )
            if candidate != node["value"]:
                retval.append(StringNode(value=candidate, path=node["path"]))
        return retval


ReplacerType = Union[
    Callable[[str, list[Union[str, int]]], str],
    list[StringNodeRule],
    StringNodeProcessor,
]


def _get_node_processor(replacer: ReplacerType) -> StringNodeProcessor:
    if isinstance(replacer, list):
        return RuleNodeProcessor(rules=replacer)
    elif callable(replacer):
        return CallableNodeProcessor(func=replacer)
    else:
        return replacer


def create_anonymizer(
    replacer: ReplacerType,
    *,
    max_depth: Optional[int] = None,
) -> Callable[[Any], Any]:
    """Create an anonymizer function."""
    processor = _get_node_processor(replacer)

    def anonymizer(data: Any) -> Any:
        nodes = _extract_string_nodes(data, {"max_depth": max_depth or 10})
        mutate_value = data

        to_update = processor.mask_nodes(nodes)
        for node in to_update:
            if not node["path"]:
                mutate_value = node["value"]
            else:
                temp = mutate_value
                for part in node["path"][:-1]:
                    temp = temp[part]

                last_part = node["path"][-1]
                temp[last_part] = node["value"]

        return mutate_value

    return anonymizer


_CACHE_MAX_ENTRIES = 50_000
"""Most distinct strings a rule cache keeps before it drops the oldest."""

_CACHE_MAX_CHARS = 16 * 1024 * 1024
"""Most characters of masked text a rule cache keeps alive."""

_MISS: Any = object()
"""Cache lookup result for a string the cache does not hold."""

_Slot = tuple[Any, Any, str, Optional[bytes]]
"""A string's container, its key or index there, a string for that place, and
the cache key of the string it was found as (`None` when it is not cacheable)."""


def _cache_key(value: str) -> bytes:
    """Return the digest a string is cached under.

    The cache holds this, not the string, so text that is about to be redacted
    is not kept in memory, and a long string costs as little as a short one.
    `surrogatepass` keeps the encoding one-to-one for the lone surrogates that
    `json.loads` can produce.
    """
    return sha256(value.encode("utf-8", "surrogatepass")).digest()


class _CachedRuleAnonymizer:
    """Mask with a rule list, remembering the masked form of each string.

    A traced agent run carries its whole message history, so most strings in a
    payload were already matched against the rules on an earlier call. A rule
    is a pure function of the string it is given, so the result is kept in a
    bounded LRU, under the SHA-256 digest of the string, and reused. A cached
    answer is the answer the rules gave for a string with that digest.

    With the rules skipped, building a `StringNode` and a path for every string
    would be most of the remaining cost. This walk keeps only the container and
    key of each string that changes, and writes those back. It visits the same
    strings as `_extract_string_nodes` and writes the same values as the
    anonymizer `create_anonymizer` returns.
    """

    def __init__(self, rules: list[StringNodeRule], *, max_depth: int) -> None:
        self._rules = RuleNodeProcessor(rules).rules
        self._max_depth = max_depth
        try:
            max_entries = int(os.environ.get("LANGSMITH_SECRET_ANONYMIZER_CACHE_MAX_ENTRIES", str(_CACHE_MAX_ENTRIES)))
        except ValueError:
            max_entries = 0
        self._max_entries = max_entries if max_entries > 0 else _CACHE_MAX_ENTRIES
        # Maps a string's digest to its masked form, or to `None` when no rule
        # matches, which is the usual case and stores no text at all.
        self._cache: OrderedDict[bytes, Optional[str]] = OrderedDict()
        self._chars = 0
        # An anonymizer runs on whichever thread creates or updates a run, so
        # several threads can share one cache.
        self._lock = threading.Lock()

    def anonymize(self, data: Any) -> Any:
        """Mask `data` in place and return it, or return the masked root string."""
        if isinstance(data, str):
            return data if isinstance(data, LangSmithSecret) else self._mask_root(data)
        if not isinstance(data, (dict, defaultdict, list)):
            return data
        # Every mask comes from a string found during the walk, and all writes
        # happen after it. A container reachable by two paths therefore gets
        # the same strings through both, as it does with `create_anonymizer`.
        misses: list[_Slot] = []
        writes: list[tuple[Any, Any, str]] = []
        # One lock round-trip for the whole payload, not one per string.
        with self._lock:
            self._scan(data, misses, writes)
        if misses:
            writes.extend(self._mask_many(misses))
        for container, key, masked in writes:
            container[key] = masked
        return data

    def _mask_root(self, value: str) -> str:
        cache = self._cache
        digest = _cache_key(value) if type(value) is str else None
        if digest is not None:
            with self._lock:
                hit = cache.get(digest, _MISS)
                if hit is not _MISS:
                    cache.move_to_end(digest)
            if hit is not _MISS:
                return value if hit is None else hit
        changed = self._mask_many([(None, None, value, digest)])
        return changed[0][2] if changed else value

    def _scan(self, root: Any, misses: list[_Slot], writes: list[tuple[Any, Any, str]]) -> None:
        """Look up every string within `max_depth` containers of `root`.

        The caller holds the lock. Adds a slot to `misses` for each string the
        cache does not hold and one to `writes` for each cached string that the
        rules change. Nothing is kept for a cached string that stays as it is,
        which is most of a payload that repeats earlier ones.
        """
        lookup = self._cache.get
        touch = self._cache.move_to_end
        digest_of = _cache_key
        level = [root]
        for _ in range(self._max_depth):
            deeper = []
            for node in level:
                items = enumerate(node) if isinstance(node, list) else node.items()
                for key, value in items:
                    if type(value) is str:
                        digest = digest_of(value)
                        hit = lookup(digest, _MISS)
                        if hit is _MISS:
                            misses.append((node, key, value, digest))
                            continue
                        touch(digest)
                        if hit is not None:
                            writes.append((node, key, hit))
                    elif isinstance(value, str):
                        # A `str` subclass can define its own equality and
                        # encoding, so it is masked from its own text each time.
                        if not isinstance(value, LangSmithSecret):
                            misses.append((node, key, value, None))
                    elif isinstance(value, (dict, defaultdict, list)):
                        deeper.append(value)
            if not deeper:
                break
            level = deeper

    def _mask_many(self, slots: list[_Slot]) -> list[tuple[Any, Any, str]]:
        """Apply the rules to each slot's string and keep the slots that change."""
        rules = self._rules
        fresh: dict[bytes, Optional[str]] = {}
        changed: list[tuple[Any, Any, str]] = []
        for container, key, value, digest in slots:
            masked = fresh.get(digest, _MISS) if digest is not None else _MISS
            if masked is _MISS:
                masked = value
                for rule in rules:
                    masked = rule["pattern"].sub(rule["replace"], masked)
                # Same operator and operand order as `RuleNodeProcessor`.
                value_changed = masked != value
                if not value_changed:
                    masked = None
                if digest is not None:
                    fresh[digest] = masked
            if masked is not None:
                changed.append((container, key, masked))
        if fresh:
            self._store(fresh)
        return changed

    def _store(self, fresh: dict[bytes, Optional[str]]) -> None:
        """Cache newly masked strings and drop the oldest entries past the bounds."""
        cache = self._cache
        with self._lock:
            for digest, masked in fresh.items():
                cost = len(masked) if masked is not None else 0
                # A masked form too large for the budget is rebuilt on every call.
                if cost > _CACHE_MAX_CHARS or digest in cache:
                    continue
                cache[digest] = masked
                self._chars += cost
            while len(cache) > self._max_entries or self._chars > _CACHE_MAX_CHARS:
                _, old_masked = cache.popitem(last=False)
                if old_masked is not None:
                    self._chars -= len(old_masked)


def _create_cached_rule_anonymizer(rules: list[StringNodeRule], max_depth: int) -> Callable[[Any], Any]:
    anonymize = _CachedRuleAnonymizer(rules, max_depth=max_depth).anonymize

    # A plain function, as `create_anonymizer` returns: `copy.deepcopy` leaves
    # a function alone, where it would try to copy the lock behind a method.
    def anonymizer(data: Any) -> Any:
        return anonymize(data)

    return anonymizer


SECRET_PLACEHOLDER = "[SECRET_DETECTED]"
"""Replacement token written in place of detected secrets by
:data:`DEFAULT_SECRET_RULES` / :func:`create_secret_anonymizer`."""


DEFAULT_SECRET_RULES: list[StringNodeRule] = [
    # ── Provider API keys (prefix-anchored, case-sensitive) ──────────────────
    # Anthropic
    {
        "pattern": re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    # OpenAI: project / service-account / admin keys, then legacy `sk-...`
    {
        "pattern": re.compile(r"sk-(?:proj|svcacct|admin)-[A-Za-z0-9_-]{20,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    {"pattern": re.compile(r"sk-[A-Za-z0-9]{32,}"), "replace": SECRET_PLACEHOLDER},
    # LangSmith (keys are multi-segment: lsv2_pt_<key>_<tail> — match the full
    # underscore-delimited tail so none of it leaks past the placeholder)
    {
        "pattern": re.compile(r"lsv2_(?:pt|sk)_[A-Za-z0-9]{32,}(?:_[A-Za-z0-9]+)*"),
        "replace": SECRET_PLACEHOLDER,
    },
    {"pattern": re.compile(r"ls__[A-Za-z0-9]{16,}"), "replace": SECRET_PLACEHOLDER},
    # GitHub personal access / app tokens
    {
        "pattern": re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    {
        "pattern": re.compile(r"github_pat_[A-Za-z0-9_]{82}"),
        "replace": SECRET_PLACEHOLDER,
    },
    # GitLab personal access token
    {"pattern": re.compile(r"glpat-[A-Za-z0-9_-]{20,}"), "replace": SECRET_PLACEHOLDER},
    # AWS access key id (covers AKIA/ASIA/ABIA/ACCA/A3T* prefixes)
    {
        "pattern": re.compile(r"\b(?:AKIA|ASIA|ABIA|ACCA|A3T[A-Z0-9])[0-9A-Z]{16}\b"),
        "replace": SECRET_PLACEHOLDER,
    },
    # Google API key + OAuth access token
    {"pattern": re.compile(r"AIza[0-9A-Za-z_-]{35}"), "replace": SECRET_PLACEHOLDER},
    {"pattern": re.compile(r"ya29\.[0-9A-Za-z_-]+"), "replace": SECRET_PLACEHOLDER},
    # Slack tokens (bot/user + app-level) + incoming webhooks
    {
        "pattern": re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    {
        "pattern": re.compile(r"xapp-\d-[A-Za-z0-9-]{10,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    {
        "pattern": re.compile(r"https://hooks\.slack\.com/services/[A-Za-z0-9/]+"),
        "replace": SECRET_PLACEHOLDER,
    },
    # Stripe
    {
        "pattern": re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{20,}\b"),
        "replace": SECRET_PLACEHOLDER,
    },
    # npm
    {"pattern": re.compile(r"npm_[A-Za-z0-9]{36}"), "replace": SECRET_PLACEHOLDER},
    # PyPI upload token
    {
        "pattern": re.compile(r"pypi-AgEIcHlwaS[A-Za-z0-9_-]{50,}"),
        "replace": SECRET_PLACEHOLDER,
    },
    # SendGrid
    {
        "pattern": re.compile(r"SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}"),
        "replace": SECRET_PLACEHOLDER,
    },
    # ── Structured tokens ────────────────────────────────────────────────────
    # JWT (header.payload.signature)
    {
        "pattern": re.compile(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"),
        "replace": SECRET_PLACEHOLDER,
    },
    # PEM private key blocks (RSA/EC/OPENSSH/DSA/plain + PGP "...KEY BLOCK")
    {
        "pattern": re.compile(
            r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?-----"
            r"[\s\S]+?-----END (?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?-----"
        ),
        "replace": SECRET_PLACEHOLDER,
    },
    # ── Structural / contextual (sensitive NAME + assignment) ─────────────────
    # KEY=value / "key": "value" where the name looks sensitive. Keep the name
    # and separator (group 1), redact the value. Notes:
    #  - (?![A-Za-z0-9]) after the keyword requires a component boundary, so
    #    `token` matches `api_token`/`mytoken` but NOT `tokenizer`/`tokens`.
    #  - the value may start with an auth scheme word (Bearer/Token/Basic) so a
    #    `X-Api-Key: Bearer <tok>` shape redacts the credential, not just "Bearer".
    #  - value excludes & and ; so query-string params past the secret survive.
    #  - requires a 6+ char value so short non-secret values are left intact.
    {
        "pattern": re.compile(
            r"""\b([A-Za-z0-9_.-]*(?:API[_-]?KEY[_-]?SALT|LICENSE[_-]?KEY|API[_-]?KEY|SECRET|TOKEN|PASSWORD|PASSWD|PRIVATE[_-]?KEY|ACCESS[_-]?KEY|AUTH[_-]?TOKEN|CLIENT[_-]?SECRET)(?![A-Za-z0-9])(?:[_.-][A-Za-z0-9]+)*["']?\s*[:=]\s*["']?)(?:(?:bearer|token|basic)\s+)?[^\s"'&;]{6,}""",
            re.IGNORECASE,
        ),
        "replace": rf"\g<1>{SECRET_PLACEHOLDER}",
    },
    # Authorization / API-key headers. Keep the header name + separator
    # (groups 1-2) and an optional scheme (group 3); redact the credential.
    # Group 3 preserves "Bearer "/"Token "/"Basic " to match the JS preset.
    {
        "pattern": re.compile(
            r"""\b(authorization|x-api-key|x-auth-token)(["']?\s*[:=]\s*["']?)(bearer\s+|token\s+|basic\s+)?[A-Za-z0-9._~+/-]{8,}=*""",
            re.IGNORECASE,
        ),
        "replace": rf"\g<1>\g<2>\g<3>{SECRET_PLACEHOLDER}",
    },
    # Bare "Bearer <token>" (any case; the scheme word is preserved via group 1).
    {
        "pattern": re.compile(r"\b(Bearer\s+)[A-Za-z0-9._~+/-]{10,}=*", re.IGNORECASE),
        "replace": rf"\g<1>{SECRET_PLACEHOLDER}",
    },
    # Credentials embedded in URLs: proto://user:PASS@host -> redact PASS only.
    # Username is optional so proto://:PASS@host (empty user) is still covered.
    {
        "pattern": re.compile(r"\b([a-z][a-z0-9+.-]*://[^:@/\s]*:)[^@/\s]+(@)", re.IGNORECASE),
        "replace": rf"\g<1>{SECRET_PLACEHOLDER}\g<2>",
    },
]
"""Curated, high-precision rules for detecting common credentials in traced
data (prompts, tool inputs/outputs, file contents, shell commands).

Favors low false positives over exhaustive coverage: provider rules are
anchored to known key prefixes, and structural rules only fire when a sensitive
*name* is paired with an assignment/separator. This is the Python parity of the
JS SDK's ``DEFAULT_SECRET_RULES``; it is NOT a port of gitleaks/secretlint
(pattern shapes are drawn from those projects as a reference only)."""


def create_secret_anonymizer(
    *,
    extra_rules: Optional[list[StringNodeRule]] = None,
    max_depth: Optional[int] = 24,
    cache: bool = True,
) -> Callable[[Any], Any]:
    """Build an anonymizer pre-loaded with :data:`DEFAULT_SECRET_RULES`.

    Pass the result to ``Client(anonymizer=...)`` to redact detected secrets
    from run inputs, outputs, and metadata client-side, before upload.

    Args:
        extra_rules: Additional rules appended after the defaults.
        max_depth: Max recursion depth (default 24; higher than
            ``create_anonymizer``'s default of 10 because traced payloads nest
            deeply, e.g. ``messages[].content[].args``).
        cache: Reuse redaction results for repeated strings (default True).
            Pass False to avoid retaining results between calls without
            changing the redacted output. The cache lives as long as the
            anonymizer and holds up to 50,000 entries by default, with a
            separate limit of 16 Mi characters of redacted text. Set
            ``LANGSMITH_SECRET_ANONYMIZER_CACHE_MAX_ENTRIES`` to a positive
            integer before creating the anonymizer to change its entry limit.
            Unset or invalid values use the default. The cache stores SHA-256
            digests and redacted results, not original strings.

    Example:
        >>> from langsmith import Client
        >>> from langsmith.anonymizer import create_secret_anonymizer
        >>> client = Client(anonymizer=create_secret_anonymizer())
    """
    rules = list(DEFAULT_SECRET_RULES)
    if extra_rules:
        rules = rules + list(extra_rules)
    if cache:
        return _create_cached_rule_anonymizer(rules, max_depth or 10)
    return create_anonymizer(rules, max_depth=max_depth)
