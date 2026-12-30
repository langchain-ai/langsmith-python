# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ...types import repo_list_params, repo_create_params, repo_update_params
from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .directories import (
    DirectoriesResource,
    AsyncDirectoriesResource,
    DirectoriesResourceWithRawResponse,
    AsyncDirectoriesResourceWithRawResponse,
    DirectoriesResourceWithStreamingResponse,
    AsyncDirectoriesResourceWithStreamingResponse,
)
from ...pagination import SyncOffsetPaginationRepos, AsyncOffsetPaginationRepos
from ..._base_client import AsyncPaginator, make_request_options
from ...types.get_repo_response import GetRepoResponse
from ...types.repo_with_lookups import RepoWithLookups
from ...types.create_repo_response import CreateRepoResponse

__all__ = ["ReposResource", "AsyncReposResource"]


class ReposResource(SyncAPIResource):
    @cached_property
    def directories(self) -> DirectoriesResource:
        return DirectoriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> ReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return ReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return ReposResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        is_public: bool,
        repo_handle: str,
        description: Optional[str] | Omit = omit,
        readme: Optional[str] | Omit = omit,
        repo_type: Literal["prompt", "file", "agent", "skill"] | Omit = omit,
        restricted_mode: Optional[bool] | Omit = omit,
        source: Optional[Literal["internal", "external"]] | Omit = omit,
        tag_value_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CreateRepoResponse:
        """Create an empty repo in the current workspace.

        Push content to it with a commit.

        Returns 409 when the workspace already has a
        repo with the same handle.

        Args:
          is_public: Whether anyone can read the repo. Public repos are refused when the organization
              disables public sharing.

          repo_handle: Name of the repo, unique in the workspace: lowercase letters, digits, hyphens
              and underscores, starting with a letter.

          description: Short description of the repo.

          readme: Markdown readme shown on the repo page.

          repo_type: Kind of repo: prompt (the default), file, agent or skill.

          restricted_mode: When true, only the repo's owners can manage its tags and owners or delete it.
              The creator becomes the first owner.

          source: Where the repo comes from: internal or external.

          tag_value_ids: IDs of resource tag values to apply to the new repo. At most 100.

          tags: Free-form labels stored on the repo, for example a use case or model.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/repos",
            body=maybe_transform(
                {
                    "is_public": is_public,
                    "repo_handle": repo_handle,
                    "description": description,
                    "readme": readme,
                    "repo_type": repo_type,
                    "restricted_mode": restricted_mode,
                    "source": source,
                    "tag_value_ids": tag_value_ids,
                    "tags": tags,
                },
                repo_create_params.RepoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CreateRepoResponse,
        )

    def retrieve(
        self,
        repo: str,
        *,
        owner: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GetRepoResponse:
        """
        Get a repo by owner and handle, with its likes, downloads and latest commit
        hash.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return self._get(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GetRepoResponse,
        )

    def update(
        self,
        repo: str,
        *,
        owner: str,
        description: Optional[str] | Omit = omit,
        is_archived: Optional[bool] | Omit = omit,
        is_public: Optional[bool] | Omit = omit,
        readme: Optional[str] | Omit = omit,
        restricted_mode: Optional[bool] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GetRepoResponse:
        """
        Update a repo's description, readme, tags, visibility, archive state or
        restricted mode.

        Only the fields sent change; send at least one. Only repos in the current
        workspace can be updated.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          description: New description. Omitted fields keep their current value.

          is_archived: Archive the repo (true) or restore it (false). Archived repos are hidden from
              lists by default.

          is_public: Make the repo public or private. Changing it requires the prompts:make-public
              permission.

          readme: New markdown readme.

          restricted_mode: Turn restricted mode on or off. Turning it on requires the prompts:tag
              permission; turning it off requires being an owner of the repo.

          tags: Labels for the repo, replacing the current list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return self._patch(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            body=maybe_transform(
                {
                    "description": description,
                    "is_archived": is_archived,
                    "is_public": is_public,
                    "readme": readme,
                    "restricted_mode": restricted_mode,
                    "tags": tags,
                },
                repo_update_params.RepoUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GetRepoResponse,
        )

    def list(
        self,
        *,
        has_commits: Optional[bool] | Omit = omit,
        include_owners: bool | Omit = omit,
        is_archived: Optional[Literal["true", "allow", "false"]] | Omit = omit,
        is_public: Optional[Literal["true", "false"]] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        query: Optional[str] | Omit = omit,
        single_repo_type: Optional[Literal["prompt", "file", "agent", "skill"]] | Omit = omit,
        repo_types: Optional[List[Literal["prompt", "file", "agent", "skill"]]] | Omit = omit,
        sort_direction: Optional[Literal["asc", "desc"]] | Omit = omit,
        sort_field: Optional[Literal["num_likes", "num_downloads", "num_views", "updated_at", "relevance"]]
        | Omit = omit,
        source: Optional[Literal["internal", "external"]] | Omit = omit,
        tag_value_id: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        tenant_handle: Optional[str] | Omit = omit,
        tenant_id: Optional[str] | Omit = omit,
        upstream_repo_handle: Optional[str] | Omit = omit,
        upstream_repo_owner: Optional[str] | Omit = omit,
        with_latest_manifest: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncOffsetPaginationRepos[RepoWithLookups]:
        """
        List the prompt, file, agent and skill repos the caller can read: the current
        workspace's repos and public repos, sorted by likes by default. Only prompt
        repos are returned unless repo_types is set, and archived repos are hidden
        unless is_archived is set.

        Args:
          has_commits: When true, only repos with at least one published commit.

          include_owners: Include each repo's owners.

          is_archived: true returns only archived repos, allow returns archived and active repos, and
              false (the default) only active ones.

          is_public: true returns only public repos and false only private ones. Omit for both.

          limit: Number of repos per page, 1 to 100. Defaults to 20.

          offset: Number of repos to skip before the page starts.

          query: Search text matched against the repo handle, description and owner handle. An
              owner/repo value searches that owner's repos by name.

          single_repo_type: Single repo type to include. Use repo_types to pass several.

          repo_types: Repo types to include: prompt, file, agent or skill. Defaults to prompt only.

          sort_direction: Sort direction: asc or desc (the default).

          sort_field: Field to sort by: num_likes (the default), num_downloads, num_views, updated_at
              or relevance.

          source: Only repos with this source: internal or external.

          tag_value_id: Only repos with these resource tag value IDs.

          tags: Only repos that have every one of these tags (the repo's tags field, not
              resource tags).

          tenant_handle: Only repos owned by the workspace with this handle. Ignored when tenant_id is
              set.

          tenant_id: Only repos owned by this workspace ID.

          upstream_repo_handle: Only repos forked from the repo with this handle.

          upstream_repo_owner: Owner handle of the repo given in upstream_repo_handle. Defaults to the current
              workspace.

          with_latest_manifest: Include each repo's latest commit manifest.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/repos",
            page=SyncOffsetPaginationRepos[RepoWithLookups],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "has_commits": has_commits,
                        "include_owners": include_owners,
                        "is_archived": is_archived,
                        "is_public": is_public,
                        "limit": limit,
                        "offset": offset,
                        "query": query,
                        "single_repo_type": single_repo_type,
                        "repo_types": repo_types,
                        "sort_direction": sort_direction,
                        "sort_field": sort_field,
                        "source": source,
                        "tag_value_id": tag_value_id,
                        "tags": tags,
                        "tenant_handle": tenant_handle,
                        "tenant_id": tenant_id,
                        "upstream_repo_handle": upstream_repo_handle,
                        "upstream_repo_owner": upstream_repo_owner,
                        "with_latest_manifest": with_latest_manifest,
                    },
                    repo_list_params.RepoListParams,
                ),
            ),
            model=RepoWithLookups,
        )

    def delete(
        self,
        repo: str,
        *,
        owner: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Delete a repo with all its commits and tags.

        Deleting a repo that does not exist succeeds. In restricted mode only the repo's
        owners can delete it.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return self._delete(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=object,
        )


class AsyncReposResource(AsyncAPIResource):
    @cached_property
    def directories(self) -> AsyncDirectoriesResource:
        return AsyncDirectoriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncReposResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        is_public: bool,
        repo_handle: str,
        description: Optional[str] | Omit = omit,
        readme: Optional[str] | Omit = omit,
        repo_type: Literal["prompt", "file", "agent", "skill"] | Omit = omit,
        restricted_mode: Optional[bool] | Omit = omit,
        source: Optional[Literal["internal", "external"]] | Omit = omit,
        tag_value_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CreateRepoResponse:
        """Create an empty repo in the current workspace.

        Push content to it with a commit.

        Returns 409 when the workspace already has a
        repo with the same handle.

        Args:
          is_public: Whether anyone can read the repo. Public repos are refused when the organization
              disables public sharing.

          repo_handle: Name of the repo, unique in the workspace: lowercase letters, digits, hyphens
              and underscores, starting with a letter.

          description: Short description of the repo.

          readme: Markdown readme shown on the repo page.

          repo_type: Kind of repo: prompt (the default), file, agent or skill.

          restricted_mode: When true, only the repo's owners can manage its tags and owners or delete it.
              The creator becomes the first owner.

          source: Where the repo comes from: internal or external.

          tag_value_ids: IDs of resource tag values to apply to the new repo. At most 100.

          tags: Free-form labels stored on the repo, for example a use case or model.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/repos",
            body=await async_maybe_transform(
                {
                    "is_public": is_public,
                    "repo_handle": repo_handle,
                    "description": description,
                    "readme": readme,
                    "repo_type": repo_type,
                    "restricted_mode": restricted_mode,
                    "source": source,
                    "tag_value_ids": tag_value_ids,
                    "tags": tags,
                },
                repo_create_params.RepoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CreateRepoResponse,
        )

    async def retrieve(
        self,
        repo: str,
        *,
        owner: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GetRepoResponse:
        """
        Get a repo by owner and handle, with its likes, downloads and latest commit
        hash.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return await self._get(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GetRepoResponse,
        )

    async def update(
        self,
        repo: str,
        *,
        owner: str,
        description: Optional[str] | Omit = omit,
        is_archived: Optional[bool] | Omit = omit,
        is_public: Optional[bool] | Omit = omit,
        readme: Optional[str] | Omit = omit,
        restricted_mode: Optional[bool] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GetRepoResponse:
        """
        Update a repo's description, readme, tags, visibility, archive state or
        restricted mode.

        Only the fields sent change; send at least one. Only repos in the current
        workspace can be updated.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          description: New description. Omitted fields keep their current value.

          is_archived: Archive the repo (true) or restore it (false). Archived repos are hidden from
              lists by default.

          is_public: Make the repo public or private. Changing it requires the prompts:make-public
              permission.

          readme: New markdown readme.

          restricted_mode: Turn restricted mode on or off. Turning it on requires the prompts:tag
              permission; turning it off requires being an owner of the repo.

          tags: Labels for the repo, replacing the current list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return await self._patch(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            body=await async_maybe_transform(
                {
                    "description": description,
                    "is_archived": is_archived,
                    "is_public": is_public,
                    "readme": readme,
                    "restricted_mode": restricted_mode,
                    "tags": tags,
                },
                repo_update_params.RepoUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=GetRepoResponse,
        )

    def list(
        self,
        *,
        has_commits: Optional[bool] | Omit = omit,
        include_owners: bool | Omit = omit,
        is_archived: Optional[Literal["true", "allow", "false"]] | Omit = omit,
        is_public: Optional[Literal["true", "false"]] | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        query: Optional[str] | Omit = omit,
        single_repo_type: Optional[Literal["prompt", "file", "agent", "skill"]] | Omit = omit,
        repo_types: Optional[List[Literal["prompt", "file", "agent", "skill"]]] | Omit = omit,
        sort_direction: Optional[Literal["asc", "desc"]] | Omit = omit,
        sort_field: Optional[Literal["num_likes", "num_downloads", "num_views", "updated_at", "relevance"]]
        | Omit = omit,
        source: Optional[Literal["internal", "external"]] | Omit = omit,
        tag_value_id: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[SequenceNotStr[str]] | Omit = omit,
        tenant_handle: Optional[str] | Omit = omit,
        tenant_id: Optional[str] | Omit = omit,
        upstream_repo_handle: Optional[str] | Omit = omit,
        upstream_repo_owner: Optional[str] | Omit = omit,
        with_latest_manifest: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[RepoWithLookups, AsyncOffsetPaginationRepos[RepoWithLookups]]:
        """
        List the prompt, file, agent and skill repos the caller can read: the current
        workspace's repos and public repos, sorted by likes by default. Only prompt
        repos are returned unless repo_types is set, and archived repos are hidden
        unless is_archived is set.

        Args:
          has_commits: When true, only repos with at least one published commit.

          include_owners: Include each repo's owners.

          is_archived: true returns only archived repos, allow returns archived and active repos, and
              false (the default) only active ones.

          is_public: true returns only public repos and false only private ones. Omit for both.

          limit: Number of repos per page, 1 to 100. Defaults to 20.

          offset: Number of repos to skip before the page starts.

          query: Search text matched against the repo handle, description and owner handle. An
              owner/repo value searches that owner's repos by name.

          single_repo_type: Single repo type to include. Use repo_types to pass several.

          repo_types: Repo types to include: prompt, file, agent or skill. Defaults to prompt only.

          sort_direction: Sort direction: asc or desc (the default).

          sort_field: Field to sort by: num_likes (the default), num_downloads, num_views, updated_at
              or relevance.

          source: Only repos with this source: internal or external.

          tag_value_id: Only repos with these resource tag value IDs.

          tags: Only repos that have every one of these tags (the repo's tags field, not
              resource tags).

          tenant_handle: Only repos owned by the workspace with this handle. Ignored when tenant_id is
              set.

          tenant_id: Only repos owned by this workspace ID.

          upstream_repo_handle: Only repos forked from the repo with this handle.

          upstream_repo_owner: Owner handle of the repo given in upstream_repo_handle. Defaults to the current
              workspace.

          with_latest_manifest: Include each repo's latest commit manifest.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/repos",
            page=AsyncOffsetPaginationRepos[RepoWithLookups],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "has_commits": has_commits,
                        "include_owners": include_owners,
                        "is_archived": is_archived,
                        "is_public": is_public,
                        "limit": limit,
                        "offset": offset,
                        "query": query,
                        "single_repo_type": single_repo_type,
                        "repo_types": repo_types,
                        "sort_direction": sort_direction,
                        "sort_field": sort_field,
                        "source": source,
                        "tag_value_id": tag_value_id,
                        "tags": tags,
                        "tenant_handle": tenant_handle,
                        "tenant_id": tenant_id,
                        "upstream_repo_handle": upstream_repo_handle,
                        "upstream_repo_owner": upstream_repo_owner,
                        "with_latest_manifest": with_latest_manifest,
                    },
                    repo_list_params.RepoListParams,
                ),
            ),
            model=RepoWithLookups,
        )

    async def delete(
        self,
        repo: str,
        *,
        owner: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Delete a repo with all its commits and tags.

        Deleting a repo that does not exist succeeds. In restricted mode only the repo's
        owners can delete it.

        Args:
          owner: Handle of the workspace that owns the repo, or - for the current workspace.

          repo: Handle of the repo.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not owner:
            raise ValueError(f"Expected a non-empty value for `owner` but received {owner!r}")
        if not repo:
            raise ValueError(f"Expected a non-empty value for `repo` but received {repo!r}")
        return await self._delete(
            path_template("/api/v1/repos/{owner}/{repo}", owner=owner, repo=repo),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=object,
        )


class ReposResourceWithRawResponse:
    def __init__(self, repos: ReposResource) -> None:
        self._repos = repos

        self.create = to_raw_response_wrapper(
            repos.create,
        )
        self.retrieve = to_raw_response_wrapper(
            repos.retrieve,
        )
        self.update = to_raw_response_wrapper(
            repos.update,
        )
        self.list = to_raw_response_wrapper(
            repos.list,
        )
        self.delete = to_raw_response_wrapper(
            repos.delete,
        )

    @cached_property
    def directories(self) -> DirectoriesResourceWithRawResponse:
        return DirectoriesResourceWithRawResponse(self._repos.directories)


class AsyncReposResourceWithRawResponse:
    def __init__(self, repos: AsyncReposResource) -> None:
        self._repos = repos

        self.create = async_to_raw_response_wrapper(
            repos.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            repos.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            repos.update,
        )
        self.list = async_to_raw_response_wrapper(
            repos.list,
        )
        self.delete = async_to_raw_response_wrapper(
            repos.delete,
        )

    @cached_property
    def directories(self) -> AsyncDirectoriesResourceWithRawResponse:
        return AsyncDirectoriesResourceWithRawResponse(self._repos.directories)


class ReposResourceWithStreamingResponse:
    def __init__(self, repos: ReposResource) -> None:
        self._repos = repos

        self.create = to_streamed_response_wrapper(
            repos.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            repos.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            repos.update,
        )
        self.list = to_streamed_response_wrapper(
            repos.list,
        )
        self.delete = to_streamed_response_wrapper(
            repos.delete,
        )

    @cached_property
    def directories(self) -> DirectoriesResourceWithStreamingResponse:
        return DirectoriesResourceWithStreamingResponse(self._repos.directories)


class AsyncReposResourceWithStreamingResponse:
    def __init__(self, repos: AsyncReposResource) -> None:
        self._repos = repos

        self.create = async_to_streamed_response_wrapper(
            repos.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            repos.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            repos.update,
        )
        self.list = async_to_streamed_response_wrapper(
            repos.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            repos.delete,
        )

    @cached_property
    def directories(self) -> AsyncDirectoriesResourceWithStreamingResponse:
        return AsyncDirectoriesResourceWithStreamingResponse(self._repos.directories)
