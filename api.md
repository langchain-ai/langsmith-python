# Shared Types

```python
from langsmith.types import QueryPatchEvent, QueryPatchOperation
```

# Sql

Types:

```python
from langsmith.types import SqlQueryResponse
```

Methods:

- <code title="post /v2/sql/query">client.sql.<a href="./src/langsmith/resources/sql.py">query</a>(\*\*<a href="src/langsmith/types/sql_query_params.py">params</a>) -> <a href="./src/langsmith/types/sql_query_response.py">SqlQueryResponse</a></code>

# ProductFeedback

Types:

```python
from langsmith.types import ProductFeedbackCreateResponse, ProductFeedbackRetrieveResponse
```

Methods:

- <code title="post /api/v1/platform/product-feedbacks">client.product_feedback.<a href="./src/langsmith/resources/product_feedback.py">create</a>(\*\*<a href="src/langsmith/types/product_feedback_create_params.py">params</a>) -> <a href="./src/langsmith/types/product_feedback_create_response.py">ProductFeedbackCreateResponse</a></code>
- <code title="get /api/v1/platform/product-feedbacks/{id}">client.product_feedback.<a href="./src/langsmith/resources/product_feedback.py">retrieve</a>(id) -> <a href="./src/langsmith/types/product_feedback_retrieve_response.py">ProductFeedbackRetrieveResponse</a></code>

# Agents

Types:

```python
from langsmith.types import Agent
```

Methods:

- <code title="post /api/v1/agents">client.agents.<a href="./src/langsmith/resources/agents.py">create</a>(\*\*<a href="src/langsmith/types/agent_create_params.py">params</a>) -> <a href="./src/langsmith/types/agent.py">Agent</a></code>
- <code title="get /api/v1/agents/{agent_id}">client.agents.<a href="./src/langsmith/resources/agents.py">retrieve</a>(agent_id, \*\*<a href="src/langsmith/types/agent_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/agent.py">Agent</a></code>
- <code title="patch /api/v1/agents/{agent_id}">client.agents.<a href="./src/langsmith/resources/agents.py">update</a>(agent_id, \*\*<a href="src/langsmith/types/agent_update_params.py">params</a>) -> <a href="./src/langsmith/types/agent.py">Agent</a></code>
- <code title="get /api/v1/agents">client.agents.<a href="./src/langsmith/resources/agents.py">list</a>(\*\*<a href="src/langsmith/types/agent_list_params.py">params</a>) -> <a href="./src/langsmith/types/agent.py">SyncItemsCursorGetPagination[Agent]</a></code>
- <code title="delete /api/v1/agents/{agent_id}">client.agents.<a href="./src/langsmith/resources/agents.py">delete</a>(agent_id) -> None</code>

# Fleet

## Orgs

Types:

```python
from langsmith.types.fleet import OrgListResponse
```

Methods:

- <code title="get /v1/fleet/orgs">client.fleet.orgs.<a href="./src/langsmith/resources/fleet/orgs/orgs.py">list</a>(\*\*<a href="src/langsmith/types/fleet/org_list_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/org_list_response.py">SyncItemsCursorGetPagination[OrgListResponse]</a></code>

### Tenants

Types:

```python
from langsmith.types.fleet.orgs import TenantListResponse
```

Methods:

- <code title="get /v1/fleet/orgs/{org_id}/tenants">client.fleet.orgs.tenants.<a href="./src/langsmith/resources/fleet/orgs/tenants.py">list</a>(org_id, \*\*<a href="src/langsmith/types/fleet/orgs/tenant_list_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/orgs/tenant_list_response.py">SyncItemsCursorGetPagination[TenantListResponse]</a></code>

## Agents

Types:

```python
from langsmith.types.fleet import AgentRetrieveResponse, AgentListResponse
```

Methods:

- <code title="get /v1/fleet/agents/{agent_id}">client.fleet.agents.<a href="./src/langsmith/resources/fleet/agents.py">retrieve</a>(agent_id, \*\*<a href="src/langsmith/types/fleet/agent_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/agent_retrieve_response.py">AgentRetrieveResponse</a></code>
- <code title="get /v1/fleet/agents">client.fleet.agents.<a href="./src/langsmith/resources/fleet/agents.py">list</a>(\*\*<a href="src/langsmith/types/fleet/agent_list_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/agent_list_response.py">SyncItemsCursorGetPagination[AgentListResponse]</a></code>

## Threads

Types:

```python
from langsmith.types.fleet import (
    ThreadCreateResponse,
    ThreadRetrieveResponse,
    ThreadUpdateResponse,
    ThreadListResponse,
    ThreadActivateSandboxResponse,
)
```

Methods:

- <code title="post /v1/fleet/threads">client.fleet.threads.<a href="./src/langsmith/resources/fleet/threads.py">create</a>(\*\*<a href="src/langsmith/types/fleet/thread_create_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/thread_create_response.py">ThreadCreateResponse</a></code>
- <code title="get /v1/fleet/threads/{thread_id}">client.fleet.threads.<a href="./src/langsmith/resources/fleet/threads.py">retrieve</a>(thread_id, \*\*<a href="src/langsmith/types/fleet/thread_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/thread_retrieve_response.py">ThreadRetrieveResponse</a></code>
- <code title="patch /v1/fleet/threads/{thread_id}">client.fleet.threads.<a href="./src/langsmith/resources/fleet/threads.py">update</a>(thread_id, \*\*<a href="src/langsmith/types/fleet/thread_update_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/thread_update_response.py">ThreadUpdateResponse</a></code>
- <code title="get /v1/fleet/threads">client.fleet.threads.<a href="./src/langsmith/resources/fleet/threads.py">list</a>(\*\*<a href="src/langsmith/types/fleet/thread_list_params.py">params</a>) -> <a href="./src/langsmith/types/fleet/thread_list_response.py">SyncItemsCursorGetPagination[ThreadListResponse]</a></code>
- <code title="post /v1/fleet/threads/{thread_id}/sandbox-activation">client.fleet.threads.<a href="./src/langsmith/resources/fleet/threads.py">activate_sandbox</a>(thread_id) -> <a href="./src/langsmith/types/fleet/thread_activate_sandbox_response.py">ThreadActivateSandboxResponse</a></code>

# Sessions

Types:

```python
from langsmith.types import (
    CustomChartsSection,
    CustomChartsSectionRequest,
    RunStatsGroupBy,
    Session,
    SessionFeedbackStat,
    SessionSortableColumns,
    TimedeltaInput,
    TracerSession,
    TracerSessionWithoutVirtualFields,
    SessionDeleteManyResponse,
    SessionResolveResponse,
)
```

Methods:

- <code title="post /api/v1/sessions">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">create</a>(\*\*<a href="src/langsmith/types/session_create_params.py">params</a>) -> <a href="./src/langsmith/types/tracer_session.py">TracerSession</a></code>
- <code title="get /api/v1/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">retrieve</a>(project_id, \*\*<a href="src/langsmith/types/session_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/tracer_session.py">TracerSession</a></code>
- <code title="patch /api/v1/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">update</a>(project_id, \*\*<a href="src/langsmith/types/session_update_params.py">params</a>) -> <a href="./src/langsmith/types/tracer_session.py">TracerSession</a></code>
- <code title="delete /api/v1/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">delete</a>(project_id) -> None</code>
- <code title="post /api/v2/sessions">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">create_v2</a>(\*\*<a href="src/langsmith/types/session_create_v2_params.py">params</a>) -> <a href="./src/langsmith/types/session.py">Session</a></code>
- <code title="post /api/v1/sessions/{session_id}/dashboard">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">dashboard</a>(session_id, \*\*<a href="src/langsmith/types/session_dashboard_params.py">params</a>) -> <a href="./src/langsmith/types/custom_charts_section.py">CustomChartsSection</a></code>
- <code title="delete /api/v2/sessions">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">delete_many</a>(\*\*<a href="src/langsmith/types/session_delete_many_params.py">params</a>) -> <a href="./src/langsmith/types/session_delete_many_response.py">SessionDeleteManyResponse</a></code>
- <code title="delete /api/v2/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">delete_v2</a>(session_id) -> None</code>
- <code title="get /api/v2/sessions">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">list_v2</a>(\*\*<a href="src/langsmith/types/session_list_v2_params.py">params</a>) -> <a href="./src/langsmith/types/session.py">SyncItemsCursorGetPagination[Session]</a></code>
- <code title="get /api/v1/sessions/resolutions">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">resolve</a>(\*\*<a href="src/langsmith/types/session_resolve_params.py">params</a>) -> <a href="./src/langsmith/types/session_resolve_response.py">SessionResolveResponse</a></code>
- <code title="get /api/v2/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">retrieve_v2</a>(session_id, \*\*<a href="src/langsmith/types/session_retrieve_v2_params.py">params</a>) -> <a href="./src/langsmith/types/session.py">Session</a></code>
- <code title="patch /api/v2/sessions/{session_id}">client.sessions.<a href="./src/langsmith/resources/sessions/sessions.py">update_v2</a>(session_id, \*\*<a href="src/langsmith/types/session_update_v2_params.py">params</a>) -> <a href="./src/langsmith/types/session.py">Session</a></code>

## Views

Types:

```python
from langsmith.types.sessions import FilterView
```

Methods:

- <code title="get /api/v2/sessions/{session_id}/views">client.sessions.views.<a href="./src/langsmith/resources/sessions/views.py">list</a>(session_id, \*\*<a href="src/langsmith/types/sessions/view_list_params.py">params</a>) -> <a href="./src/langsmith/types/sessions/filter_view.py">SyncItemsCursorGetPagination[FilterView]</a></code>

## Users

Types:

```python
from langsmith.types.sessions import EndUser
```

Methods:

- <code title="post /api/v1/platform/sessions/{session_id}/users">client.sessions.users.<a href="./src/langsmith/resources/sessions/users.py">create</a>(session_id, \*\*<a href="src/langsmith/types/sessions/user_create_params.py">params</a>) -> <a href="./src/langsmith/types/sessions/end_user.py">EndUser</a></code>
- <code title="get /api/v1/platform/sessions/{session_id}/users/{user_id}">client.sessions.users.<a href="./src/langsmith/resources/sessions/users.py">retrieve</a>(user_id, \*, session_id) -> <a href="./src/langsmith/types/sessions/end_user.py">EndUser</a></code>
- <code title="patch /api/v1/platform/sessions/{session_id}/users/{user_id}">client.sessions.users.<a href="./src/langsmith/resources/sessions/users.py">update</a>(user_id, \*, session_id, \*\*<a href="src/langsmith/types/sessions/user_update_params.py">params</a>) -> <a href="./src/langsmith/types/sessions/end_user.py">EndUser</a></code>
- <code title="get /api/v1/platform/sessions/{session_id}/users">client.sessions.users.<a href="./src/langsmith/resources/sessions/users.py">list</a>(session_id, \*\*<a href="src/langsmith/types/sessions/user_list_params.py">params</a>) -> <a href="./src/langsmith/types/sessions/end_user.py">SyncItemsCursorGetPagination[EndUser]</a></code>

# Datasets

Types:

```python
from langsmith.types import (
    DataType,
    Dataset,
    DatasetTransformation,
    DatasetVersion,
    FeedbackCreateCoreSchema,
    SortByDatasetColumn,
)
```

Methods:

- <code title="get /api/v2/datasets">client.datasets.<a href="./src/langsmith/resources/datasets/datasets.py">list_v2</a>(\*\*<a href="src/langsmith/types/dataset_list_v2_params.py">params</a>) -> <a href="./src/langsmith/types/dataset.py">SyncItemsCursorGetPagination[Dataset]</a></code>

## Examples

Types:

```python
from langsmith.types.datasets import ExampleUpdateMetadataResponse
```

Methods:

- <code title="delete /api/v1/platform/datasets/{dataset_id}/examples/{example_id}">client.datasets.examples.<a href="./src/langsmith/resources/datasets/examples.py">delete</a>(example_id, \*, dataset_id) -> None</code>
- <code title="patch /api/v1/platform/datasets/{dataset_id}/examples/metadata">client.datasets.examples.<a href="./src/langsmith/resources/datasets/examples.py">update_metadata</a>(dataset_id, \*\*<a href="src/langsmith/types/datasets/example_update_metadata_params.py">params</a>) -> <a href="./src/langsmith/types/datasets/example_update_metadata_response.py">ExampleUpdateMetadataResponse</a></code>

## ExperimentRuns

Types:

```python
from langsmith.types.datasets import ExperimentRunQueryResponse
```

Methods:

- <code title="post /api/v2/datasets/{dataset_id}/experiment-runs">client.datasets.experiment_runs.<a href="./src/langsmith/resources/datasets/experiment_runs.py">query</a>(dataset_id, \*\*<a href="src/langsmith/types/datasets/experiment_run_query_params.py">params</a>) -> <a href="./src/langsmith/types/datasets/experiment_run_query_response.py">SyncItemsCursorPostPagination[ExperimentRunQueryResponse]</a></code>

# Runs

Types:

```python
from langsmith.types import (
    ResponseBodyForRunsGenerateQuery,
    Run,
    RunIngest,
    RunSchema,
    RunSelectField,
    RunStatsQueryParams,
    RunType,
    RunTypeEnum,
    RunsFilterDataSourceTypeEnum,
    RunGetURLResponse,
)
```

Methods:

- <code title="get /api/v2/runs/{run_id}/url">client.runs.<a href="./src/langsmith/resources/runs/runs.py">get_url</a>(run_id, \*\*<a href="src/langsmith/types/run_get_url_params.py">params</a>) -> <a href="./src/langsmith/types/run_get_url_response.py">RunGetURLResponse</a></code>
- <code title="post /api/v2/runs/query">client.runs.<a href="./src/langsmith/resources/runs/runs.py">query_v2</a>(\*\*<a href="src/langsmith/types/run_query_v2_params.py">params</a>) -> <a href="./src/langsmith/types/run.py">SyncItemsCursorPostPagination[Run]</a></code>
- <code title="get /api/v2/runs/{run_id}">client.runs.<a href="./src/langsmith/resources/runs/runs.py">retrieve_v2</a>(run_id, \*\*<a href="src/langsmith/types/run_retrieve_v2_params.py">params</a>) -> <a href="./src/langsmith/types/run.py">Run</a></code>

## Streaming

Types:

```python
from langsmith.types.runs import StreamingQueryV2Response
```

Methods:

- <code title="post /api/v2/runs/query">client.runs.streaming.<a href="./src/langsmith/resources/runs/streaming.py">query_v2</a>(\*\*<a href="src/langsmith/types/runs/streaming_query_v2_params.py">params</a>) -> <a href="./src/langsmith/types/runs/streaming_query_v2_response.py">StreamingQueryV2Response</a></code>

## Share

Types:

```python
from langsmith.types.runs import ShareCreateResponse
```

Methods:

- <code title="post /api/v2/runs/{run_id}/share">client.runs.share.<a href="./src/langsmith/resources/runs/share.py">create</a>(run_id, \*\*<a href="src/langsmith/types/runs/share_create_params.py">params</a>) -> <a href="./src/langsmith/types/runs/share_create_response.py">ShareCreateResponse</a></code>
- <code title="delete /api/v2/runs/{trace_id}/share">client.runs.share.<a href="./src/langsmith/resources/runs/share.py">delete</a>(trace_id, \*\*<a href="src/langsmith/types/runs/share_delete_params.py">params</a>) -> None</code>

## Users

Types:

```python
from langsmith.types.runs import UserQueryResponse
```

Methods:

- <code title="post /api/v2/runs/users/query">client.runs.users.<a href="./src/langsmith/resources/runs/users.py">query</a>(\*\*<a href="src/langsmith/types/runs/user_query_params.py">params</a>) -> <a href="./src/langsmith/types/runs/user_query_response.py">UserQueryResponse</a></code>

# Threads

Types:

```python
from langsmith.types import Thread, ThreadStats, ThreadTrace, ThreadAggregateStatsResponse
```

Methods:

- <code title="post /api/v2/threads/stats">client.threads.<a href="./src/langsmith/resources/threads/threads.py">aggregate_stats</a>(\*\*<a href="src/langsmith/types/thread_aggregate_stats_params.py">params</a>) -> <a href="./src/langsmith/types/thread_aggregate_stats_response.py">ThreadAggregateStatsResponse</a></code>
- <code title="get /api/v2/threads/{thread_id}/traces">client.threads.<a href="./src/langsmith/resources/threads/threads.py">list_traces</a>(thread_id, \*\*<a href="src/langsmith/types/thread_list_traces_params.py">params</a>) -> <a href="./src/langsmith/types/thread_trace.py">SyncItemsCursorGetPagination[ThreadTrace]</a></code>
- <code title="post /api/v2/threads/query">client.threads.<a href="./src/langsmith/resources/threads/threads.py">query</a>(\*\*<a href="src/langsmith/types/thread_query_params.py">params</a>) -> <a href="./src/langsmith/types/thread.py">SyncItemsCursorPostPagination[Thread]</a></code>
- <code title="get /api/v2/threads/{thread_id}/stats">client.threads.<a href="./src/langsmith/resources/threads/threads.py">stats</a>(thread_id, \*\*<a href="src/langsmith/types/thread_stats_params.py">params</a>) -> <a href="./src/langsmith/types/thread_stats.py">ThreadStats</a></code>

## Streaming

Types:

```python
from langsmith.types.threads import StreamingQueryResponse
```

Methods:

- <code title="post /api/v2/threads/query">client.threads.streaming.<a href="./src/langsmith/resources/threads/streaming.py">query</a>(\*\*<a href="src/langsmith/types/threads/streaming_query_params.py">params</a>) -> <a href="./src/langsmith/types/threads/streaming_query_response.py">StreamingQueryResponse</a></code>

## Share

Types:

```python
from langsmith.types.threads import ShareCreateResponse, ShareRetrieveResponse
```

Methods:

- <code title="post /api/v2/threads/{thread_id}/share">client.threads.share.<a href="./src/langsmith/resources/threads/share.py">create</a>(thread_id, \*\*<a href="src/langsmith/types/threads/share_create_params.py">params</a>) -> <a href="./src/langsmith/types/threads/share_create_response.py">ShareCreateResponse</a></code>
- <code title="get /api/v2/threads/{thread_id}/share">client.threads.share.<a href="./src/langsmith/resources/threads/share.py">retrieve</a>(thread_id, \*\*<a href="src/langsmith/types/threads/share_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/threads/share_retrieve_response.py">ShareRetrieveResponse</a></code>
- <code title="delete /api/v2/threads/{thread_id}/share">client.threads.share.<a href="./src/langsmith/resources/threads/share.py">delete</a>(thread_id, \*\*<a href="src/langsmith/types/threads/share_delete_params.py">params</a>) -> None</code>

# Traces

Types:

```python
from langsmith.types import Trace, TraceAggregates
```

Methods:

- <code title="get /api/v2/traces/{trace_id}/runs">client.traces.<a href="./src/langsmith/resources/traces/traces.py">list_runs</a>(trace_id, \*\*<a href="src/langsmith/types/trace_list_runs_params.py">params</a>) -> <a href="./src/langsmith/types/run.py">SyncItemsCursorGetPagination[Run]</a></code>
- <code title="post /api/v2/traces/query">client.traces.<a href="./src/langsmith/resources/traces/traces.py">query</a>(\*\*<a href="src/langsmith/types/trace_query_params.py">params</a>) -> <a href="./src/langsmith/types/trace.py">SyncItemsCursorPostPagination[Trace]</a></code>

## Streaming

Types:

```python
from langsmith.types.traces import StreamingQueryResponse
```

Methods:

- <code title="post /api/v2/traces/query">client.traces.streaming.<a href="./src/langsmith/resources/traces/streaming.py">query</a>(\*\*<a href="src/langsmith/types/traces/streaming_query_params.py">params</a>) -> <a href="./src/langsmith/types/traces/streaming_query_response.py">StreamingQueryResponse</a></code>

# AISearch

Types:

```python
from langsmith.types import AISearchParseResponse
```

Methods:

- <code title="post /api/v2/ai-search/parse">client.ai_search.<a href="./src/langsmith/resources/ai_search.py">parse</a>(\*\*<a href="src/langsmith/types/ai_search_parse_params.py">params</a>) -> <a href="./src/langsmith/types/ai_search_parse_response.py">AISearchParseResponse</a></code>

# Evaluators

Types:

```python
from langsmith.types import (
    CodeEvaluatorTopLevel,
    Evaluator,
    EvaluatorPagerdutyAlert,
    EvaluatorTopLevel,
    EvaluatorWebhook,
    Rule,
    EvaluatorListResponse,
)
```

Methods:

- <code title="get /api/v1/runs/rules">client.evaluators.<a href="./src/langsmith/resources/evaluators.py">list</a>(\*\*<a href="src/langsmith/types/evaluator_list_params.py">params</a>) -> <a href="./src/langsmith/types/evaluator_list_response.py">EvaluatorListResponse</a></code>
- <code title="post /api/v1/runs/rules/decision-models">client.evaluators.<a href="./src/langsmith/resources/evaluators.py">create_decision_model</a>(\*\*<a href="src/langsmith/types/evaluator_create_decision_model_params.py">params</a>) -> <a href="./src/langsmith/types/evaluator.py">Evaluator</a></code>
- <code title="post /api/v1/runs/rules">client.evaluators.<a href="./src/langsmith/resources/evaluators.py">create_rule</a>(\*\*<a href="src/langsmith/types/evaluator_create_rule_params.py">params</a>) -> <a href="./src/langsmith/types/evaluator.py">Evaluator</a></code>
- <code title="post /api/v1/runs/rules/trajectory-models">client.evaluators.<a href="./src/langsmith/resources/evaluators.py">create_trajectory_model</a>(\*\*<a href="src/langsmith/types/evaluator_create_trajectory_model_params.py">params</a>) -> <a href="./src/langsmith/types/evaluator.py">Evaluator</a></code>
- <code title="get /api/v2/runs/rules">client.evaluators.<a href="./src/langsmith/resources/evaluators.py">list_v2</a>(\*\*<a href="src/langsmith/types/evaluator_list_v2_params.py">params</a>) -> <a href="./src/langsmith/types/rule.py">SyncItemsCursorGetPagination[Rule]</a></code>

# OnlineEvaluators

Types:

```python
from langsmith.types import (
    BulkDeleteEvaluatorFailedItem,
    BulkDeleteEvaluatorsResponse,
    CreateOnlineCodeEvaluatorRequest,
    CreateOnlineEvaluatorRequest,
    CreateOnlineEvaluatorResponse,
    CreateOnlineLlmEvaluatorRequest,
    GetOnlineEvaluatorSpendResponse,
    OnlineCodeEvaluator,
    OnlineEvaluator,
    OnlineEvaluatorRunRule,
    OnlineEvaluatorSpendDay,
    OnlineEvaluatorSpendGroup,
    OnlineEvaluatorType,
    OnlineLlmEvaluator,
    OnlineSpendLimit,
    UpdateOnlineCodeEvaluatorRequest,
    UpdateOnlineEvaluatorRequest,
    UpdateOnlineEvaluatorResponse,
    UpdateOnlineLlmEvaluatorRequest,
)
```

Methods:

- <code title="post /api/v1/platform/evaluators">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">create</a>(\*\*<a href="src/langsmith/types/online_evaluator_create_params.py">params</a>) -> <a href="./src/langsmith/types/create_online_evaluator_response.py">CreateOnlineEvaluatorResponse</a></code>
- <code title="get /api/v1/platform/evaluators/{evaluator_id}">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">retrieve</a>(evaluator_id) -> <a href="./src/langsmith/types/online_evaluator.py">OnlineEvaluator</a></code>
- <code title="patch /api/v1/platform/evaluators/{evaluator_id}">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">update</a>(evaluator_id, \*\*<a href="src/langsmith/types/online_evaluator_update_params.py">params</a>) -> <a href="./src/langsmith/types/update_online_evaluator_response.py">UpdateOnlineEvaluatorResponse</a></code>
- <code title="get /api/v1/platform/evaluators">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">list</a>(\*\*<a href="src/langsmith/types/online_evaluator_list_params.py">params</a>) -> <a href="./src/langsmith/types/online_evaluator.py">SyncOffsetPaginationOnlineEvaluators[OnlineEvaluator]</a></code>
- <code title="delete /api/v1/platform/evaluators/{evaluator_id}">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">delete</a>(evaluator_id, \*\*<a href="src/langsmith/types/online_evaluator_delete_params.py">params</a>) -> None</code>
- <code title="delete /api/v1/platform/evaluators">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">bulk_delete</a>(\*\*<a href="src/langsmith/types/online_evaluator_bulk_delete_params.py">params</a>) -> <a href="./src/langsmith/types/bulk_delete_evaluators_response.py">BulkDeleteEvaluatorsResponse</a></code>
- <code title="get /api/v1/platform/evaluators/spend">client.online_evaluators.<a href="./src/langsmith/resources/online_evaluators.py">spend</a>(\*\*<a href="src/langsmith/types/online_evaluator_spend_params.py">params</a>) -> <a href="./src/langsmith/types/get_online_evaluator_spend_response.py">GetOnlineEvaluatorSpendResponse</a></code>

# ModelPrices

Types:

```python
from langsmith.types import ModelPrice
```

Methods:

- <code title="post /api/v1/orgs/current/model-price-map">client.model_prices.<a href="./src/langsmith/resources/model_prices.py">create</a>(\*\*<a href="src/langsmith/types/model_price_create_params.py">params</a>) -> <a href="./src/langsmith/types/model_price.py">ModelPrice</a></code>
- <code title="get /api/v1/orgs/current/model-price-map/{id}">client.model_prices.<a href="./src/langsmith/resources/model_prices.py">retrieve</a>(id) -> <a href="./src/langsmith/types/model_price.py">ModelPrice</a></code>
- <code title="put /api/v1/orgs/current/model-price-map/{id}">client.model_prices.<a href="./src/langsmith/resources/model_prices.py">update</a>(id, \*\*<a href="src/langsmith/types/model_price_update_params.py">params</a>) -> <a href="./src/langsmith/types/model_price.py">ModelPrice</a></code>
- <code title="get /api/v1/orgs/current/model-price-map">client.model_prices.<a href="./src/langsmith/resources/model_prices.py">list</a>(\*\*<a href="src/langsmith/types/model_price_list_params.py">params</a>) -> <a href="./src/langsmith/types/model_price.py">SyncItemsCursorGetPagination[ModelPrice]</a></code>
- <code title="delete /api/v1/orgs/current/model-price-map/{id}">client.model_prices.<a href="./src/langsmith/resources/model_prices.py">delete</a>(id) -> None</code>

# Public

## Runs

Types:

```python
from langsmith.types.public import RunQueryResponse
```

Methods:

- <code title="get /api/v2/public/{share_token}/run/{run_id}">client.public.runs.<a href="./src/langsmith/resources/public/runs.py">retrieve</a>(run_id, \*, share_token, \*\*<a href="src/langsmith/types/public/run_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/run.py">Run</a></code>
- <code title="post /api/v2/public/{share_token}/runs/query">client.public.runs.<a href="./src/langsmith/resources/public/runs.py">query</a>(share_token, \*\*<a href="src/langsmith/types/public/run_query_params.py">params</a>) -> <a href="./src/langsmith/types/public/run_query_response.py">RunQueryResponse</a></code>

# AnnotationQueues

Types:

```python
from langsmith.types import (
    AnnotationQueueRubricItemSchema,
    AnnotationQueueSchema,
    AnnotationQueueSizeSchema,
    RunSchemaWithAnnotationQueueInfo,
    AnnotationQueueRetrieveResponse,
    AnnotationQueueRetrieveAnnotationQueuesResponse,
    AnnotationQueueRetrieveQueuesResponse,
)
```

Methods:

- <code title="get /api/v1/annotation-queues/{queue_id}">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve</a>(queue_id) -> <a href="./src/langsmith/types/annotation_queue_retrieve_response.py">AnnotationQueueRetrieveResponse</a></code>
- <code title="patch /api/v1/annotation-queues/{queue_id}">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">update</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queue_update_params.py">params</a>) -> object</code>
- <code title="delete /api/v1/annotation-queues/{queue_id}">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">delete</a>(queue_id) -> object</code>
- <code title="post /api/v1/annotation-queues">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">annotation_queues</a>(\*\*<a href="src/langsmith/types/annotation_queue_annotation_queues_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queue_schema.py">AnnotationQueueSchema</a></code>
- <code title="post /api/v1/annotation-queues/status/{annotation_queue_run_id}">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">create_run_status</a>(annotation_queue_run_id, \*\*<a href="src/langsmith/types/annotation_queue_create_run_status_params.py">params</a>) -> object</code>
- <code title="post /api/v1/annotation-queues/{queue_id}/export">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">export</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queue_export_params.py">params</a>) -> object</code>
- <code title="post /api/v1/annotation-queues/populate">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">populate</a>(\*\*<a href="src/langsmith/types/annotation_queue_populate_params.py">params</a>) -> object</code>
- <code title="get /api/v1/annotation-queues">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_annotation_queues</a>(\*\*<a href="src/langsmith/types/annotation_queue_retrieve_annotation_queues_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queue_retrieve_annotation_queues_response.py">SyncOffsetPaginationTopLevelArray[AnnotationQueueRetrieveAnnotationQueuesResponse]</a></code>
- <code title="get /api/v1/annotation-queues/{run_id}/queues">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_queues</a>(run_id) -> <a href="./src/langsmith/types/annotation_queue_retrieve_queues_response.py">AnnotationQueueRetrieveQueuesResponse</a></code>
- <code title="get /api/v1/annotation-queues/{queue_id}/run/{index}">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_run</a>(index, \*, queue_id, \*\*<a href="src/langsmith/types/annotation_queue_retrieve_run_params.py">params</a>) -> <a href="./src/langsmith/types/run_schema_with_annotation_queue_info.py">RunSchemaWithAnnotationQueueInfo</a></code>
- <code title="get /api/v1/annotation-queues/{queue_id}/size">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_size</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queue_retrieve_size_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queue_size_schema.py">AnnotationQueueSizeSchema</a></code>
- <code title="get /api/v1/annotation-queues/{queue_id}/total_archived">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_total_archived</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queue_retrieve_total_archived_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queue_size_schema.py">AnnotationQueueSizeSchema</a></code>
- <code title="get /api/v1/annotation-queues/{queue_id}/total_size">client.annotation_queues.<a href="./src/langsmith/resources/annotation_queues/annotation_queues.py">retrieve_total_size</a>(queue_id) -> <a href="./src/langsmith/types/annotation_queue_size_schema.py">AnnotationQueueSizeSchema</a></code>

## Runs

Types:

```python
from langsmith.types.annotation_queues import (
    RunCreateResponse,
    RunListResponse,
    RunCreateByKeyResponse,
)
```

Methods:

- <code title="post /api/v1/annotation-queues/{queue_id}/runs">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">create</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/run_create_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/run_create_response.py">RunCreateResponse</a></code>
- <code title="patch /api/v1/annotation-queues/{queue_id}/runs/{queue_run_id}">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">update</a>(queue_run_id, \*, queue_id, \*\*<a href="src/langsmith/types/annotation_queues/run_update_params.py">params</a>) -> object</code>
- <code title="get /api/v1/annotation-queues/{queue_id}/runs">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">list</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/run_list_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/run_list_response.py">RunListResponse</a></code>
- <code title="post /api/v1/annotation-queues/{queue_id}/runs/by-key">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">create_by_key</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/run_create_by_key_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/run_create_by_key_response.py">RunCreateByKeyResponse</a></code>
- <code title="post /api/v1/annotation-queues/{queue_id}/runs/delete">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">delete_all</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/run_delete_all_params.py">params</a>) -> object</code>
- <code title="delete /api/v1/annotation-queues/{queue_id}/runs/{queue_run_id}">client.annotation_queues.runs.<a href="./src/langsmith/resources/annotation_queues/runs.py">delete_queue</a>(queue_run_id, \*, queue_id) -> object</code>

## Items

Types:

```python
from langsmith.types.annotation_queues import (
    AnnotationQueueItemAgreementState,
    AnnotationQueueItemAnswer,
    AnnotationQueueItemKeyReviews,
    ItemCreateResponse,
    ItemUpdateResponse,
    ItemListResponse,
    ItemCreateStatusResponse,
    ItemDeleteAllResponse,
    ItemRetrieveCountResponse,
    ItemRetrievePlacementResponse,
    ItemRetrieveReviewsResponse,
    ItemSetFinalResponse,
)
```

Methods:

- <code title="post /api/v1/platform/annotation-queues/{queue_id}/items">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">create</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/item_create_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_create_response.py">ItemCreateResponse</a></code>
- <code title="patch /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">update</a>(item_id, \*, queue_id, \*\*<a href="src/langsmith/types/annotation_queues/item_update_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_update_response.py">ItemUpdateResponse</a></code>
- <code title="get /api/v1/platform/annotation-queues/{queue_id}/items">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">list</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/item_list_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_list_response.py">SyncItemsBidirectionalCursorGetPagination[ItemListResponse]</a></code>
- <code title="delete /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}/finals/{key}">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">clear_final</a>(key, \*, queue_id, item_id) -> None</code>
- <code title="post /api/v1/platform/annotation-queues/items/{queue_item_id}/status">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">create_status</a>(queue_item_id, \*\*<a href="src/langsmith/types/annotation_queues/item_create_status_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_create_status_response.py">ItemCreateStatusResponse</a></code>
- <code title="post /api/v1/platform/annotation-queues/{queue_id}/items/delete">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">delete_all</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/item_delete_all_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_delete_all_response.py">ItemDeleteAllResponse</a></code>
- <code title="get /api/v1/platform/annotation-queues/{queue_id}/items/count">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">retrieve_count</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/item_retrieve_count_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_retrieve_count_response.py">ItemRetrieveCountResponse</a></code>
- <code title="get /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}/placement">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">retrieve_placement</a>(item_id, \*, queue_id) -> <a href="./src/langsmith/types/annotation_queues/item_retrieve_placement_response.py">ItemRetrievePlacementResponse</a></code>
- <code title="get /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}/reviews">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">retrieve_reviews</a>(item_id, \*, queue_id) -> <a href="./src/langsmith/types/annotation_queues/item_retrieve_reviews_response.py">ItemRetrieveReviewsResponse</a></code>
- <code title="put /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}/finals/{key}">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">set_final</a>(key, \*, queue_id, item_id, \*\*<a href="src/langsmith/types/annotation_queues/item_set_final_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/item_set_final_response.py">ItemSetFinalResponse</a></code>
- <code title="put /api/v1/platform/annotation-queues/{queue_id}/items/{item_id}/reviews/{key}">client.annotation_queues.items.<a href="./src/langsmith/resources/annotation_queues/items.py">set_review</a>(key, \*, queue_id, item_id, \*\*<a href="src/langsmith/types/annotation_queues/item_set_review_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/annotation_queue_item_key_reviews.py">AnnotationQueueItemKeyReviews</a></code>

## Reviewers

Types:

```python
from langsmith.types.annotation_queues import ReviewerCreateResponse, ReviewerListResponse
```

Methods:

- <code title="post /api/v1/platform/annotation-queues/{queue_id}/reviewers">client.annotation_queues.reviewers.<a href="./src/langsmith/resources/annotation_queues/reviewers.py">create</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/reviewer_create_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/reviewer_create_response.py">ReviewerCreateResponse</a></code>
- <code title="get /api/v1/platform/annotation-queues/{queue_id}/reviewers">client.annotation_queues.reviewers.<a href="./src/langsmith/resources/annotation_queues/reviewers.py">list</a>(queue_id, \*\*<a href="src/langsmith/types/annotation_queues/reviewer_list_params.py">params</a>) -> <a href="./src/langsmith/types/annotation_queues/reviewer_list_response.py">SyncItemsCursorGetPagination[ReviewerListResponse]</a></code>
- <code title="delete /api/v1/platform/annotation-queues/{queue_id}/reviewers/{identity_id}">client.annotation_queues.reviewers.<a href="./src/langsmith/resources/annotation_queues/reviewers.py">delete</a>(identity_id, \*, queue_id) -> None</code>

# PromptWebhooks

Types:

```python
from langsmith.types import PromptWebhook, PromptWebhookListResponse, PromptWebhookTestResponse
```

Methods:

- <code title="post /api/v1/prompt-webhooks">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">create</a>(\*\*<a href="src/langsmith/types/prompt_webhook_create_params.py">params</a>) -> <a href="./src/langsmith/types/prompt_webhook.py">PromptWebhook</a></code>
- <code title="get /api/v1/prompt-webhooks/{webhook_id}">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">retrieve</a>(webhook_id) -> <a href="./src/langsmith/types/prompt_webhook.py">PromptWebhook</a></code>
- <code title="patch /api/v1/prompt-webhooks/{webhook_id}">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">update</a>(webhook_id, \*\*<a href="src/langsmith/types/prompt_webhook_update_params.py">params</a>) -> <a href="./src/langsmith/types/prompt_webhook.py">PromptWebhook</a></code>
- <code title="get /api/v1/prompt-webhooks">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">list</a>() -> <a href="./src/langsmith/types/prompt_webhook_list_response.py">PromptWebhookListResponse</a></code>
- <code title="delete /api/v1/prompt-webhooks/{webhook_id}">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">delete</a>(webhook_id) -> None</code>
- <code title="post /api/v1/prompt-webhooks/test">client.prompt_webhooks.<a href="./src/langsmith/resources/prompt_webhooks.py">test</a>(\*\*<a href="src/langsmith/types/prompt_webhook_test_params.py">params</a>) -> <a href="./src/langsmith/types/prompt_webhook_test_response.py">PromptWebhookTestResponse</a></code>

# DataPlanes

Types:

```python
from langsmith.types import (
    AwsDataPlaneCreateRequest,
    AzureDataPlaneCreateRequest,
    DataPlane,
    GcpDataPlaneCreateRequest,
    DataPlaneListResponse,
)
```

Methods:

- <code title="post /orgs/current/data-planes">client.data_planes.<a href="./src/langsmith/resources/data_planes.py">create</a>(\*\*<a href="src/langsmith/types/data_plane_create_params.py">params</a>) -> <a href="./src/langsmith/types/data_plane.py">DataPlane</a></code>
- <code title="get /orgs/current/data-planes/{id}">client.data_planes.<a href="./src/langsmith/resources/data_planes.py">retrieve</a>(id) -> <a href="./src/langsmith/types/data_plane.py">DataPlane</a></code>
- <code title="patch /orgs/current/data-planes/{id}">client.data_planes.<a href="./src/langsmith/resources/data_planes.py">update</a>(id, \*\*<a href="src/langsmith/types/data_plane_update_params.py">params</a>) -> <a href="./src/langsmith/types/data_plane.py">DataPlane</a></code>
- <code title="get /orgs/current/data-planes">client.data_planes.<a href="./src/langsmith/resources/data_planes.py">list</a>(\*\*<a href="src/langsmith/types/data_plane_list_params.py">params</a>) -> <a href="./src/langsmith/types/data_plane_list_response.py">DataPlaneListResponse</a></code>
- <code title="delete /orgs/current/data-planes/{id}">client.data_planes.<a href="./src/langsmith/resources/data_planes.py">delete</a>(id) -> <a href="./src/langsmith/types/data_plane.py">DataPlane</a></code>

# Info

Types:

```python
from langsmith.types import InfoListResponse
```

Methods:

- <code title="get /api/v1/info">client.info.<a href="./src/langsmith/resources/info.py">list</a>() -> <a href="./src/langsmith/types/info_list_response.py">InfoListResponse</a></code>

# WorkspaceSecrets

Types:

```python
from langsmith.types import WorkspaceSecret
```

Methods:

- <code title="get /api/v2/workspaces/current/secrets">client.workspace_secrets.<a href="./src/langsmith/resources/workspace_secrets.py">list</a>(\*\*<a href="src/langsmith/types/workspace_secret_list_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_secret.py">SyncItemsCursorGetPagination[WorkspaceSecret]</a></code>
- <code title="delete /api/v1/workspaces/current/secrets/{key}">client.workspace_secrets.<a href="./src/langsmith/resources/workspace_secrets.py">delete</a>(key) -> None</code>
- <code title="put /api/v1/workspaces/current/secrets/{key}">client.workspace_secrets.<a href="./src/langsmith/resources/workspace_secrets.py">upsert</a>(key, \*\*<a href="src/langsmith/types/workspace_secret_upsert_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_secret.py">WorkspaceSecret</a></code>

# WorkspaceTags

Types:

```python
from langsmith.types import TagKeyWithValues, WorkspaceTagListResponse
```

Methods:

- <code title="get /api/v1/workspaces/current/tags">client.workspace_tags.<a href="./src/langsmith/resources/workspace_tags/workspace_tags.py">list</a>(\*\*<a href="src/langsmith/types/workspace_tag_list_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_tag_list_response.py">WorkspaceTagListResponse</a></code>

## Keys

Types:

```python
from langsmith.types.workspace_tags import TagKey, KeyListResponse
```

Methods:

- <code title="post /api/v1/workspaces/current/tag-keys">client.workspace_tags.keys.<a href="./src/langsmith/resources/workspace_tags/keys/keys.py">create</a>(\*\*<a href="src/langsmith/types/workspace_tags/key_create_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_tags/tag_key.py">TagKey</a></code>
- <code title="get /api/v1/workspaces/current/tag-keys/{tag_key_id}">client.workspace_tags.keys.<a href="./src/langsmith/resources/workspace_tags/keys/keys.py">retrieve</a>(tag_key_id) -> <a href="./src/langsmith/types/workspace_tags/tag_key.py">TagKey</a></code>
- <code title="patch /api/v1/workspaces/current/tag-keys/{tag_key_id}">client.workspace_tags.keys.<a href="./src/langsmith/resources/workspace_tags/keys/keys.py">update</a>(tag_key_id, \*\*<a href="src/langsmith/types/workspace_tags/key_update_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_tags/tag_key.py">TagKey</a></code>
- <code title="get /api/v1/workspaces/current/tag-keys">client.workspace_tags.keys.<a href="./src/langsmith/resources/workspace_tags/keys/keys.py">list</a>() -> <a href="./src/langsmith/types/workspace_tags/key_list_response.py">KeyListResponse</a></code>
- <code title="delete /api/v1/workspaces/current/tag-keys/{tag_key_id}">client.workspace_tags.keys.<a href="./src/langsmith/resources/workspace_tags/keys/keys.py">delete</a>(tag_key_id) -> None</code>

### Values

Types:

```python
from langsmith.types.workspace_tags.keys import TagValue, ValueListResponse
```

Methods:

- <code title="post /api/v1/workspaces/current/tag-keys/{tag_key_id}/tag-values">client.workspace_tags.keys.values.<a href="./src/langsmith/resources/workspace_tags/keys/values.py">create</a>(tag_key_id, \*\*<a href="src/langsmith/types/workspace_tags/keys/value_create_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_tags/keys/tag_value.py">TagValue</a></code>
- <code title="get /api/v1/workspaces/current/tag-keys/{tag_key_id}/tag-values/{tag_value_id}">client.workspace_tags.keys.values.<a href="./src/langsmith/resources/workspace_tags/keys/values.py">retrieve</a>(tag_value_id, \*, tag_key_id) -> <a href="./src/langsmith/types/workspace_tags/keys/tag_value.py">TagValue</a></code>
- <code title="patch /api/v1/workspaces/current/tag-keys/{tag_key_id}/tag-values/{tag_value_id}">client.workspace_tags.keys.values.<a href="./src/langsmith/resources/workspace_tags/keys/values.py">update</a>(tag_value_id, \*, tag_key_id, \*\*<a href="src/langsmith/types/workspace_tags/keys/value_update_params.py">params</a>) -> <a href="./src/langsmith/types/workspace_tags/keys/tag_value.py">TagValue</a></code>
- <code title="get /api/v1/workspaces/current/tag-keys/{tag_key_id}/tag-values">client.workspace_tags.keys.values.<a href="./src/langsmith/resources/workspace_tags/keys/values.py">list</a>(tag_key_id) -> <a href="./src/langsmith/types/workspace_tags/keys/value_list_response.py">ValueListResponse</a></code>
- <code title="delete /api/v1/workspaces/current/tag-keys/{tag_key_id}/tag-values/{tag_value_id}">client.workspace_tags.keys.values.<a href="./src/langsmith/resources/workspace_tags/keys/values.py">delete</a>(tag_value_id, \*, tag_key_id) -> None</code>

# AuditLogs

Types:

```python
from langsmith.types import AuditLogListResponse, AuditLogListOperationsResponse
```

Methods:

- <code title="get /api/v1/audit-logs">client.audit_logs.<a href="./src/langsmith/resources/audit_logs.py">list</a>(\*\*<a href="src/langsmith/types/audit_log_list_params.py">params</a>) -> <a href="./src/langsmith/types/audit_log_list_response.py">SyncItemsCursorLegacyGetPagination[AuditLogListResponse]</a></code>
- <code title="get /api/v1/audit-logs/operations">client.audit_logs.<a href="./src/langsmith/resources/audit_logs.py">list_operations</a>() -> <a href="./src/langsmith/types/audit_log_list_operations_response.py">AuditLogListOperationsResponse</a></code>

# UserGroups

Types:

```python
from langsmith.types import UserGroup, UserGroupListResponse
```

Methods:

- <code title="post /api/v1/platform/orgs/current/user-groups">client.user_groups.<a href="./src/langsmith/resources/user_groups/user_groups.py">create</a>(\*\*<a href="src/langsmith/types/user_group_create_params.py">params</a>) -> <a href="./src/langsmith/types/user_group.py">UserGroup</a></code>
- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}">client.user_groups.<a href="./src/langsmith/resources/user_groups/user_groups.py">retrieve</a>(user_group_id) -> <a href="./src/langsmith/types/user_group.py">UserGroup</a></code>
- <code title="patch /api/v1/platform/orgs/current/user-groups/{user_group_id}">client.user_groups.<a href="./src/langsmith/resources/user_groups/user_groups.py">update</a>(user_group_id, \*\*<a href="src/langsmith/types/user_group_update_params.py">params</a>) -> <a href="./src/langsmith/types/user_group.py">UserGroup</a></code>
- <code title="get /api/v1/platform/orgs/current/user-groups">client.user_groups.<a href="./src/langsmith/resources/user_groups/user_groups.py">list</a>(\*\*<a href="src/langsmith/types/user_group_list_params.py">params</a>) -> <a href="./src/langsmith/types/user_group_list_response.py">SyncItemsCursorGetPagination[UserGroupListResponse]</a></code>
- <code title="delete /api/v1/platform/orgs/current/user-groups/{user_group_id}">client.user_groups.<a href="./src/langsmith/resources/user_groups/user_groups.py">delete</a>(user_group_id) -> None</code>

## Members

Types:

```python
from langsmith.types.user_groups import (
    MemberListResponse,
    MemberAddResponse,
    MemberListWorkspaceResponse,
)
```

Methods:

- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}/members">client.user_groups.members.<a href="./src/langsmith/resources/user_groups/members.py">list</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/member_list_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/member_list_response.py">SyncItemsCursorGetPagination[MemberListResponse]</a></code>
- <code title="delete /api/v1/platform/orgs/current/user-groups/{user_group_id}/members/{identity_id}">client.user_groups.members.<a href="./src/langsmith/resources/user_groups/members.py">delete</a>(identity_id, \*, user_group_id) -> None</code>
- <code title="post /api/v1/platform/orgs/current/user-groups/{user_group_id}/members">client.user_groups.members.<a href="./src/langsmith/resources/user_groups/members.py">add</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/member_add_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/member_add_response.py">MemberAddResponse</a></code>
- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspace-members">client.user_groups.members.<a href="./src/langsmith/resources/user_groups/members.py">list_workspace</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/member_list_workspace_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/member_list_workspace_response.py">SyncItemsCursorGetPagination[MemberListWorkspaceResponse]</a></code>

## AccessPolicies

Types:

```python
from langsmith.types.user_groups import UserGroupAccessPolicy
```

Methods:

- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies">client.user_groups.access_policies.<a href="./src/langsmith/resources/user_groups/access_policies.py">list</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/access_policy_list_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/user_group_access_policy.py">SyncItemsCursorGetPagination[UserGroupAccessPolicy]</a></code>
- <code title="delete /api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies/{access_policy_id}">client.user_groups.access_policies.<a href="./src/langsmith/resources/user_groups/access_policies.py">delete</a>(access_policy_id, \*, user_group_id, \*\*<a href="src/langsmith/types/user_groups/access_policy_delete_params.py">params</a>) -> None</code>
- <code title="post /api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies">client.user_groups.access_policies.<a href="./src/langsmith/resources/user_groups/access_policies.py">attach</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/access_policy_attach_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/user_group_access_policy.py">UserGroupAccessPolicy</a></code>

## Workspaces

Types:

```python
from langsmith.types.user_groups import UserGroupWorkspaceGrant
```

Methods:

- <code title="post /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces">client.user_groups.workspaces.<a href="./src/langsmith/resources/user_groups/workspaces.py">create</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/workspace_create_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/user_group_workspace_grant.py">UserGroupWorkspaceGrant</a></code>
- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}">client.user_groups.workspaces.<a href="./src/langsmith/resources/user_groups/workspaces.py">retrieve</a>(workspace_id, \*, user_group_id) -> <a href="./src/langsmith/types/user_groups/user_group_workspace_grant.py">UserGroupWorkspaceGrant</a></code>
- <code title="patch /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}">client.user_groups.workspaces.<a href="./src/langsmith/resources/user_groups/workspaces.py">update</a>(workspace_id, \*, user_group_id, \*\*<a href="src/langsmith/types/user_groups/workspace_update_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/user_group_workspace_grant.py">UserGroupWorkspaceGrant</a></code>
- <code title="get /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces">client.user_groups.workspaces.<a href="./src/langsmith/resources/user_groups/workspaces.py">list</a>(user_group_id, \*\*<a href="src/langsmith/types/user_groups/workspace_list_params.py">params</a>) -> <a href="./src/langsmith/types/user_groups/user_group_workspace_grant.py">SyncItemsCursorGetPagination[UserGroupWorkspaceGrant]</a></code>
- <code title="delete /api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}">client.user_groups.workspaces.<a href="./src/langsmith/resources/user_groups/workspaces.py">delete</a>(workspace_id, \*, user_group_id) -> None</code>

# Repos

Types:

```python
from langsmith.types import (
    CreateRepoResponse,
    DemoConfig,
    EPromptOptimizationAlgorithm,
    GetRepoResponse,
    PromptimConfig,
    RepoWithLookups,
)
```

Methods:

- <code title="post /api/v1/repos">client.repos.<a href="./src/langsmith/resources/repos/repos.py">create</a>(\*\*<a href="src/langsmith/types/repo_create_params.py">params</a>) -> <a href="./src/langsmith/types/create_repo_response.py">CreateRepoResponse</a></code>
- <code title="get /api/v1/repos/{owner}/{repo}">client.repos.<a href="./src/langsmith/resources/repos/repos.py">retrieve</a>(repo, \*, owner) -> <a href="./src/langsmith/types/get_repo_response.py">GetRepoResponse</a></code>
- <code title="patch /api/v1/repos/{owner}/{repo}">client.repos.<a href="./src/langsmith/resources/repos/repos.py">update</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/repo_update_params.py">params</a>) -> <a href="./src/langsmith/types/get_repo_response.py">GetRepoResponse</a></code>
- <code title="get /api/v1/repos">client.repos.<a href="./src/langsmith/resources/repos/repos.py">list</a>(\*\*<a href="src/langsmith/types/repo_list_params.py">params</a>) -> <a href="./src/langsmith/types/repo_with_lookups.py">SyncOffsetPaginationRepos[RepoWithLookups]</a></code>
- <code title="delete /api/v1/repos/{owner}/{repo}">client.repos.<a href="./src/langsmith/resources/repos/repos.py">delete</a>(repo, \*, owner) -> object</code>

## Directories

Types:

```python
from langsmith.types.repos import (
    DirectorySelector,
    FileEntry,
    DirectoryListResponse,
    DirectoryCommitResponse,
)
```

Methods:

- <code title="get /api/v1/platform/hub/repos/{owner}/{repo}/directories">client.repos.directories.<a href="./src/langsmith/resources/repos/directories.py">list</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/repos/directory_list_params.py">params</a>) -> <a href="./src/langsmith/types/repos/directory_list_response.py">DirectoryListResponse</a></code>
- <code title="delete /api/v1/platform/hub/repos/{owner}/{repo}/directories">client.repos.directories.<a href="./src/langsmith/resources/repos/directories.py">delete</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/repos/directory_delete_params.py">params</a>) -> None</code>
- <code title="post /api/v1/platform/hub/repos/{owner}/{repo}/directories/commits">client.repos.directories.<a href="./src/langsmith/resources/repos/directories.py">commit</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/repos/directory_commit_params.py">params</a>) -> <a href="./src/langsmith/types/repos/directory_commit_response.py">DirectoryCommitResponse</a></code>

# Commits

Types:

```python
from langsmith.types import (
    CommitManifestResponse,
    CommitWithLookups,
    CommitCreateResponse,
    CommitRetrieveResponse,
)
```

Methods:

- <code title="post /api/v1/commits/{owner}/{repo}">client.commits.<a href="./src/langsmith/resources/commits.py">create</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/commit_create_params.py">params</a>) -> <a href="./src/langsmith/types/commit_create_response.py">CommitCreateResponse</a></code>
- <code title="get /api/v1/commits/{owner}/{repo}/{commit}">client.commits.<a href="./src/langsmith/resources/commits.py">retrieve</a>(commit, \*, owner, repo, \*\*<a href="src/langsmith/types/commit_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/commit_retrieve_response.py">CommitRetrieveResponse</a></code>
- <code title="get /api/v1/commits/{owner}/{repo}">client.commits.<a href="./src/langsmith/resources/commits.py">list</a>(repo, \*, owner, \*\*<a href="src/langsmith/types/commit_list_params.py">params</a>) -> <a href="./src/langsmith/types/commit_with_lookups.py">SyncOffsetPaginationCommits[CommitWithLookups]</a></code>

# TracingViews

Types:

```python
from langsmith.types import TracingView
```

Methods:

- <code title="post /api/v1/platform/tracing-views">client.tracing_views.<a href="./src/langsmith/resources/tracing_views.py">create</a>(\*\*<a href="src/langsmith/types/tracing_view_create_params.py">params</a>) -> <a href="./src/langsmith/types/tracing_view.py">TracingView</a></code>
- <code title="get /api/v1/platform/tracing-views/{view_id}">client.tracing_views.<a href="./src/langsmith/resources/tracing_views.py">retrieve</a>(view_id) -> <a href="./src/langsmith/types/tracing_view.py">TracingView</a></code>
- <code title="patch /api/v1/platform/tracing-views/{view_id}">client.tracing_views.<a href="./src/langsmith/resources/tracing_views.py">update</a>(view_id, \*\*<a href="src/langsmith/types/tracing_view_update_params.py">params</a>) -> <a href="./src/langsmith/types/tracing_view.py">TracingView</a></code>
- <code title="get /api/v1/platform/tracing-views">client.tracing_views.<a href="./src/langsmith/resources/tracing_views.py">list</a>(\*\*<a href="src/langsmith/types/tracing_view_list_params.py">params</a>) -> <a href="./src/langsmith/types/tracing_view.py">SyncItemsCursorGetPagination[TracingView]</a></code>
- <code title="delete /api/v1/platform/tracing-views/{view_id}">client.tracing_views.<a href="./src/langsmith/resources/tracing_views.py">delete</a>(view_id) -> None</code>

# Issues

Types:

```python
from langsmith.types import Issue
```

Methods:

- <code title="get /api/v1/platform/issues/{id}">client.issues.<a href="./src/langsmith/resources/issues.py">retrieve</a>(id, \*\*<a href="src/langsmith/types/issue_retrieve_params.py">params</a>) -> <a href="./src/langsmith/types/issue.py">Issue</a></code>
- <code title="get /api/v1/platform/issues">client.issues.<a href="./src/langsmith/resources/issues.py">list</a>(\*\*<a href="src/langsmith/types/issue_list_params.py">params</a>) -> <a href="./src/langsmith/types/issue.py">SyncOffsetPaginationIssues[Issue]</a></code>

# Sandboxes

Types:

```python
from langsmith.types import (
    DownloadURLResponse,
    ProxyConfig,
    SandboxListResponse,
    SandboxMountConfig,
    SandboxResponse,
    SandboxStatusResponse,
    ServiceURLResponse,
    SnapshotListResponse,
    SnapshotResponse,
    SandboxListUsageCostsResponse,
    SandboxRetrieveUsageResponse,
)
```

Methods:

- <code title="get /api/v2/sandboxes/usage/costs">client.sandboxes.<a href="./src/langsmith/resources/sandboxes/sandboxes.py">list_usage_costs</a>(\*\*<a href="src/langsmith/types/sandbox_list_usage_costs_params.py">params</a>) -> <a href="./src/langsmith/types/sandbox_list_usage_costs_response.py">SyncItemsCursorGetPagination[SandboxListUsageCostsResponse]</a></code>
- <code title="get /api/v2/sandboxes/usage">client.sandboxes.<a href="./src/langsmith/resources/sandboxes/sandboxes.py">retrieve_usage</a>() -> <a href="./src/langsmith/types/sandbox_retrieve_usage_response.py">SandboxRetrieveUsageResponse</a></code>

## Commands

Types:

```python
from langsmith.types.sandboxes import CommandCreateResponse
```

Methods:

- <code title="post /api/v2/sandboxes/{sandbox_id}/commands">client.sandboxes.commands.<a href="./src/langsmith/resources/sandboxes/commands.py">create</a>(sandbox_id, \*\*<a href="src/langsmith/types/sandboxes/command_create_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/command_create_response.py">CommandCreateResponse</a></code>

## CommandHistory

Types:

```python
from langsmith.types.sandboxes import (
    CommandHistory,
    CommandHistoryQueryResponse,
    CommandHistoryRetrieveOutputResponse,
)
```

Methods:

- <code title="get /api/v2/sandboxes/{sandbox_id}/commands/{command_id}">client.sandboxes.command_history.<a href="./src/langsmith/resources/sandboxes/command_history.py">retrieve</a>(command_id, \*, sandbox_id) -> <a href="./src/langsmith/types/sandboxes/command_history.py">CommandHistory</a></code>
- <code title="post /api/v2/sandboxes/{sandbox_id}/commands/query">client.sandboxes.command_history.<a href="./src/langsmith/resources/sandboxes/command_history.py">query</a>(sandbox_id, \*\*<a href="src/langsmith/types/sandboxes/command_history_query_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/command_history_query_response.py">CommandHistoryQueryResponse</a></code>
- <code title="get /api/v2/sandboxes/{sandbox_id}/commands/{command_id}/output">client.sandboxes.command_history.<a href="./src/langsmith/resources/sandboxes/command_history.py">retrieve_output</a>(command_id, \*, sandbox_id, \*\*<a href="src/langsmith/types/sandboxes/command_history_retrieve_output_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/command_history_retrieve_output_response.py">CommandHistoryRetrieveOutputResponse</a></code>

## NetworkLogs

Types:

```python
from langsmith.types.sandboxes import NetworkActivity, NetworkLogQueryResponse
```

Methods:

- <code title="get /api/v2/sandboxes/{sandbox_id}/network-logs/{activity_id}">client.sandboxes.network_logs.<a href="./src/langsmith/resources/sandboxes/network_logs.py">retrieve</a>(activity_id, \*, sandbox_id) -> <a href="./src/langsmith/types/sandboxes/network_activity.py">NetworkActivity</a></code>
- <code title="post /api/v2/sandboxes/{sandbox_id}/network-logs/query">client.sandboxes.network_logs.<a href="./src/langsmith/resources/sandboxes/network_logs.py">query</a>(sandbox_id, \*\*<a href="src/langsmith/types/sandboxes/network_log_query_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/network_log_query_response.py">NetworkLogQueryResponse</a></code>

## Boxes

Types:

```python
from langsmith.types.sandboxes import BoxBatchDeleteResponse, BoxListServiceURLsResponse
```

Methods:

- <code title="post /api/v2/sandboxes/boxes">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">create</a>(\*\*<a href="src/langsmith/types/sandboxes/box_create_params.py">params</a>) -> <a href="./src/langsmith/types/sandbox_response.py">SandboxResponse</a></code>
- <code title="get /api/v2/sandboxes/boxes/{name}">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">retrieve</a>(name) -> <a href="./src/langsmith/types/sandbox_response.py">SandboxResponse</a></code>
- <code title="patch /api/v2/sandboxes/boxes/{name}">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">update</a>(path_name, \*\*<a href="src/langsmith/types/sandboxes/box_update_params.py">params</a>) -> <a href="./src/langsmith/types/sandbox_response.py">SandboxResponse</a></code>
- <code title="get /api/v2/sandboxes/boxes">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">list</a>(\*\*<a href="src/langsmith/types/sandboxes/box_list_params.py">params</a>) -> <a href="./src/langsmith/types/sandbox_response.py">SyncItemsCursorGetPagination[SandboxResponse]</a></code>
- <code title="delete /api/v2/sandboxes/boxes/{name}">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">delete</a>(name) -> None</code>
- <code title="post /api/v2/sandboxes/boxes/batch-delete">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">batch_delete</a>(\*\*<a href="src/langsmith/types/sandboxes/box_batch_delete_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/box_batch_delete_response.py">BoxBatchDeleteResponse</a></code>
- <code title="post /api/v2/sandboxes/boxes/{name}/snapshot">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">create_snapshot</a>(path_name, \*\*<a href="src/langsmith/types/sandboxes/box_create_snapshot_params.py">params</a>) -> <a href="./src/langsmith/types/snapshot_response.py">SnapshotResponse</a></code>
- <code title="delete /api/v2/sandboxes/boxes/{name}/service-urls">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">delete_service_url</a>(name, \*\*<a href="src/langsmith/types/sandboxes/box_delete_service_url_params.py">params</a>) -> None</code>
- <code title="post /api/v2/sandboxes/boxes/{name}/download-url">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">generate_download_url</a>(name, \*\*<a href="src/langsmith/types/sandboxes/box_generate_download_url_params.py">params</a>) -> <a href="./src/langsmith/types/download_url_response.py">DownloadURLResponse</a></code>
- <code title="post /api/v2/sandboxes/boxes/{name}/service-url">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">generate_service_url</a>(name, \*\*<a href="src/langsmith/types/sandboxes/box_generate_service_url_params.py">params</a>) -> <a href="./src/langsmith/types/service_url_response.py">ServiceURLResponse</a></code>
- <code title="get /api/v2/sandboxes/boxes/{name}/status">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">get_status</a>(name) -> <a href="./src/langsmith/types/sandbox_status_response.py">SandboxStatusResponse</a></code>
- <code title="get /api/v2/sandboxes/boxes/{name}/service-urls">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">list_service_urls</a>(name, \*\*<a href="src/langsmith/types/sandboxes/box_list_service_urls_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/box_list_service_urls_response.py">SyncItemsCursorGetPagination[BoxListServiceURLsResponse]</a></code>
- <code title="post /api/v2/sandboxes/boxes/{name}/start">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">start</a>(name) -> <a href="./src/langsmith/types/sandbox_response.py">SandboxResponse</a></code>
- <code title="post /api/v2/sandboxes/boxes/{name}/stop">client.sandboxes.boxes.<a href="./src/langsmith/resources/sandboxes/boxes.py">stop</a>(name) -> None</code>

## Volumes

Types:

```python
from langsmith.types.sandboxes import VolumeResponse
```

Methods:

- <code title="post /api/v2/sandboxes/volumes">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">create</a>(\*\*<a href="src/langsmith/types/sandboxes/volume_create_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/volume_response.py">VolumeResponse</a></code>
- <code title="get /api/v2/sandboxes/volumes/{volume}">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">retrieve</a>(volume) -> <a href="./src/langsmith/types/sandboxes/volume_response.py">VolumeResponse</a></code>
- <code title="patch /api/v2/sandboxes/volumes/{volume}">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">update</a>(volume, \*\*<a href="src/langsmith/types/sandboxes/volume_update_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/volume_response.py">VolumeResponse</a></code>
- <code title="get /api/v2/sandboxes/volumes">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">list</a>(\*\*<a href="src/langsmith/types/sandboxes/volume_list_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/volume_response.py">SyncItemsCursorGetPagination[VolumeResponse]</a></code>
- <code title="delete /api/v2/sandboxes/volumes/{volume}">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">delete</a>(volume) -> None</code>
- <code title="post /api/v2/sandboxes/volumes/{volume}/clone">client.sandboxes.volumes.<a href="./src/langsmith/resources/sandboxes/volumes.py">clone</a>(volume, \*\*<a href="src/langsmith/types/sandboxes/volume_clone_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/volume_response.py">VolumeResponse</a></code>

## Registries

Types:

```python
from langsmith.types.sandboxes import RegistryListResponse, RegistryResponse
```

Methods:

- <code title="post /api/v2/sandboxes/registries">client.sandboxes.registries.<a href="./src/langsmith/resources/sandboxes/registries.py">create</a>(\*\*<a href="src/langsmith/types/sandboxes/registry_create_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/registry_response.py">RegistryResponse</a></code>
- <code title="get /api/v2/sandboxes/registries/{name}">client.sandboxes.registries.<a href="./src/langsmith/resources/sandboxes/registries.py">retrieve</a>(name) -> <a href="./src/langsmith/types/sandboxes/registry_response.py">RegistryResponse</a></code>
- <code title="patch /api/v2/sandboxes/registries/{name}">client.sandboxes.registries.<a href="./src/langsmith/resources/sandboxes/registries.py">update</a>(path_name, \*\*<a href="src/langsmith/types/sandboxes/registry_update_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/registry_response.py">RegistryResponse</a></code>
- <code title="get /api/v2/sandboxes/registries">client.sandboxes.registries.<a href="./src/langsmith/resources/sandboxes/registries.py">list</a>(\*\*<a href="src/langsmith/types/sandboxes/registry_list_params.py">params</a>) -> <a href="./src/langsmith/types/sandboxes/registry_list_response.py">RegistryListResponse</a></code>
- <code title="delete /api/v2/sandboxes/registries/{name}">client.sandboxes.registries.<a href="./src/langsmith/resources/sandboxes/registries.py">delete</a>(name) -> None</code>

## Snapshots

Types:

```python
from langsmith.types.sandboxes import SnapshotRetrieveByNameResponse
```

Methods:

- <code title="post /api/v2/sandboxes/snapshots">client.sandboxes.snapshots.<a href="./src/langsmith/resources/sandboxes/snapshots.py">create</a>(\*\*<a href="src/langsmith/types/sandboxes/snapshot_create_params.py">params</a>) -> <a href="./src/langsmith/types/snapshot_response.py">SnapshotResponse</a></code>
- <code title="get /api/v2/sandboxes/snapshots/{snapshot_id}">client.sandboxes.snapshots.<a href="./src/langsmith/resources/sandboxes/snapshots.py">retrieve</a>(snapshot_id) -> <a href="./src/langsmith/types/snapshot_response.py">SnapshotResponse</a></code>
- <code title="get /api/v2/sandboxes/snapshots">client.sandboxes.snapshots.<a href="./src/langsmith/resources/sandboxes/snapshots.py">list</a>(\*\*<a href="src/langsmith/types/sandboxes/snapshot_list_params.py">params</a>) -> <a href="./src/langsmith/types/snapshot_response.py">SyncItemsCursorGetPagination[SnapshotResponse]</a></code>
- <code title="delete /api/v2/sandboxes/snapshots/{snapshot_id}">client.sandboxes.snapshots.<a href="./src/langsmith/resources/sandboxes/snapshots.py">delete</a>(snapshot_id) -> None</code>
- <code title="get /api/v2/sandboxes/snapshots-by-name/{name}">client.sandboxes.snapshots.<a href="./src/langsmith/resources/sandboxes/snapshots.py">retrieve_by_name</a>(name) -> <a href="./src/langsmith/types/sandboxes/snapshot_retrieve_by_name_response.py">SnapshotRetrieveByNameResponse</a></code>
