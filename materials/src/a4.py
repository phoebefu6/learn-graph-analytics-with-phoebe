from pagelib import *
import math
def circle(cx, cy, rad, n, start=90):
    return [(round(cx + rad * math.cos(math.radians(start + 360 * i / n))), round(cy - rad * math.sin(math.radians(start + 360 * i / n)))) for i in range(n)]
LIB = circle(250, 160, 92, 22)
R4 = circle(600, 100, 46, 5, 162)
R6 = [(820, 250), (750, 232), (670, 250), (590, 232), (510, 250)]
MULE, R6L = (432, 108), (424, 236)
def scene(fill_rings):
    out = [screen(222, 138, 56, 40, "soft"), screen(582, 88, 36, 26, "mint" if fill_rings else "soft")]
    for x, y in LIB:
        d = math.hypot(x - 250, y - 158); out.append(line(round(x - (x - 250) / d * 10, 1), round(y - (y - 158) / d * 10, 1), round(x - (x - 250) / d * 52, 1), round(y - (y - 158) / d * 52, 1), color="#C3CDE6"))
    for x, y in R4:
        d = math.hypot(x - 600, y - 101); out.append(line(round(x - (x - 600) / d * 10, 1), round(y - (y - 101) / d * 10, 1), round(x - (x - 600) / d * 26, 1), round(y - (y - 101) / d * 26, 1)))
    out += [line(MULE[0] - 10, MULE[1] + 3, 282, 150), line(MULE[0] + 10, MULE[1] - 2, 552, 100), line(R6L[0] - 10, R6L[1] - 4, 282, 172)]
    for (x1, y1), (x2, y2) in zip([R6L] + R6[::-1][:-1], R6[::-1]):
        d = math.hypot(x2 - x1, y2 - y1); out.append(line(round(x1 + (x2 - x1) / d * 10, 1), round(y1 + (y2 - y1) / d * 10, 1), round(x2 - (x2 - x1) / d * 10, 1), round(y2 - (y2 - y1) / d * 10, 1)))
    rf = "mint" if fill_rings else "soft"
    out += [dot(x, y, 7, "soft") for x, y in LIB] + [dot(x, y, 7, rf) for x, y in R4 + R6] + [dot(*MULE, 7, rf), dot(*R6L, 7, rf)]
    return out
PAGE = dict(
 level=3, accent="the rings", aud=["Data analysts and data scientists", "Light code, or the exercise alone"],
 agenda=["Connected groups, communities, and what a group proves", "the Ring Hunt"],
 desc="Find fraud rings in a graph of accounts: connected groups and their limits, communities with Louvain and Leiden, resolution and random order, and how to check a group before anyone acts on it.",
 sub="Sessions 2 and 3 built the graph and ranked single accounts. Rings are groups, so this session looks for groups: first the simple kind, everything that is connected, then communities, where many links sit inside and few go out. Then you hunt all six of Quillwork's rings in the exercise.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Quillwork, a constructed second-hand marketplace</strong>: 400 seller accounts, 36 of them in six fraud rings, so the <strong>base rate</strong> is 9%. Two accounts are linked when they share a device, a phone or a payout account. A <strong>connected group</strong> holds every account you can reach by following links. A <strong>community</strong> is a group with many links inside and few going out. The exercise on this page calculates 105 designs by written rules. Quillwork and its results are made up. The NetworkX documentation and the research quotes are real, read on 18 December 2026.",
 win="A ring-hunt design with real numbers: which links, which method, the size above which a group counts as a public place, the queue for the fraud team, its precision and recall, and how you would check one flagged group.",
 parts=[
  dict(covers="connected groups", h2="Connected groups are simple, and one link joins too much", mins=5,
   lede="The simplest group is everything that is connected. It needs no settings and gives the same answer every time. Its weakness is that one shared link is enough to join two groups. A single mule who once used the library computer puts a whole ring inside the library.",
   fig=fig("a4a", 340, "The library computer with 22 honest accounts around it. Ring 4 is joined to it through one mule who also used the library computer, and ring 6, a chain, is joined through its last member. A dashed line around all of them marks one connected group of 34 accounts.", "one shared computer puts two rings inside the library", [
     path("M140 46 L848 46 L848 304 L140 304 Z", dash=True, color="#991B1B"),
     *scene(False),
     label(250, 278, "library computer: 22 honest accounts", "S", "middle"),
     label(660, 72, "ring 4: mules on one device", "S"),
     label(560, 288, "ring 6: a chain of shared devices", "S"),
     label(140, 30, "ONE CONNECTED GROUP: 34 ACCOUNTS", "R"),
     label(30, 326, "Constructed. Device and payout links. Over 15 accounts, a group counts as a public place and scores 0.", "N")]),
   cards=[("live", "How a connected group works", 3, "<p>Start at any account. Follow every link, then every link of those accounts, until nothing new appears. Everything you reached is one connected group. NetworkX calls it a connected component: <code>nx.connected_components(G)</code> gives \"A set of nodes in one connected component of the graph.\"</p><p>It has no settings, no randomness, and it is fast. Use it first. It tells you which accounts are tied together at all, and how big the groups are.</p>"),
     ("live", "Why size alone misleads", 3, table(["Connected group at Quillwork, device and payout links", "Accounts", "What it really is"], [["The library, ring 4 and ring 6", "34", "22 honest people and two rings, joined by two accounts"], ["Rings 1 and 2", "12", "Two rings run by one organiser"], ["Rings 3 and 5", "6 each", "Each ring alone"], ["Households", "2 or 3", "Families"]]) + "<p>A rule of thumb helps: a group much bigger than any ring you have seen is probably a public place. In the exercise, a group of more than 15 accounts scores 0. Even so, ranking connected groups by size catches 24 of the 36 fraud accounts in a queue of 40, because rings 4 and 6 are lost inside the library.</p>"),
     ("self", "Paths, for the follow-up", 2, "<p>Once a group is flagged, the fraud analyst asks how two accounts are connected. <code>nx.shortest_path(G, a, b)</code> gives the chain of shared things between them.</p><p>Write that chain into the case file. \"Shares a device with an account that shares a payout account with a known ring\" is evidence a person can check. \"Is in group 17\" is not.</p>")],
   story="<strong>The ring inside the library.</strong> At constructed Quillwork, the first group search used connected groups with device and payout links. The biggest group had 34 accounts, so the fraud analyst opened it expecting a large ring. It was mostly the town library. Hidden in it were six mule accounts on one device, joined to the library because one mule had once checked payouts there, and a chain of six more accounts. One honest-looking link had made two rings disappear into a crowd."),
  dict(covers="communities", h2="Communities: many links inside, few going out", mins=5,
   lede="A community method asks a better question than who is connected. It asks which accounts have more links among themselves than chance would give them. The library, ring 4 and ring 6 then come apart, because the two bridges are only a few links among many.",
   fig=fig("a4b", 340, "The same accounts as before. Now three dashed outlines: the library community with 24 accounts, including the two accounts that used the library computer; ring 4 as a community of five; ring 6 as a community of five.", "the same accounts, split into three communities", [
     path("M140 40 L450 40 L450 300 L140 300 Z", dash=True),
     path("M530 34 L672 34 L672 164 L530 164 Z", dash=True, color="#1D4ED8"),
     path("M490 206 L846 206 L846 276 L490 276 Z", dash=True, color="#1D4ED8"),
     *scene(True),
     label(250, 278, "library community: 24", "S", "middle"),
     label(686, 72, "ring 4: 5", "B"), label(686, 90, "one mule stays", "S"), label(686, 106, "with the library", "S"),
     label(668, 294, "ring 6: 5", "B", "middle"),
     label(30, 326, "Constructed. Louvain on device and payout links. NetworkX gives the same sizes with seeds 0, 1 and 2.", "N")]),
   cards=[("live", "What Louvain does", 3, "<p>Louvain is the most used community method. Its authors describe it: \"Our method is a heuristic method that is based on modularity optimization.\" Modularity counts the links inside each community and compares them with what you would expect if links were placed at random. A heuristic is a method that finds a good answer quickly, without promising the best one.</p><p>It is fast. The authors report that \"identifying communities in a 118 million nodes network took only 152 minutes\". In NetworkX it is <code>nx.community.louvain_communities(G, seed=1)</code>.</p>"),
     ("live", "Two settings that change the answer", 3, "<p><strong>Resolution.</strong> The NetworkX guide says: \"Higher resolution produces smaller communities. Low resolution produces larger communities.\" The default is 1. Rings are small, so a higher resolution can help, and it can also cut a ring in two.</p><p><strong>Order.</strong> The guide also says: \"The order in which the nodes are considered can affect the final output. In the algorithm the ordering happens using a random shuffle.\" Fix the <code>seed</code> so a result can be repeated, and run a few seeds to see whether the groups stay the same. At Quillwork, seeds 0, 1 and 2 give the same communities.</p>"),
     ("self", "Small groups in a big graph", 2, "<p>Modularity has a known blind spot. Fortunato and Barthelemy showed that \"modularity optimization may fail to identify modules smaller than a scale which depends on the total size of the network\". In a graph of millions of accounts, a ring of six can be merged into a bigger community.</p><p>That is why rings 1 and 2 stay together here, and why large graphs are often split first, for example into connected groups, before communities are searched inside each one.</p>")],
   story="<strong>152 minutes.</strong> In 2008, Vincent Blondel and three colleagues in Belgium published the method now called Louvain. They wanted communities in networks far too big for the methods of the time. They reported that \"identifying communities in a 118 million nodes network took only 152 minutes\". That speed made Louvain the default in many tools, including NetworkX. How well connected its groups really are was measured only eleven years later, by the authors of Leiden."),
  dict(covers="checking a group", h2="A community is a lead, not a verdict", mins=5,
   lede="A community method always returns groups, even in a graph with no rings at all. So every flagged group must be checked: what holds it together, whether it stays when the seed changes, and whether an honest reason explains it. Researchers also disagree about which method to trust.",
   fig=fig("a4c", 300, "Left: a Louvain community drawn as one dashed outline that holds two triangles with no link between them, because the account that joined them moved to another community. Right: Leiden splits the same accounts into two connected communities.", "a group whose pieces do not touch is not a group", [
     label(30, 30, "LOUVAIN CAN LEAVE A COMMUNITY IN PIECES", "R"),
     path("M44 56 L384 56 L384 214 L44 214 Z", dash=True, color="#991B1B"),
     *net({"a": (96, 100, "soft"), "b": (150, 82, "soft"), "c": (130, 160, "soft"), "d": (282, 100, "soft"), "e": (336, 82, "soft"), "f": (316, 160, "soft")}, [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("e", "f"), ("d", "f")]),
     dot(214, 250, 9, "red"), line(206, 243, 140, 170, dash=True), line(222, 243, 306, 170, dash=True),
     label(236, 256, "the bridge moved out", "S"),
     arrow(424, 134, 480, 134),
     label(500, 30, "LEIDEN CHECKS EACH ONE IS CONNECTED", "B"),
     path("M500 56 L660 56 L660 214 L500 214 Z", dash=True, color="#1D4ED8"), path("M680 56 L840 56 L840 214 L680 214 Z", dash=True, color="#1D4ED8"),
     *net({"a": (544, 100, "mint"), "b": (606, 82, "mint"), "c": (584, 160, "mint"), "d": (724, 100, "mint"), "e": (786, 82, "mint"), "f": (764, 160, "mint")}, [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("e", "f"), ("d", "f")]),
     label(30, 286, "Schematic, after Traag, Waltman and van Eck, 2019.", "N")]),
   cards=[("live", "Louvain or Leiden", 3, "<p><strong>People disagree here.</strong> The authors of Leiden found that \"the Louvain algorithm may yield arbitrarily badly connected communities.\" In their tests, \"up to 25% of the communities are badly connected and up to 16% are disconnected.\" They built Leiden to fix this, so they report on their own method. NetworkX now says: \"Leiden ensures that the communities are well connected whereas Louvain does not.\"</p><p>Louvain remains the most used, and on many graphs both give the same groups. Leiden is native in NetworkX from version 3.7, and it scores groups by a different measure by default, so its resolution of 1 is not the same as Louvain's.</p>"),
     ("live", "Four checks before a group goes to a person", 3, table(["Check", "Question", "At Quillwork"], [["What holds it", "Which shared things make the links?", "Ring 1: one payout account and two devices"], ["Size", "Is it bigger than any ring you have seen?", "Over 15: probably a public place"], ["Stability", "Does it stay with another seed or resolution?", "Seeds 0, 1 and 2 agree"], ["Honest reason", "Could a household, shop or library explain it?", "The stall: six accounts, one shop phone"]])),
     ("self", "No method is best for every task", 2, "<p>Peel, Larremore and Clauset proved that \"there can be no algorithm that is optimal for all possible community detection tasks.\" They also showed that labels people attach, such as a known fraud ring, \"are not the same as ground truth\".</p><p>For fraud work, that means testing a method on your own data, against rings you have already confirmed, and with honest groups in the test. The exercise below does exactly that on a small scale.</p>")],
   story="<strong>Groups that were not groups.</strong> In 2019, Vincent Traag, Ludo Waltman and Nees Jan van Eck at Leiden University looked closely at the communities Louvain returns. They found that some of them fall apart: the accounts inside have no path between them that stays inside the community. In their tests, up to 16% of the communities were disconnected. They designed a new method that checks and repairs this, and named it after their university.")],
 demo=dict(h2="The Ring Hunt", lede="First pass the bar in the exercise. Then run the same hunt in Python, write your design down, and explain one flagged group to a partner.",
  fig=fig("a4d", 236, "Four steps: pass the bar in the exercise, run the starter with two seeds, write the design with its numbers, and explain one flagged group to a partner.", "pass the bar, run it, write it, explain it", [
     *net({"a": (60, 60, "mint"), "b": (110, 44, "mint"), "c": (96, 104, "mint"), "d": (150, 100, "soft")}, [("a", "b"), ("b", "c"), ("a", "c"), ("c", "d")]),
     label(105, 166, "Pass the bar", "B", "middle"), label(105, 184, "8 min", "S", "middle"), arrow(186, 74, 226, 74),
     screen(246, 36, 110, 76, "soft"), label(301, 166, "Run the starter", "L", "middle"), label(301, 184, "5 min", "S", "middle"), arrow(374, 74, 414, 74),
     doc(440, 28, 70, 88, "soft", 5), label(475, 166, "Write the design", "L", "middle"), label(475, 184, "6 min", "S", "middle"), arrow(530, 74, 570, 74),
     person(596, 40, "soft"), speech(652, 28, 170, 40, "Why is this a ring?"), label(700, 166, "Explain one", "L", "middle"), label(700, 184, "3 min", "S", "middle"),
     label(30, 222, "A group you cannot explain should not reach the fraud team.", "N")]),
  widget='    <div id="gra-bench" data-mode="full"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Pass the bar.</strong> Eight minutes. Before you click, guess which links and which method will win. Change one setting at a time. Find a design that catches at least 27 of the 36 fraud accounts, with at least 6 in 10 of the queue being fraud. Then find the best one.", "★ What passes, after you have tried", """
8 of the 105 designs pass. All use a queue of 40.

Links             Method                     Caught  Precision
device + payout   Louvain                     34/36    85%
all three         Louvain                     30/36    75%
payout only       degree, group or Louvain    27/36    68%
phone + payout    degree, group or Louvain    27/36    68%

Payout links alone miss ring 4 (mules on one device).
Adding devices brings in the library, and only Louvain
splits it off. PageRank and betweenness never pass.
A queue of 20 cannot pass: it holds at most 20 of 36.
A queue of 60 cannot pass: at most 36 of 60 are fraud."""),
   ("<strong>Run the starter.</strong> Five minutes. In <a href=\"https://github.com/phoebefu6/learn-graph-analytics-with-phoebe/tree/main/starter\">the starter</a>, run <code>make_data.py</code>, then <code>hunt.py</code> with your best design and two different seeds. If you have NetworkX 3.7 or newer, try <code>--method leiden</code> too. On paper: write down which numbers you expect before you run.", "★ Quillwork, device and payout, Louvain, queue 40", """
400 accounts, 430 links (device,payout), method louvain, queue 40
caught 34 of 36 fraud accounts: recall 94%
queue that is fraud: precision 85%   at random: 9%
in the queue: honest 6, ring 1 6, ring 2 6, ring 3 6,
              ring 4 5, ring 5 6, ring 6 5

Seeds 1, 2 and 3 give the same result here.
A bigger, messier graph will not be so kind."""),
   ("<strong>Write the design.</strong> Six minutes. One line each, with a number where there can be one. This is what you would hand to the fraud team.", "★ Quillwork's ring-hunt design", """
Links       same device, same payout account
            (not phone: the market stall shares one)
Method      Louvain, resolution 1, seed fixed;
            three seeds must agree
Public      a group over 15 accounts is a public place
Queue       40 accounts a day for 2 fraud analysts
Result      34 of 36 caught, 85% of the queue is fraud,
            against a base rate of 9%
Misses      one mule and one chain member who sit
            in the library community
Check       every group: what holds it, size, seeds,
            honest reason"""),
   ("<strong>Explain one.</strong> Three minutes. Pick one flagged group. A partner plays the fraud analyst and asks why it is a ring. Answer only with the shared things that link it. If you cannot, it should not be in the queue.",)],
  bad=("A design that hopes", "We run community detection on all the data\nand send the biggest groups to the fraud team.\n\nWhich links? Which method and which seed?\nHow big is too big? How many can the team check?\nHow much of the queue will be fraud?")),
 scripts='<script src="../assets/ring-data.js?v=1"></script>\n<script src="../assets/ring-live.js?v=1"></script>\n',
 home_h2="Before session 5", home=["Run a community method on your own graph from session 2, with three seeds. Note which groups stay the same.", "For the three biggest groups, write what holds each one together, and whether an honest reason explains it.", "If you have confirmed cases, count how many fall in flagged groups, and how big the groups are. That is your first precision and recall.", "Note any group that a person already knew about. Session 5 shows why those make tests look better than they are."],
 quiz=[dict(q="Connected groups put two rings inside a group of 34 with a library computer. What is the best next step?", a=2, o=["Lower the size cap, so the group of 34 is ranked again", "Remove the library computer's links from the data by hand", "Use a community method, so the few bridges do not join them", "Rank the group's accounts by betweenness, to find the bridges"], why="A community method separates groups that are joined by only a few links. Removing data by hand hides the problem, and raising or lowering the cap only changes which crowd is ranked."),
  dict(q="Louvain gives different groups with seed 1 and seed 7. What does that tell you?", a=0, o=["Those groups are not stable, so check them before acting", "Seed 1 is right, because it was the first one you ran", "The graph has an error, because results should not change", "Louvain is broken, so switch to connected groups for good"], why="Louvain visits nodes in a random order, and the NetworkX guide says this can change the result. Groups that move with the seed are weak evidence. Groups that stay are stronger."),
  dict(q="A colleague says the community method found 40 rings, so there are 40 rings. What do you answer?", a=3, o=["Agree, because modularity measures how real a group is", "Agree, if the method was Leiden rather than Louvain", "Disagree, because community methods cannot find rings", "Disagree: they are 40 leads, and each needs a check"], why="Community methods return groups in any graph, including honest households and shops. Peel and others showed that no method is best for every task. A group becomes a ring when a person has checked what holds it together.")],
 sources=[(1, "Connected components; Louvain resolution and random order; Leiden native in 3.7", "NetworkX 3.7 documentation and release notes, read 18 December 2026"), (1, "Louvain: a heuristic based on modularity; 118 million nodes in 152 minutes", "Blondel and others, Journal of Statistical Mechanics, 2008"), (1, "Up to 25% badly connected and up to 16% disconnected", "Traag, Waltman and van Eck, Scientific Reports, 2019. The authors created Leiden"), (1, "The resolution limit of modularity", "Fortunato and Barthelemy, PNAS, 2007"), (1, "No algorithm is best for all community tasks; labels are not ground truth", "Peel, Larremore and Clauset, Science Advances, 2017"), (1, "All 105 designs", "Calculated in the page by written rules. A separate Python program, and NetworkX itself, give the same results"), (0, "Quillwork and its stories", "Constructed for teaching")],
 cheat=[("Connected first", "No settings, but one link joins too much."), ("Size has a ceiling", "Far bigger than any ring: a public place."), ("Communities", "More links inside than chance gives."), ("Fix the seed", "Then check that other seeds agree."), ("Louvain or Leiden", "Leiden keeps every group connected."), ("A lead, not a verdict", "Explain what holds the group.")],
 next="The rings you know are found. Session 5 turns to the next link and to features for a model, and shows how a test can leak the answer.")
