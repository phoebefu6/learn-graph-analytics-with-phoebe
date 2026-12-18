"""The Ring Hunt: constructed Quillwork marketplace accounts, planted fraud rings, and five ways to rank them.
Internal. Run: python3 materials/ring_model.py  -> prints the summary and writes assets/ring-data.js
Everything is deterministic: no randomness in the methods (Louvain here visits nodes in id order)."""
import json, os, random
from collections import defaultdict, deque

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
KINDS = ["device", "phone", "payout"]
METHODS = ["degree", "pagerank", "betweenness", "component", "louvain"]
QUEUES = [20, 40, 60]
BAR = dict(recall=0.75, precision=0.6)   # catch 3 in 4 fraud accounts; at least 6 in 10 of the queue are fraud


def make_data():
    """Quillwork accounts. attrs[id][kind] is a list: an account can use more than one device."""
    acc = []
    attrs = {}
    group = {}
    def new(ring=0):
        a = len(acc) + 1; acc.append((a, ring))
        attrs[a] = {k: [f"{k[0]}{a}"] for k in KINDS}   # its own device, phone and payout account
        return a
    legit = [new() for _ in range(364)]
    i = 0
    for h in range(40):                     # households share a device; some share a joint account or a phone
        size = 3 if h % 4 == 0 else 2
        mem = legit[i:i + size]; i += size
        for m in mem: attrs[m]["device"] = [f"dh{h}"]; group[m] = "household"
        if h % 3 == 0:
            for m in mem[:2]: attrs[m]["payout"] = [f"ph{h}"]
        if h % 5 == 1:
            for m in mem[:2]: attrs[m]["phone"] = [f"fh{h}"]
    lib = legit[i:i + 22]; i += 22          # the library computer
    for m in lib: attrs[m]["device"] = ["d-library"]; group[m] = "library"
    stall = legit[i:i + 6]; i += 6          # a market stall with one shop phone
    for m in stall: attrs[m]["phone"] = ["f-stall"]; group[m] = "stall"
    agency = legit[i:i + 5]; i += 5         # a selling agency pays out to one business account
    for m in agency: attrs[m]["payout"] = ["p-agency"]; group[m] = "agency"
    R = {r: [new(r) for _ in range(6)] for r in range(1, 7)}
    # R1, R2: one organiser. Each ring shares a payout account and two devices; one account uses a device of each ring
    for r in (1, 2):
        for j, m in enumerate(R[r]):
            attrs[m]["payout"] = [f"pr{r}"]; attrs[m]["device"] = [f"dr{r}{j // 3}"]
    attrs[R[2][0]]["device"].append("dr11")
    for m in R[3]: attrs[m]["payout"] = ["pr3"]                 # R3: careful ring, shares only the payout account
    for m in R[4]: attrs[m]["device"] = ["dr4"]                 # R4: mule accounts on one device
    attrs[R[4][5]]["device"].append("d-library")                #     one mule also used the library computer
    for m in R[5]: attrs[m]["phone"] = ["fr5"]; attrs[m]["payout"] = ["pr5"]   # R5: one phone, one payout account
    for j, m in enumerate(R[6]):                                # R6: a chain, each shares a device with the next
        attrs[m]["device"] = [f"dr6{j}"] + ([f"dr6{j - 1}"] if j else [])
    for m in R[6][:3]: attrs[m]["payout"] = ["pr6"]
    attrs[R[6][5]]["device"].append("d-library")
    make_data.group = group
    return acc, attrs


def project(acc, attrs, kinds):
    by = defaultdict(list)
    for a, _ in acc:
        for k in kinds:
            for v in attrs[a][k]: by[(k, v)].append(a)
    adj = {a: set() for a, _ in acc}
    for mem in by.values():
        for x in mem:
            for y in mem:
                if x != y: adj[x].add(y)
    return {a: sorted(s) for a, s in adj.items()}


def degree(adj):
    return {a: float(len(v)) for a, v in adj.items()}


def pagerank(adj, alpha=0.85, it=100):
    ids = sorted(adj); N = len(ids); pr = {a: 1.0 / N for a in ids}
    for _ in range(it):
        dang = sum(pr[a] for a in ids if not adj[a])
        nxt = {a: (1 - alpha) / N + alpha * dang / N for a in ids}
        for a in ids:
            if adj[a]:
                s = alpha * pr[a] / len(adj[a])
                for b in adj[a]: nxt[b] += s
        pr = nxt
    return pr


def betweenness(adj):
    ids = sorted(adj); cb = {a: 0.0 for a in ids}
    for s in ids:
        S = []; P = {w: [] for w in ids}; sig = {w: 0.0 for w in ids}; sig[s] = 1.0
        d = {w: -1 for w in ids}; d[s] = 0; Q = deque([s])
        while Q:
            v = Q.popleft(); S.append(v)
            for w in adj[v]:
                if d[w] < 0: d[w] = d[v] + 1; Q.append(w)
                if d[w] == d[v] + 1: sig[w] += sig[v]; P[w].append(v)
        dl = {w: 0.0 for w in ids}
        while S:
            w = S.pop()
            for v in P[w]: dl[v] += sig[v] / sig[w] * (1 + dl[w])
            if w != s: cb[w] += dl[w]
    return {a: cb[a] / 2 for a in ids}


def components(adj):
    comp, out = {}, {}
    for a in sorted(adj):
        if a in comp: continue
        mem, Q = [], deque([a]); comp[a] = a
        while Q:
            v = Q.popleft(); mem.append(v)
            for w in adj[v]:
                if w not in comp: comp[w] = a; Q.append(w)
        for v in mem: out[v] = float(len(mem))
    return out


def louvain_groups(adj):
    """Deterministic Louvain: local moves in id order until no gain, then aggregate; repeat. Unweighted input."""
    # weighted graph on super-nodes
    W = {a: {b: 1.0 for b in adj[a]} for a in adj}
    member = {a: [a] for a in adj}
    while True:
        nodes = sorted(W)
        m2 = sum(sum(W[a].values()) for a in nodes)   # 2m, self loops counted twice-consistent
        if m2 == 0: break
        k = {a: sum(W[a].values()) for a in nodes}
        com = {a: a for a in nodes}; tot = {a: k[a] for a in nodes}
        moved_any = False
        improved = True
        while improved:
            improved = False
            for a in nodes:
                ca = com[a]
                links = defaultdict(float)
                for b, w in W[a].items():
                    if b != a: links[com[b]] += w
                tot[ca] -= k[a]
                best, gain = ca, links.get(ca, 0.0) - tot[ca] * k[a] / m2
                for c in sorted(links):
                    g = links[c] - tot[c] * k[a] / m2
                    if g > gain + 1e-12: best, gain = c, g
                tot[best] += k[a]
                if best != ca: com[a] = best; improved = True; moved_any = True
        if not moved_any: break
        NW = defaultdict(lambda: defaultdict(float)); nm = defaultdict(list)
        for a in nodes:
            nm[com[a]] += member[a]; NW[com[a]]
            for b, w in W[a].items(): NW[com[a]][com[b]] += w
        W = {c: dict(NW[c]) for c in NW}; member = dict(nm)
    out = {}
    for c, mem in member.items():
        for v in mem: out[v] = float(len(mem))
    return out


GROUP_CAP = 15   # a group bigger than this is a public place (a library, a stall), not a ring: score 0


def capped(sz):
    return {a: (v if v <= GROUP_CAP else 0.0) for a, v in sz.items()}


def scores(adj, method):
    if method == "component": return capped(components(adj))
    if method == "louvain": return capped(louvain_groups(adj))
    return {"degree": degree, "pagerank": pagerank, "betweenness": betweenness}[method](adj)


def shuffle_key(a):
    """Fixed shuffle for ties: the same in Python and JavaScript, unrelated to whether an account is fraud."""
    return (a * 2654435761) % 4294967296


def queue(sc, k):
    return sorted(sc, key=lambda a: (-round(sc[a], 9), shuffle_key(a)))[:k]


COMBOS = [[k for i, k in enumerate(KINDS) if m >> i & 1] for m in range(1, 8)]


def run_all(acc, attrs):
    fraud = {a for a, r in acc if r}
    res = []
    for kinds in COMBOS:
        adj = project(acc, attrs, kinds)
        for meth in METHODS:
            sc = scores(adj, meth)
            for k in QUEUES:
                q = queue(sc, k); hit = len([a for a in q if a in fraud])
                p, r = hit / len(q), hit / len(fraud)
                res.append(dict(kinds="+".join(kinds), method=meth, k=k, hit=hit, precision=round(p, 4), recall=round(r, 4),
                                passes=r >= BAR["recall"] and p >= BAR["precision"], flagged=q))
    return res


def write_js(acc, attrs, res):
    data = dict(accounts=[dict(id=a, ring=r, group=make_data.group.get(a, "ring" if r else "alone"), **{k: attrs[a][k] for k in KINDS}) for a, r in acc], cap=GROUP_CAP, kinds=KINDS, methods=METHODS,
                queues=QUEUES, bar=BAR, expect=[{k: v for k, v in x.items() if k != "flagged"} for x in res])
    with open(os.path.join(ROOT, "assets", "ring-data.js"), "w") as f:
        f.write("window.QUILLWORK = " + json.dumps(data, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    acc, attrs = make_data()
    res = run_all(acc, attrs)
    fraud = sum(1 for _, r in acc if r)
    print(f"accounts {len(acc)} fraud {fraud} base rate {fraud/len(acc):.3f}  designs {len(res)}  pass {sum(x['passes'] for x in res)}")
    for x in res:
        print(f"{x['kinds']:20s} {x['method']:12s} k{x['k']:<3d} hit{x['hit']:<3d} P{x['precision']:.2f} R{x['recall']:.2f} {'PASS' if x['passes'] else ''}")
    write_js(acc, attrs, res)


# ---- session 5: link prediction and the leakage trap (numbers quoted on the page) ----
import math


def adamic_adar(adj, u, v):
    common = set(adj[u]) & set(adj[v])
    return sum(1 / math.log(len(adj[w])) for w in common if len(adj[w]) > 1)


def lesson5(acc, attrs, kinds=("device", "payout")):
    adj = project(acc, attrs, list(kinds)); ids = sorted(adj)
    edges = sorted({(a, b) for a in ids for b in adj[a] if a < b})
    n_pairs = len(ids) * (len(ids) - 1) // 2
    # 1. hide one link in ten, chosen by the fixed shuffle, and rank every unlinked pair by Adamic-Adar
    hidden = [e for e in edges if shuffle_key(e[0] * 1000 + e[1]) % 10 == 0]
    hs = set(hidden); kept = {a: [b for b in adj[a] if (min(a, b), max(a, b)) not in hs] for a in ids}
    cand = [(adamic_adar(kept, a, b), shuffle_key(a * 1000 + b), (a, b)) for a in ids for b in ids if a < b and b not in kept[a]]
    cand.sort(key=lambda x: (-x[0], x[1]))
    top = [c[2] for c in cand[:len(hidden)]]
    lp = dict(edges=len(edges), pairs=n_pairs, hidden=len(hidden), unlinked=len(cand), top_hits=len([e for e in top if e in hs]),
              random_rate=round(len(hidden) / len(cand), 5), scored=len([c for c in cand if c[0] > 0]))
    # 2. "linked to a known fraud account": test split by account vs test split by ring
    fraud = {a: r for a, r in acc if r}
    def rule(known):
        test = [a for a in ids if a not in known]
        flag = [a for a in test if any(known.get(b) for b in adj[a])]
        tf = [a for a in test if a in fraud]; hit = [a for a in flag if a in fraud]
        return dict(test_fraud=len(tf), caught=len(hit), flagged=len(flag), recall=round(len(hit) / len(tf), 3) if tf else 0, precision=round(len(hit) / len(flag), 3) if flag else 0)
    by_acc = {a: (a in fraud) for a in ids if shuffle_key(a) % 3 != 0}          # two in three accounts have a known label
    by_ring = {a: (a in fraud) for a in ids if fraud.get(a) not in (3, 4) and shuffle_key(a) % 3 != 0}   # rings 3 and 4 are new
    new = [a for a in ids if fraud.get(a) in (3, 4)]
    new_caught = len([a for a in new if any(by_ring.get(b) for b in adj[a])])
    return dict(link_prediction=lp, split_by_account=rule(by_acc), split_by_ring=rule(by_ring), new_rings=dict(members=len(new), caught=new_caught))


if __name__ == "__main__":
    print(json.dumps(lesson5(*make_data()), indent=1))
