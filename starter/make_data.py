"""Write the constructed Quillwork data as three CSV files in data/.
Run: python3 make_data.py
accounts.csv  one row per seller account
links.csv     one row per thing an account uses: kind (device, phone, payout) and value
truth.csv     which accounts belong to a fraud ring. Use it only to check your queue, never as a feature."""
import csv, os

KINDS = ["device", "phone", "payout"]


def build():
    acc, attrs, group = [], {}, {}
    def new(ring=0):
        a = len(acc) + 1; acc.append((a, ring)); attrs[a] = {k: [f"{k[0]}{a}"] for k in KINDS}; return a
    legit = [new() for _ in range(364)]
    i = 0
    for h in range(40):
        size = 3 if h % 4 == 0 else 2
        mem = legit[i:i + size]; i += size
        for m in mem: attrs[m]["device"] = [f"dh{h}"]; group[m] = "household"
        if h % 3 == 0:
            for m in mem[:2]: attrs[m]["payout"] = [f"ph{h}"]
        if h % 5 == 1:
            for m in mem[:2]: attrs[m]["phone"] = [f"fh{h}"]
    for m in legit[i:i + 22]: attrs[m]["device"] = ["d-library"]; group[m] = "library"
    i += 22
    for m in legit[i:i + 6]: attrs[m]["phone"] = ["f-stall"]; group[m] = "stall"
    i += 6
    for m in legit[i:i + 5]: attrs[m]["payout"] = ["p-agency"]; group[m] = "agency"
    R = {r: [new(r) for _ in range(6)] for r in range(1, 7)}
    for r in (1, 2):
        for j, m in enumerate(R[r]): attrs[m]["payout"] = [f"pr{r}"]; attrs[m]["device"] = [f"dr{r}{j // 3}"]
    attrs[R[2][0]]["device"].append("dr11")
    for m in R[3]: attrs[m]["payout"] = ["pr3"]
    for m in R[4]: attrs[m]["device"] = ["dr4"]
    attrs[R[4][5]]["device"].append("d-library")
    for m in R[5]: attrs[m]["phone"] = ["fr5"]; attrs[m]["payout"] = ["pr5"]
    for j, m in enumerate(R[6]): attrs[m]["device"] = [f"dr6{j}"] + ([f"dr6{j - 1}"] if j else [])
    for m in R[6][:3]: attrs[m]["payout"] = ["pr6"]
    attrs[R[6][5]]["device"].append("d-library")
    return acc, attrs, group


if __name__ == "__main__":
    acc, attrs, group = build()
    os.makedirs("data", exist_ok=True)
    with open("data/accounts.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["account_id"])
        for a, _ in acc: w.writerow([a])
    with open("data/links.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["account_id", "kind", "value"])
        for a, _ in acc:
            for k in KINDS:
                for v in attrs[a][k]: w.writerow([a, k, v])
    with open("data/truth.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["account_id", "ring", "honest_group"])
        for a, r in acc: w.writerow([a, r, "" if r else group.get(a, "alone")])
    print(f"wrote data/: {len(acc)} accounts, {sum(1 for _, r in acc if r)} in rings")
