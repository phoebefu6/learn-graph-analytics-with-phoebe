"""Check the in-browser engine (assets/ring-live.js) against the Python model, design by design.
Internal. Run: python3 materials/compare_rings.py
Compares the exact queue of accounts for all 105 designs. Then plants a change (GROUP_CAP 30) to prove the check can fail."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ring_model as M

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def js_all(data_path):
    code = f"""
global.window = undefined; global.QUILLWORK = undefined;
require({json.dumps(data_path)}); require({json.dumps(os.path.join(ROOT, 'assets', 'ring-live.js'))});
console.log(JSON.stringify(globalThis.RING.all()));"""
    code = code.replace("require(" + json.dumps(data_path) + ")", "eval(require('fs').readFileSync(" + json.dumps(data_path) + ", 'utf8').replace('window.QUILLWORK', 'globalThis.QUILLWORK'))")
    out = subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def compare(py, js):
    bad = []
    for a, b in zip(py, js):
        key = f"{a['kinds']} {a['method']} {a['k']}"
        if a["kinds"] != b["kinds"] or a["method"] != b["method"] or a["k"] != b["k"]:
            bad.append(key + " order"); continue
        if a["flagged"] != b["flagged"] or a["passes"] != b["passes"]:
            bad.append(key)
    return bad if len(py) == len(js) else ["length"]


acc, attrs = M.make_data()
py = M.run_all(acc, attrs)
js = js_all(os.path.join(ROOT, "assets", "ring-data.js"))
bad = compare(py, js)
print(f"{len(py)} designs, {len(bad)} differ {bad[:5]}")
print(f"pass {sum(x['passes'] for x in py)} in Python, {sum(x['passes'] for x in js)} in JavaScript")

# planted change: the page's data says groups up to 30 count; the model keeps 15
d = open(os.path.join(ROOT, "assets", "ring-data.js")).read().replace('"cap":15', '"cap":30')
assert '"cap":30' in d
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
    f.write(d)
planted = compare(py, js_all(f.name))
os.unlink(f.name)
print(f"planted change found in {len(planted)}")
sys.exit(1 if bad or not planted else 0)
