<div align="center">

# Thomas Kuhn Foundation
### Public Knowledge MCP

**Explore the works of Thomas S. Kuhn through evidence-linked AI research.**

[![MCP · v1.0.0](https://img.shields.io/badge/MCP-v1.0.0-243B53?style=for-the-badge)](docs/interface.md)
[![Transport · Streamable HTTP](https://img.shields.io/badge/Transport-Streamable_HTTP-243B53?style=for-the-badge)](docs/interface.md#connection-contract)
[![Access · Public read-only](https://img.shields.io/badge/Access-Public_read--only-176B69?style=for-the-badge)](docs/interface.md#tools)

[![ChatGPT · Setup](https://img.shields.io/badge/ChatGPT-Setup-176B69?style=flat-square)](docs/chatgpt.md)
[![Claude · Setup](https://img.shields.io/badge/Claude-Setup-AB6241?style=flat-square)](docs/claude.md)
[![Local HTTP examples · 10/10 passed](https://img.shields.io/badge/Local_HTTP_examples-10%2F10_passed-237A57?style=flat-square)](#09--verification-record)
[![Datasets · CSV + JSON](https://img.shields.io/badge/Datasets-CSV_%2B_JSON-526D82?style=flat-square)](#07--public-data)
[![Graph · JSON-LD + RDF](https://img.shields.io/badge/Graph-JSON--LD_%2B_RDF-526D82?style=flat-square)](#07--public-data)

[Foundation](https://thomaskuhnfoundation.org/) &nbsp;·&nbsp; [Reference Centre](https://thomaskuhnfoundation.org/reference) &nbsp;·&nbsp; [Connect ChatGPT](docs/chatgpt.md) &nbsp;·&nbsp; [Connect Claude](docs/claude.md) &nbsp;·&nbsp; [Research examples](examples/research-workflows.md)

</div>

---

## 01 · A research interface for the philosophy of science

What distinguishes normal science from a scientific revolution? How did Kuhn's understanding of incommensurability evolve? How should his original essays be distinguished from later collected editions?

The Thomas Kuhn Foundation's **Model Context Protocol (MCP)** service gives compatible AI assistants structured access to the Foundation's reviewed public Reference Centre. Instead of relying exclusively on a model's training knowledge, researchers can ask the assistant to retrieve identified concepts, bibliographic entries, scholarly publications and historical cases, then construct an answer anchored in actual retrieved evidence.

<table>
<tr>
<th width="50%">Research without targeted retrieval</th>
<th width="50%">Research with the Foundation MCP</th>
</tr>
<tr>
<td>References may depend on model recollection.<br>Original works and later interpretations can be conflated.<br>Claims require independent source checking.</td>
<td>Retrieve identified public records and their source links.<br>Distinguish primary works, secondary scholarship and editorial summaries.<br>Preserve a retrieval trail for independent checking.</td>
</tr>
</table>

The MCP is a read-only scholarly reference interface, not a full-text library, an exhaustive bibliographic database, a scientific classification or prediction service. The assistant writes the synthesis; the Foundation supplies reviewed records. This repository documents the remote service, not its server implementation.

## 02 · Connect in minutes

| Connection setting | Value |
| --- | --- |
| Display name | Thomas Kuhn Foundation |
| Remote MCP URL | `https://thomaskuhnfoundation.org/mcp` |
| Transport | Streamable HTTP (remote HTTPS) |
| Authentication | None required |
| Server identity | `org.thomaskuhnfoundation/knowledge` |
| Interface version | 1.0.0 |

<table>
<tr>
<td width="50%" valign="top">

### ChatGPT

[![Read the ChatGPT guide](https://img.shields.io/badge/Connection-ChatGPT-176B69?style=flat-square)](docs/chatgpt.md)

1. Open the custom MCP/plugin creation controls available to your account.
2. Add the endpoint above with no authentication.
3. Enable the connection in a new conversation and inspect the available tools.

[Detailed instructions and eligibility notes →](docs/chatgpt.md)

</td>
<td width="50%" valign="top">

### Claude

[![Read the Claude guide](https://img.shields.io/badge/Connection-Claude-AB6241?style=flat-square)](docs/claude.md)

1. Open Customize → Connectors and add a custom connector.
2. Enter the same remote endpoint and select no sign-in.
3. Enable the connector in a conversation.

[Detailed instructions and workspace notes →](docs/claude.md)

</td>
</tr>
</table>

No local server installation, Foundation account or Foundation API key is needed. Client-side account eligibility and workspace permissions still apply. Follow the linked official-client instructions in each guide if the interface differs.

> [!NOTE]
> Connection from ChatGPT and Claude is the intended workflow. End-to-end commercial-client connections and live endpoint availability have not been independently verified for this documentation release. Specialised ChatGPT Deep Research/company knowledge compatibility is not certified. A browser GET to the MCP endpoint may correctly return HTTP 405; use the [human-readable guide](https://thomaskuhnfoundation.org/mcp-guide) instead.

### Your first research prompt

Paste this into a conversation after enabling the connection:

```text
Use the Thomas Kuhn Foundation connector to search for and retrieve
the concept records for normal science and disciplinary matrix.

Explain how these concepts relate to scientific problem solving.
Cite the Foundation records and their underlying bibliographic sources.
Distinguish the Foundation's explanation from Kuhn's original argument.

If retrieval fails, report the failure. Do not invent citations,
quotations, page numbers or tool results.
```

Check the actual tool activity before treating a response as connector-grounded research.

## 03 · From a question to an evidence-led answer

```mermaid
flowchart LR
    Q["Research question"] --> A["ChatGPT / Claude"]
    A --> S["MCP · search"]
    S --> F["MCP · fetch"]
    F --> E["Reviewed records<br/>and source links"]
    E --> R["Cited synthesis<br/>and evidence log"]
    classDef question fill:#243B53,stroke:#243B53,color:#FFFFFF
    classDef retrieve fill:#176B69,stroke:#176B69,color:#FFFFFF
    classDef evidence fill:#AB6241,stroke:#AB6241,color:#FFFFFF
    class Q,A question
    class S,F retrieve
    class E,R evidence
```

Search identifies candidate records. Fetch retrieves the relevant public content and provenance. The assistant then interprets the evidence. A useful research answer clearly distinguishes retrieved statements, primary-source claims, secondary interpretations and its own inference.

### Available tools

| Tool | Arguments | Research use |
| --- | --- | --- |
| `search` | `query`, optional `kind`, `offset`, `limit` | Find concepts, works, publications or historical cases |
| `fetch` | `id` | Retrieve a record using its exact identifier |
| `public_datasets` | `{}` | Discover versioned CSV/JSON distributions and graph URLs |
| `membership_application` | `{}` | Read the public application requirements; no submission |

Search accepts short lexical queries, with title matches prioritised. Optional record kinds include `concept`, `entry`, `bibliography`, `publication`, `atlas`, `thinker`, `work`, `source` and `page`, among others. Use `nextOffset` until it is null to retrieve subsequent results. Maximum page size is 50.

See the complete [tool schemas, response shapes and resource discovery guide](docs/interface.md).

## 04 · Research laboratory

Seven investigations are documented in the [full research workflow guide](examples/research-workflows.md). Each includes a copy-ready prompt, a retrieval plan and an evidence anchor.

| Investigation | Example query and kind | Research outcome |
| --- | --- | --- |
| Scientific practice | `normal science` · `concept` | Conceptual reconstruction |
| Scientific commitments | `disciplinary matrix` · `concept` | Concept and source comparison |
| Incommensurability | `incommensurability` · `entry` | Philosophical argument analysis |
| Bibliographic genealogy | `essential tension` · `bibliography` | Edition-aware bibliography |
| Kuhn and Popper | `Popper` · `entry` | Comparative philosophy memo |
| Theory choice | `theory choice` · `publication` | Annotated scholarly reading list |
| Scientific revolutions | `cosmic microwave` · `atlas` | Historical evidence analysis |
| Philosophy of medicine | `medicine` · `entry` | Interdisciplinary analysis |

The following examples use real record IDs and values returned by the tested local HTTP service, not invented conversations or sample papers.

### A · Distinguish the original essay from the collected work

**Question:** When citing *The Essential Tension*, which publication is being referenced?

**Prompt for ChatGPT or Claude:**

> Retrieve the original essay, the collected essay and the book records for The Essential Tension from the Foundation MCP. Prepare a chronological table distinguishing publication type, year, venue and bibliographic evidence. Explain why the two 1977 records must not be counted as two independent original essays.

**Observed catalogue results**

| Year | Type | Title / context | Record ID |
| ---: | --- | --- | --- |
| 1959 | Original essay | The Essential Tension: Tradition and Innovation in Scientific Research — University of Utah research conference | `kuhn-039` |
| 1977 | Book | The Essential Tension: Selected Studies in Scientific Tradition and Change — University of Chicago Press | `kuhn-006` |
| 1977 | Collected essay | The Essential Tension: Tradition and Innovation in Scientific Research — chapter 9 of the collected volume | `kuhn-018` |

The full identifiers begin with `tkf://public/bibliography/`. All three were located by search and fetched successfully. Verify the edition and page range against the primary publication before quoting.

[Open the Foundation bibliography →](https://thomaskuhnfoundation.org/reference/bibliography)

### B · Trace a philosophical interpretation to contemporary scholarship

**Question:** How does a later scholar reconstruct Kuhnian rationality?

```json
{"query":"theory choice","kind":"publication","limit":50}
```

The executable example paginates the search and fetches `tkf://public/publication/thomas-kuhns-theory-of-rationality` when returned.

| Observed field | Retrieved value |
| --- | --- |
| Title | Thomas Kuhn’s theory of rationality |
| Author | Pirozelli P. |
| Year | 2019 |
| Venue | Manuscrito |
| DOI | [10.1590/0100-6045.2019.V42N3.PP](https://doi.org/10.1590/0100-6045.2019.V42N3.PP) |

Ask the assistant to analyse the catalogue's contribution description, then distinguish the author's interpretation from Kuhn's primary text. Retrieving metadata is not equivalent to reading the full article.

### C · Investigate a historical case of scientific change

```json
{"query":"cosmic microwave","kind":"atlas","limit":10}
```

Fetch `tkf://public/atlas/TKF-SRA-001` after locating it in the results.

**Observed case fields**

```json
{
  "title": "Cosmic microwave background",
  "publicationYear": 1965,
  "recognitionYear": 1978,
  "intervalYears": 13
}
```

The interval is the difference between the selected publication and recognition years. The source record links to the [original publication](https://doi.org/10.1086/148307) and [Nobel recognition evidence](https://www.nobelprize.org/prizes/lists/all-nobel-prizes-in-physics/all/). It is not a universal discovery lag or a predictor of future scientific revolutions.

[Open the Scientific Revolution Atlas →](https://thomaskuhnfoundation.org/reference/scientific-revolution-atlas)

## 05 · Run the verified Python examples

[![Python · Standard library only](https://img.shields.io/badge/Python_3-Standard_library_only-3776AB?style=flat-square&logo=python&logoColor=white)](examples/research_examples.py)

No package installation is required. The published script uses Python's standard library, negotiates the legacy MCP protocol, discovers tools, locates each expected example by search, fetches the corresponding record and obtains the dataset distribution list. It reports failures instead of fabricating results.

From your own computer:

```bash
git clone https://github.com/Thomas-Kuhn-Foundation/MCP.git
cd MCP
python examples/research_examples.py > research-evidence.json
```

The default endpoint is the public HTTPS service. For an authorised local test service use the optional `--endpoint` argument. No server code is included here, and local execution is not needed when using ChatGPT or Claude.

<details>
<summary><strong>Ten search/fetch pairs exercised successfully in the local HTTP test</strong></summary>

| Search | Kind | Fetched identifier suffix |
| --- | --- | --- |
| normal science | concept | normal-science |
| disciplinary matrix | concept | disciplinary-matrix |
| incommensurability | entry | incommensurability |
| Popper | entry | kuhn-and-popper |
| essential tension | bibliography | kuhn-039 |
| essential tension | bibliography | kuhn-006 |
| essential tension | bibliography | kuhn-018 |
| theory choice | publication | thomas-kuhns-theory-of-rationality |
| cosmic microwave | atlas | TKF-SRA-001 |
| medicine | entry | kuhn-in-medicine |

Each ID is namespaced as `tkf://public/{kind}/{id}`. All ten returned non-empty fetched records. Dataset discovery returned four distributions.

</details>

[View the executable source →](examples/research_examples.py) · [Developer examples →](examples/README.md)

## 06 · Direct HTTP: verified cURL and jq walkthrough

For reproducible retrieval without an AI assistant, use the following Bash commands. They require cURL and jq. The sequence was executed successfully against the local PHP service with the endpoint changed to the local test address. The public endpoint in the commands below is the deployment URL, not a claim of a completed live test.

**1. Configure the transport and initialise the connection.**

```bash
MCP_URL=https://thomaskuhnfoundation.org/mcp

rpc() {
  curl --fail-with-body --silent --show-error "$MCP_URL" \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -H 'MCP-Protocol-Version: 2025-11-25' \
    --data "$1"
}

rpc '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"tkf-readme","version":"1.0"}}}' \
  | jq -e '.result.protocolVersion == "2025-11-25"'

rpc '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

The tested initialisation returned HTTP 200 and selected protocol 2025-11-25; the notification returned HTTP 202 with no body. Continue only if that version was selected. Use the Python client for automatic handling of the negotiated version.

**2. Search for the normal science concept.**

```bash
rpc '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search","arguments":{"query":"normal science","kind":"concept","limit":10}}}' \
  | jq -e '.result.content[0].text | fromjson | .results[] | select(.id == "tkf://public/concept/normal-science")'
```

Actual selected result from local HTTP execution:

```json
{
  "id": "tkf://public/concept/normal-science",
  "title": "Normal science",
  "url": "https://thomaskuhnfoundation.org/reference#concept-normal-science",
  "kind": "concept"
}
```

**3. Fetch the identified concept and its provenance.**

```bash
rpc '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"fetch","arguments":{"id":"tkf://public/concept/normal-science"}}}' \
  | jq -e '.result.content[0].text | fromjson | .text | fromjson | {name, definition, sources}'
```

The returned definition was:

> Research within an established tradition through solution of problems recognised within it.

This is the **Foundation's editorial definition**, not a quotation from Kuhn. The two returned bibliographic sources were:

- Kuhn, T. S. (1962; fourth edition 2012). [The Structure of Scientific Revolutions](https://press.uchicago.edu/ucp/books/book/chicago/S/bo13179781). University of Chicago Press.
- Kuhn, T. S. (1977). [The Essential Tension](https://press.uchicago.edu/ucp/books/book/chicago/E/bo5970650.html). University of Chicago Press.

Notice the two `fromjson` operations in the fetch pipeline: the outer MCP text content is JSON, and the record's own text is a JSON-encoded catalogue object. This is important when writing clients.

**4. Discover the current public data.**

```bash
rpc '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"public_datasets","arguments":{}}}' \
  | jq -e '.result.content[0].text | fromjson | {release, downloads, graph}'
```

Always use the returned distribution URLs and release identifier, rather than guessing the current filenames.

## 07 · Public data

The public semantic graph is accessible without an MCP client. Use the downloadable datasets for structured bibliographic and historical research; use the graph for machine-readable relationships and provenance.

| Resource | Representation | Access |
| --- | --- | --- |
| MCP guide | HTML | [Read the guide](https://thomaskuhnfoundation.org/mcp-guide) |
| Bibliography | Versioned CSV and JSON | [Collection](https://thomaskuhnfoundation.org/reference/bibliography) |
| Scientific Revolution Atlas | Versioned CSV and JSON | [Collection](https://thomaskuhnfoundation.org/reference/scientific-revolution-atlas) |
| Semantic graph | JSON-LD | [View JSON-LD](https://thomaskuhnfoundation.org/knowledge-graph.jsonld) |
| Semantic graph | RDF/Turtle | [View Turtle](https://thomaskuhnfoundation.org/knowledge-graph.ttl) |
| Resource directory | Text | [llms.txt](https://thomaskuhnfoundation.org/llms.txt) |
| Consolidated reviewed text | Text | [llms-full.txt](https://thomaskuhnfoundation.org/llms-full.txt) |
| Server metadata | JSON | [Manifest](https://thomaskuhnfoundation.org/mcp/server.json) |

The local verification returned dataset release `2026.11.28-r2`, four downloadable distributions and two semantic graph URLs. Discover the current release dynamically. The manifest is not proof of official Registry publication.

## 08 · Research integrity

> [!IMPORTANT]
> Cite the evidence, not just the assistant. A curated catalogue description is not a substitute for the original article or edition.

For every research result, retain the following evidence:

| Evidence layer | Citation practice |
| --- | --- |
| Foundation concept or entry | Canonical record URL and access date |
| Kuhn's primary work | Exact consulted edition; chapter or page only when verified |
| Secondary publication | Author, title, year, venue and DOI/publisher URL |
| Historical atlas | Original-publication and recognition sources, dating caveats |
| AI synthesis | Label interpretation and uncertainty; do not attribute it to the Foundation |

A useful research appendix records the queries, kinds, returned IDs, records actually fetched, access date, server version and dataset release. Distinguish independent web research from Foundation retrieval. An empty search is not evidence that no relevant literature exists.

The service exposes reviewed public institutional and scholarly knowledge only. It does not provide proprietary scientific-engine information, confidential records, automated scientific classification, or application submission. Do not send unpublished manuscripts, personal information or credentials to a public connection.

[Read the full research integrity and citation guide →](docs/research-integrity.md)

## 09 · Verification record

[![Examples · 10/10 passed locally](https://img.shields.io/badge/Examples-10%2F10_passed_locally-237A57?style=flat-square)](examples/research_examples.py)
[![cURL + jq · Locally verified](https://img.shields.io/badge/cURL_%2B_jq-Locally_verified-237A57?style=flat-square)](#06--direct-http-verified-curl-and-jq-walkthrough)
[![Live clients · Not yet verified](https://img.shields.io/badge/Live_clients-Not_yet_verified-AB6241?style=flat-square)](docs/chatgpt.md)

| Verification | Evidence |
| --- | --- |
| Date | 29 November 2026 |
| Environment | Local PHP 8.4.24 / Apache 2.4.68 |
| Transport | HTTP POST to the local MCP endpoint; revision 2025-11-25 |
| Python example source | Published script, Git blob `c0a2bcda197aec0f32bd8eabe75ce0b1e02cfb7f` |
| Search/fetch cases | 10/10 returned expected IDs and non-empty content |
| Dataset discovery | 4 distributions and 2 graph URLs |
| cURL/jq walkthrough | Initialisation, notification, search, fetch and dataset discovery executed successfully |
| Latest deployed HTTPS service and AI-client connection | Not independently verified |

The tests use the locally available full earlier website catalogue, with the reviewed publication policy. They are not a fresh full-runtime test of the subsequent merged website release. The example identifiers were also checked against the current catalogue in the original documentation work. Result rankings, additional records and release identifiers can change. The badges describe recorded local results, not continuous-integration or uptime monitoring.

## 10 · Documentation and support

| Documentation | Purpose |
| --- | --- |
| [ChatGPT](docs/chatgpt.md) | Connect, retrieve and research |
| [Claude](docs/claude.md) | Configure a custom remote connector |
| [Research workflows](examples/research-workflows.md) | Seven detailed investigations and copy-ready prompts |
| [Interface](docs/interface.md) | Tools, parameters, resource discovery, errors and protocol |
| [Executable examples](examples/README.md) | Python and raw JSON-RPC examples |
| [Research integrity](docs/research-integrity.md) | Attribution, edition control and evidence limits |

If the connector fails, consult [troubleshooting](docs/interface.md#troubleshooting). Report documentation issues in the [public issue tracker](https://github.com/Thomas-Kuhn-Foundation/MCP/issues). Include the tool name, safe reproduction parameters, error and client version; do not include private data.

---

<div align="center">

**Thomas Kuhn Foundation**

[Website](https://thomaskuhnfoundation.org/) · [Reference Centre](https://thomaskuhnfoundation.org/reference) · [Privacy](https://thomaskuhnfoundation.org/privacy)

© Thomas Kuhn Foundation. Linked publications remain subject to their respective rights and access conditions.

</div>
