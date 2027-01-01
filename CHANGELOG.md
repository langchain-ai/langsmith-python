# Changelog

## [0.18.6](https://github.com/langchain-ai/langsmith-python/compare/v0.18.5...v0.18.6) (2027-01-01)


### Chores

* **deps-dev:** bump the minor-and-patch group across 1 directory with 4 updates ([9be8008](https://github.com/langchain-ai/langsmith-python/commit/9be800840e7f378adc8b6f4c018eb49ca11b7aac))
* **deps-dev:** bump types-psutil from 7.2.2.20261206 to 7.2.2.20261223 in /sdks/python ([b33a7ee](https://github.com/langchain-ai/langsmith-python/commit/b33a7eec848b8cf532eeca801dbd0b5ddc62c408))
* **deps:** bump the minor-and-patch group in /sdks/python with 6 updates ([6705420](https://github.com/langchain-ai/langsmith-python/commit/670542055c17f852456e54429b3445edb97d00f9))

## [0.18.5](https://github.com/langchain-ai/langsmith-python/compare/v0.18.4...v0.18.5) (2026-12-31)


### Features

* **sandbox-deployments:** share one sandbox per environment and run task tools on the platform ([d847144](https://github.com/langchain-ai/langsmith-python/commit/d847144cd77fa915603d3bc94df3e45752c271f5))
* **sandboxes:** add detached command start with keep-alive and signed exit webhooks ([f2da043](https://github.com/langchain-ai/langsmith-python/commit/f2da043e109457b8ded19690af8182de9304f81d))


### Bug Fixes

* **agent-auth:** keep connect links right when a principal has several accounts ([a451575](https://github.com/langchain-ai/langsmith-python/commit/a451575e556e810b810aa8a669c7fe94226706b0))
* **python:** preserve OpenAI Agents events passed as iterators ([291219a](https://github.com/langchain-ai/langsmith-python/commit/291219ae76e99e706ce246a19e1f955dd4933301))


### Chores

* **deps-dev:** bump types-tqdm from 4.70.0.20261204 to 4.70.0.20261217 in /sdks/python ([355e86b](https://github.com/langchain-ai/langsmith-python/commit/355e86b4f7b4b94d3a6eb9d585283875f82e03da))
* **deps-dev:** bump vcrpy from 9.4.2 to 10.0.0 in /sdks/python ([b7e9d71](https://github.com/langchain-ai/langsmith-python/commit/b7e9d713f350f7f7d104e574eba5e240374d2197))

## [0.18.4](https://github.com/langchain-ai/langsmith-python/compare/v0.18.3...v0.18.4) (2026-12-29)


### Features

* **agent-auth:** issue agent access tokens for federated agents ([c24c24b](https://github.com/langchain-ai/langsmith-python/commit/c24c24b363b0056f29f4750107d5e8e80aaa7ca6))
* **azure:** add the PROD and DEV tier to Azure data planes ([804f016](https://github.com/langchain-ai/langsmith-python/commit/804f016e4407be53a097f4c12ae33969a141c0e5))
* **azure:** make sandboxes opt-in on Azure BYOC data planes ([e730fd8](https://github.com/langchain-ai/langsmith-python/commit/e730fd8bce9264adc2a03d26a3ae4817d46dd58a))
* **mda:** use Agent Auth for Studio GitHub setup behind feature flag ([18dd862](https://github.com/langchain-ai/langsmith-python/commit/18dd8625179f21bbbf93c83d6a8d560b2c271828))
* **redaction:** persist project redaction settings and ignore rule paths ([81e9cf2](https://github.com/langchain-ai/langsmith-python/commit/81e9cf2d63e1102197fd3a0d3760519cb83fa950))
* **sdks:** accept session_id when creating presigned feedback tokens ([b5a9936](https://github.com/langchain-ai/langsmith-python/commit/b5a993678c18413132e0461d0e8d90579b43d127))
* **sdks:** share runs through v2 when session and trace ids are given ([f87255b](https://github.com/langchain-ai/langsmith-python/commit/f87255b5ae09c44b1ad3a9e842c4f436dce68ca3))


### Bug Fixes

* **gateway:** block workspace secrets sent outside their allowed hosts by default ([05771c1](https://github.com/langchain-ai/langsmith-python/commit/05771c1a870a29dc5b712f975e1bde2cd9b1afd3))
* **python:** preserve Google ADK parallel tool result pairing ([fab873d](https://github.com/langchain-ai/langsmith-python/commit/fab873d0ba7b0a8a70d73e7c6b5783b9df316c01))
* **sdk:** prevent prompt cache refresh races and stale write-backs ([7b157ea](https://github.com/langchain-ai/langsmith-python/commit/7b157ea728605132d15a67ca0929a31b7907a93f))
* **sdk:** price OpenAI Agents SDK responses at their service tier ([d1edace](https://github.com/langchain-ai/langsmith-python/commit/d1edaceb879de801dc3c82126861b18aa65fd18d))


### Chores

* **deps-dev:** bump ty from 0.0.75 to 1.5.0 in /sdks/python ([d323046](https://github.com/langchain-ai/langsmith-python/commit/d323046752a9590a13f5d3a8ee6489b83ad67caf))
* **deps-dev:** bump types-psutil from 7.2.2.20261122 to 7.2.2.20261206 in /sdks/python ([99f3311](https://github.com/langchain-ai/langsmith-python/commit/99f33117e7cca5bf0352c51ef108d1fa045a0187))
* **deps:** bump the minor-and-patch group across 1 directory with 4 updates ([2171ec4](https://github.com/langchain-ai/langsmith-python/commit/2171ec411f7dde8424c5e36a8a9aeb08a0e19916))

## [0.18.3](https://github.com/langchain-ai/langsmith-python/compare/v0.18.2...v0.18.3) (2026-12-23)


### Features

* **datasets:** publish example_filter in the API docs, SDKs and /info ([f9c8697](https://github.com/langchain-ai/langsmith-python/commit/f9c8697261f879dfa13325ac0ceaf1126c22bba5))
* **fleet:** return each agent's tracing project from the Fleet agents API ([24b2d5b](https://github.com/langchain-ai/langsmith-python/commit/24b2d5b5c10bad5f2dd87826e75be7f653892909))
* **tracing:** expose custom views in the CLI ([cc54832](https://github.com/langchain-ai/langsmith-python/commit/cc548322ad0ffeb13dd75e70e29a39e2b4172e57))


### Bug Fixes

* exclude sensitive settings from SDK trace metadata ([6e24d99](https://github.com/langchain-ai/langsmith-python/commit/6e24d99a1073fc281525f759abe588ed1fb5da92))
* **sdk:** sandbox clients leave no tracing thread behind ([a1b3f7c](https://github.com/langchain-ai/langsmith-python/commit/a1b3f7ccf2a7a998957bdc30c3cf81af20643872))


### Documentation

* **runs:** document v2 runs query time bounds and 401-day limit ([b798251](https://github.com/langchain-ai/langsmith-python/commit/b79825105ac75b17ef2dbc6a15e171bacde9c598))

## [0.18.2](https://github.com/langchain-ai/langsmith-python/compare/v0.18.1...v0.18.2) (2026-12-21)


### Features

* **sdk:** add per-client Claude Agent SDK tracing ([3157854](https://github.com/langchain-ai/langsmith-python/commit/31578549f80f7b7814b4c8acb76b1c53c48511f7))

## [0.18.1](https://github.com/langchain-ai/langsmith-python/compare/v0.18.0...v0.18.1) (2026-12-21)


### Features

* **agentplatform:** add, list and remove federated logins on agent environments ([57af878](https://github.com/langchain-ai/langsmith-python/commit/57af87847373d501b974fae2641737a38e7a9ce4))
* **agentplatform:** recognise a federated caller as its agent at the gateways ([c599668](https://github.com/langchain-ai/langsmith-python/commit/c599668242d448b4a79a63507bae007f6451cc97))
* **annotation-queues:** delete queue items by run ID ([b0e280b](https://github.com/langchain-ai/langsmith-python/commit/b0e280b691f1974b7de19a45606bc62ed485b772))
* **annotation-queues:** expose queue reviewers in the SDKs, CLI and MCP ([dbdaa8a](https://github.com/langchain-ai/langsmith-python/commit/dbdaa8af2dc872e96c954c0814725e0fa4e8ff4d))
* **byoc:** let GCP data planes name a customer image registry at creation ([b5e25b0](https://github.com/langchain-ai/langsmith-python/commit/b5e25b0a0fde16bcb42ca15c930d4f60ab5f9f81))
* **cli:** add projects update-v2 and deprecate projects update ([faf5292](https://github.com/langchain-ai/langsmith-python/commit/faf5292b173e7ad09dc10eb7c1c8b47bffb9dd50))
* **cli:** expose audit logs in the SDKs, CLI and MCP catalog ([abca895](https://github.com/langchain-ai/langsmith-python/commit/abca8959407959d73ee664efb99e6274f8be411e))
* **cli:** expose run rule create as evaluators create-rule ([ad74aff](https://github.com/langchain-ai/langsmith-python/commit/ad74aff992ee24eccc3561fe29fd26df79b678f8))
* **cli:** expose the runs users query in the SDKs, CLI and MCP catalog ([da15e34](https://github.com/langchain-ai/langsmith-python/commit/da15e34d66010d798e30f5bb31e4733314e8ff60))
* **fleet:** show agents shared across workspaces ([494777a](https://github.com/langchain-ai/langsmith-python/commit/494777a289afc78ab6191371fb891fe20d805b63))
* **sandboxes:** run a startup command on every boot without memory ([1feb5e5](https://github.com/langchain-ai/langsmith-python/commit/1feb5e55c425b80df51deabb0217272dc1fb4c27))
* **sandboxes:** stdin, kill and kill_on_disconnect on the exec SSE stream; client.sandboxes streams over SSE only ([7979a4c](https://github.com/langchain-ai/langsmith-python/commit/7979a4ca82b4cd297fc372139176a6953c81ef7f))
* **sandboxes:** support shared RWX mounts for CladeFS volumes ([192d72e](https://github.com/langchain-ai/langsmith-python/commit/192d72e74f2b550d44a088e6e6d5a58034f5566f))
* **saved-views:** add a cursor-paginated v2 list of a project's saved views ([59486d8](https://github.com/langchain-ai/langsmith-python/commit/59486d807f14a47addd7a96938c194b87fd22235))
* **sdk:** add an opt-in result cache to the Python secret anonymizer ([7ad260b](https://github.com/langchain-ai/langsmith-python/commit/7ad260b5f32edd60dc5160fa3bf984220c1ec8fc))
* **sdk:** make the Python secret anonymizer cache limit configurable ([6cc995a](https://github.com/langchain-ai/langsmith-python/commit/6cc995a3beac89bac2c7c504135ae0cb26ac3ea8))
* **sdks:** move legacy annotation queue methods to the items endpoints ([ff2782f](https://github.com/langchain-ai/langsmith-python/commit/ff2782f8583b2e868c68616bedf63f02985747e3))


### Bug Fixes

* **fleet:** enforce ownership, inventory, and grant cleanup boundaries ([c249c9b](https://github.com/langchain-ai/langsmith-python/commit/c249c9b241e7cb69b46fbf3c22dff5dc2cd16aa6))
* **sdk:** close async clients owned by converted sandboxes ([f379b4e](https://github.com/langchain-ai/langsmith-python/commit/f379b4e79c57a489517ee74e560d948b6add76b5))
* **sdk:** exclude replica endpoints from trace metadata ([d00afc6](https://github.com/langchain-ai/langsmith-python/commit/d00afc6e0ca74df19ca2acaa789418def907ab88))


### Performance Improvements

* **sdk:** enable secret anonymizer caching by default ([ef29e32](https://github.com/langchain-ai/langsmith-python/commit/ef29e3240f531e23863ed2c95413153ce44c87b0))


### Documentation

* use v2 filters in query API references ([f717e25](https://github.com/langchain-ai/langsmith-python/commit/f717e251d374c81ba5cdc97dc36779d551311319))

## [0.18.0](https://github.com/langchain-ai/langsmith-python/compare/v0.17.0...v0.18.0) (2026-12-17)


### ⚠ BREAKING CHANGES

* **sdk:** sandboxes on the main LangSmith client; deprecate SandboxClient

### Features

* chart thread evaluator feedback on coding agent overviews ([536ba49](https://github.com/langchain-ai/langsmith-python/commit/536ba49b9eacb6df5cff50e4ed1b6bfe0c17c137))
* **sandboxes:** 7-day sandbox memory lifetime, enforced per workspace by flag, warn-only by default ([4a0254c](https://github.com/langchain-ai/langsmith-python/commit/4a0254cfcd7dbf915221b7c4776d089abddebccd))
* **sandboxes:** serve download links from a stored copy behind a 16-character token ([bc3d030](https://github.com/langchain-ai/langsmith-python/commit/bc3d030133a192cdffd40f8bd19ebeea3889e0f3))
* **sdk:** sandboxes on the main LangSmith client; deprecate SandboxClient ([1888ec8](https://github.com/langchain-ai/langsmith-python/commit/1888ec81bb07708dec4e739678f1bc2e7b2b45b7))
* show elapsed duration in the Threads table ([52dad85](https://github.com/langchain-ai/langsmith-python/commit/52dad85cc95b1e0111658a3dad8dcf9b30cd0f99))


### Documentation

* **sandboxes:** backtick placeholder URLs in API field descriptions ([0c7903c](https://github.com/langchain-ai/langsmith-python/commit/0c7903ca543b38558f11843e23c8512094819e1d))


### Build System

* **python-sdk:** bump uuid-utils to 1.3.0 with UUIDv7 compatibility ([6fc9118](https://github.com/langchain-ai/langsmith-python/commit/6fc911884e925c61e4b1fbcf3f1801aabe3045b6))

## [0.17.0](https://github.com/langchain-ai/langsmith-python/compare/v0.16.12...v0.17.0) (2026-12-16)


### ⚠ BREAKING CHANGES

* **annotation-queues:** items.list returns ItemsBidirectionalCursorGetPagination instead of ItemsCursorGetPagination in Python, TypeScript and Go
* **runs:** cursor-paginate GET /v2/traces/{trace_id}/runs [closes LSO-5055]

### Features

* **annotation-queues:** expose previous_cursor on items.list pages ([26858af](https://github.com/langchain-ai/langsmith-python/commit/26858af19ab982ca684f379df9da246aa1b89693))
* **annotation-queues:** items.list returns ItemsBidirectionalCursorGetPagination instead of ItemsCursorGetPagination in Python, TypeScript and Go ([26858af](https://github.com/langchain-ai/langsmith-python/commit/26858af19ab982ca684f379df9da246aa1b89693))
* **byoc:** set an AWS custom domain on data plane creation ([896685d](https://github.com/langchain-ai/langsmith-python/commit/896685d0741364b6f12284387078df3968810b9c))
* **byoc:** show GCP custom domain DNS records in the API and UI ([ef48959](https://github.com/langchain-ai/langsmith-python/commit/ef4895956684344f6920bfcf85477cab2062606e))
* **cli:** expose organization model prices in the SDKs, CLI and MCP catalog ([aa25def](https://github.com/langchain-ai/langsmith-python/commit/aa25deffaaf9c91522734a4343e5ec77b1a708dc))
* **cli:** expose project end users in the SDKs, CLI and MCP catalog ([9a6e144](https://github.com/langchain-ai/langsmith-python/commit/9a6e144c19f7dbd50f64eb7d22a4765ffea25bd8))
* **cli:** expose prompt repos and commits in the CLI and MCP catalog ([b8a0af1](https://github.com/langchain-ai/langsmith-python/commit/b8a0af1308b7956c3dcccb25bdbf64149e935d93))
* **cli:** expose user groups in the SDKs, CLI and MCP catalog ([eb2b74e](https://github.com/langchain-ai/langsmith-python/commit/eb2b74ef30323c414883c1f8372d7bd6f76805a8))
* **evaluators:** create raven-1 trajectory model evaluators in one API call ([f686743](https://github.com/langchain-ai/langsmith-python/commit/f6867437e8c07a81433a87038a0c0b36416ea377))
* **fleet:** publish agent and thread operations and generate them in the SDKs ([ac69593](https://github.com/langchain-ai/langsmith-python/commit/ac6959381485875856edc579479cd37a27528a6f))
* record which rule added each annotation queue item ([9540a92](https://github.com/langchain-ai/langsmith-python/commit/9540a92bd41e8e73c387cc4b6b65a607d59da89d))
* Report experiment webhook support and set SDK end_time ([56b5d68](https://github.com/langchain-ai/langsmith-python/commit/56b5d686b5e798d2a8ac760e8de53d334f15c150))
* **run-rules:** turn off rules whose saved filter SmithDB rejects [closes LSO-5316] ([f14364a](https://github.com/langchain-ai/langsmith-python/commit/f14364acb2dd81515afc5aeff0d6a1f78f98d7a3))
* **runs:** cursor-paginate GET /v2/traces/{trace_id}/runs [closes LSO-5055] ([6eb0a31](https://github.com/langchain-ai/langsmith-python/commit/6eb0a311a5c348cf04798c2f79facbb18c41acc5))
* **sandboxes:** support regional endpoints for GCS mounts ([48df91f](https://github.com/langchain-ai/langsmith-python/commit/48df91f087ff4d731ae904dd7acc332f85008ebe))
* **smithdb:** support PostgreSQL extended queries in the gateway ([b5e00d5](https://github.com/langchain-ai/langsmith-python/commit/b5e00d5f1112e1ad4238e45ff1f8f04372de4237))


### Bug Fixes

* **python-sdk:** validate scores against explicit feedback configs ([bbb5289](https://github.com/langchain-ai/langsmith-python/commit/bbb5289eca9ad4ffad39cc2a42e56c36a23643f6))
* **sdk:** reject non-mcp servers in wrap_mcp_server ([ae51c9b](https://github.com/langchain-ai/langsmith-python/commit/ae51c9b53c2e48a661952543c4ad002a0a600a41))


### Performance Improvements

* **sdk:** record async spans on the event loop when traces are batched ([7b7c661](https://github.com/langchain-ai/langsmith-python/commit/7b7c661008a06d0baa5711ba900cd22ab2b16e19))


### Build System

* **deps-dev:** bump the minor-and-patch group in /sdks/python with 2 updates ([aaece3a](https://github.com/langchain-ai/langsmith-python/commit/aaece3a75861c31a4cbeff36ef1bc01a4195204b))
* **deps-dev:** bump types-tqdm from 4.70.0.20261106 to 4.70.0.20261204 in /sdks/python ([7703f49](https://github.com/langchain-ai/langsmith-python/commit/7703f49cd783ea43d058a9aaabdcc07eb1474b45))
* **deps:** bump the minor-and-patch group in /sdks/python with 3 updates ([ec690aa](https://github.com/langchain-ai/langsmith-python/commit/ec690aa4f089f176c2091bb6b8c99dfddeff67ea))

## [0.16.12](https://github.com/langchain-ai/langsmith-python/compare/v0.16.11...v0.16.12) (2026-12-10)


### Features

* **byoc:** serve GCP data planes at a customer hostname ([afb697f](https://github.com/langchain-ai/langsmith-python/commit/afb697fc13e63717407c02e6c8460b33cee6eb7e))


### Bug Fixes

* **sdk-python:** import langsmith.schemas on pydantic &lt;2.9 ([fce7670](https://github.com/langchain-ai/langsmith-python/commit/fce7670db01be549705ad235bed5696306f7ac3e))


### Chores

* **deps-dev:** bump cachetools from 7.2.0 to 8.0.5 in /sdks/python ([f1019ef](https://github.com/langchain-ai/langsmith-python/commit/f1019ef0eb8c3b16df702f7f19f32be8aa2509be))
* **deps-dev:** bump the minor-and-patch group in /sdks/python with 3 updates ([1bcb09b](https://github.com/langchain-ai/langsmith-python/commit/1bcb09b18a44311390257955c275cce45b7d7660))

## [0.16.11](https://github.com/langchain-ai/langsmith-python/compare/v0.16.10...v0.16.11) (2026-12-10)


### Features

* **annotation-queues:** let backward item lists start from the end ([4de39a0](https://github.com/langchain-ai/langsmith-python/commit/4de39a032db16af01e42d5cd0878ae17b253415c))
* **byoc:** accept a custom hostname for Azure data planes ([452d07e](https://github.com/langchain-ai/langsmith-python/commit/452d07ec836813705aed213232aa0b94f9083c67))
* **charts:** record and show dashboard creators ([7c872e4](https://github.com/langchain-ai/langsmith-python/commit/7c872e41f3244acda70f835cc4abc878f380f70e))
* **data-planes:** let BYOC customers set the sandbox host pool size on AWS ([e0046bd](https://github.com/langchain-ai/langsmith-python/commit/e0046bdb65af8e5cacc1b17bec131a9397d1774f))
* **sandboxes:** configurable refresh interval for bucket mounts ([be3fbf4](https://github.com/langchain-ai/langsmith-python/commit/be3fbf4760d45287ce32192557f2857141961802))
* **sessions:** add Go v2 project delete routes ([875dcfb](https://github.com/langchain-ai/langsmith-python/commit/875dcfb10f5d70197f0dd6eaf3e01bb12cb41a98))


### Bug Fixes

* **langsmith:** replace orjson with meteorjson ([88fd23c](https://github.com/langchain-ai/langsmith-python/commit/88fd23ca1a5fbd9678c9412c52d0f89dcfff04ef))
* **python:** stop DeprecationWarning on `from langsmith.wrappers import ...` ([6498bc8](https://github.com/langchain-ai/langsmith-python/commit/6498bc8965973349648cbf6d3e565b3f63127a43))


### Chores

* **deps-dev:** bump the minor-and-patch group in /sdks/python with 2 updates ([9369135](https://github.com/langchain-ai/langsmith-python/commit/93691359e150756d2199c5079a49f1b7972d7879))
* **deps-dev:** bump types-psutil from 7.2.2.20261111 to 7.2.2.20261122 in /sdks/python ([476a9db](https://github.com/langchain-ai/langsmith-python/commit/476a9db5d283493f7ea1e015fab4e0f064d7525e))


### Documentation

* **sql:** describe the SQL dialect for query_sql and sql query ([9a89372](https://github.com/langchain-ai/langsmith-python/commit/9a893727ccb64fcc7e046817b59af354295c1331))


### Build System

* **python-sdk:** require multipart 2.0.2 for development ([5fe4d43](https://github.com/langchain-ai/langsmith-python/commit/5fe4d43b2c0b034e16b30b1633e35b83a8e9a715))

## [0.16.10](https://github.com/langchain-ai/langsmith-python/compare/v0.16.9...v0.16.10) (2026-12-08)


### Features

* **deprecation:** move the v1 SaaS sunset to Feb 15, 2027 ([45380f0](https://github.com/langchain-ai/langsmith-python/commit/45380f091344fbd7243030824af04f0b14a134d7))


### Bug Fixes

* **python:** stop DeprecationWarning on import on Python 3.14 ([f406ee0](https://github.com/langchain-ai/langsmith-python/commit/f406ee0e6d699cc1785748da0e0ffdb690dca2c2))


### Chores

* **deps-dev:** bump types-pyyaml from 6.0.12.20260906 to 6.0.12.20261113 in /sdks/python ([08aef71](https://github.com/langchain-ai/langsmith-python/commit/08aef7144a831145d2e8d20f6648e93e4371efde))
* **deps:** bump the minor-and-patch group across 1 directory with 10 updates ([b3fe599](https://github.com/langchain-ai/langsmith-python/commit/b3fe5995a623cf665e5553f6af627524a27daf15))

## [0.16.9](https://github.com/langchain-ai/langsmith-python/compare/v0.16.8...v0.16.9) (2026-12-04)


### Features

* add Azure OpenAI as a decision-model provider ([bfe8852](https://github.com/langchain-ai/langsmith-python/commit/bfe8852fbd24c3314d6de3e6074392282d6b04e5))
* **sandboxes:** publish the sandbox architecture field ([fa605ef](https://github.com/langchain-ai/langsmith-python/commit/fa605efc3c166031694c63b3fb743a5914efa75a))
* **sdk:** distinct user agent for Python AsyncClient ([05167c5](https://github.com/langchain-ai/langsmith-python/commit/05167c5af756e530e39251aae16b2beaf1aba7e6))


### Bug Fixes

* **annotation-queues:** restore legacy single-review completion for service accounts ([f5fa94f](https://github.com/langchain-ai/langsmith-python/commit/f5fa94f69469f8c807e87df345895657894cbd53))

## [0.16.8](https://github.com/langchain-ai/langsmith-python/compare/v0.16.7...v0.16.8) (2026-12-04)


### Features

* **sql:** stream SQL query results on request ([1f335c8](https://github.com/langchain-ai/langsmith-python/commit/1f335c803ee909a67e84f1b9dca015545bca2624))


### Bug Fixes

* **sandbox:** verify proxy callbacks against LangSmith's sandbox callback keys, and refuse user tokens signed with them ([25ef57b](https://github.com/langchain-ai/langsmith-python/commit/25ef57b471e99cfd59ce1dc29894a0be3a35e8e7))
* **sdk-py:** make Google ADK traces render correctly in Trajectory ([548b354](https://github.com/langchain-ai/langsmith-python/commit/548b354367e4a84dd0b86656eb75832afd7200d8))


### Chores

* **deps-dev:** bump types-psutil from 7.2.2.20260906 to 7.2.2.20261111 in /sdks/python ([2955b29](https://github.com/langchain-ai/langsmith-python/commit/2955b298dc6f91abafa70ae7e35dc5a4cd69099f))

## [0.16.7](https://github.com/langchain-ai/langsmith-python/compare/v0.16.6...v0.16.7) (2026-12-03)


### Features

* **annotation-queues:** record finals as feedback on the item's run ([5dfe12b](https://github.com/langchain-ai/langsmith-python/commit/5dfe12bdc03a644e6dcef7941410e215dbd2dc3b))
* **annotation-queues:** separate Disagreed from Completed in the review sidebar and queue Overview ([35d6880](https://github.com/langchain-ai/langsmith-python/commit/35d6880d0393347690595da9cf13d009c6294c8b))
* **authz:** switch checks to the renamed permissions [resolves ENT-2053] ([ec6f984](https://github.com/langchain-ai/langsmith-python/commit/ec6f984fa18e992b48571f004ce52a5925cba167))
* **mcp:** let agents set up online evaluation and automation rules ([001dc95](https://github.com/langchain-ai/langsmith-python/commit/001dc9533fd5eceedf2c59b7e6c37934cd0c1650))
* **python:** capture hook outputs in Claude Agent SDK traces ([3e5ff01](https://github.com/langchain-ai/langsmith-python/commit/3e5ff017a53ceba1bebdce824782c88268b44b19))
* **sdk-python:** make the sandbox SSE connect timeout configurable ([be6e64a](https://github.com/langchain-ai/langsmith-python/commit/be6e64a84337efd9bfdd817680d0414664874d97))
* **sdks:** accept caller-supplied sandbox command IDs ([c3aa307](https://github.com/langchain-ai/langsmith-python/commit/c3aa307b876285952b14129a9cfdf63ae38b17fd))
* **sdks:** eagerly reconnect and close sandbox command handles ([f179ba3](https://github.com/langchain-ai/langsmith-python/commit/f179ba38ed7fc5e5a2abca46a0858680b4974b0e))


### Bug Fixes

* **sdk-python,sdk-go:** close dead sandbox tunnel sessions via yamux keepalive ([3063ef9](https://github.com/langchain-ai/langsmith-python/commit/3063ef954751047c8cb2c24c5ea5f66cd90e2247))
* **sdks:** keep sandbox command streams open after kill ([cb59099](https://github.com/langchain-ai/langsmith-python/commit/cb5909908f9d79c10ddc784c55c1241bc4b583de))
* **sdks:** keep voice audio under the OTLP request size limit ([6884464](https://github.com/langchain-ai/langsmith-python/commit/6884464bcc24cd8f2b33e88a5f8ba87bcde28b66))
* **sdk:** wait for the boot in Python start_sandbox ([63b9105](https://github.com/langchain-ai/langsmith-python/commit/63b9105b08f026c0a1934b62207d2ccd289762fa))


### Documentation

* document v2 query filter syntax ([5a57404](https://github.com/langchain-ai/langsmith-python/commit/5a57404e593fae341bad7817c54e29d8cdb7a31b))

## [0.16.6](https://github.com/langchain-ai/langsmith-python/compare/v0.16.5...v0.16.6) (2026-12-02)


### Features

* **sandboxes:** publish command and network log OpenAPI contracts ([5ca9708](https://github.com/langchain-ai/langsmith-python/commit/5ca9708917634c889a825050d32262435ccf171d))

## [0.16.5](https://github.com/langchain-ai/langsmith-python/compare/v0.16.4...v0.16.5) (2026-12-02)


### Features

* **sdk:** generate organization data planes ([fd55954](https://github.com/langchain-ai/langsmith-python/commit/fd55954c37a460de2bd36a610d2afe88ceb986d0))


### Bug Fixes

* **sdk:** finalize Anthropic streams with required JSON buffers ([d213099](https://github.com/langchain-ai/langsmith-python/commit/d213099a5da6e2be4f7af8efc5b5f28dee429f44))

## [0.16.4](https://github.com/langchain-ai/langsmith-python/compare/v0.16.3...v0.16.4) (2026-12-01)


### Features

* **annotation-queues:** add open and waiting_on_others item lists ([d6f0a2f](https://github.com/langchain-ai/langsmith-python/commit/d6f0a2f982bcdfdc1da31cac2f57b5bef9f3f8d5))
* Context Hub stores binary and large files, and Git mirrors ([2081e98](https://github.com/langchain-ai/langsmith-python/commit/2081e9852128b7ad936d8094ccbb4438ab04ac11))
* **evaluators:** add a trajectory evaluator type for raven-1 ([a481107](https://github.com/langchain-ai/langsmith-python/commit/a48110743a0d7fef56e5ff2c07e2c4ee6adfbd8d))
* **python:** trace every MCP client and server with configure_mcp ([9f0267a](https://github.com/langchain-ai/langsmith-python/commit/9f0267ad9ebf0987157bef8f11bc264af70bdb27))


### Bug Fixes

* gate sandbox nested virtualization behind an entitlement ([4280331](https://github.com/langchain-ai/langsmith-python/commit/4280331f39627ddde52537e22ca4a50e4685f401))

## [0.16.3](https://github.com/langchain-ai/langsmith-python/compare/v0.16.2...v0.16.3) (2026-11-29)


### Features

* accept cancelled run status in readers ([de01f91](https://github.com/langchain-ai/langsmith-python/commit/de01f914282e8318e0d88be4808d61351499a9b4))
* **python:** trace MCP clients and servers ([36c0092](https://github.com/langchain-ai/langsmith-python/commit/36c009298d1dd673d8bb80e9fa57d20ccd3f4519))
* **runs:** expose inserted_at on V2 run and comparison reads ([f281234](https://github.com/langchain-ai/langsmith-python/commit/f28123498b2d28e3abcd455baa8b3cdb6d02b12e))
* **sdks:** emit ls_run_status on OTEL spans and test Claude Agent SDK cancel paths (LIN-734) ([25dbca6](https://github.com/langchain-ai/langsmith-python/commit/25dbca62aa9ffc69c048dcb8b2be96b5b69c42b2))


### Bug Fixes

* **python:** drop vulnerable Soup Sieve from the SDK lockfile ([d8b44cd](https://github.com/langchain-ai/langsmith-python/commit/d8b44cda15db1d1c6d765a58a7482997ba44530e))
* **sdk:** say Python replacements are async in deprecation warnings ([2f811fc](https://github.com/langchain-ai/langsmith-python/commit/2f811fc8105fad568e4837755675f0200e759632))
* **sdks:** patch vulnerable Java, JavaScript and Python SDK dependencies ([76f1f01](https://github.com/langchain-ai/langsmith-python/commit/76f1f019f6e08def8208139f275788bd864f2e07))

## [0.16.2](https://github.com/langchain-ai/langsmith-python/compare/v0.16.1...v0.16.2) (2026-11-24)


### Features

* **annotation-queues:** list a queue's reviewers with their progress ([73c5164](https://github.com/langchain-ai/langsmith-python/commit/73c516406db2b26ef436194ff4051d66488161f8))


### Bug Fixes

* **sdk:** keep only span context for ended OTel spans ([5857a07](https://github.com/langchain-ai/langsmith-python/commit/5857a07a9467a07cc429cafae1da2312c4f52218))
* **sdk:** log Gemini model turns with the assistant role in wrapper inputs ([35bb388](https://github.com/langchain-ai/langsmith-python/commit/35bb388ac3133c84dff259d1dd2272707f817555))

## [0.16.1](https://github.com/langchain-ai/langsmith-python/compare/v0.16.0...v0.16.1) (2026-11-23)


### Features

* **cli:** expose sandbox memory, lifecycle, snapshot, volume and file options ([1b8dd10](https://github.com/langchain-ai/langsmith-python/commit/1b8dd10c48a953ccde464a48c072f1835f6081ea))
* **sdks:** post thread feedback from the Python and JS clients ([a76e04c](https://github.com/langchain-ai/langsmith-python/commit/a76e04c94b763d7361b60d4843090ae385d2a931))

## [0.16.0](https://github.com/langchain-ai/langsmith-python/compare/v0.15.1...v0.16.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* add cursor-paginated workspace secrets listing

### Features

* add cursor-paginated workspace secrets listing ([9707eec](https://github.com/langchain-ai/langsmith-python/commit/9707eec8967680287b4b491202fb7a135f4acffc))
* **feedback:** delete feedback from Go ([5015724](https://github.com/langchain-ai/langsmith-python/commit/501572413bb2669a5a10eaeb2c42781749220d97))
* **sdk:** Let tracing_context Skip Copying the Parent's Tags and Metadata ([1cd8712](https://github.com/langchain-ai/langsmith-python/commit/1cd8712955f446888856a4c38c08fc5808687678))


### Bug Fixes

* **robin:** keep Terminal-Bench verifiers running through a dropped connection ([b1e64c2](https://github.com/langchain-ai/langsmith-python/commit/b1e64c2cf4b93176f39985ddfba771be96e68520))
* **run-rules:** return backfill_id on create and list every outcomes page in backfill logs ([5f4b65a](https://github.com/langchain-ai/langsmith-python/commit/5f4b65ad8e433de8e6cdff0ef570980b63ad8b00))

## [0.15.1](https://github.com/langchain-ai/langsmith-python/compare/v0.15.0...v0.15.1) (2026-11-20)


### Features

* **annotation-queues:** return agreement on the items list and count ([b7423ba](https://github.com/langchain-ai/langsmith-python/commit/b7423bafcfefb0b62d0cdd01d2fdeb748f059d2b))
* **annotation-queues:** set and clear a final answer on a completed item ([c14d018](https://github.com/langchain-ai/langsmith-python/commit/c14d0186ffda299e420c55dfa9fae45ddf01f6c1))
* **host:** chart Postgres out-of-memory restarts for Cloud SQL deployments ([2c8e849](https://github.com/langchain-ai/langsmith-python/commit/2c8e84998d1f56795c56ff185a50ac1ded484ab8))
* let LangSmith MCP agents report product feedback ([b868c51](https://github.com/langchain-ai/langsmith-python/commit/b868c519b3db2f6b3728313c37b5af1b157e1955))
* **python:** let evaluate() upload only some runs ([5ac14ce](https://github.com/langchain-ai/langsmith-python/commit/5ac14ce6f483ab36caa780206467f85274375a2c))
* **runs:** add stride to /v2/threads/stats and return thread feedback stats ([4a0a372](https://github.com/langchain-ai/langsmith-python/commit/4a0a372b863385a27edc3a02891a9d97e0c4ee86))
* **sdk:** add sandbox volumes, batch delete and usage to the SDKs ([be58592](https://github.com/langchain-ai/langsmith-python/commit/be58592acb97669ef4caea85157a81e57651c677))
* **sdk:** add tag_value_ids to sandbox create in the Python and JS clients ([98c80a8](https://github.com/langchain-ai/langsmith-python/commit/98c80a8a344cff3205a3ca72de30ebc933da3837))
* **sdk:** generate workspace resource tag keys and values ([d54dea5](https://github.com/langchain-ai/langsmith-python/commit/d54dea5b8eed54b9aed89c1430b89133137ba154))


### Bug Fixes

* **run-rules:** apply all filters together in GET /runs/rules ([4469dc4](https://github.com/langchain-ai/langsmith-python/commit/4469dc4462fb5e59149512a95941a70fd57c183f))
* **runs:** gate standard runs/query page limits behind FF_RUNS_QUERY_PAGE_LIMITS [closes LSO-5052] ([5db2818](https://github.com/langchain-ai/langsmith-python/commit/5db28184dc1e99e02ab519f0f3e1db1ed5dcef86))
* **sdk:** Preserve local evaluation experiment names ([294d059](https://github.com/langchain-ai/langsmith-python/commit/294d05953aca4d48ff8a5f6bd7a19eb88dc4da41))


### Documentation

* **runs:** mark POST /v2/traces/query as a read [closes LSO-5053] ([40be1b7](https://github.com/langchain-ai/langsmith-python/commit/40be1b7543e13be56215f3ee32e3e1e3970f748a))


### Build System

* **deps:** bump the minor-and-patch group across 1 directory with 4 updates ([72a2cf0](https://github.com/langchain-ai/langsmith-python/commit/72a2cf057c6c883504bcf5bc0fa9181e708d4aac))

## [0.15.0](https://github.com/langchain-ai/langsmith-python/compare/v0.14.17...v0.15.0) (2026-11-17)


### ⚠ BREAKING CHANGES

* **sessions:** publish v2 write APIs and SDK methods
* **sandboxes:** require explicit permissions for sandbox access delegation
* drop Python 3.10 support from the Python SDK
* **sandboxes:** add literal and callback proxy attribution
* **sessions:** filter GET /api/v2/sessions by session type
* **api:** hide the Missing sentinel from annotation queue and chart PATCH schemas
* **sdk:** feedback rubric parity in the Python and JS clients
* **sessions:** document project costs as numbers

### Features

* add evaluator metadata field ([1946f6e](https://github.com/langchain-ai/langsmith-python/commit/1946f6e9f7b864f6aebfdffea815243a8c4e58a6))
* **agent-platform:** expose the agent's UUID on agent responses ([2d5cf37](https://github.com/langchain-ai/langsmith-python/commit/2d5cf37c96f57e40b2f68c7df728263036cbc08b))
* **annotation-queues:** return rubric keys from the queue list behind include_rubric_keys ([1d763e4](https://github.com/langchain-ai/langsmith-python/commit/1d763e43317542405fa178bd38a82ea7ab36d3be))
* **byoc:** make sandboxes opt-in on AWS data planes and default host headroom to 0 ([51ef7b6](https://github.com/langchain-ai/langsmith-python/commit/51ef7b69ada0bba468c37e282da5a26ac10bad2d))
* **cli,sdk-go:** store profile secrets in the OS keychain ([97f54e8](https://github.com/langchain-ai/langsmith-python/commit/97f54e8864179d77bd020737ba69eaf924403acb))
* **engine:** add issue type (actionable | finding) ([c4fb9cc](https://github.com/langchain-ai/langsmith-python/commit/c4fb9cc7c42f333c898814e06a72d19b4abeb4d4))
* expose AI search parse in the public API and SDKs ([880094a](https://github.com/langchain-ai/langsmith-python/commit/880094ac1df440e854c73a8f86303c7b0a8bd437))
* filter evaluators by metadata ([e1e7163](https://github.com/langchain-ai/langsmith-python/commit/e1e71637c25337855a5fa9ca4f310b8a78085202))
* generate SQL query SDK clients ([ea8e5b2](https://github.com/langchain-ai/langsmith-python/commit/ea8e5b2c9fb66f6e3db764248b2e77b2b3813a35))
* parse AI search in query endpoints ([062348b](https://github.com/langchain-ai/langsmith-python/commit/062348bff0261e99a33b83447e98be45bca8e516))
* per-priority queue charts on the deployment metrics page ([c3d0b10](https://github.com/langchain-ai/langsmith-python/commit/c3d0b10dde48aaef54b0c4f795803aed7982ba67))
* **rules:** deprecate GET /api/v1/runs/rules and index run_rules for V2 paging ([04f42e8](https://github.com/langchain-ai/langsmith-python/commit/04f42e84892b74bc9d3d0c134990746e55d3803a))
* **run-rules:** accept v2 filters for thread evaluators ([3dcaf2a](https://github.com/langchain-ai/langsmith-python/commit/3dcaf2a241941544d46e53927fed8803ceecb416))
* **run-rules:** thread-level decision-model rules ([36c9ac8](https://github.com/langchain-ai/langsmith-python/commit/36c9ac8aacab53b067f0acc28f5a57a81aea6053))
* **sandboxes:** add literal and callback proxy attribution ([27d44b2](https://github.com/langchain-ai/langsmith-python/commit/27d44b2d8e660502cb4906d10001f63588080750))
* **sandboxes:** narrow AWS/GCP proxy rules with match_hosts, pass through presigned URLs ([107469c](https://github.com/langchain-ai/langsmith-python/commit/107469c6d225dac9f03d2a447ed74e3378547824))
* **sandboxes:** require explicit permissions for sandbox access delegation ([a1097c0](https://github.com/langchain-ai/langsmith-python/commit/a1097c00e27174593e4b73a04e2618ffacf4c4de))
* **sandboxes:** restrict header rules to an exact scheme and port ([bc27c0b](https://github.com/langchain-ai/langsmith-python/commit/bc27c0b17fc07cb0b71f9068228bf75bb757ecf4))
* scope roster queue review to dealt assignments ([a19f4cb](https://github.com/langchain-ai/langsmith-python/commit/a19f4cb1ec05549d5464baaa986c39b406eb55d9))
* **sdk:** add bulk example metadata update to the SDKs ([61e191c](https://github.com/langchain-ai/langsmith-python/commit/61e191cccdc582d19a77da06635d6199fe7a5df1))
* **sdk:** add datasets.listV2 for GET /api/v2/datasets ([8647b03](https://github.com/langchain-ai/langsmith-python/commit/8647b03842af213fe5b75dc0ff95a03bac77276e))
* **sdk:** feedback rubric parity in the Python and JS clients ([c64557b](https://github.com/langchain-ai/langsmith-python/commit/c64557b196328a2c437b7511354cd16edd33f4d9))
* **sdk:** generate Prompt Hub repos and commits in the Python and TypeScript SDKs ([e6e6c54](https://github.com/langchain-ai/langsmith-python/commit/e6e6c544364d6e28facd4ceae2ca8dfba6facd72))
* **sdk:** generate workspace secrets list ([065ac4b](https://github.com/langchain-ai/langsmith-python/commit/065ac4b7788156ca7d8edeb480f30420e9728bde))
* **sdks:** add paginated V2 rule-list methods ([195a55e](https://github.com/langchain-ai/langsmith-python/commit/195a55e94c4ad3e0f39015cad09c71cd1a952190))
* **sdks:** move internal methods off deprecated endpoints ([c26a507](https://github.com/langchain-ai/langsmith-python/commit/c26a507ab442d449cad7d6e5604725b7c925c15f))
* search agents by normalized name or ID ([5a457da](https://github.com/langchain-ai/langsmith-python/commit/5a457dabeb5e8fbdcbbacfb4d127e924393c3818))
* **sessions:** accept longlived_ttl_days on POST and PATCH /sessions ([197e23a](https://github.com/langchain-ai/langsmith-python/commit/197e23a76af1a79a4cd082a1b6afdf7c338d0ca7))
* **sessions:** add cursor-paginated GET /api/v2/sessions ([18e75c0](https://github.com/langchain-ai/langsmith-python/commit/18e75c0fa5efb55c1e8ba2fac9edcf8a9366dfef))
* **sessions:** filter GET /api/v2/sessions by session type ([48395aa](https://github.com/langchain-ai/langsmith-python/commit/48395aa26c15d53d6ab478f35b4eaade3b94fad8))
* **sessions:** publish v2 write APIs and SDK methods ([46ea4a6](https://github.com/langchain-ai/langsmith-python/commit/46ea4a656e7c21b97bd42c904ce1a3938668b231))
* show total agent count in the table header ([97c0f0a](https://github.com/langchain-ai/langsmith-python/commit/97c0f0a5f61c932da68b6240268ae7bf4738a0ad))
* **ttl:** make the allowed long-lived retention days configurable ([b6ff0be](https://github.com/langchain-ai/langsmith-python/commit/b6ff0bea4b1c851ad14f9908b049c3cda4c9d2f7))


### Bug Fixes

* **api:** hide the Missing sentinel from annotation queue and chart PATCH schemas ([30c0710](https://github.com/langchain-ai/langsmith-python/commit/30c071003eb8eb7fd2d2d4cd933ccaa6bd931c13))
* drop Python 3.10 support from the Python SDK ([6ec8267](https://github.com/langchain-ai/langsmith-python/commit/6ec8267b97589912693badd6a8e5a8a5c506b4b4))
* enable changing Studio no-code agent owners ([141af0e](https://github.com/langchain-ai/langsmith-python/commit/141af0e7f91a40c37411ae922d7d083aaece9afa))
* expose session dashboards in Python and TypeScript SDKs ([8a1300c](https://github.com/langchain-ai/langsmith-python/commit/8a1300cd043c08cf4dd785f11a1741fb4fe16d30))
* **sandboxes:** never attach proxy credentials to non-canonical paths ([96101f4](https://github.com/langchain-ai/langsmith-python/commit/96101f42bc044970bea0a52f6fb88f722b16c985))
* **sdk:** update dataset splits via the bulk metadata endpoint ([a5a1578](https://github.com/langchain-ai/langsmith-python/commit/a5a1578bc48a514eb9177e554ac15fe2084e064e))
* **sessions:** align v1 endpoint sunset notices to July 1, 2027 ([187ecd6](https://github.com/langchain-ai/langsmith-python/commit/187ecd650e06c3ec611fee3edeab329fec05c841))
* **sessions:** document project costs as numbers ([f8e3393](https://github.com/langchain-ai/langsmith-python/commit/f8e33934ed963f6e23d24b7dbb718bb328e5f4d7))
* **sessions:** generate sessions.delete for the Python and TypeScript SDKs ([cea2b6b](https://github.com/langchain-ai/langsmith-python/commit/cea2b6b722d91c6025aa902bdb017772d6281a47))
* **sessions:** generate sessions.retrieve for the Python and TypeScript SDKs ([957d161](https://github.com/langchain-ai/langsmith-python/commit/957d161e51585db4f9236cfe7b9f8a540c9aedf4))


### Chores

* **deps:** bump joserfc from 1.7.5 to 1.7.6 in /sdks/python ([1d8000c](https://github.com/langchain-ai/langsmith-python/commit/1d8000cf3c1288b733be652bebc0f15af417d70e))
* **deps:** bump the minor-and-patch group across 1 directory with 19 updates ([58f5e51](https://github.com/langchain-ai/langsmith-python/commit/58f5e515747410198a4a33742d99e705b158aa12))
* **deps:** update Python SDK vcrpy and importlib-metadata ([7b1ce5c](https://github.com/langchain-ai/langsmith-python/commit/7b1ce5ce1100599d8090f2793d070b736a3d6d36))
* **sdk:** accept preserve_memory_on_stop in sandbox create_sandbox ([2bd3c54](https://github.com/langchain-ai/langsmith-python/commit/2bd3c5425baae33ba984a40414dbffb72586c4c7))


### Documentation

* **annotation-queues:** document extend_trace_retention default on add items ([8c26bbb](https://github.com/langchain-ai/langsmith-python/commit/8c26bbbe758e68a882aa39f9bb7b8ad88c3a55e6))
* clarify public trace query read semantics ([36d5c7c](https://github.com/langchain-ai/langsmith-python/commit/36d5c7c61d5d0db0502e9c5b55f3a2e502f90fa9))


### Build System

* **deps-dev:** bump types-requests from 2.33.0.20261006 to 2.33.0.20261030 in /sdks/python ([07f76fc](https://github.com/langchain-ai/langsmith-python/commit/07f76fc24a1d4819c5a680e0801412effa71e0a4))
* **deps-dev:** bump types-tqdm from 4.70.0.20260906 to 4.70.0.20261106 in /sdks/python ([4a7d880](https://github.com/langchain-ai/langsmith-python/commit/4a7d880a8d81e4759ce406d8aa8572d69edd2b35))
* **deps-dev:** bump vcrpy from 8.5.0 to 9.4.2 in /sdks/python ([4481573](https://github.com/langchain-ai/langsmith-python/commit/4481573dac06cf82e28b1056261a0c425826fb22))
* **deps:** bump authlib from 1.8.0 to 1.9.1 in /sdks/python ([f987c2c](https://github.com/langchain-ai/langsmith-python/commit/f987c2cb84cc1720cc305db6637bce047f29c2be))
* **deps:** bump nltk from 3.10.3 to 3.10.4 in /sdks/python ([8b7665c](https://github.com/langchain-ai/langsmith-python/commit/8b7665c76da5825a706da4c2f65a017d53c9cd49))
* update Python SDK MCP security dependencies ([e1f29ce](https://github.com/langchain-ai/langsmith-python/commit/e1f29ce5573c1a5c25a4135e1f6266d4506965a7))
* update Python SDK security dependencies (nltk, pillow, pyasn1) ([cc536ee](https://github.com/langchain-ai/langsmith-python/commit/cc536ee135dd5bc7f302a8a977d05e4f51b27b5a))

## [0.14.17](https://github.com/langchain-ai/langsmith-python/compare/v0.14.16...v0.14.17) (2026-11-02)


### Features

* **cli:** add langsmith evaluators create-decision-model ([534a040](https://github.com/langchain-ai/langsmith-python/commit/534a040cfe964f13a6f18a9dd754e93e0661fed8))
* **sandboxes:** AWS session tags on proxy role rules ([bc15831](https://github.com/langchain-ai/langsmith-python/commit/bc15831e6c47ed6bab97b5494973089ed1df39a7))
* **sdk:** read profile api_key_env in Python, JS and Java SDKs ([ce4946f](https://github.com/langchain-ai/langsmith-python/commit/ce4946f1906f5bef55f10526c24acbfbb4e1202d))


### Bug Fixes

* **evaluators:** show the effective spend limit in the evaluator tables ([b00e161](https://github.com/langchain-ai/langsmith-python/commit/b00e1613f5b5bdb02e8dbfcf4705edf0e8eb1389))
* expose v1 session creation and updates in Python and TypeScript SDKs (LSO-4121, LSO-4130) ([de2293b](https://github.com/langchain-ai/langsmith-python/commit/de2293b2f6e33310bf8fd0f27805df97f0c84ea5))
* restore disposable Engine sandboxes with released SDK ([6529456](https://github.com/langchain-ai/langsmith-python/commit/6529456e7a84290024a635bac12f90efbe8833cf))
* **sdks:** unify shared-profile OAuth refresh locking ([d9c5731](https://github.com/langchain-ai/langsmith-python/commit/d9c5731c770651ab20b89e8d8792f02331e6ac81))


### Chores

* **deps-dev:** bump types-requests from 2.33.0.20260906 to 2.33.0.20261006 in /sdks/python ([6c9be7b](https://github.com/langchain-ai/langsmith-python/commit/6c9be7b1de45ee23892554b303f1244a97dc92a2))


### Documentation

* **sandboxes:** document match_paths on proxy rules ([b764565](https://github.com/langchain-ai/langsmith-python/commit/b76456565e21e4e6db018a1bb3880517a2773fbd))


### Build System

* refresh CA bundles for dev ops ([b202202](https://github.com/langchain-ai/langsmith-python/commit/b2022023baf08720440cf594d6bb7bc540d50053))

## [0.14.16](https://github.com/langchain-ai/langsmith-python/compare/v0.14.15...v0.14.16) (2026-10-29)


### Features

* **py:** trace OpenAI Agents API sessions in wrap_openai ([dac7037](https://github.com/langchain-ai/langsmith-python/commit/dac7037c898ee39ea605ca47c8831d2653c06f0b))
* **sdks:** add create_decision_model to the generated SDKs ([61afde1](https://github.com/langchain-ai/langsmith-python/commit/61afde1097584e69578330b97517b836975b942d))


### Bug Fixes

* **sdk:** drop the base workspace for write replicas on another instance ([1a255bb](https://github.com/langchain-ai/langsmith-python/commit/1a255bb0bbae6cbaba0f6e1a39baabc437929b7e))


### Reverts

* provision disposable Engine sandboxes ([d3a4a2c](https://github.com/langchain-ai/langsmith-python/commit/d3a4a2c4ca6413ffaea91e2d27eee5d32b29e49f))

## [0.14.15](https://github.com/langchain-ai/langsmith-python/compare/v0.14.14...v0.14.15) (2026-10-29)


### Features

* add HTTPS destination rewrite rules for sandboxes ([3e27a3a](https://github.com/langchain-ai/langsmith-python/commit/3e27a3a405300aaca73df109c6fe900bb17a094c))
* **annotation-queues:** rubric item required_if and visible_if conditions ([7af99d4](https://github.com/langchain-ai/langsmith-python/commit/7af99d4f24ba8ba1ed4aea5a184b7d77f7499bc2))
* **feedback:** add allows_multiple_categories flag to categorical feedback configs ([ae2d72f](https://github.com/langchain-ai/langsmith-python/commit/ae2d72fb3b965f97c48865ff2400b485ec9abfe4))
* **sandboxes:** allow non-persistent mode for all tenants ([8ff0144](https://github.com/langchain-ai/langsmith-python/commit/8ff01441a9f07e1ced19451c32b47d962ae16336))
* **sandboxes:** show granular usage instead of dollar estimates ([8b48112](https://github.com/langchain-ai/langsmith-python/commit/8b481128795c22581e1d3612251507ab939376d1))
* **sdk-py:** support CLI profile selection and preferred profile auth ([331fec0](https://github.com/langchain-ai/langsmith-python/commit/331fec0ccdbe7326784d053160ff25f920798d10))


### Bug Fixes

* **ci:** keep Co-authored-by trailers in SDK exports ([1702d37](https://github.com/langchain-ai/langsmith-python/commit/1702d37a9ede32578ea24944596afb9eb2284010))
* **sandboxes:** cap non-persistent sandbox disk at 16 GiB per vCPU ([1171a82](https://github.com/langchain-ai/langsmith-python/commit/1171a82cd3a8bd277f8e72d76d538cdd07c9696f))
* **sandboxes:** retain recorded storage across sampling gaps ([9e81d8e](https://github.com/langchain-ai/langsmith-python/commit/9e81d8ee06f628f191b5fdaf153a47aaace122a1))
* **sdk-py:** show SmithDB migration deprecation warnings by default ([acfb537](https://github.com/langchain-ai/langsmith-python/commit/acfb5376dbfc4849576f0659024b2d23a1773f26))


### Performance Improvements

* provision disposable Engine sandboxes ([037ec1d](https://github.com/langchain-ai/langsmith-python/commit/037ec1d1fc44901aa0a13dcb49ed355459da44a1))


### Chores

* **sdks:** regenerate python.patch for tzdata 2026.6 ([d0678b8](https://github.com/langchain-ai/langsmith-python/commit/d0678b8ac40717266a65d225f54902a6d8ecabfd))


### Documentation

* **api:** describe the annotation queue, example and feedback token CLI flags ([b7ab19b](https://github.com/langchain-ai/langsmith-python/commit/b7ab19b9a6dba917df268149ea380bfc17621b71))

## [0.14.14](https://github.com/langchain-ai/langsmith-python/compare/v0.14.13...v0.14.14) (2026-10-27)


### Features

* include subtree usage in frontend runs queries ([5e8d827](https://github.com/langchain-ai/langsmith-python/commit/5e8d827def1ecacd55760d7c36f86752589feb8c))
* **python:** accept address in agent and voice integrations ([6704dd3](https://github.com/langchain-ai/langsmith-python/commit/6704dd3e954195448c3c3f2a809d8cccd0e70648))
* **python:** accept address in wrapper tracing_extra ([cea48fa](https://github.com/langchain-ai/langsmith-python/commit/cea48fa75f34c8229575bfcf5d0d5e82a4222532))
* **sdks:** stream v2 run, trace and thread queries ([b5e557a](https://github.com/langchain-ai/langsmith-python/commit/b5e557a204cff0f68ed32818f9658c00b9d88d24))

## [0.14.13](https://github.com/langchain-ai/langsmith-python/compare/v0.14.12...v0.14.13) (2026-10-27)


### ⚠ BREAKING CHANGES

* **sandboxes:** add sandbox volumes

### Features

* add agent owner API support ([6854d88](https://github.com/langchain-ai/langsmith-python/commit/6854d8813f18143f8f5ec2af758eade440e6b020))
* **backend:** add support for uploading custom avatars for agents ([f06bffc](https://github.com/langchain-ai/langsmith-python/commit/f06bffceb9233646afcbac98d2e76d478c48b304))
* **engine:** scan and fix GitLab projects through a workspace service account ([19f9076](https://github.com/langchain-ai/langsmith-python/commit/19f90767908aec4a9c6ca11d90c01e913e7df153))
* **engine:** scope GitHub fixes to the instance they were opened on ([fc41248](https://github.com/langchain-ai/langsmith-python/commit/fc4124843e7b20a5e12372a92b051552b9e53c4c))
* **js-sdk:** batch createFeedback through the multipart endpoint ([a6569b5](https://github.com/langchain-ai/langsmith-python/commit/a6569b5fbf212fe58b624faf07003d7def5709ab))
* let Engine boards verify without requesting a preview ([f1c915e](https://github.com/langchain-ai/langsmith-python/commit/f1c915e6a7b249951ed8d9e8aaa5e39212643704))
* **sandboxes:** add sandbox volumes ([f4bef1c](https://github.com/langchain-ai/langsmith-python/commit/f4bef1ccbb20849a121e69a13f86913f4e3bc000))
* **sandboxes:** create non-persistent sandboxes with `persistent: false` (private beta), never billed for storage ([4f8def7](https://github.com/langchain-ai/langsmith-python/commit/4f8def7c176c33813aa1d190ccaf95332d165a94))
* **sandboxes:** embed token-mode service URLs and browser windows with the token kept out of server-visible URLs ([d9188df](https://github.com/langchain-ai/langsmith-python/commit/d9188df1a53b5d3924d0589b45730e90a23e9be1))
* **sandboxes:** relay sandbox egress through a customer's network ([9363303](https://github.com/langchain-ai/langsmith-python/commit/9363303d3788f4fa399067ca60c7c65c920db990))
* **sandboxes:** sandbox functions ([89f7345](https://github.com/langchain-ai/langsmith-python/commit/89f73451e4c0de94c78cb5636011ea60d4058354))
* **sdk:** add select and exclude_default_fields to list_examples in the Python SDK ([bbf5b46](https://github.com/langchain-ai/langsmith-python/commit/bbf5b469559fe95c69f6832e82e2d9bc8cf50ac3))
* **sdks:** add resolve_destination to the Python SDK ([012283c](https://github.com/langchain-ai/langsmith-python/commit/012283cdfa9123b8119e84601355a311c4547464))


### Bug Fixes

* **py:** make Client.flush() wait for buffered run ops ([ccfb6b5](https://github.com/langchain-ai/langsmith-python/commit/ccfb6b5c1df5f839df02684dc121ae4f6dfb9155))
* **sdk-python:** stop AsyncExperimentResults iteration from hanging when processing fails ([ba06e4b](https://github.com/langchain-ai/langsmith-python/commit/ba06e4b29fb3f151cf98ed07d3bffca796b51853))
* **sdk:** default Python agent creation to EXTERNAL ([39fb8af](https://github.com/langchain-ai/langsmith-python/commit/39fb8af8a50c07aab13f634e725b8d4de9818fea))
* **security:** update application certifi bundles ([82a5a67](https://github.com/langchain-ai/langsmith-python/commit/82a5a67f274c0900ea50108f0b00fe903373f6f6))


### Chores

* release 0.14.13 ([19c23cf](https://github.com/langchain-ai/langsmith-python/commit/19c23cfd6a5d1a694efec9c77ecc82f4d4845946))


### Documentation

* remove the beta label from agent addressing ([a19186a](https://github.com/langchain-ai/langsmith-python/commit/a19186ab077b77bf70bef020a6c80d6c2694d98c))
* **threads:** bring POST /api/v2/threads/query into API standards compliance ([5fe228c](https://github.com/langchain-ai/langsmith-python/commit/5fe228cff681c82f0a3da4ca54acf84ff44a2406))


### Refactors

* consolidate SDK tooling under sdks ([c2f0ef2](https://github.com/langchain-ai/langsmith-python/commit/c2f0ef2e1f0d6989ed73030864db679f47c5b6fe))


### Build System

* **deps:** consolidate dependency updates and align checkpoint versions ([5cdd396](https://github.com/langchain-ai/langsmith-python/commit/5cdd3965ab971d2766d106f108daea4ffe31dbe5))

## [0.14.12](https://github.com/langchain-ai/langsmith-python/compare/v0.14.11...v0.14.12) (2026-10-21)


### Features

* **agents:** add agent registry CRUD to SDKs and CLI ([d3de1d5](https://github.com/langchain-ai/langsmith-python/commit/d3de1d5e012e92e9f585e43c2ed6bb2bc05703bc))
* **authz:** add root_run_metadata policy conditions and compiled trace_filters ([64684e0](https://github.com/langchain-ai/langsmith-python/commit/64684e058ff7339501fb121920cb8d04a2517a43))
* **cli:** expose runs share and get-url to the CLI ([fcfae7c](https://github.com/langchain-ai/langsmith-python/commit/fcfae7cde308b3962eb324bed7aa2772f116ea87))
* **evaluators:** add trajectory input type for code evaluators ([9b6f6e5](https://github.com/langchain-ai/langsmith-python/commit/9b6f6e540ac7c2f6f9e96d26ab78c546cf15e6af))
* **sandboxes:** let LangSmith login service URLs be embedded by named origins ([dcf7c3e](https://github.com/langchain-ai/langsmith-python/commit/dcf7c3e1e2278756d4528a21ac279be2446db95f))
* **sdk-python:** create enforced feedback configs ([1e3cd15](https://github.com/langchain-ai/langsmith-python/commit/1e3cd1519115b805913c624239323c580fb14e2d))


### Bug Fixes

* **sandboxes:** add cursor pagination to registry listing ([1a44460](https://github.com/langchain-ai/langsmith-python/commit/1a444601f66ef1fe6ac53671b89177a8b2fc2992))
* **sdk-python:** use reference outputs for example creation ([f995f42](https://github.com/langchain-ai/langsmith-python/commit/f995f42b7e7d51ff8f0dcd1acc823573558a482f))
* **sdk-python:** use reference outputs for example creation ([7cbb508](https://github.com/langchain-ai/langsmith-python/commit/7cbb5087ab823fd1f3e97601d76a237a8e09a00b))
* **sdk:** keep wrap_openai Responses stream output when it ends incomplete or failed ([e88c57c](https://github.com/langchain-ai/langsmith-python/commit/e88c57cd3f87ffec9dd6d46027026a6821ea8f03))
* support Standard Units in sandbox cost breakdowns ([e9bee5c](https://github.com/langchain-ai/langsmith-python/commit/e9bee5c23eaf328998430a134318c5161dd02fcf))


### Chores

* remove langsmith-sdk and staging repo leftovers, update SDK docs ([459d4bd](https://github.com/langchain-ai/langsmith-python/commit/459d4bd46205d422b0466227cb431de73973c2ca))


### Documentation

* move sandbox auth options to the bottom of README.md ([#71](https://github.com/langchain-ai/langsmith-python/issues/71)) ([be8a4db](https://github.com/langchain-ai/langsmith-python/commit/be8a4dbd51dab7866d9d7791ae31e8f4d51af400))

## [0.14.11](https://github.com/langchain-ai/langsmith-python/compare/v0.14.10...v0.14.11) (2026-10-16)


### Chores

* drop the release-as pin now that 0.14.10 is out ([#68](https://github.com/langchain-ai/langsmith-python/issues/68)) ([1b41cc8](https://github.com/langchain-ai/langsmith-python/commit/1b41cc8fae1b23bc16f50cd0355dc53092803580))

## [0.14.10](https://github.com/langchain-ai/langsmith-python/compare/v0.14.9-rc.1...v0.14.10) (2026-10-15)


### Chores

* switch release-please to the stable channel, release 0.14.10 ([#52](https://github.com/langchain-ai/langsmith-python/issues/52)) ([9cbdb21](https://github.com/langchain-ai/langsmith-python/commit/9cbdb21b14c666279ae1465fe75b01cb5871a83b))

## [0.14.9-rc.1](https://github.com/langchain-ai/langsmith-python/compare/v0.12.6...v0.14.9-rc.1) (2026-10-15)


### ⚠ BREAKING CHANGES

* **sandboxes:** split ProxyGCPConfig into workload-identity and service-account variants

### Features

* add can_use_teams field to instance info response ([8fa142a](https://github.com/langchain-ai/langsmith-python/commit/8fa142a4050eb4e441f0a8a163f34ec32d593a83))
* **configs:** add deletion/enforcement fields and include_all_configs ([6fe595f](https://github.com/langchain-ai/langsmith-python/commit/6fe595f1807f2c6aeca75035221a0cb26b230a8a))
* ensure that address does not need to be revived, rely on typeddict ([#64](https://github.com/langchain-ai/langsmith-python/issues/64)) ([cd6a3b8](https://github.com/langchain-ai/langsmith-python/commit/cd6a3b8356fbfb451f4debcdc847669bf0ad2709))
* **evaluators:** add code_evaluator_input to code evaluator schemas ([cc4b6dd](https://github.com/langchain-ai/langsmith-python/commit/cc4b6dd6fad0747d2fb22fb1263ac70d4c40cad5))
* **feedback:** add feedback_config_id field and expose id on feedback config ([1b06c46](https://github.com/langchain-ai/langsmith-python/commit/1b06c463d1366645e941d2be47d0e07bf5b69407))
* **runs:** add ai_search field and SSE streaming to query endpoints ([468261e](https://github.com/langchain-ai/langsmith-python/commit/468261e7c706a30b42a148678ea626c1be10467a))
* **runs:** add min/max feedback_modified_at filter fields ([9744532](https://github.com/langchain-ai/langsmith-python/commit/9744532f6abf27893af308a35143920d5eda2259))
* **runs:** add prompt and completion cost detail metric fields ([b57c3ca](https://github.com/langchain-ai/langsmith-python/commit/b57c3caa785be888a7e543b1e1119b533b65def7))
* **runs:** add prompt and completion token detail metric fields ([86c0485](https://github.com/langchain-ai/langsmith-python/commit/86c04855d39c66b23bfa6af2ca6c9e9ae7dfdfef))
* **sandboxes:** add Azure Blob mount and Azure proxy auth config support ([6b4f573](https://github.com/langchain-ai/langsmith-python/commit/6b4f57382bde3f0ca93ffc2919f25795e463d1e4))
* **sandboxes:** add encryption spec and cache/encryption mount variants ([f8b84c7](https://github.com/langchain-ai/langsmith-python/commit/f8b84c7d27be90b55cacf50d69e212ad2823134c))
* **sandboxes:** add subject_scope and workload identity fields to AWS and GCP configs ([90d553c](https://github.com/langchain-ai/langsmith-python/commit/90d553c46e336b53eea2550b7eca9a0cfa136249))
* **sandboxes:** split ProxyGCPConfig into workload-identity and service-account variants ([e3fdc2c](https://github.com/langchain-ai/langsmith-python/commit/e3fdc2c1fb83359ff5ab399b8780fff674e04aa2))
* **sessions:** add resolve endpoint to look up a tracing project by address ([9fc8ab4](https://github.com/langchain-ai/langsmith-python/commit/9fc8ab484263d769c21b154dec3837ed119f6ff2))
* **webhooks:** add test_webhook_destination endpoint ([dd20d24](https://github.com/langchain-ai/langsmith-python/commit/dd20d2444f7277d292d5f2463b2da46705cb1f4f))


### Bug Fixes

* build, lint, and test failures (feat: add upsert and delete Slack app configuration permission scopes) ([ec9d4f0](https://github.com/langchain-ai/langsmith-python/commit/ec9d4f0b4d88def5cdf9cdbcd256c9444a877aae))
* **ci:** let pyperf workers import the bench package ([#60](https://github.com/langchain-ai/langsmith-python/issues/60)) ([8164635](https://github.com/langchain-ai/langsmith-python/commit/81646354e09b36c9c6059f6515613e3b1c235da0))
* prepare Python publishing and repair production sync ([5a1d9c1](https://github.com/langchain-ai/langsmith-python/commit/5a1d9c14c13179168c99c022be8aa8839cbabf50))


### Chores

* cut the python release candidate as 0.14.6-rc.1 ([#62](https://github.com/langchain-ai/langsmith-python/issues/62)) ([2565869](https://github.com/langchain-ai/langsmith-python/commit/2565869bc3cd4e522c9664f514ee4aab2de36f14))
* cut the python release candidate as 0.14.9-rc.1 ([#65](https://github.com/langchain-ai/langsmith-python/issues/65)) ([d4b14c4](https://github.com/langchain-ai/langsmith-python/commit/d4b14c4bde85a7c372ba6eed889c9cbe674fe3ee))


### Documentation

* **py:** document Python staging contributions ([f7e6ea5](https://github.com/langchain-ai/langsmith-python/commit/f7e6ea550bc38759aeda4874d387d7518f223ca9))
