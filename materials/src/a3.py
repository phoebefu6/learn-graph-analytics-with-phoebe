from pagelib import *
import math
def circle(cx, cy, rad, n, start=90):
    return [(round(cx + rad * math.cos(math.radians(start + 360 * i / n))), round(cy - rad * math.sin(math.radians(start + 360 * i / n)))) for i in range(n)]
def clique(pts, fill, r=9):
    nodes = {f"n{i}": (x, y, fill) for i, (x, y) in enumerate(pts)}
    return net(nodes, [(f"n{i}", f"n{j}") for i in range(len(pts)) for j in range(i + 1, len(pts))], r=r)
STAR = circle(200, 150, 92, 10)
DEG = [("0", 247), ("1", 60), ("2", 34), ("3 to 8", 35), ("23", 22), ("24 to 28", 2)]
LG, RG = circle(110, 150, 50, 6, 0), circle(370, 150, 50, 6, 0)
PAGE = dict(
 level=2, accent="important", aud=["Data analysts and data scientists", "Light code, or the exercise alone"],
 agenda=["Degree, PageRank, closeness and betweenness", "the centrality card"],
 desc="Rank accounts in a graph four ways: degree, PageRank, closeness and betweenness. What each score measures, why the library computer tops the list, and why an important account is not the same as a suspicious one.",
 sub="Session 2 built Quillwork's graph. The first thing most people do with a graph is ask who is most important in it. There are four common answers, and each one measures something different. Today you learn what each score means at Quillwork, and when it points at an honest account.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Quillwork, a constructed second-hand marketplace</strong>: 400 seller accounts, 36 of them in six fraud rings, so the <strong>base rate</strong> (how much fraud there is at all) is 9%. Each account is a <strong>node</strong>, and a <strong>link</strong> (or edge) joins two accounts that share a device or a payout account. A score that says how central a node is in the graph is called a <strong>centrality</strong>. <strong>Precision</strong> is how much of the fraud team's queue is fraud, and <strong>recall</strong> is how much of the fraud is in the queue. Quillwork, its accounts, rings and all results are constructed. The NetworkX documentation and the research quotes are real, read on 18 December 2026.",
 win="A centrality card for your own graph: for each score, what a high value means in your data, an honest reason it could be high, what to use it for, and what never to use it for.",
 parts=[
  dict(covers="degree", h2="Degree: count the links", mins=5,
   lede="The simplest score counts each account's links. An account that shares things with many others gets a high degree. It is quick, easy to explain, and at Quillwork it puts a public computer near the top of the list.",
   fig=fig("a3a", 320, "Left: one account drawn in the middle with ten links to ten other accounts: its degree is 10. Right: a bar chart of the degree of all 400 Quillwork accounts with device and payout links. 247 accounts have degree 0, 60 have 1, 34 have 2, 35 have 3 to 8, 22 have 23, and 2 have 24 to 28. The bar of 22 is the library computer's users.", "the highest degrees at Quillwork belong to a public computer", [
     label(30, 30, "DEGREE = HOW MANY LINKS", "H"),
     *net({"c": (200, 150, "pri"), **{f"s{i}": (x, y, "soft") for i, (x, y) in enumerate(STAR)}}, [("c", f"s{i}") for i in range(10)]),
     label(200, 276, "this account: degree 10", "L", "middle"),
     line(420, 40, 420, 290, dash=True),
     label(450, 30, "DEGREE OF ALL 400 ACCOUNTS", "H"),
     line(456, 250, 850, 250, color="#C3CDE6"),
     *[x for i, (name, n) in enumerate(DEG) for x in (
        bar(470 + i * 64, 250 - max(3, round(n * 180 / 247)), 44, max(3, round(n * 180 / 247)), "mint" if name == "23" else "soft"),
        label(492 + i * 64, 250 - max(3, round(n * 180 / 247)) - 8, str(n), "A", "middle"),
        label(492 + i * 64, 268, name, "S", "middle"))],
     label(748, 196, "library", "B", "middle"),
     label(653, 290, "links per account, device and payout", "S", "middle"),
     label(30, 312, "Constructed. Each library user shares one computer with 23 other accounts, so each has degree 23.", "N")]),
   cards=[("live", "What degree measures", 3, "<p>The <strong>degree</strong> of a node is how many links it has. The NetworkX guide says: \"The degree centrality for a node v is the fraction of nodes it is connected to.\" So <code>nx.degree_centrality(G)</code> divides the count by the number of other nodes, 399 at Quillwork. The order of accounts stays the same.</p><p>At Quillwork, degree is the number of other accounts that share a device or a payout account with you. It answers one question well: who shares with the most people?</p>"),
     ("live", "The library computer tops the list", 3, table(["Accounts", "Degree", "Why"], [["The 22 library users", "23 each", "21 other library users, plus one ring 4 mule and one ring 6 member who also used the computer"], ["The ring 4 mule", "28", "Five other mules, plus the 23 library users"], ["Most ring members", "5", "Five others on the same payout account or device"], ["The selling agency", "4 each", "Four others on one business payout account"]]) + "<p>One shared thing used by many people gives every one of them a high degree. Degree cannot tell a public place from a ring. It only counts.</p>"),
     ("self", "Count things, not only links", 2, "<p>A library user has 23 links and only one shared thing. A ring 1 member has fewer links, and shares two things with some of them: a payout account and a device.</p><p>Two quick checks help. Count the shared things behind each account's links, as well as the links. And use the weights from session 2: the sum of an account's link weights is called its weighted degree, <code>G.degree(weight=\"weight\")</code>.</p>")],
   story="<strong>The top of the list.</strong> At constructed Quillwork, the head of the fraud team asked for the 40 most connected accounts, expecting the organisers of the rings. The data scientist sorted by degree. The first account was a ring 4 mule. The next 23 were the library computer's users and one ring 6 member. The fraud analyst knew the library at once, and asked a better question: connected to whom, and through what?"),
  dict(covers="PageRank and closeness", h2="PageRank and closeness: important neighbours, short distances", mins=5,
   lede="PageRank says an account is important when important accounts link to it. Closeness says an account is important when it is near everyone else. Both were built for other kinds of network, and both need care with links that come from shared things.",
   fig=fig("a3b", 320, "Left: five web pages. Three pages link to the middle page with arrows, and the middle page links on to a fourth. A person stands above, a random surfer who follows links. Right: six accounts that share things, joined by plain lines with no direction.", "PageRank was built for links with a direction", [
     label(30, 30, "WEB PAGES: LINKS HAVE A DIRECTION", "H"),
     screen(40, 60, 90, 56, "soft"), screen(330, 60, 90, 56, "soft"), screen(40, 214, 90, 56, "soft"), screen(330, 214, 90, 56, "soft"),
     screen(180, 136, 100, 64, "mint"),
     arrow(134, 104, 176, 140), arrow(326, 104, 284, 140), arrow(134, 226, 176, 196), arrow(284, 196, 326, 226),
     person(208, 52, "soft", .6),
     label(196, 84, "a surfer", "S", "end"),
     label(230, 292, "many links in, from pages with links in: high rank", "S", "middle"),
     line(470, 40, 470, 280, dash=True),
     label(500, 30, "SHARED THINGS: NO DIRECTION", "H"),
     *net({"a": (540, 90, "soft"), "b": (640, 70, "soft"), "c": (760, 96, "soft"), "d": (580, 190, "soft"), "e": (700, 176, "soft"), "f": (810, 210, "soft")}, [("a", "b"), ("a", "d"), ("b", "e"), ("d", "e"), ("c", "e"), ("c", "f"), ("e", "f")]),
     label(670, 262, "a shared device links both ways", "S", "middle"),
     label(670, 280, "so every link points in and out", "S", "middle"),
     label(30, 312, "Schematic. The surfer follows a link with probability 0.85 and jumps to any page with 0.15.", "N")]),
   cards=[("live", "PageRank and the random surfer", 3, "<p>Imagine a person who starts on a random web page and keeps clicking links at random. Sometimes they get bored and jump to any page at all. A page's PageRank is the share of time this surfer spends on it. Pages that many well-visited pages link to score high.</p><p>Brin and Page wrote: \"We usually set d to 0.85.\" That is the chance the surfer follows a link instead of jumping. NetworkX keeps it: \"Damping parameter for PageRank, default=0.85.\" The call is <code>nx.pagerank(G)</code>. The guide also warns that the calculation \"has no guarantee of convergence\": it may not settle on an answer.</p>"),
     ("live", "Closeness: near to everyone", 3, "<p>The NetworkX guide defines closeness as \"the reciprocal of the average shortest path distance to u over all n-1 reachable nodes.\" In plain words: count the steps from an account to every account it can reach, take the average, and turn it upside down. Few steps on average means high closeness.</p><p>Closeness counts only the accounts you can reach. At Quillwork most accounts share nothing, so they reach no one. Closeness is not in the exercise below. <code>nx.closeness_centrality(G)</code> computes it if you want to try it on your own graph.</p>"),
     ("self", "Why direction matters", 2, "<p>A web page chooses its links. A link from a well-known page is a vote, and PageRank counts the votes. Shared-thing links have no direction and nobody chose them: if account A shares a device with B, then B shares it with A.</p><p>On a graph like that, PageRank still runs. It spreads each account's score over its neighbours, and big groups of linked accounts tend to collect a lot of it. It no longer measures votes. Ask what your links mean before you choose a score built for another kind of link.</p>")],
   story="<strong>The surfer who got bored.</strong> In 1998, Sergey Brin and Lawrence Page at Stanford described PageRank as part of a web search engine. They pictured a random surfer who clicks link after link and, now and then, gets bored and jumps to a random page. The chance of carrying on was a setting, d, and they wrote: \"We usually set d to 0.85.\" Almost three decades later, NetworkX still uses 0.85 as its default."),
  dict(covers="betweenness", h2="Betweenness: who sits on the bridges", mins=5,
   lede="Betweenness asks how often an account lies on the shortest path between two others. Accounts that join two groups score high. At Quillwork the strongest bridges are made by an honest place, and a ring where everyone shares one thing has no bridge at all.",
   fig=fig("a3c", 300, "Left: two groups of accounts, the library users and ring 4, joined only through one account in the middle, the bridge. Right: ring 3, six accounts on one payout account, where every account is linked to every other, so no account lies between two others.", "a bridge scores high; a tight ring scores zero", [
     label(30, 30, "A BRIDGE BETWEEN TWO GROUPS", "H"),
     *clique(LG, "soft", 8), *clique(RG, "soft", 8),
     line(228, 148, 171, 150), line(229, 143, 145, 111), line(252, 148, 309, 150), line(251, 143, 335, 111),
     dot(240, 150, 9, "mint"),
     label(240, 100, "the bridge", "B", "middle"),
     label(110, 236, "library users", "S", "middle"), label(370, 236, "ring 4 mules", "S", "middle"),
     label(240, 266, "one mule who also used the library computer", "S", "middle"),
     line(470, 40, 470, 280, dash=True),
     label(500, 30, "RING 3: ALL ON ONE PAYOUT ACCOUNT", "H"),
     *clique(circle(675, 140, 70, 6), "soft"),
     label(675, 248, "every pair is linked directly,", "S", "middle"),
     label(675, 266, "so nobody is between: all score 0", "S", "middle"),
     label(30, 290, "Constructed, simplified: the real library has 22 users and ring 4 has six mules.", "N")]),
   cards=[("live", "What betweenness measures", 3, "<p>The NetworkX guide says: \"Betweenness centrality of a node v is the sum of the fraction of all-pairs shortest paths that pass through v.\" Take every pair of accounts, find the shortest chains of links between them, and count how many pass through the account. The call is <code>nx.betweenness_centrality(G)</code>.</p><p>The idea is old. Linton Freeman published \"A Set of Measures of Centrality Based on Betweenness\" in the journal Sociometry, volume 40, issue 1, starting on page 35, in March 1977. NetworkX cites this paper for the idea.</p>"),
     ("live", "Bridges at Quillwork", 3, table(["Account", "Why it is a bridge", "Honest part"], [["The ring 4 mule", "Joins ring 4 to the library users", "It used a public computer"], ["The last ring 6 member", "Joins the ring 6 chain to the library users", "It used the same computer"], ["A household member", "A person in two households joins both (constructed example)", "All of it"]]) + "<p>In the data, the two strongest bridges are ring accounts. What makes them bridges is an honest place. The mule's link to the library is the least suspicious thing it did. A ring where everyone shares one thing, such as ring 3 or ring 5, has no bridge, so every member scores 0.</p>"),
     ("self", "Big graphs and weights", 2, "<p>Brandes' algorithm, which NetworkX uses, runs \"in O(nm) and O(nm + n2 log n) time on unweighted and weighted networks, respectively\". Here n is the number of nodes, m the number of links, and n2 means n squared. For millions of accounts that is slow, so NetworkX can sample: \"If k is not None, use k sampled nodes as sources for the considered paths.\"</p><p>Watch the weights. The guide says: \"Weights are used to calculate weighted shortest paths, so they are interpreted as distances.\" A weight of 2 from session 2 means a stronger link, but betweenness reads it as a longer one. Leave weights out, or turn them into distances first.</p>")],
   story="<strong>The chain that ended in the library.</strong> At constructed Quillwork, the fraud analyst sorted accounts by betweenness and found members of ring 6 near the top. Ring 6 is a chain: each member shares a device with the next, so every path along it passes through the members in the middle. The last member had once used the library computer, which made it the link between the chain and 22 honest strangers. The high score was real. What it pointed at was a public computer, and the fraud analyst wrote that next to the score.")],
 demo=dict(h2="The centrality card", lede="First guess how the three scores will rank Quillwork's accounts, and test them in the exercise. Then compute degree by hand on a small drawing, fill a centrality card for your own graph, and let a partner find an honest account at the top.",
  fig=fig("a3d", 236, "Four steps: predict and try the three scores in the exercise, compute degree by hand on eight nodes, fill the centrality card, and let a partner name a high-scoring honest account.", "predict, count, fill, challenge", [
     person(46, 36, "soft"), speech(100, 28, 110, 40, "Degree wins?"), label(110, 166, "Predict and try", "L", "middle"), label(110, 184, "7 min", "S", "middle"), arrow(222, 72, 256, 72),
     *net({"a": (282, 48, "mint"), "b": (336, 44, "soft"), "c": (290, 104, "soft"), "d": (352, 100, "soft")}, [("a", "b"), ("a", "c"), ("a", "d"), ("b", "d")]),
     label(316, 166, "Degree by hand", "B", "middle"), label(316, 184, "4 min", "S", "middle"), arrow(380, 72, 416, 72),
     doc(440, 28, 70, 88, "soft", 5), label(475, 166, "Fill the card", "L", "middle"), label(475, 184, "8 min", "S", "middle"), arrow(530, 72, 566, 72),
     person(590, 36, "soft"), speech(646, 28, 180, 40, "This one is honest."), label(706, 166, "Name one", "L", "middle"), label(706, 184, "3 min", "S", "middle"),
     label(30, 222, "A score you cannot explain in your own data should not rank anyone.", "N")]),
  widget='    <div id="gra-bench" data-mode="rank"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Predict and try.</strong> Seven minutes. Write down the order you expect: which of degree, PageRank and betweenness will put the most fraud into a queue of 40? Then try the three in the exercise, and read each result against the base rate of 9%. With Python, run <code>hunt.py</code> in <a href=\"https://github.com/phoebefu6/learn-graph-analytics-with-phoebe/tree/main/starter\">the starter</a> with <code>--method degree</code>, <code>pagerank</code> or <code>betweenness</code>.", "★ The three scores, after you have tried", """
Device and payout links, queue of 40.
Score         Precision  Recall  Caught
degree           45%      50%    18/36
betweenness      25%      28%    10/36
PageRank         23%      25%     9/36
At random: 9%.

All three beat random. None passes the bar.
Degree fills half the queue with library users.
Betweenness finds bridges and chains; tight rings
score 0. Rings are groups, not hubs: session 4
looks for groups and does much better."""),
   ("<strong>Degree by hand.</strong> Four minutes. Take eight nodes from the drawing you made in session 1. Count the links of each node and write the number beside it. Circle the highest. Then ask: is it high because of a ring, or because of a shared place?", "★ Eight Quillwork accounts, counted by hand", """
Six ring 4 mules (m1 to m6) on one device,
two library users (L1, L2) on the library computer.
m6 used both.

m1 to m5   5 links each (the other mules)
m6         7 links (5 mules, L1, L2)   highest
L1, L2     2 links each (each other, m6)

In the full graph, L1 and L2 have degree 23.
A small drawing hides what the crowd adds."""),
   ("<strong>Fill the centrality card.</strong> Eight minutes. One row for each score you might use on your own graph. Say what a high value means in your data, an honest reason it could be high, what you would use it for, and what you would never use it for.", "★ Quillwork's centrality card", """
DEGREE
High means   shares with many accounts
Honest       the library computer, the agency account
Use for      finding public things to drop
Never for    a fraud score on its own

PAGERANK
High means   linked to other well-linked accounts
Honest       big honest groups collect score
Use for      links with a direction, such as payments
Never for    shared-thing links, which have none

BETWEENNESS
High means   joins two groups
Honest       one visit to a public computer
Use for      finding bridges for a person to check
Never for    ranking tight rings: they all score 0

CLOSENESS (not in the exercise)
High means   few steps to everyone it can reach
Honest       a member of a big public group
Never for    graphs where most accounts reach no one"""),
   ("<strong>Name one.</strong> Three minutes. A partner looks at your top five accounts for one score and names one that could be high for an honest reason. Write that reason into the card.",)],
  bad=("A card that ranks suspicion", "Score       Meaning\ndegree      the more links, the more suspicious\nPageRank    the most important accounts are\n            the ring leaders\n\nNo honest reasons. The library users and\nthe selling agency are now the top suspects.")),
 scripts='<script src="../assets/ring-data.js?v=1"></script>\n<script src="../assets/ring-live.js?v=1"></script>\n',
 home_h2="Before session 4", home=["Compute degree and betweenness for your own graph from session 2. List the top ten accounts for each.", "For each of those accounts, write what shared thing gives it the score, and whether an honest reason explains it.", "Find one tight group in your graph where every member links to every other. Check that its members have betweenness 0.", "Bring your centrality card. Session 4 stops ranking single accounts and looks for groups."],
 quiz=[dict(q="The 22 accounts with the highest degree all used one library computer. What should you do?", a=1, o=["Send all 22 to the fraud team, because degree found them", "Treat the computer as a public thing before ranking again", "Switch to PageRank, because it ignores public computers", "Raise the queue to 60, so the rings also get a place"], why="A public thing gives everyone who used it a high degree. Find it and drop it, as in session 2, then rank again. PageRank and a longer queue do not remove the crowd."),
  dict(q="Ring 3's six accounts all share one payout account. Their betweenness is 0. Why?", a=2, o=["Betweenness ignores payout links and counts only devices", "The ring is too small for betweenness to be calculated", "Every pair is linked directly, so no member is between two others", "The library computer takes all the shortest paths in the graph"], why="When every member links to every other, the shortest path between any two is the direct link. No member lies on it, so every member scores 0. Tight rings are invisible to betweenness."),
  dict(q="A colleague wants to use PageRank to find ring leaders in the shared-device graph. What do you say?", a=0, o=["Shared links have no direction, so PageRank does not measure votes", "PageRank is the best score, because search engines use it", "PageRank works, if the damping factor is set to 0.5", "PageRank finds leaders, because important accounts link to them"], why="PageRank was built for links somebody chose, such as web links. Shared-thing links have no direction and nobody chose them. At Quillwork, PageRank does worst of the three scores in the exercise.")],
 sources=[(1, "Degree, closeness, PageRank and betweenness definitions; damping 0.85; sampling with k; weights read as distances", "NetworkX 3.7 documentation, read 18 December 2026"), (1, "We usually set d to 0.85", "Brin and Page, 1998, archived copy of the Stanford page"), (1, "A Set of Measures of Centrality Based on Betweenness", "Freeman, Sociometry 40(1), from page 35, 1977"), (1, "O(nm) time for betweenness", "Brandes, Journal of Mathematical Sociology, 2001"), (1, "Degrees, bridges and the three scores in the exercise", "Calculated from the constructed Quillwork data by a written program; NetworkX gives the same results"), (0, "Quillwork and its stories", "Constructed for teaching")],
 cheat=[("Degree", "How many links. Public things win."), ("PageRank", "Built for links with a direction."), ("Closeness", "Few steps to everyone reachable."), ("Betweenness", "On the paths between groups."), ("Weights are distances", "For betweenness, a strong link is a long one."), ("Important is not suspicious", "Scores find hubs. Rings are groups.")],
 next="Every score ranked single accounts, and none passed the bar. Rings are groups, so session 4 looks for groups: connected groups first, then communities.")
