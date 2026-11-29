# Research workflows for ChatGPT and Claude

[Home](../README.md) · [Connect ChatGPT](../docs/chatgpt.md) · [Connect Claude](../docs/claude.md)

Each prompt is designed for a conversation with the Thomas Kuhn Foundation connection enabled. The tool sequences are reproducible starting points, not fabricated assistant transcripts. Actual ranking and the amount retrieved may differ. Use the precise records returned by the live server and record the retrieval date. The machine-readable [research examples](research_examples.py) exercise ten search/fetch pairs for the same themes.

## 1. Conceptual reconstruction: normal science and the disciplinary matrix

**Research question:** How does shared scientific practice organise problem solving without requiring an explicit universal rule?

**Prompt to paste into ChatGPT or Claude**

> Search the Foundation connector for the concepts normal science and disciplinary matrix, fetch both concept records, and retrieve the related Reference Centre entry on normal science. Explain how shared exemplars and commitments relate to problem solving. Distinguish the Foundation's summary from Kuhn's own arguments. Give a concise conceptual map, a source table and two questions for further reading. Cite only retrieved records or explicitly identified external sources.

**Retrieval plan:** search normal science / concept; search disciplinary matrix / concept; fetch matching IDs. Relevant records include `tkf://public/concept/normal-science` and `tkf://public/concept/disciplinary-matrix`.

**Evidence anchor:** [Normal science](https://thomaskuhnfoundation.org/reference#concept-normal-science) and [disciplinary matrix](https://thomaskuhnfoundation.org/reference#concept-disciplinary-matrix). A shared framework of scientific practice is not a claim that scientific activity is mere conformity.

## 2. Incommensurability: reconstruct an argument

**Prompt**

> Retrieve the Foundation entry on incommensurability. Identify its historical and later conceptual distinctions, and retrieve the associated concept if available. Build a three-column table of philosophical claim, textual or bibliographic support, and qualification. Explain whether incommensurability necessarily rules out communication. Mark any claim that requires checking a primary edition. Do not present the Foundation's editorial text as a direct quotation by Kuhn.

**Retrieval plan:** search incommensurability / entry; fetch `tkf://public/entry/incommensurability`; inspect its sections and sources; search the corresponding concept.

**Evidence anchor:** [Incommensurability in Kuhn's philosophy](https://thomaskuhnfoundation.org/reference/incommensurability), including links to Kuhn's books and the Stanford Encyclopedia of Philosophy. The published concept distinguishes difficulty of comparison from impossibility of communication.

## 3. Bibliographic genealogy: The Essential Tension

**Prompt**

> Search the Foundation bibliography for Essential Tension. Retrieve the original essay, collected essay and book records individually. Construct a chronological bibliographic table identifying title, year, publication type, venue and evidence link. Explain why the two 1977 entries are not two independent original publications. Flag the edition or chapter details that must be checked before quoting.

**Retrieval plan:** search essential tension / bibliography; paginate as needed, then fetch these three records.

| Record | Catalogue year | Type |
| --- | ---: | --- |
| `tkf://public/bibliography/kuhn-039` | 1959 | Original essay |
| `tkf://public/bibliography/kuhn-018` | 1977 | Collected essay |
| `tkf://public/bibliography/kuhn-006` | 1977 | Book |

The titles and dates above were verified in the catalogue. Use the returned evidence for venue and edition information. [Foundation bibliography](https://thomaskuhnfoundation.org/reference/bibliography).

## 4. Kuhn versus Popper: compare intellectual positions

**Prompt**

> Find and fetch the Foundation entry on Kuhn and Popper. Find the Popper thinker record and the primary work records or source citations referenced by the entry. Compare criticism, anomaly handling and the function of established scientific practice without treating either thinker as a caricature. Produce a short research memo with one evidence link per substantive claim and separate the primary works from secondary accounts. State where a comparison needs a direct reading of the original texts.

**Retrieval plan:** search Popper / entry and thinker; fetch `tkf://public/entry/kuhn-and-popper` and `tkf://public/thinker/person-popper` when returned.

**Evidence anchor:** [Thomas Kuhn versus Karl Popper](https://thomaskuhnfoundation.org/reference/kuhn-and-popper), which references the 1970 debate volume *Criticism and the Growth of Knowledge*, including Kuhn's contributions.

## 5. Contemporary scholarship: rationality and theory choice

**Prompt**

> Use the Foundation connector to find contemporary publication records for theory choice and scientific rationality. Fetch relevant records before synthesising. Include Pirozelli's Thomas Kuhn's theory of rationality if it appears. Build an annotated reading list with author, year, venue, external publication link, a paraphrase of the catalogue's contribution, and a question to verify by reading the original. Distinguish the interpretation of Kuhn from evidence about scientific communities. Make no claim of exhaustive coverage.

**Retrieval plan:** search theory choice / publication; fetch returned IDs including `tkf://public/publication/thomas-kuhns-theory-of-rationality`. Consult the [theory choice entry](https://thomaskuhnfoundation.org/reference/theory-choice) for context.

**Evidence anchor:** P. Pirozelli (2019), *Thomas Kuhn’s theory of rationality*, Manuscrito, [DOI](https://doi.org/10.1590/0100-6045.2019.V42N3.PP). The catalogue describes shared values and differing interpretations as relevant to rational choice. Verify the argument against the publication.

## 6. Scientific Revolution Atlas: a historically grounded case study

**Prompt**

> Search the Foundation atlas for cosmic microwave and fetch its case record. Identify the publication and recognition events, cite both evidence sources, and calculate the elapsed calendar years. Explain what the observational evidence contributed and what it did not establish by itself. Compare this case with two other atlas records only after retrieving them. Do not interpret the intervals as a prediction model or a universal time to acceptance.

**Retrieval plan:** search cosmic microwave / atlas; fetch `tkf://public/atlas/TKF-SRA-001`; call public_datasets for the current atlas downloads if a larger descriptive analysis is needed.

**Verified example:** the catalogue records 1965 as the publication year, 1978 as the recognition year, and 13 as the interval. This concerns evidence relevant to cosmological models, not the origin of the hot Big Bang hypothesis. [Atlas](https://thomaskuhnfoundation.org/reference/scientific-revolution-atlas). Preserve the selection and dating caveats.

## 7. Disciplinary application: philosophy of medicine

**Prompt**

> Retrieve the Foundation entry on Kuhnian philosophy in medicine and nursing. Extract its distinct examples and accompanying sources. Choose two contrasting epistemological questions and explain how Kuhnian ideas illuminate them, while identifying the limits of the analogy. Prepare a table of source, discipline, philosophical issue, evidence type and remaining research question. Do not provide clinical advice or assert that an observed change establishes a scientific revolution.

**Retrieval plan:** search medicine / entry; fetch `tkf://public/entry/kuhn-in-medicine`; search and retrieve relevant publication records using specific titles or short keywords.

**Evidence anchor:** [Kuhnian philosophy in medicine and nursing](https://thomaskuhnfoundation.org/reference/kuhn-in-medicine). The reference includes scholarly discussion of medical decision-making and competing explanations in cancer research.

## Adapt to the client

For ChatGPT, ask for a concise cited research brief or a reading matrix after explicitly selecting the plugin. For Claude, request an argument memo, a structured table or a seminar handout after enabling the connector. In either client, inspect actual retrieval activity; do not count a model's recollection as a tool call.

For a reproducibility appendix, add this sentence to any prompt:

> Append a compact evidence log listing the queries, kinds, fetched IDs, canonical links, retrieval date and limitations. Distinguish records actually fetched from those merely suggested. If retrieval fails, stop and report the failure.
