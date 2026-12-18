# References and their roles

For the response to editorial note 9, references appropriateness.

We checked every citation against the work it cites and the sentence that
carries it. Each reference either supports the statement that cites it or
names a dataset, method, tool or model that the study uses. None is cited for
padding. The check changed two citations, and the revision adds seven
references for the data, software, model and code that the study used.

Removed. Li et al. (2023), "A Survey of Graph Meets Large Language Model", was
cited in Section 1 for the claim that flat retrieval cannot represent the
relationships a compositional question has to traverse. The survey covers
large language models for graph learning and does not discuss retrieval. The
citation is removed, and the sentence rests on the argument of its paragraph.

Reworded. Section 1 said that model errors are "systematic rather than random"
and that the model states them "with the same confidence as a correct answer",
citing Huang et al. (2025). The survey describes hallucinations as plausible
and convincing, which makes them hard to detect. It makes neither of the other
two claims. The sentence now states what the survey reports.

Added. References 24 to 29 cite the two dataset releases, the graph database,
the sentence encoder, the agent library and the backbone model. Reference 33
cites the archive of this study's code and run records. The Guide for Authors
asks that data, software and models used in a study appear in the reference
list with persistent identifiers where they exist. The archive has a DOI. None
of the other six has one, so each gives its version or revision and its URL.

## The table

No. is the number in the revised paper and Suppl. the number in its
supplement. Cited in gives section numbers, with S for the supplement.

| No. | Suppl. | Reference | Cited in | Role |
| --- | --- | --- | --- | --- |
| 1 | – | Huang et al. (2025), survey of hallucination in large language models | 1 | States the problem. Model errors are plausible and hard to detect, and their three sources call for different interventions. |
| 2 | – | Lewis et al. (2020), retrieval-augmented generation | 1, 2.1 | Defines retrieval-augmented generation, the static approach that AGR is contrasted with. |
| 3 | 17 | Edge et al. (2024), GraphRAG | 1, 2.1, 5.3; S4.4 | Static retrieval over a graph. The Static GraphRAG baseline follows it. |
| 4 | 10 | Sun et al. (2024), Think-on-Graph | 1, 2.2, 2.4, Table 2, 4.1, 5.3; S2.3, S4.4 | The agentic baseline, reimplemented on the same environment. Source of the seeding protocol and of published results in Table 2. |
| 5 | – | Chen et al. (2024), Plan-on-Graph | 1, 2.2, 2.4, Table 2, 7.4 | Planning with reflection over a graph. Published results in Table 2 and the comparison with the state of the art. |
| 6 | 2 | Luo et al. (2024), Reasoning on Graphs | 1, 2.2, 2.4, Table 2, 3, 4.1, 7.4, Data availability; S1.3, S2.3 | Its public distribution supplies the questions and subgraphs. A fine-tuned system in Table 2, and the size of its training splits in 7.4. |
| 7 | 11 | Dhuliawala et al. (2024), Chain-of-Verification | 1, 2.3, 4.2; S3 | Self-checking after generation, the main contrast for verification inside the search loop. |
| 8 | 13 | Yih et al. (2016), WebQSP | 1, 5.2; S4.1 | One of the two benchmarks. |
| 9 | 14 | Talmor and Berant (2018), ComplexWebQuestions | 1, 5.2; S4.1 | The other benchmark. |
| 10 | 1 | Bollacker et al. (2008), Freebase | 1, 3; S1.1 | The knowledge graph under both benchmarks and the environment. |
| 11 | 16 | Karpukhin et al. (2020), dense passage retrieval | 2.1; S4.4 | Dense retrieval, which the Vector-RAG baseline applies to graph triples. |
| 12 | 7 | Reimers and Gurevych (2019), Sentence-BERT | 2.1, 3; S1.3, S4.4 | The sentence-encoder method behind the embedding model that links entities and pre-ranks relations. |
| 13 | – | Gutiérrez et al. (2024), HippoRAG | 2.1 | Static graph retrieval by a random walk from the query's entities. |
| 14 | – | Jiang et al. (2024), KG-Agent | 2.2, Table 2 | A tool-using agent with a fine-tuned model. Published results in Table 2. |
| 15 | – | Jiang et al. (2023), StructGPT | 2.2, Table 2 | Reads structured data through interfaces. Published results in Table 2. |
| 16 | 5 | Xu et al. (2024), Generate-on-Graph | 2.2, Table 2, 7.4; S1.3 | Admits model-generated triples, where AGR admits graph triples alone. Published results in Table 2. Its case study supports the claim about mediator nodes in S1.3. |
| 17 | – | Luo et al. (2025), KBQA-o1 | 2.2, Table 2 | Tree search over an agent, the closest search design. Its ablation is quoted in 2.2 and its results are in Table 2. |
| 18 | 9 | Yao et al. (2023), ReAct | 2.2, 4; S2.1 | The model-driven agent loop that AGR's controlled loop departs from. |
| 19 | – | Pearl (1984), Heuristics | 2.2 | Names AGR's search family, guided best-first search with a bounded beam and backtracking. |
| 20 | – | Gu et al. (2021), GrailQA | 2.2 | The benchmark of the KBQA-o1 ablation quoted in 2.2. |
| 21 | – | Huang et al. (2024), large language models cannot self-correct reasoning yet | 2.3 | Models cannot reliably correct their own reasoning without outside feedback, the case for checking against the graph. |
| 22 | – | Shinn et al. (2023), Reflexion | 2.3 | Self-critique between attempts, contrasted with checks against the graph. |
| 23 | 12 | Min et al. (2023), FActScore | 2.3, 4.2; S3 | Decomposition into atomic facts checked against a source, the method closest to the verification layer. |
| 24 | 3 | Luo (2023), RoG-webqsp dataset, revision c063253 | 3, Data availability; S1.3 | New. The WebQSP release of the distribution that the study uses. |
| 25 | 4 | Luo (2023), RoG-cwq dataset, revision b0f6275 | 3, Data availability; S1.3 | New. The CWQ release of the distribution that the study uses. |
| 26 | 6 | Neo4j, Inc. (2026), Neo4j Community Edition 5.26.28 | 3; S1.3 | New. The graph database that stores and serves the environment. |
| 27 | 8 | Sentence Transformers (2021), all-MiniLM-L6-v2, revision 1110a24 | 3; S1.3 | New. The embedding model. |
| 28 | – | LangChain (2026), LangGraph 1.2.9 | 4 | New. The library the state machine is built with. |
| 29 | 15 | OpenAI (2026), GPT-5.4 mini, snapshot gpt-5.4-mini-2026-03-17 | 5.3; S4.3 | New. The backbone model that every system shares. |
| 30 | 18 | Cohen (1960), coefficient of agreement | 5.4; S4.5 | Cohen's κ, the agreement statistic for the gold labels. |
| 31 | 20 | Efron (1979), bootstrap methods | 5.4; S4.5 | The percentile bootstrap behind every confidence interval. |
| 32 | 21 | McNemar (1947), correlated proportions | 5.4; S4.5 | McNemar's test for paired comparisons. |
| 33 | – | Khan and Sharmin (2026), Agentic Graph Reasoning code and run records, version 1.0.0, Zenodo | Data availability | New. The archive of the code, prompts, run records and analysis scripts, with DOI 10.5281/zenodo.24015660. |
| – | 19 | Landis and Koch (1977), observer agreement | S4.5 | The scale on which κ = 0.6995 reads as substantial agreement. |
