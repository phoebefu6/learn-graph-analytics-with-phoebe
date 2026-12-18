# Sources (raw) - learn-graph-analytics-with-phoebe

All pages read on 2026-12-18 by fetching them directly (curl / WebFetch). Quotes are copied verbatim from the fetched text.
For PDFs the text came from pypdf extraction; ligatures (fi, ff) are written out as plain letters, nothing else changed.
"COULD NOT VERIFY" means the page could not be read; nothing under that label is quoted from memory.

---

## 1. NetworkX documentation

**Current stable version: NetworkX 3.7.** Every page below has the title "... NetworkX 3.7 documentation". PyPI's JSON API (https://pypi.org/pypi/networkx/json) gives 3.7 as the latest version, uploaded 2026-09-21.
Note: this Mac has NetworkX 3.1 installed locally. 3.1 has no `leiden_communities` (see 1h).

### 1a. pagerank
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_analysis.pagerank_alg.pagerank.html
- Read: 2026-12-18
- Signature: `pagerank(G, alpha=0.85, personalization=None, max_iter=100, tol=1e-06, nstart=None, weight='weight', dangling=None)`
- Quotes:
  - "PageRank computes a ranking of the nodes in the graph G based on the structure of the incoming links."
  - "Damping parameter for PageRank, default=0.85."
  - "Undirected graphs will be converted to a directed graph with two directed edges for each undirected edge."
  - "The eigenvector calculation is done by the power iteration method and has no guarantee of convergence."
- Summary: Ranks nodes by incoming-link structure (random-surfer model). alpha defaults to 0.85. Undirected input is silently converted to a directed graph.

### 1b. betweenness_centrality
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html
- Read: 2026-12-18
- Signature: `betweenness_centrality(G, k=None, normalized=True, weight=None, endpoints=False, seed=None)`
- Quotes:
  - "Betweenness centrality of a node v is the sum of the fraction of all-pairs shortest paths that pass through v."
  - "If k is not None, use k sampled nodes as sources for the considered paths."
  - "The resulting sampled counts are then inflated to approximate betweenness."
  - "If True, the betweenness values are rescaled by dividing by the number of possible (s, t)-pairs in the graph."
  - "Weights are used to calculate weighted shortest paths, so they are interpreted as distances."
  - "The algorithm is from Ulrik Brandes [1]."
  - The reference reads: "Ulrik Brandes: A Faster Algorithm for Betweenness Centrality. Journal of Mathematical Sociology 25(2):163-177, 2001."
  - Freeman is cited as: "Linton C. Freeman: A set of measures of centrality based on betweenness. Sociometry 40: 35-41, 1977"
- Summary: Uses Brandes' algorithm. `k` samples pivot nodes to approximate the score. `seed` only matters when k is set. Edge weights are treated as distances, not strengths. The page does NOT state a time complexity.

### 1c. closeness_centrality
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.closeness_centrality.html
- Read: 2026-12-18 (via WebFetch, so the quotes passed through its summariser)
- Signature: `closeness_centrality(G, u=None, distance=None, wf_improved=True, *, sp=None)`
- Quotes:
  - "the reciprocal of the average shortest path distance to u over all n-1 reachable nodes."
  - "If True, scale by the fraction of nodes reachable." (wf_improved, the Wasserman and Faust variant)
- Summary: The inverse of average distance to reachable nodes. With the default wf_improved=True, nodes in small components are scaled down.

### 1d. degree_centrality
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.degree_centrality.html
- Read: 2026-12-18 (via WebFetch)
- Signature: `degree_centrality(G)`
- Quotes:
  - "The degree centrality for a node v is the fraction of nodes it is connected to."
  - "The degree centrality values are normalized by dividing by the maximum possible degree"
- Summary: Degree divided by n-1. The page notes that multigraphs and self-loops can push values above 1.

### 1e. connected_components
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.connected_components.html
- Read: 2026-12-18 (via WebFetch)
- Signature: `connected_components(G)`
- Quotes:
  - "A set of nodes in one connected component of the graph."
  - "This function is for undirected graphs only."
- Summary: A generator of node sets. A directed graph raises NetworkXNotImplemented, so use the weakly or strongly connected variants instead.

### 1f. louvain_communities
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html
- Read: 2026-12-18
- Signature: `louvain_communities(G, weight='weight', resolution=1, threshold=1e-07, max_level=None, seed=None)`
- Quotes:
  - "It is a heuristic algorithm based on modularity optimization."
  - "Higher resolution produces smaller communities. Low resolution produces larger communities."
  - "If resolution is less than 1, the algorithm favors larger communities. Greater than 1 favors smaller communities"
  - "The order in which the nodes are considered can affect the final output. In the algorithm the ordering happens using a random shuffle."
  - seed: "Indicator of random number generation state."
- Summary: A greedy modularity heuristic. Node order is randomly shuffled, so results can differ between runs unless `seed` is fixed. `resolution` sets community size. The page cites Blondel et al. 2008, Traag et al. 2019 and Dugue & Perez (the directed case).

### 1g. leiden_communities (exists natively in 3.7)
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.leiden.leiden_communities.html
- Read: 2026-12-18
- Signature: `leiden_communities(G, *, weight='weight', resolution=1.0, max_level=None, seed=None, metric='cpm', theta=0.01)`
- Quotes:
  - "The metric can be modularity or Constant Potts Model (CPM). Leiden ensures that the communities are well connected whereas Louvain does not."
  - "With a lower resolution, larger communities are produced."
  - Notes: "The order in which the nodes are considered can affect the final output."
- Summary: In 3.7 this is a native implementation, and the page names no backend requirement. **The default metric is 'cpm', not modularity**, so `resolution=1.0` here does not mean the same thing as Louvain's `resolution=1`. cugraph is listed as an optional GPU backend.
- Version history (release notes, read 2026-12-18):
  - https://networkx.org/documentation/stable/release/release_3.5.html : "Add Leiden as a backend-only algorithm (#7743)."
  - https://networkx.org/documentation/stable/release/release_3.7.html : "Leiden based community detection algorithms are now supported via leiden_communities and leiden_partitions."
  - In short: 3.5 and 3.6 needed a backend, 3.7 runs Leiden natively.

### 1h. adamic_adar_index
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_prediction.adamic_adar_index.html
- Read: 2026-12-18
- Signature: `adamic_adar_index(G, ebunch=None)`
- Quotes:
  - "This index leads to zero-division for nodes only connected via self-loops."
  - "If ebunch is None then all nonexistent edges in the graph will be used."
  - Raises "NetworkXNotImplemented If G is a DiGraph, a Multigraph or a MultiDiGraph."
- Summary: Sums 1/log(degree) over shared neighbours, so rare shared neighbours count more. Works on undirected simple graphs only. The page cites Liben-Nowell & Kleinberg (the 2004 version).

### 1i. jaccard_coefficient
- URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.link_prediction.jaccard_coefficient.html
- Read: 2026-12-18
- Signature: `jaccard_coefficient(G, ebunch=None)`
- Quotes:
  - "Compute the Jaccard coefficient of all node pairs in ebunch."
  - "An iterator of 3-tuples in the form (u, v, p) where (u, v) is a pair of nodes and p is their Jaccard coefficient."
- Summary: Shared neighbours divided by the union of neighbours. Undirected simple graphs only.

### 1j. common_neighbors
- URL: https://networkx.org/documentation/stable/reference/generated/networkx.classes.function.common_neighbors.html
- Read: 2026-12-18
- Signature: `common_neighbors(G, u, v)`
- Quotes:
  - "Returns the common neighbors of two nodes in a graph."
  - "Set of common neighbors of u and v in the graph."
- Summary: Returns the set of shared neighbours for one pair. It lives in `networkx.classes.function`, not in `link_prediction`. The link_prediction module only has the related `common_neighbor_centrality` (CCPA, alpha=0.8).
- Note: the URL under `reference/algorithms/generated/` returns 404. Use the `reference/generated/` path above.

### 1k. bipartite projection
- projected_graph URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.bipartite.projection.projected_graph.html
- weighted_projected_graph URL: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.bipartite.projection.weighted_projected_graph.html
- Read: 2026-12-18
- Signatures: `projected_graph(B, nodes, multigraph=False)`, `weighted_projected_graph(B, nodes, ratio=False)`
- Quotes:
  - "They retain their attributes and are connected in G if they have a common neighbor in B."
  - "No attempt is made to verify that the input graph B is bipartite."
  - weighted: "with weights representing the number of shared neighbors or the ratio between actual shared neighbors and possible shared neighbors if ratio is True"
- Summary: Turns an account-device (two-mode) graph into an account-account graph. The weighted version records how many devices each pair shares. Neither function checks that the input is really bipartite.

---

## 2. Brin & Page 1998 - damping factor 0.85
- URL read: https://web.archive.org/web/20241230011014/http://infolab.stanford.edu/~backrub/google.html (Wayback copy of the canonical Stanford page)
- Cross-check: https://snap.stanford.edu/class/cs224w-readings/Brin98Anatomy.pdf (scan of the journal version, Computer Networks and ISDN Systems 30 (1998) 107-117)
- Read: 2026-12-18
- Quotes:
  - "The parameter d is a damping factor which can be set between 0 and 1. We usually set d to 0.85."
  - "We assume there is a "random surfer" who is given a Web page at random and keeps clicking on links, never hitting "back" but eventually gets bored" (from the scanned PDF; its OCR adds small typos)
  - "the d damping factor is the probability at each page the "random surfer" will get bored and request another random page." (scanned PDF)
- Summary: The source of the 0.85 default. d is the chance the surfer keeps following links rather than jumping to a random page.
- COULD NOT VERIFY directly: http://infolab.stanford.edu/~backrub/google.html (connection refused on ports 80 and 443). Page et al. 1999 tech report http://ilpubs.stanford.edu:8090/422/1/1999-66.pdf (returned HTTP 500).

## 3. Freeman 1977 and Brandes 2001

### Freeman 1977
- URL: https://api.crossref.org/works/10.2307/3033543 (publisher page https://www.jstor.org/stable/3033543)
- Read: 2026-12-18
- Facts from Crossref: title "A Set of Measures of Centrality Based on Betweenness"; author Linton C. Freeman; Sociometry vol. 40, issue 1, first page 35, published March 1977; DOI 10.2307/3033543.
- NetworkX cites the page range as 35-41.
- COULD NOT VERIFY the full text or the end page: JSTOR returned a JavaScript "Client Challenge" page.
- Summary: The original definition of betweenness centrality.

### Brandes 2001
- URL: https://kops.uni-konstanz.de/handle/123456789/5739 (University of Konstanz repository abstract). Metadata from https://api.crossref.org/works/10.1080/0022250X.2001.9990249
- Read: 2026-12-18
- Quotes:
  - "They require O(n + m) space and run in O(nm) and O(nm + n2 log n) time on unweighted and weighted networks, respectively" ("n2" is n squared, flattened in the HTML)
  - "Experimental evidence is provided that this substantially increases the range of networks for which centrality analysis is feasible."
- Facts (Crossref): Journal of Mathematical Sociology 25(2):163-177, June 2001.
- Summary: Exact betweenness costs O(nm) time on unweighted graphs, which is why NetworkX offers k-sampling for large graphs.
- The Taylor & Francis page (tandfonline) returned almost no content.

## 4. Blondel et al. 2008 (Louvain)
- URL: https://arxiv.org/abs/0803.0476 (abstract), the PDF https://arxiv.org/pdf/0803.0476, and Crossref https://api.crossref.org/works/10.1088/1742-5468/2008/10/P10008 (publisher abstract)
- Read: 2026-12-18
- Quotes:
  - "Our method is a heuristic method that is based on modularity optimization."
  - "It is shown to outperform all other known community detection method in terms of computation time." (arXiv wording; the published abstract says "methods")
  - From the PDF: "identifying communities in a 118 million nodes network took only 152 minutes"
- Facts: J. Stat. Mech. (2008) P10008. Authors Blondel, Guillaume, Lambiotte, Lefebvre.
- Summary: Louvain greedily maximises modularity. Its headline claim is speed, with a 118M-node web graph run in 152 minutes.

## 5. Traag, Waltman & van Eck 2019 (Leiden)
- URL: https://arxiv.org/abs/1810.08473. Publisher abstract via Crossref https://api.crossref.org/works/10.1038/s41598-019-41695-z (Scientific Reports 9, 5233, 2019)
- Read: 2026-12-18
- Quotes:
  - "the Louvain algorithm may yield arbitrarily badly connected communities. In the worst case, communities may even be disconnected, especially when running the algorithm iteratively."
  - "we observe that up to 25% of the communities are badly connected and up to 16% are disconnected."
  - "We prove that the Leiden algorithm yields communities that are guaranteed to be connected."
  - From the PDF: "This problem is different from the well-known issue of the resolution limit of modularity"
- Summary: Louvain can return communities that are not internally connected. Leiden fixes this and is also faster.

## 6. Fortunato & Barthelemy 2007 (resolution limit)
- URL: https://arxiv.org/abs/physics/0607100. Publisher abstract via Crossref https://api.crossref.org/works/10.1073/pnas.0605965104 (PNAS 104(1):36-41)
- Read: 2026-12-18
- Quotes:
  - PNAS: "modularity optimization may fail to identify modules smaller than a scale which depends on the total size of the network and on the degree of interconnectedness of the modules"
  - arXiv: "The probability that a module conceals well-defined substructures is the highest if the number of links internal to the module is of the order of \sqrt{2L} or smaller."
- Summary: Modularity cannot see communities below a size set by the whole graph (about sqrt(2L) internal links), so small fraud rings can be merged into bigger groups.

## 7. Peel, Larremore & Clauset 2017 (metadata is not ground truth)
- URL: https://arxiv.org/abs/1608.05878. Metadata via Crossref https://api.crossref.org/works/10.1126/sciadv.1602548 (Science Advances 3(5) e1602548, 2017)
- Read: 2026-12-18
- Quotes:
  - "Here, we show that metadata are not the same as ground truth, and that treating them as such induces severe theoretical and practical problems."
  - "we prove a general No Free Lunch theorem for community detection, which implies that there can be no algorithm that is optimal for all possible community detection tasks."
  - Publisher teaser (Crossref): "No ground truth, no free lunch, and the complex coupling of metadata with structure."
- Summary: A node label (such as "known fraudster") is not the true community structure, and no community algorithm is best for every task.

## 8. Liben-Nowell & Kleinberg 2007 (link prediction)
- URL: https://www.cs.cornell.edu/home/kleinber/link-pred.pdf (preprint dated January 8, 2004; this is the version NetworkX cites). Published version via Crossref https://api.crossref.org/works/10.1002/asi.20591 (JASIST 58(7):1019-1031, 2007)
- Read: 2026-12-18
- Quotes (from the 2004 preprint):
  - "we use as our baseline a random predictor which simply randomly selects pairs of authors who did not collaborate in the training interval."
  - "There is no single clear winner among the techniques"
  - "Some of the very simple measures also perform surprisingly well, including common neighbors and the Adamic/Adar measure."
  - "The Katz measure and its variants based on clustering and low-rank approximation perform consistently well"
  - "we could not beat random guessing by a factor of more than about seven." (STOC/FOCS data)
- Summary: Compares proximity scores (graph distance, common neighbours, Jaccard, Adamic/Adar, preferential attachment, Katz, hitting time, rooted PageRank, SimRank and others) on arXiv co-authorship networks against a random baseline. Adamic/Adar and common neighbours do surprisingly well, and Katz variants are the most consistent.

## 9. Yang, Lichtenwalter & Chawla 2015 (evaluating link prediction)
- URL: https://arxiv.org/abs/1505.04094 and the PDF https://arxiv.org/pdf/1505.04094. Metadata via Crossref https://api.crossref.org/works/10.1007/s10115-014-0789-0 (Knowledge and Information Systems 45(3):751-782; online 2014-10-09)
- Read: 2026-12-18
- Quotes:
  - "We also recommend the use of precision-recall threshold curves and associated areas in lieu of receiver operating characteristic curves due to complications that arise from extreme imbalance"
  - "a primary reason link prediction is such a challenging domain within which to evaluate and interpret performance, is extreme class imbalance"
  - "in longitudinal networks, randomly sampling edges for testing from a single data set in a supervised approach reflects prediction performance with respect to a random process"
  - "Precision and precision-recall curves offer baseline performance calibrated to the class balance ratio, and this can present a soberer view of performance."
  - On undirected graphs: "the same method may predict two different results for a link between va and vb depending on the order in which vertices are presented."
- Summary: Pitfalls covered: random edge holdout instead of a time split, extreme class imbalance making AUROC look good, test-set sampling, and pair ordering in undirected graphs. The authors recommend PR curves and AUPR.

## 10. Graph-based fraud detection practice

### 10a. Pourhabibi et al. 2020 (survey)
- URL: https://api.openalex.org/works/doi:10.1016/j.dss.2020.113303 (abstract rebuilt from OpenAlex's word index). Metadata via Crossref https://api.crossref.org/works/10.1016/j.dss.2020.113303
- Read: 2026-12-18
- Quotes:
  - "Graph-based anomaly detection (GBAD) approaches are among the most popular techniques used to analyze connectivity patterns in communication networks and identify suspicious behaviors."
  - "we develop a framework to synthesize the existing literature on the application of GBAD methods in fraud detection published between 2007 and 2018."
- Facts: Pourhabibi, Ong, Kam, Boo. Decision Support Systems 133, 113303 (June 2020). Open access (hybrid).
- Summary: A systematic review of 2007-2018 graph-based anomaly detection for fraud, covering trends and open challenges.
- COULD NOT VERIFY on the publisher page: ScienceDirect returned HTTP 403. The RMIT repository page returned an empty body.

### 10b. Shared-device linking: Liu et al. 2018, GEM at Alipay (academic, peer-reviewed; authors from Ant Financial, so an industry lab)
- URL: https://arxiv.org/abs/2002.12307 and the PDF https://arxiv.org/pdf/2002.12307. The PDF states CIKM '18, DOI 10.1145/3269206.3272010 (confirmed by Crossref search)
- Read: 2026-12-18
- Quotes:
  - "adaptively learns discriminative embeddings from heterogeneous account-device graphs based on two fundamental weaknesses of attackers, i.e. device aggregation and activity aggregation."
  - "The basic idea of device aggregation is that if an account signups or logins the same device or a common set of devices together with a large number of other ac[counts]"
  - Caveat: "It is quite common that normal accounts share the same IP address with malicious accounts due to the noisy data, or the IP address comes from a common proxy."
  - Devices listed include "phone number, Media access control address (MAC), IMEI (International Mobile Equipment Identity), SIM number"
- Summary: Attackers reuse a small pool of devices across many accounts, so an account-device graph exposes rings. Shared IPs and proxies also link innocent accounts.
- No vendor source used.

## 11. Saito & Rehmsmeier 2015
- URL: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432 (PLOS ONE 10(3): e0118432, 2015-03-04)
- Read: 2026-12-18
- Quotes:
  - Title: "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets"
  - "the visual interpretability of ROC plots in the context of imbalanced datasets can be deceptive with respect to conclusions about the reliability of classification performance"
- Summary: When fraud is rare, report PR curves, because ROC curves can make a classifier look better than it is.

## 12. Zachary 1977 karate club
- URL: https://arxiv.org/pdf/cond-mat/0112110 (Girvan & Newman 2002, secondary source). Original metadata via Crossref https://api.crossref.org/works/10.1086/jar.33.4.3629752 and the abstract via OpenAlex https://api.openalex.org/works/doi:10.1086/jar.33.4.3629752. Also https://networkx.org/documentation/stable/reference/generated/networkx.generators.social.karate_club_graph.html
- Read: 2026-12-18
- Quotes:
  - Girvan & Newman: "Zachary observed 34 members of a karate club over a period of two years."
  - Girvan & Newman: "resulted in the instructor's leaving and starting a new club, taking about a half of the original club's members with him."
  - Zachary abstract (OpenAlex): "The process leading to fission is viewed as an unequal flow of sentiments and information across the ties in a social network."
  - NetworkX: each node's 'club' attribute is "either 'Mr. Hi' or 'Officer'"
- Facts: Zachary, "An Information Flow Model for Conflict and Fission in Small Groups", Journal of Anthropological Research 33(4):452-473, Dec 1977.
- Local check: NetworkX 3.1 `karate_club_graph()` has 34 nodes, 78 edges and a 17/17 club split.
- Summary: A 34-member club that split in two after a dispute. It is the standard test case for community detection.

---

## Contested or inconsistent between sources
1. **Blondel phone-network size:** the arXiv abstract says "2.6 million customers", the published J. Stat. Mech. abstract (Crossref) says "2 million customers".
2. **Karate club edge count:** NetworkX's graph has 78 edges, but Blondel et al.'s Table 1 lists Karate as "34/77" nodes/links. The split is 17/17 in NetworkX labels and "about a half" in Girvan & Newman.
3. **Leiden in NetworkX depends on the version:**
   - 3.5 and 3.6: backend-only.
   - 3.7: native, but the default `metric='cpm'`, so `resolution=1.0` does not mean the same as Louvain's modularity `resolution=1`.
   - The local machine has 3.1, which has no Leiden. Pin `networkx>=3.7`.
4. **Liben-Nowell & Kleinberg date:** NetworkX cites the 2004 preprint, while the peer-reviewed version is JASIST 2007. The quotes above come from the 2004 preprint.
5. **Yang et al. year:** published online 2014-10-09, in the volume 45(3) issue dated 2015. Cite either year, but be consistent.
6. **Fortunato & Barthelemy wording:** the arXiv abstract says the scale depends on "the total number L of links", the PNAS abstract says "the total size of the network". The meaning is the same, but quote the PNAS version if citing PNAS.
7. **Brandes complexity:** the NetworkX page gives no complexity figure. O(nm) comes from Brandes' own abstract.
8. **Freeman page range:** NetworkX says 35-41, but Crossref only confirms the first page (35). JSTOR could not be read.
9. **Shared attributes as evidence:** GEM itself warns that shared IPs or proxies link innocent accounts to malicious ones. Shared-attribute links are a signal, not proof.
