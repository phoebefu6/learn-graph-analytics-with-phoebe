"""The Ring Hunt with NetworkX: build the account graph, rank accounts, and score the queue against the truth.
Run:  python3 hunt.py --links device,payout --method louvain --queue 40
Needs networkx 3.0 or newer; --method leiden needs networkx 3.7 or newer."""
import argparse, csv
from collections import defaultdict
import networkx as nx
from networkx.algorithms import bipartite

GROUP_CAP = 15   # a group bigger than this is a public place (a library, a stall), not a ring


def load(links):
    B = nx.Graph()
    accounts = [int(r["account_id"]) for r in csv.DictReader(open("data/accounts.csv"))]
    B.add_nodes_from(accounts, bipartite=0)
    for r in csv.DictReader(open("data/links.csv")):
        if r["kind"] in links:
            thing = (r["kind"], r["value"])
            B.add_node(thing, bipartite=1); B.add_edge(int(r["account_id"]), thing)
    # two accounts are linked when they share a thing; weight = how many things they share
    return bipartite.weighted_projected_graph(B, accounts)


def group_sizes(groups):
    size = {}
    for g in groups:
        for a in g: size[a] = len(g) if len(g) <= GROUP_CAP else 0
    return size


def scores(G, method, seed):
    if method == "degree": return dict(G.degree())
    if method == "pagerank": return nx.pagerank(G, alpha=0.85, weight=None)
    if method == "betweenness": return nx.betweenness_centrality(G, normalized=False)
    if method == "component": return group_sizes(nx.connected_components(G))
    if method == "louvain": return group_sizes(nx.community.louvain_communities(G, weight=None, seed=seed))
    if method == "leiden": return group_sizes(nx.community.leiden_communities(G, weight=None, seed=seed))
    raise SystemExit(f"unknown method {method}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--links", default="device,payout", help="comma list of device, phone, payout")
    p.add_argument("--method", default="louvain", help="degree, pagerank, betweenness, component, louvain, leiden")
    p.add_argument("--queue", type=int, default=40)
    p.add_argument("--seed", type=int, default=1, help="Louvain and Leiden visit nodes in a random order")
    a = p.parse_args()
    G = load(set(a.links.split(",")))
    sc = scores(G, a.method, a.seed)
    # ties are broken by a fixed shuffle of account numbers, the same order as the exercise on the page
    queue = sorted(G.nodes, key=lambda n: (-round(sc.get(n, 0), 9), (n * 2654435761) % 2**32))[:a.queue]
    truth = {int(r["account_id"]): int(r["ring"]) for r in csv.DictReader(open("data/truth.csv"))}
    fraud = sum(1 for r in truth.values() if r)
    hit = sum(1 for n in queue if truth[n])
    print(f"{G.number_of_nodes()} accounts, {G.number_of_edges()} links ({a.links}), method {a.method}, queue {a.queue}")
    pct = lambda x: f"{int(x * 100 + 0.5)}%"   # round half up, as the pages do
    print(f"caught {hit} of {fraud} fraud accounts: recall {pct(hit / fraud)}")
    print(f"queue that is fraud: precision {pct(hit / len(queue))}   at random: {pct(fraud / len(truth))}")
    by = defaultdict(int)
    for n in queue: by[f"ring {truth[n]}" if truth[n] else "honest"] += 1
    print("in the queue:", dict(sorted(by.items())))


if __name__ == "__main__":
    main()
