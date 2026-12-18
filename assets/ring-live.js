/* The Ring Hunt: Quillwork marketplace (constructed). One engine, four views.
   RING.run is pure; materials/compare_rings.py checks it against materials/ring_model.py. */
(function (root) {
  "use strict";
  var D = root.QUILLWORK || (typeof QUILLWORK !== "undefined" ? QUILLWORK : null); if (!D) return;
  var A = D.accounts, IDS = A.map(function (a) { return a.id; }).sort(function (x, y) { return x - y; });
  var BY = {}; A.forEach(function (a) { BY[a.id] = a; });
  var FRAUD = A.filter(function (a) { return a.ring; }).length;
  function num(a, b) { return a - b; }

  function project(kinds) {
    var by = {}, adj = {};
    IDS.forEach(function (a) { adj[a] = {}; kinds.forEach(function (k) { BY[a][k].forEach(function (v) { var key = k + "|" + v; (by[key] = by[key] || []).push(a); }); }); });
    Object.keys(by).forEach(function (key) { var m = by[key]; m.forEach(function (x) { m.forEach(function (y) { if (x !== y) adj[x][y] = 1; }); }); });
    var out = {}; IDS.forEach(function (a) { out[a] = Object.keys(adj[a]).map(Number).sort(num); }); return out;
  }
  function degree(adj) { var s = {}; IDS.forEach(function (a) { s[a] = adj[a].length; }); return s; }
  function pagerank(adj) {
    var N = IDS.length, alpha = 0.85, pr = {}; IDS.forEach(function (a) { pr[a] = 1 / N; });
    for (var it = 0; it < 100; it++) {
      var dang = 0; IDS.forEach(function (a) { if (!adj[a].length) dang += pr[a]; });
      var nx = {}; IDS.forEach(function (a) { nx[a] = (1 - alpha) / N + alpha * dang / N; });
      IDS.forEach(function (a) { if (adj[a].length) { var s = alpha * pr[a] / adj[a].length; adj[a].forEach(function (b) { nx[b] += s; }); } });
      pr = nx;
    }
    return pr;
  }
  function betweenness(adj) {
    var cb = {}; IDS.forEach(function (a) { cb[a] = 0; });
    IDS.forEach(function (s) {
      var S = [], P = {}, sig = {}, d = {}, Q = [s], h = 0;
      IDS.forEach(function (w) { P[w] = []; sig[w] = 0; d[w] = -1; }); sig[s] = 1; d[s] = 0;
      while (h < Q.length) { var v = Q[h++]; S.push(v); adj[v].forEach(function (w) { if (d[w] < 0) { d[w] = d[v] + 1; Q.push(w); } if (d[w] === d[v] + 1) { sig[w] += sig[v]; P[w].push(v); } }); }
      var dl = {}; IDS.forEach(function (w) { dl[w] = 0; });
      while (S.length) { var w = S.pop(); P[w].forEach(function (v) { dl[v] += sig[v] / sig[w] * (1 + dl[w]); }); if (w !== s) cb[w] += dl[w]; }
    });
    IDS.forEach(function (a) { cb[a] = cb[a] / 2; }); return cb;
  }
  function components(adj) {
    var comp = {}, out = {};
    IDS.forEach(function (a) {
      if (comp[a] != null) return; var mem = [], Q = [a], h = 0; comp[a] = a;
      while (h < Q.length) { var v = Q[h++]; mem.push(v); adj[v].forEach(function (w) { if (comp[w] == null) { comp[w] = a; Q.push(w); } }); }
      mem.forEach(function (v) { out[v] = mem.length; });
    });
    return out;
  }
  function louvain(adj) {
    var W = {}, member = {};
    IDS.forEach(function (a) { W[a] = {}; adj[a].forEach(function (b) { W[a][b] = 1; }); member[a] = [a]; });
    function keys(o) { return Object.keys(o).map(Number).sort(num); }
    function sum(o) { var t = 0; Object.keys(o).forEach(function (k) { t += o[k]; }); return t; }
    while (true) {
      var nodes = keys(W), m2 = 0, k = {}, com = {}, tot = {};
      nodes.forEach(function (a) { m2 += sum(W[a]); });
      if (m2 === 0) break;
      nodes.forEach(function (a) { k[a] = sum(W[a]); com[a] = a; tot[a] = k[a]; });
      var movedAny = false, improved = true;
      while (improved) {
        improved = false;
        nodes.forEach(function (a) {
          var ca = com[a], links = {};
          Object.keys(W[a]).forEach(function (bk) { var b = Number(bk); if (b !== a) links[com[b]] = (links[com[b]] || 0) + W[a][bk]; });
          tot[ca] -= k[a];
          var best = ca, gain = (links[ca] || 0) - tot[ca] * k[a] / m2;
          keys(links).forEach(function (c) { var g = links[c] - tot[c] * k[a] / m2; if (g > gain + 1e-12) { best = c; gain = g; } });
          tot[best] += k[a];
          if (best !== ca) { com[a] = best; improved = true; movedAny = true; }
        });
      }
      if (!movedAny) break;
      var NW = {}, nm = {};
      nodes.forEach(function (a) {
        var c = com[a]; nm[c] = (nm[c] || []).concat(member[a]); NW[c] = NW[c] || {};
        Object.keys(W[a]).forEach(function (bk) { var cb = com[Number(bk)]; NW[c][cb] = (NW[c][cb] || 0) + W[a][bk]; });
      });
      W = NW; member = nm;
    }
    var out = {}; Object.keys(member).forEach(function (c) { member[c].forEach(function (v) { out[v] = member[c].length; }); }); return out;
  }
  function capped(sz) { var o = {}; IDS.forEach(function (a) { o[a] = sz[a] <= D.cap ? sz[a] : 0; }); return o; }
  var FN = { degree: degree, pagerank: pagerank, betweenness: betweenness, component: function (g) { return capped(components(g)); }, louvain: function (g) { return capped(louvain(g)); } };
  function shuffleKey(a) { return (a * 2654435761) % 4294967296; }
  function r9(x) { return Math.round(x * 1e9) / 1e9; }
  function queue(sc, k) { return IDS.slice().sort(function (a, b) { return (r9(sc[b]) - r9(sc[a])) || (shuffleKey(a) - shuffleKey(b)); }).slice(0, k); }
  var CACHE = {};
  function run(d) {
    var kinds = D.kinds.filter(function (k) { return d.links.indexOf(k) >= 0; }), key = kinds.join("+") + "|" + d.method;
    var sc = CACHE[key] || (CACHE[key] = FN[d.method](project(kinds)));
    var q = queue(sc, d.k), hit = q.filter(function (a) { return BY[a].ring; }).length;
    var p = hit / q.length, r = hit / FRAUD;
    return { kinds: kinds.join("+"), method: d.method, k: d.k, flagged: q, hit: hit, precision: Math.round(p * 1e4) / 1e4, recall: Math.round(r * 1e4) / 1e4, passes: r >= D.bar.recall && p >= D.bar.precision };
  }
  var COMBOS = []; for (var m = 1; m < 8; m++) COMBOS.push(D.kinds.filter(function (k, i) { return m >> i & 1; }));
  function all() { var out = []; COMBOS.forEach(function (ks) { D.methods.forEach(function (me) { D.queues.forEach(function (k) { out.push(run({ links: ks, method: me, k: k })); }); }); }); return out; }
  root.RING = { run: run, all: all, fraud: FRAUD };
  if (typeof document === "undefined") return;
  var mount = document.getElementById("gra-bench"); if (!mount) return;
  var mode = mount.getAttribute("data-mode") || "full";
  var LINKS = [["device", "Same device"], ["phone", "Same phone"], ["payout", "Same payout account"]];
  var METH = { degree: "Degree: most links", pagerank: "PageRank", betweenness: "Betweenness: bridges", component: "Connected group", louvain: "Louvain community" };
  var MODES = {
    links: { title: "The Ring Hunt: which links count?", intro: "400 Quillwork seller accounts. Two accounts are linked when they share what you choose below. Groups of linked accounts are ranked by size, and the 40 at the top go to the fraud team.", rows: ["links"], methods: [], c: { links: ["device", "phone", "payout"], method: "component", k: 40 } },
    rank: { title: "The Ring Hunt: who is important?", intro: "Device and payout links, and a queue of 40 for the fraud team. Rank the accounts three ways, and see who rises to the top.", rows: ["method"], methods: ["degree", "pagerank", "betweenness"], c: { links: ["device", "payout"], method: "degree", k: 40 } },
    full: { title: "The Ring Hunt: find the rings", intro: "36 of the 400 accounts belong to six fraud rings. The fraud team checks a queue of accounts each day. Pass the bar: catch at least 3 in 4 fraud accounts, and at least 6 in 10 accounts in the queue must be fraud.", rows: ["links", "method", "queue"], methods: D.methods, c: { links: ["device", "phone", "payout"], method: "degree", k: 20 } },
    queue: { title: "The Ring Hunt: how long a queue?", intro: "Device and payout links, ranked by Louvain community. Choose how many accounts the fraud team checks each day.", rows: ["queue"], methods: [], c: { links: ["device", "payout"], method: "louvain", k: 20 } }
  };
  var M = MODES[mode] || MODES.full, c = { links: M.c.links.slice(), method: M.c.method, k: M.c.k };
  function el(t, k, x) { var e = document.createElement(t); if (k) e.className = k; if (x != null) e.textContent = x; return e; }
  function pct(x) { return Math.round(x * 100) + "%"; }
  function chip(label, on, key, fn) { var b = el("button", "gra-chip" + (on ? " is-on" : ""), label); b.type = "button"; b.setAttribute("aria-pressed", on ? "true" : "false"); b.setAttribute("data-k", key); b.onclick = fn; return b; }
  function group(title, sub, chips) { var d = el("div", "gra-need"), h = el("div", "gra-nh"), o = el("div", "gra-opts"); h.appendChild(el("b", null, title)); h.appendChild(el("span", null, sub)); d.appendChild(h); chips.forEach(function (x) { o.appendChild(x); }); d.appendChild(o); mount.appendChild(d); }
  function rows() {
    M.rows.forEach(function (r) {
      if (r === "links") group("Links", "Two accounts are linked when they share one of these. Choose one or more", LINKS.map(function (x) {
        var on = c.links.indexOf(x[0]) >= 0;
        return chip(x[1], on, "links" + x[0], function () { if (on && c.links.length === 1) return; c.links = on ? c.links.filter(function (y) { return y !== x[0]; }) : c.links.concat([x[0]]); draw("links" + x[0]); });
      }));
      if (r === "method") group("Method", "How accounts are ranked for the queue", M.methods.map(function (m) { return chip(METH[m], c.method === m, "method" + m, function () { c.method = m; draw("method" + m); }); }));
      if (r === "queue") group("Queue", "Accounts the fraud team checks each day", D.queues.map(function (k) { return chip(k + " accounts", c.k === k, "queue" + k, function () { c.k = k; draw("queue" + k); }); }));
    });
  }
  function verdict(k, t) { var v = el("div", "gra-verdict is-" + k, t); v.setAttribute("role", "status"); mount.appendChild(v); }
  function metrics(a) { var m = el("div", "gra-metrics"); a.forEach(function (x) { var b = el("div", "gra-metric" + (x[3] ? " is-over" : "")); b.appendChild(el("span", "gra-mlabel", x[0])); b.appendChild(el("span", "gra-mvalue", x[1])); b.appendChild(el("span", "gra-munit", x[2])); m.appendChild(b); }); mount.appendChild(m); }
  function strip(r) {
    mount.appendChild(el("p", "gra-sub", "The queue, from the top: each square is one account"));
    var s = el("div", "gra-strip"); r.flagged.forEach(function (a) { var i = el("i", BY[a].ring ? "f1" : "f4"); i.title = "Account " + a + (BY[a].ring ? ": fraud ring " + BY[a].ring : ": not fraud"); s.appendChild(i); }); mount.appendChild(s);
    var lg = el("div", "gra-legend"); [["f1", "fraud account"], ["f4", "honest account, checked for nothing"]].forEach(function (x) { var sp = el("span"); sp.appendChild(el("i", x[0])); sp.appendChild(document.createTextNode(x[1])); lg.appendChild(sp); }); mount.appendChild(lg);
  }
  var WHO = { library: "The library computer", stall: "The market stall's shop phone", agency: "The selling agency's payout account", household: "Households sharing a device or an account", alone: "Accounts that share nothing" };
  function bars(r) {
    var inq = {}; r.flagged.forEach(function (a) { inq[a] = 1; });
    mount.appendChild(el("p", "gra-sub", "Caught, ring by ring")); var g = el("div", "gra-bars");
    for (var ring = 1; ring <= 6; ring++) {
      var mem = A.filter(function (a) { return a.ring === ring; }), n = mem.filter(function (a) { return inq[a.id]; }).length;
      var l = el("div", "gra-bar"), t = el("div", "gra-track"), b = el("i", "f1"); b.style.width = (100 * n / mem.length).toFixed(2) + "%"; if (n) t.appendChild(b);
      l.appendChild(el("span", "gra-bn", "Ring " + ring)); l.appendChild(t); l.appendChild(el("span", "gra-bv" + (n < mem.length ? " is-bad" : ""), n + " of " + mem.length)); g.appendChild(l);
    }
    mount.appendChild(g);
    var fp = {}; r.flagged.forEach(function (a) { if (!BY[a].ring) fp[BY[a].group] = (fp[BY[a].group] || 0) + 1; });
    var ks = Object.keys(WHO).filter(function (k) { return fp[k]; });
    if (ks.length) {
      mount.appendChild(el("p", "gra-sub", "Honest accounts in the queue, and why they look linked")); var h = el("div", "gra-bars");
      ks.forEach(function (k) { var l = el("div", "gra-bar"), t = el("div", "gra-track"), b = el("i", "f4"); b.style.width = (100 * fp[k] / r.k).toFixed(2) + "%"; t.appendChild(b); l.appendChild(el("span", "gra-bn", WHO[k])); l.appendChild(t); l.appendChild(el("span", "gra-bv is-bad", String(fp[k]))); h.appendChild(l); });
      mount.appendChild(h);
    }
  }
  function draw(focus) {
    mount.textContent = ""; mount.className = "gra-panel"; mount.appendChild(el("p", "gra-title", M.title)); mount.appendChild(el("p", "gra-intro", M.intro));
    rows();
    var r = run(c), base = FRAUD / IDS.length;
    if (mode === "full" || mode === "queue") {
      var n = all().filter(function (x) { return x.passes; }).length;
      if (r.passes) verdict("good", "It passes: " + r.hit + " of " + FRAUD + " fraud accounts caught, and " + pct(r.precision) + " of the queue is fraud. " + (mode === "full" ? n + " of the 105 designs pass. Could you explain yours to the fraud team?" : ""));
      else if (r.recall < D.bar.recall && r.precision < D.bar.precision) verdict("bad", "The queue misses " + (FRAUD - r.hit) + " fraud accounts, and most of it is honest accounts.");
      else if (r.recall < D.bar.recall) verdict("ok", "Most of the queue is fraud, but " + (FRAUD - r.hit) + " of " + FRAUD + " fraud accounts are not in it. The bar is 3 in 4.");
      else verdict("ok", "It catches " + r.hit + " of " + FRAUD + ", but " + (r.k - r.hit) + " of " + r.k + " checks go to honest accounts. The bar is 6 in 10 fraud.");
    } else verdict(r.precision >= D.bar.precision ? "good" : r.precision >= 0.3 ? "ok" : "bad", r.hit + " of the " + r.k + " accounts at the top are fraud, " + pct(r.precision) + ". A queue picked at random would hold about " + pct(base) + ".");
    metrics([["Fraud caught", r.hit + " of " + FRAUD, "recall " + pct(r.recall) + ", the bar is 75%", r.recall < D.bar.recall], ["Queue that is fraud", pct(r.precision), "precision, the bar is 60%", r.precision < D.bar.precision], ["At random", pct(base), "36 of 400 accounts are fraud", 0]]);
    strip(r); bars(r);
    mount.appendChild(el("p", "gra-attr", "Constructed marketplace, rings and results, calculated in your browser. Every method follows a written rule, without chance. Groups larger than " + D.cap + " accounts count as public places, such as a library, and are not ranked. Ties are broken by a fixed order of accounts."));
    if (focus) { var f = mount.querySelector('[data-k="' + focus + '"]'); if (f) f.focus({ preventScroll: true }); }
  }
  draw();
})(typeof window === "undefined" ? globalThis : window);
