# Line Counter

Single-purpose API. Stateless. Deterministic. Returns JSON only.

## Endpoints
- GET `/health`
- GET `/v1/line-count?text=`

## Example

Request:
`/v1/line-count?text=hello%0Aworld%0A`

Response:
```json
{
  "input": "hello\nworld\n",
  "line_count": 2
}
