<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `amazon_devops_guru/apis/events.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.list_events

- **Route**: `POST /events`
- **Auth**: `sigv4`
- **Signature**: `def list_events(*, body: EventsRequest | EventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListEventsResponse`
- **Returns (raw)**: `ApiResult[ListEventsResponse, ListEventsErrorBody]`
- **Error**: `ListEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsRequest` | `amazon_devops_guru/models/events_request.py` |
| `EventsRequestDict` | `amazon_devops_guru/models/events_request.py` |
| `ListEventsResponse` | `amazon_devops_guru/models/list_events_response.py` |
| `ListEventsErrorBody` | `amazon_devops_guru/errors/list_events_error.py` |
| `ValidationException` | `amazon_devops_guru/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_devops_guru/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_devops_guru/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_devops_guru/models/throttling_exception.py` |
| `InternalServerException` | `amazon_devops_guru/models/internal_server_exception.py` |

