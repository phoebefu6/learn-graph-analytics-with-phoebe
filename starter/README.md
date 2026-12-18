# The Ring Hunt starter

A small Python project over the constructed Quillwork marketplace: 400 seller accounts, six planted fraud rings, and the same methods as the exercise on the course pages. Quillwork, its accounts and its rings are made up for teaching.

| File | What it does |
|---|---|
| `make_data.py` | Writes `data/accounts.csv`, `data/links.csv` and `data/truth.csv`. Run it again to start fresh |
| `hunt.py` | Builds the account graph from the links you choose, ranks the accounts, and scores the queue |
| `requirements.txt` | NetworkX 3.0 or newer. Leiden needs NetworkX 3.7 or newer |

## Run it

```bash
python3 -m pip install -r requirements.txt
python3 make_data.py
python3 hunt.py --links device,payout --method louvain --queue 40
```

`--method` is one of `degree`, `pagerank`, `betweenness`, `component`, `louvain` or `leiden`. `--seed` changes the random order in which Louvain and Leiden visit accounts.

## What to know

- Two accounts are linked when they share a device, a phone or a payout account. NetworkX calls this a projection of a two-part graph: accounts on one side, the things they use on the other.
- Groups bigger than 15 accounts count as public places, such as a library computer, and score 0.
- `truth.csv` says which accounts are in a ring. Use it only to check a queue. A feature built from it would leak the answer.
- With NetworkX 3.1 and seed 1, every result matched the exercise on the pages. Another version or seed can move a few accounts in Louvain.
