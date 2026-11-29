# Public MCP interface

[Home](../README.md) · [Executable examples](../examples/README.md)

## Connection contract

Send JSON-RPC 2.0 requests to `https://thomaskuhnfoundation.org/mcp` using Streamable HTTP. No authorisation header is required. Use `Content-Type: application/json` and `Accept: application/json, text/event-stream` on POST requests. The service returns JSON, not a standalone SSE stream. It does not issue a session ID or support a persistent GET stream. Use an MCP-aware client for version negotiation; legacy initialisation revisions 2025-11-25, 2025-06-18 and 2025-03-26 and per-request discovery revision 2026-07-28 are implemented. The runnable examples use 2025-11-25 for portability.

## Tools

| Tool | Required input | Optional input | Purpose |
| --- | --- | --- | --- |
| `search` | `query` (string) | `kind` (string), `offset` (integer), `limit` (integer) | Find reviewed records and page excerpts |
| `fetch` | `id` (string) | None | Retrieve an identified item |
| `public_datasets` | Empty object | None | Discover current distributions, graph URLs and dataset release |
| `membership_application` | Empty object | None | Read membership information and the existing browser application route |

All tools are read-only. Extra arguments are not supported.

### Search

Argument example:

```json
{"query":"normal science","kind":"concept","offset":0,"limit":10}
```

Search is lexical, not an unrestricted semantic search. Whitespace-separated terms must match; short queries usually perform better than long natural-language questions. Title matches are prioritised. Use separate queries for alternative spellings or synonyms. An empty query lists items of the requested kind. A blank or omitted kind searches all kinds.

Allowed kinds: `page`, `entry`, `concept`, `publication`, `bibliography`, `atlas`, `thinker`, `work`, `source`, `person`, `concept-group`, `collection`, `reading-destination`.

- Query: up to 300 UTF-8 bytes.
- Offset: 0–100000; default 0.
- Limit: 1–50; default 20.
- Return: `results` array, `total` matching count, and `nextOffset` (integer or null).
- Each hit contains `id`, `title`, `url` and `kind`. Follow nextOffset to page through results. Do not assume fixed totals or ranks.

One actual example item from the checked catalogue (not a complete response):

```json
{"id":"tkf://public/concept/normal-science","title":"Normal science","url":"https://thomaskuhnfoundation.org/reference#concept-normal-science","kind":"concept"}
```

### Fetch

```json
{"id":"tkf://public/concept/normal-science"}
```

Use the exact ID returned by search, not the display title. IDs are limited to 1000 UTF-8 bytes. The result object includes `id`, `title`, `url` and `text`; page results can additionally include links and scope. The text of a typed catalogue record is itself JSON-encoded data. A page returns human-readable reviewed text, while a dataset or graph returns its published representation. Decode typed record text separately. The canonical `url` supports citation, but is not necessarily the external publisher or primary work URL.

Examples of data fields: concept records include definition and sources; article entries include sections with associated sources; bibliography includes year, kind, venue and evidence; publication records include authors, year, venue, contribution and external URL; atlas records include publication and recognition years, editorial interpretation and evidence records.

### Datasets and membership

Call either tool with `{}`. Dataset discovery returns `downloads` (URL and MIME type), `graph` (graph URLs) and `release`. The four versioned downloads represent bibliography and Scientific Revolution Atlas in CSV and JSON. Retrieve the exact URLs returned by discovery rather than guessing a release filename. The membership tool returns public requirements and directs users to the browser workflow; it never creates or submits an application. Do not send personal information through this MCP.

## Resource discovery

MCP clients can use `tools/list`, `resources/list`, `resources/templates/list` and `resources/read`. Use a listed resource URI or a catalogue record ID returned by search. Catalogue resource templates are under `tkf://public/{kind}/{id}`. A resource read returns a contents array with URI, MIME type and text. There is no remote-URL fetching proxy.

| Public HTTP resource | Format |
| --- | --- |
| [Guide](https://thomaskuhnfoundation.org/mcp-guide) | HTML |
| [Knowledge graph](https://thomaskuhnfoundation.org/knowledge-graph.jsonld) | JSON-LD |
| [Knowledge graph](https://thomaskuhnfoundation.org/knowledge-graph.ttl) | Turtle |
| [AI resource directory](https://thomaskuhnfoundation.org/llms.txt) | Text |
| [Consolidated reviewed text](https://thomaskuhnfoundation.org/llms-full.txt) | Text |
| [Server manifest](https://thomaskuhnfoundation.org/mcp/server.json) | JSON |

For ordinary research use targeted retrieval rather than requesting the entire graph or consolidated text. A public web page may include material outside the MCP publication scope; a human-facing page and its MCP projection need not be identical.

## Response envelope

A successful tool call returns an MCP result containing `content`, whose text item is a JSON string. First decode the JSON-RPC response, then decode `result.content[0].text`. For typed fetch results decode the inner `text` field as JSON when appropriate. Do not confuse protocol success with tool success: inspect `isError` and JSON-RPC `error`.

## Troubleshooting

| Observation | What to do |
| --- | --- |
| HTTP 405 on a browser GET to /mcp | Expected. Use a connected client or POST; see the human guide for browser reading. |
| HTTP 403 | Use a supported server-side client; direct cross-origin browser requests are not supported. |
| HTTP 406 or 415 | Check both Accept media types and JSON Content-Type. |
| HTTP 413 | Reduce the request body (maximum 64 KiB). |
| JSON-RPC invalid parameters or tool isError | Inspect the tool schema; use a returned ID and allowed arguments. |
| No search results | Try simpler terms and a different kind; coverage is selective. An empty result does not prove no scholarship exists. |
| HTTP 500/503 or connection failure | Stop, report that retrieval was unavailable, and retry later or use the human Reference Centre. Do not fabricate results. |

Read-only access does not imply permission to redistribute the text of linked publications. See [research integrity](research-integrity.md).
