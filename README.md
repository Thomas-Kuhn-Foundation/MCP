# Thomas Kuhn Foundation | Public Knowledge MCP

**A research interface for the history and philosophy of science.**

Connect ChatGPT, Claude or another compatible Model Context Protocol (MCP) client to the Thomas Kuhn Foundation's reviewed public Reference Centre. Discover Thomas S. Kuhn's works, trace philosophical concepts to their sources, explore scholarly debates and investigate historical cases of scientific change.

| Connection | Value |
| --- | --- |
| Server name | Thomas Kuhn Foundation Public Knowledge |
| Remote endpoint | `https://thomaskuhnfoundation.org/mcp` |
| Transport | Streamable HTTP (remote HTTPS) |
| Authentication | None |
| Access | Read-only public knowledge |
| Server identity | `org.thomaskuhnfoundation/knowledge` |
| Interface version | 1.0.0 |

The Foundation hosts the service; this repository is its public documentation, not a server installation or a copy of the Reference Centre.

## Start in three steps

1. Add the exact HTTPS endpoint as a custom MCP connection in [ChatGPT](docs/chatgpt.md) or [Claude](docs/claude.md).
2. Enable the connection in a conversation.
3. Try this prompt:

> Use the Thomas Kuhn Foundation connector to retrieve its concept records for normal science and disciplinary matrix. Explain their relationship, then cite the Foundation's records and the bibliographic sources returned by the connector. Separate the Foundation's explanation from Kuhn's own published argument. Do not invent page numbers or quotations.

## Researcher's guide

| Resource | What it covers |
| --- | --- |
| [ChatGPT](docs/chatgpt.md) | Connection, first prompt and research workflow |
| [Claude](docs/claude.md) | Remote connector setup, first prompt and research workflow |
| [Research examples](examples/research-workflows.md) | Seven copy-ready, evidence-led investigations |
| [MCP interface](docs/interface.md) | Tool arguments, response shapes, pagination, resources and errors |
| [Reproducible HTTP examples](examples/README.md) | A dependency-free Python client and raw JSON-RPC requests |
| [Research integrity and citation](docs/research-integrity.md) | Provenance, editions, evidence limits and reproducibility |

## What can I explore?

- Kuhn's biography, major works and bibliography, including original and collected appearances.
- Concepts such as normal science, exemplars, anomalies, scientific revolutions, incommensurability and the disciplinary matrix.
- Intellectual debates with Popper and others, theory choice, realism and scientific values.
- Selected contemporary scholarly publications, disciplinary applications and historical scientific-revolution cases.
- Versioned bibliography and atlas data and the public semantic knowledge graph.

The connector retrieves curated material, not arbitrary papers from the internet. It is not a full-text library, systematic-review database, scientific prediction or classification service. The assistant synthesises the retrieved material; the server does not write an interpretation on your behalf. No private records or proprietary scientific-engine material are available.

## Public data and further reading

[Foundation website](https://thomaskuhnfoundation.org/) · [Reference Centre](https://thomaskuhnfoundation.org/reference) · [Bibliography](https://thomaskuhnfoundation.org/reference/bibliography) · [Scientific Revolution Atlas](https://thomaskuhnfoundation.org/reference/scientific-revolution-atlas) · [MCP guide](https://thomaskuhnfoundation.org/mcp-guide) · [JSON-LD](https://thomaskuhnfoundation.org/knowledge-graph.jsonld) · [RDF/Turtle](https://thomaskuhnfoundation.org/knowledge-graph.ttl) · [Resource directory](https://thomaskuhnfoundation.org/llms.txt)

## Compatibility and verification

The documented tool interface and ten example search/fetch pairs were checked against the available local PHP release on 29 November 2026. The selected example identifiers were also checked against the current public-source catalogue. End-to-end connection from ChatGPT or Claude and current live HTTPS availability have not been independently verified for this documentation release. Connection controls, account eligibility and client-specific features may vary. Use the official client instructions linked in each guide. A published manifest does not itself establish Registry listing or client-directory approval.

For technical problems, see [troubleshooting](docs/interface.md#troubleshooting). Report documentation issues through this repository's [Issues](https://github.com/Thomas-Kuhn-Foundation/MCP/issues). Do not post unpublished manuscripts, personal information or private credentials in an issue.

© Thomas Kuhn Foundation. Linked publications remain subject to their respective rights and access conditions.
