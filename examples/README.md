# Run the examples without an AI client

[Home](../README.md) · [Tool reference](../docs/interface.md)

## Python 3

The following script is a read-only reference client using only Python's standard library. It is optional; ChatGPT and Claude users need no local software.

```sh
python examples/research_examples.py
```

Run from the repository root. It negotiates a legacy Streamable HTTP connection, lists tools, runs ten catalogue search/fetch pairs and obtains the dataset distribution list. The output is JSON, which you may save locally:

```sh
python examples/research_examples.py > research-evidence.json
```

The script can also target a local test instance via `--endpoint`. It validates server identity and checks that each example ID was actually returned by search before fetching it. It fails visibly if a record is absent or the server is unavailable. It does not contact a model API, create a Foundation account, or perform write actions.

**Validation:** all ten pairs and four advertised dataset distributions were exercised successfully using HTTP against the available local PHP release on 29 November 2026. Example IDs were checked in the current source catalogue. Live HTTPS and commercial AI-client connections were not independently verified; this is not a live transcript.

## Raw JSON-RPC example

Start a legacy connection by sending this request to the exact endpoint:

```sh
curl --request POST 'https://thomaskuhnfoundation.org/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"research-example","version":"1.0"}}}'
```

Check the returned protocol version and serverInfo. Assuming 2025-11-25 is selected, send the initialised notification:

```sh
curl --request POST 'https://thomaskuhnfoundation.org/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Then search:

```sh
curl --request POST 'https://thomaskuhnfoundation.org/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search","arguments":{"query":"normal science","kind":"concept","limit":10}}}'
```

If the result contains the normal-science concept ID, fetch it:

```sh
curl --request POST 'https://thomaskuhnfoundation.org/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-11-25' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"fetch","arguments":{"id":"tkf://public/concept/normal-science"}}}'
```

The tool result is JSON-encoded in the MCP text content item. See the [response contract](../docs/interface.md#response-envelope). Prefer the Python example or an MCP client for automated handling, pagination and error checking. The commands assume a shell that supports backslash continuation and single quotes; on Windows PowerShell use the Python example instead.

## Further research

Use the [research prompts](research-workflows.md) to interpret retrieved evidence. The script retrieves source records; it does not generate or certify scholarly conclusions.
