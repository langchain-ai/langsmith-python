# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union

from ..._httpx import httpx
from ..._types import (
    Body,
    Omit,
    Query,
    Headers,
    NotGiven,
    SequenceNotStr,
    Base64FileInput,
    omit,
    not_given,
)
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.sandboxes import command_create_params
from ...types.sandboxes.command_create_response import CommandCreateResponse

__all__ = ["CommandsResource", "AsyncCommandsResource"]


class CommandsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CommandsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return CommandsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CommandsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return CommandsResourceWithStreamingResponse(self)

    def create(
        self,
        sandbox_id: str,
        *,
        command: Union[str, SequenceNotStr[str]],
        command_id: str | Omit = omit,
        keep_alive: bool | Omit = omit,
        on_exit: command_create_params.OnExit | Omit = omit,
        run_config: command_create_params.RunConfig | Omit = omit,
        shell: str | Omit = omit,
        stdin: Union[str, Base64FileInput] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandCreateResponse:
        """
        Start a non-blocking detached command inside a sandbox and return immediately
        with its command ID and PID. Output is captured to command history without
        pausing when no stream client is attached. Set keep_alive=true (with
        timeout_seconds between 1 and 86400) to hold the sandbox's idle timeout while
        the command runs; keep_alive defaults to false. When on_exit is provided,
        LangSmith POSTs a signed command.exited webhook (with X-LangSmith-Signature-JWT,
        verifiable via SandboxTokenVerifier) when the command finishes or if the sandbox
        stops before completion. Inspect status and output with GET
        /commands/{command_id} and GET /commands/{command_id}/output, or terminate with
        POST /execute/stream/kill.

        Args:
          command: Command accepts either a shell command string or an argv string array.

          command_id: CommandID optionally sets a client-chosen command identifier. Passing an
              already-running or recently finished command_id returns that command without
              starting a second process. A UUIDv7 is generated when omitted.

          keep_alive: KeepAlive prevents the sandbox from idle-stopping while this command is running.
              Defaults to false (opt-in) and requires timeout_seconds between 1 and 86400 (24
              hours) so a hung command cannot keep a sandbox awake indefinitely.

          on_exit: OnExit configures an HTTPS webhook notified when this command exits or when the
              sandbox stops before an exit code is observed.

          run_config: RunConfig overrides user, working directory, and environment variables for this
              command only.

          shell: Shell overrides the default shell when command is a shell string.

          stdin: Stdin is written to the process as it spawns (base64-encoded on the wire), after
              which stdin is closed.

          timeout_seconds: TimeoutSeconds bounds wall-clock execution time in seconds (0 means no timeout).
              Required (1-86400 seconds) when keep_alive is true.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/commands", sandbox_id=sandbox_id),
            body=maybe_transform(
                {
                    "command": command,
                    "command_id": command_id,
                    "keep_alive": keep_alive,
                    "on_exit": on_exit,
                    "run_config": run_config,
                    "shell": shell,
                    "stdin": stdin,
                    "timeout_seconds": timeout_seconds,
                },
                command_create_params.CommandCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandCreateResponse,
        )


class AsyncCommandsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCommandsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCommandsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCommandsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncCommandsResourceWithStreamingResponse(self)

    async def create(
        self,
        sandbox_id: str,
        *,
        command: Union[str, SequenceNotStr[str]],
        command_id: str | Omit = omit,
        keep_alive: bool | Omit = omit,
        on_exit: command_create_params.OnExit | Omit = omit,
        run_config: command_create_params.RunConfig | Omit = omit,
        shell: str | Omit = omit,
        stdin: Union[str, Base64FileInput] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandCreateResponse:
        """
        Start a non-blocking detached command inside a sandbox and return immediately
        with its command ID and PID. Output is captured to command history without
        pausing when no stream client is attached. Set keep_alive=true (with
        timeout_seconds between 1 and 86400) to hold the sandbox's idle timeout while
        the command runs; keep_alive defaults to false. When on_exit is provided,
        LangSmith POSTs a signed command.exited webhook (with X-LangSmith-Signature-JWT,
        verifiable via SandboxTokenVerifier) when the command finishes or if the sandbox
        stops before completion. Inspect status and output with GET
        /commands/{command_id} and GET /commands/{command_id}/output, or terminate with
        POST /execute/stream/kill.

        Args:
          command: Command accepts either a shell command string or an argv string array.

          command_id: CommandID optionally sets a client-chosen command identifier. Passing an
              already-running or recently finished command_id returns that command without
              starting a second process. A UUIDv7 is generated when omitted.

          keep_alive: KeepAlive prevents the sandbox from idle-stopping while this command is running.
              Defaults to false (opt-in) and requires timeout_seconds between 1 and 86400 (24
              hours) so a hung command cannot keep a sandbox awake indefinitely.

          on_exit: OnExit configures an HTTPS webhook notified when this command exits or when the
              sandbox stops before an exit code is observed.

          run_config: RunConfig overrides user, working directory, and environment variables for this
              command only.

          shell: Shell overrides the default shell when command is a shell string.

          stdin: Stdin is written to the process as it spawns (base64-encoded on the wire), after
              which stdin is closed.

          timeout_seconds: TimeoutSeconds bounds wall-clock execution time in seconds (0 means no timeout).
              Required (1-86400 seconds) when keep_alive is true.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/commands", sandbox_id=sandbox_id),
            body=await async_maybe_transform(
                {
                    "command": command,
                    "command_id": command_id,
                    "keep_alive": keep_alive,
                    "on_exit": on_exit,
                    "run_config": run_config,
                    "shell": shell,
                    "stdin": stdin,
                    "timeout_seconds": timeout_seconds,
                },
                command_create_params.CommandCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandCreateResponse,
        )


class CommandsResourceWithRawResponse:
    def __init__(self, commands: CommandsResource) -> None:
        self._commands = commands

        self.create = to_raw_response_wrapper(
            commands.create,
        )


class AsyncCommandsResourceWithRawResponse:
    def __init__(self, commands: AsyncCommandsResource) -> None:
        self._commands = commands

        self.create = async_to_raw_response_wrapper(
            commands.create,
        )


class CommandsResourceWithStreamingResponse:
    def __init__(self, commands: CommandsResource) -> None:
        self._commands = commands

        self.create = to_streamed_response_wrapper(
            commands.create,
        )


class AsyncCommandsResourceWithStreamingResponse:
    def __init__(self, commands: AsyncCommandsResource) -> None:
        self._commands = commands

        self.create = async_to_streamed_response_wrapper(
            commands.create,
        )
