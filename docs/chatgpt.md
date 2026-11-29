# Connect ChatGPT

[Home](../README.md) · [Research examples](../examples/research-workflows.md)

## Add the remote MCP

Use the current [OpenAI custom MCP setup guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) (checked 29 November 2026).

1. Open [Plugins](https://chatgpt.com/plugins) in ChatGPT. Use the add control and choose the custom MCP server option.
2. Name the connection **Thomas Kuhn Foundation** and supply the URL `https://thomaskuhnfoundation.org/mcp`.
3. Choose no authentication where offered. The Foundation does not require an OAuth client, token, API key or user account for public MCP retrieval.
4. Review the permission warning, create the plugin and inspect the discovered tools. Install it if prompted.
5. Open a new conversation and select the connection using the @ menu.

Where the legacy Apps interface is still shown, use its custom app creation and tool-scanning flow. Account and workspace policies determine whether custom connections can be created; Business and Enterprise/Edu may require an administrator or delegated permission. Do not assume every subscription includes this facility. If the control is absent, consult the current OpenAI guidance rather than entering the URL into an unrelated app.

## First conversation

Copy this into a conversation with the connector enabled:

> Use only the Thomas Kuhn Foundation connector for your initial evidence collection. Search for the concept normal science, retrieve the matching concept record, then retrieve the disciplinary matrix concept. Explain the difference and relationship in 200 words, citing the actual records and their source URLs. Indicate whether each cited item is Kuhn's work or a secondary explanation. If the connector is unavailable, say so rather than answering from memory.

Inspect the tool activity: the assistant should actually use search and fetch. A fluent answer without retrieval is not a connection test.

## Example: build a doctoral reading list

> Use the Foundation connector to search the bibliography for Essential Tension and retrieve the original essay, the collected essay and the book records separately. Then search contemporary publications for theory choice and retrieve three relevant records. Build a reading sequence distinguishing primary texts from later scholarship. Include publication years, venues, source URLs and one question to investigate for each reading. Do not claim to have read the full publications unless their full texts were actually accessed.

The [research workflow guide](../examples/research-workflows.md) describes the expected retrieval steps and evidence checks.

## Deep Research and company knowledge

Ordinary custom MCP plugin use is the intended starting point. OpenAI also documents specific search/fetch compatibility requirements for [Deep Research and company knowledge](https://developers.openai.com/api/docs/mcp). The current server supplies JSON-encoded text tool results and additional search pagination fields; specialised compatibility is not certified, and the current interface does not advertise structuredContent. Do not assume that the connection will be available in those modes. If it is not selectable, conduct the retrieval in a normal connected conversation, save the returned source list, and use it as explicitly labelled input to subsequent research. Additional web sources must be identified separately.

## Troubleshooting

If connection creation fails, check the exact URL and workspace permissions, then see [HTTP troubleshooting](interface.md#troubleshooting). A browser opening the MCP URL directly may receive HTTP 405; this is expected because MCP requests use POST. Open the [human-readable guide](https://thomaskuhnfoundation.org/mcp-guide) instead.

ChatGPT is a third-party research client, not the author or publisher of the Foundation's catalogue. Check all references and claims before using generated work in a thesis or publication.
