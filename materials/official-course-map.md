# Course map - learn-graph-analytics-with-phoebe (Graph & Network Analytics)

Internal. Never link from a page. Facts read 18 December 2026 (full quotes and URLs: `sources-raw.md`).
Re-verify NetworkX version notes before delivery: NetworkX moves quickly (3.7 added native Leiden).

## 1. Sessions

| # | File | Title | Level | Widget mode | Output (the document) |
|---|---|---|---|---|---|
| 1 | a1-when-the-answer-is-in-the-links.html | When the answer is in the links | 1 | none | A list of relationship questions, each with the graph to draw |
| 2 | a2-build-the-graph-from-tables.html | Build the graph from tables | 2 | links | A link table, and which links to trust or drop |
| 3 | a3-four-ways-to-be-important.html | Four ways to be important | 2 | rank | A centrality card: what each score means here, when it misleads |
| 4 | a4-find-the-rings.html | Find the rings | 3 | full (main) | A ring-hunt design with its numbers |
| 5 | a5-predict-the-next-link.html | Predict the next link, feed the model | 3 | none (computed tables) | A feature list with a leakage check |
| 6 | a6-one-investigation.html | One investigation, end to end | 3 | queue | A case file for the fraud team |

Audience: data analysts and data scientists. Light code. Starter: Python + NetworkX on CSV files.

## 2. Seams (link once each, absolute URL, do not reteach)

- Graph databases, Cypher, SPARQL, modelling entities, GraphRAG: Knowledge Graphs https://phoebefu6.github.io/learn-knowledge-graphs-with-phoebe/ (its session 5 gives a short tour of paths, centrality and communities; here we go deep on analysis)
- General anomaly scoring (isolation forest etc.): Anomaly Detection https://phoebefu6.github.io/learn-anomaly-detection-with-phoebe/
- General feature work and leakage in features: Feature Engineering https://phoebefu6.github.io/learn-feature-engineering-with-phoebe/
- Neural nets (graph neural networks are only named): Deep Learning https://phoebefu6.github.io/learn-deep-learning-with-phoebe/
- Python and pandas basics: Python Data Analysis https://phoebefu6.github.io/learn-python-data-analysis-with-phoebe/
- Who decides, managing up (network bench there): Stakeholder Management https://phoebefu6.github.io/learn-stakeholder-management-with-phoebe/

## 3. The case: Quillwork (constructed) and every result

Quillwork is a constructed second-hand marketplace. 400 seller accounts. 36 belong to six fraud rings (base rate 9%: 36 of 400).
Things an account uses: device, phone, payout account (the bank account money is paid to). Two accounts are linked when they share one.

Honest sharing (the traps):
- 40 households share a device (2 or 3 accounts); some couples share a joint payout account (14 households), some a phone.
- The library computer: 22 honest accounts on one device.
- A market stall: 6 honest accounts share one shop phone.
- A selling agency: 5 honest accounts pay out to one business account.

The six rings (6 accounts each):
- Rings 1 and 2: one organiser. Each shares a payout account and two devices; one account of ring 2 also uses a ring 1 device.
- Ring 3: careful, shares only a payout account.
- Ring 4: mule accounts on one device; one mule also used the library computer.
- Ring 5: one phone and one payout account.
- Ring 6: a chain: each member shares a device with the next; the first three share a payout account; the last also used the library computer.

Rules of the exercise: groups bigger than 15 accounts count as public places (library) and score 0. Ties are broken by a fixed shuffle. The fraud team checks a queue of 20, 40 or 60 accounts. The bar: recall at least 75% (catch 3 in 4 fraud accounts) and precision at least 60% (6 in 10 of the queue are fraud).
105 designs = 7 link choices by 5 methods by 3 queues. **8 pass.** Checked: JS = Python on all 105 (compare_rings.py), and the NetworkX starter (3.1, seed 1) gives the same precision and recall on the 75 designs tested.

Mode links (connected group, queue 40), precision / recall:
device 30% / 33%; phone 15% / 17%; payout 68% / 75%; device+phone 40% / 44%; device+payout 60% / 67%; phone+payout 68% / 75%; all three 60% / 67%.

Mode rank (device+payout, queue 40): degree 45% / 50%; PageRank 23% / 25%; betweenness 25% / 28%. (Louvain on the same: 85% / 94%.)

Mode queue (device+payout, Louvain): queue 20: 100% / 56% (20 of 36); queue 40: 85% / 94% (34 of 36); queue 60: 57% / 94%.
A queue of 20 can never pass (at most 20 of 36 = 56%). A queue of 60 can never pass (at most 36 of 60 = 60%, and the best has 34).

The 8 passing designs (all queue 40):
- payout only with degree, connected group or Louvain: 68% / 75% (27 caught; misses ring 4 and half of ring 6)
- phone+payout with degree, connected group or Louvain: 68% / 75%
- device+payout with Louvain: 85% / 94% (34 caught) - the best
- all three links with Louvain: 75% / 83% (30 caught)
PageRank and betweenness never pass. Device links alone never pass (the library computer and households). Connected groups with device links lose rings 4 and 6 into the library group (34 accounts, over the cap); Louvain splits them out.

Default of mode full (all three links, degree, queue 20): 10% / 6%. Starter Louvain seeds 1, 2, 3 all give 85% / 94% on device+payout.

Session 5 numbers (device+payout graph, from ring_model.lesson5):
- The graph has 430 links among 400 accounts; 79,800 possible pairs. Hide one link in ten (54) and rank the 79,424 unlinked pairs by Adamic-Adar: 49 of the top 54 are the hidden links (91%). A random guess would be right 0.068% of the time. Only 163 unlinked pairs score above zero. Reason: shared things make tight groups, so a missing link inside a group is easy to guess. A new account with no links yet scores zero with every account.
- Rule "flag an account linked to a known fraud account". Test split by account (2 in 3 labels known, random): 11 of 12 fraud accounts in the test caught (92%), 19 flagged, precision 58%. Test split by ring (rings 3 and 4 brand new, never labelled): 0 of the 12 new-ring accounts caught. The random split measured how well we find accounts next to fraud we already know, not new rings.

## 4. Quotable facts (verbatim; all read 18 Dec 2026; tier A = primary)

NetworkX 3.7 (stable; released 2026-09-21 on PyPI):
- pagerank: "Damping parameter for PageRank, default=0.85." / "The eigenvector calculation is done by the power iteration method and has no guarantee of convergence."
- betweenness_centrality: "Betweenness centrality of a node v is the sum of the fraction of all-pairs shortest paths that pass through v." / "If k is not None, use k sampled nodes as sources for the considered paths." / "Weights are used to calculate weighted shortest paths, so they are interpreted as distances."
- closeness_centrality: "the reciprocal of the average shortest path distance to u over all n-1 reachable nodes."
- degree_centrality: "The degree centrality for a node v is the fraction of nodes it is connected to."
- louvain_communities: "It is a heuristic algorithm based on modularity optimization." / "Higher resolution produces smaller communities. Low resolution produces larger communities." / "The order in which the nodes are considered can affect the final output. In the algorithm the ordering happens using a random shuffle."
- leiden_communities (native since 3.7; backend-only in 3.5 and 3.6; default metric CPM, not modularity): "Leiden ensures that the communities are well connected whereas Louvain does not."
- bipartite projection: "They retain their attributes and are connected in G if they have a common neighbor in B." / weighted: "with weights representing the number of shared neighbors"
Brin & Page 1998: "We usually set d to 0.85." (archived copy of the Stanford page)
Brandes 2001: "run in O(nm) and O(nm + n2 log n) time on unweighted and weighted networks, respectively" (n2 = n squared)
Freeman 1977: Sociometry 40(1), from 35, "A Set of Measures of Centrality Based on Betweenness" (facts only, no quote)
Blondel et al. 2008 (Louvain): "Our method is a heuristic method that is based on modularity optimization." / "identifying communities in a 118 million nodes network took only 152 minutes"
Traag, Waltman, van Eck 2019 (Leiden): "the Louvain algorithm may yield arbitrarily badly connected communities." / "we observe that up to 25% of the communities are badly connected and up to 16% are disconnected."
Fortunato & Barthelemy 2007 (PNAS): "modularity optimization may fail to identify modules smaller than a scale which depends on the total size of the network and on the degree of interconnectedness of the modules"
Peel, Larremore, Clauset 2017: "metadata are not the same as ground truth, and that treating them as such induces severe theoretical and practical problems." / "there can be no algorithm that is optimal for all possible community detection tasks."
Liben-Nowell & Kleinberg (2004 preprint, 2007 journal): "There is no single clear winner among the techniques" / "Some of the very simple measures also perform surprisingly well, including common neighbors and the Adamic/Adar measure."
Yang, Lichtenwalter, Chawla 2015: "extreme class imbalance" / "in longitudinal networks, randomly sampling edges for testing from a single data set in a supervised approach reflects prediction performance with respect to a random process" / "Precision and precision-recall curves offer baseline performance calibrated to the class balance ratio, and this can present a soberer view of performance."
Saito & Rehmsmeier 2015 (title): "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets"
Pourhabibi et al. 2020 (survey, abstract via OpenAlex): "Graph-based anomaly detection (GBAD) approaches are among the most popular techniques used to analyze connectivity patterns in communication networks and identify suspicious behaviors."
Liu et al. 2018, GEM (Ant Financial lab, peer-reviewed; the authors run the payment platform): "two fundamental weaknesses of attackers, i.e. device aggregation and activity aggregation." / caveat: "It is quite common that normal accounts share the same IP address with malicious accounts due to the noisy data, or the IP address comes from a common proxy."
Zachary 1977 karate club: "Zachary observed 34 members of a karate club over a period of two years." (Girvan & Newman). The club split in two.

## 5. CONTESTED (show both sides, say who has an interest)
- Louvain or Leiden: Leiden's authors (who built it) show Louvain can give badly connected or disconnected groups; Louvain stays the most used and fastest; in Quillwork both find the same rings. NetworkX now ships both.
- Communities as truth: Peel et al.: a label (such as "known fraud ring") is not ground truth, and no algorithm is best for all tasks. Practice: fraud teams use communities as leads for people to check.
- Which link prediction score: Liben-Nowell & Kleinberg: no clear winner, simple ones do well; Yang et al.: most published evaluations are flawed (random splits, ROC under imbalance).
- Shared devices as evidence: Liu et al. (a payment platform's own lab) find device aggregation a key weakness of attackers, and also warn that shared IPs and proxies link honest accounts. Quillwork's library computer is the same trap.

## 6. Not covered
Graph neural networks and embeddings (named only), temporal and dynamic graphs beyond session 5's split, graph databases and queries, large-scale tools (Spark GraphFrames, graph databases' built-in algorithms), directed and weighted centrality in depth.

## 7. Session 1 numbers (ring_model, all three kinds of link)
- 159 of 400 accounts share at least one thing with another account; all 36 fraud accounts are among them, and so are 123 honest ones. 445 links in all.
- Naive rule "share a device with 5 or more other accounts": 30 accounts flagged, 8 of them fraud (27%, three times the base rate), 22 honest, most of them library users.

## 8. Session 4 numbers (device+payout links)
- Connected groups: the library, ring 4 and ring 6 form ONE connected group of 34 accounts (22 + 6 + 6), over the cap of 15, so all score 0. Rings 1 and 2 form one group of 12 (the shared organiser device).
- Louvain on the same graph: a library community of 24 (the 22 library users, plus the ring 4 mule and the ring 6 member who used the library computer), ring 4 as a community of 5, ring 6 as a community of 5. Rings 1 and 2 stay together as 12. NetworkX louvain_communities with seeds 0, 1 and 2 gives the same sizes.
- Connected group, queue 40: 60% / 67% (24 caught: rings 1, 2, 3, 5).
