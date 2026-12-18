from pagelib import *
def ring6(cx, cy, rad, fill="soft", hub=None):
    import math
    pts = {f"n{i}": (round(cx + rad * math.cos(math.radians(90 + 60 * i))), round(cy - rad * math.sin(math.radians(90 + 60 * i))), fill) for i in range(6)}
    return pts
PAGE = dict(
 level=1, accent="in the links", aud=["Data analysts and data scientists", "Light code, or paper"],
 agenda=["Rows, links, and the questions only links answer", "your relationship questions"],
 desc="See why some answers live in the links between records, not in the records: nodes, links, groups and the four kinds of question a graph answers, with a constructed marketplace and its fraud rings.",
 sub="Every account in a table can look normal, while six of them quietly pay out to the same bank account. A table shows you rows. A graph shows you who is connected to whom. Today you learn to see the second picture, and to write down the questions only it can answer.",
 intro_h2="Where we start",
 intro="The running example is <strong>Quillwork, a constructed second-hand marketplace</strong> with 400 seller accounts. 36 of them belong to six fraud rings. In graph words, each account is a <strong>node</strong>, and a <strong>link</strong> (also called an edge) joins two accounts that share something: a device, a phone, or a payout account, the bank account that receives the money. The company, its accounts and all results are made up. The methods, the NetworkX documentation and the quotes from research are real, read on 18 December 2026.",
 win="A list of the relationship questions your team asks, each with its nodes, its links, and the honest reasons a link could exist.",
 parts=[
  dict(covers="rows and links", h2="Some answers are not in any row", mins=5,
   lede="A table describes each record on its own line. Fraud rings hide well in tables, because each account on its own looks ordinary. What gives them away is what they share. To see that, you turn the rows into a picture of links.",
   fig=fig("a1a", 318, "Left: six account rows in a table, each looking normal. Right: the same six accounts drawn as nodes, all linked to one payout account, drawn as a stack of coins in the middle.", "the same six accounts, as rows and as links", [
     label(30, 30, "AS ROWS: EACH ONE LOOKS FINE", "H"),
     *[x for r in range(6) for x in (bar(30, 46 + r * 34, 64, 24, "soft"), bar(102, 46 + r * 34, 120, 24, "soft"), bar(230, 46 + r * 34, 90, 24, "soft"))],
     label(62, 268, "account", "S", "middle"), label(162, 268, "sales, reviews", "S", "middle"), label(275, 268, "payout", "S", "middle"),
     arrow(350, 150, 420, 150),
     label(470, 30, "AS LINKS: THEY SHARE ONE PAYOUT ACCOUNT", "B"),
     stack(616, 118, 64, 58, "mint"),
     *net({**{f"a{i}": (x, y, "soft") for i, (x, y) in enumerate([(520, 80), (520, 214), (648, 62), (648, 236), (776, 80), (776, 214)])}},
          [], r=14),
     line(533, 89, 612, 132), line(533, 205, 612, 162), line(648, 77, 648, 114), line(648, 222, 648, 180), line(763, 89, 684, 132), line(763, 205, 684, 162),
     label(648, 268, "one payout account", "S", "middle"),
     label(30, 304, "Constructed: ring 3 of Quillwork. Nothing in any single row is unusual.", "N")]),
   cards=[("live", "The words you need", 3, table(["Word", "Meaning", "At Quillwork"], [["Node", "One thing in the graph", "A seller account"], ["Link, or edge", "A connection between two nodes", "Two accounts share a device, a phone or a payout account"], ["Degree", "How many links a node has", "How many other accounts share something with it"], ["Connected group", "Nodes that can reach each other through links", "Every account tied together by sharing, step by step"], ["Community", "A group with many links inside and few outside", "Usually a ring, a household, or one shared place"]]) + "<p>Graph people also say component for a connected group, and vertex for a node. They mean the same.</p>"),
     ("live", "Who shares at Quillwork", 3, "<p>Of the 400 accounts, 159 share at least one thing with another account. All 36 fraud accounts are among them. So are 123 honest ones.</p><p>That second number is the hard part of graph work on fraud. Sharing is the clue that finds rings, and sharing is also normal life. A graph does not tell you who is guilty. It tells you where to look, and how much to trust what you see.</p>"),
     ("self", "Where the links come from", 2, "<p>Quillwork has no table called links. It has one row for each thing an account uses: account 383 uses device <code>dr4</code>, account 384 uses the same device. Two accounts are linked when they share a value.</p><p>So the graph is something you build, by choosing which shared things count. Session 2 builds it and shows that this choice matters more than any algorithm.</p>")],
   story="<strong>The refunds that looked normal.</strong> At constructed Quillwork, the support team reviewed six new seller accounts one by one after a run of refund complaints. Each had a few sales, a few good reviews and a normal bank account. Each was closed as fine. A fraud analyst later put the payout accounts side by side, and all six were the same. The rows had been checked. The link between them had not, because no row contains it."),
  dict(covers="four questions", h2="Four questions only links can answer", mins=5,
   lede="Most graph work answers one of four questions. Who is connected to whom? Who is important in the network? Which groups belong together? Which link will appear next? Each question has its own family of methods, and each has its own way of misleading you.",
   fig=fig("a1b", 300, "Four small graphs. Connected: two separate groups. Important: one node with many links highlighted. Groups: two tight clusters joined by one link. Next link: two nodes with many shared neighbours and a dashed line between them.", "four questions, four kinds of answer", [
     *net({"a": (70, 80, "mint"), "b": (130, 60, "mint"), "c": (110, 130, "mint"), "d": (170, 140, "soft"), "e": (190, 80, "soft")}, [("a", "b"), ("a", "c"), ("b", "c"), ("d", "e")]),
     label(130, 196, "Connected?", "B", "middle"), label(130, 214, "groups that reach each other", "S", "middle"), label(130, 230, "session 2", "S", "middle"),
     *net({"h": (350, 105, "mint"), "1": (300, 60, "soft"), "2": (400, 60, "soft"), "3": (290, 140, "soft"), "4": (410, 150, "soft"), "5": (350, 170, "soft")}, [("h", "1"), ("h", "2"), ("h", "3"), ("h", "4"), ("h", "5")]),
     label(350, 214, "Important?", "B", "middle"), label(350, 232, "who sits at the centre", "S", "middle"), label(350, 248, "session 3", "S", "middle"),
     *net({"p": (500, 70, "mint"), "q": (540, 110, "mint"), "r": (500, 140, "mint"), "s": (610, 80, "soft"), "t": (650, 130, "soft"), "u": (600, 150, "soft")}, [("p", "q"), ("q", "r"), ("p", "r"), ("q", "s"), ("s", "t"), ("t", "u"), ("s", "u")]),
     label(575, 196, "Grouped?", "B", "middle"), label(575, 214, "many links inside, few out", "S", "middle"), label(575, 230, "session 4", "S", "middle"),
     *net({"x": (730, 70, "mint"), "y": (830, 70, "mint"), "m1": (760, 140, "soft"), "m2": (800, 140, "soft")}, [("x", "m1"), ("x", "m2"), ("y", "m1"), ("y", "m2")]),
     line(742, 70, 818, 70, dash=True),
     label(780, 196, "Next link?", "B", "middle"), label(780, 214, "two share many friends", "S", "middle"), label(780, 230, "session 5", "S", "middle"),
     label(30, 286, "Schematic. Pale aqua marks what each question is looking for.", "N")]),
   cards=[("live", "The question decides the method", 3, table(["Question", "Typical method", "At Quillwork"], [["Who is connected to whom?", "Connected groups, shortest paths", "Which accounts are tied together at all"], ["Who is important?", "Degree, PageRank, betweenness, closeness", "Which account sits in the middle of the sharing"], ["Which groups belong together?", "Community methods such as Louvain and Leiden", "Which accounts form a ring"], ["Which link comes next?", "Common neighbours, Adamic-Adar", "Which accounts will start sharing soon"]]) + "<p>Write the question first. A method that answers a different question gives a precise number about the wrong thing.</p>"),
     ("live", "An old idea with a famous club", 3, "<p>Studying groups through their links is older than computers. In the 1970s, the anthropologist Wayne Zachary watched a karate club. As Girvan and Newman later summarised: \"Zachary observed 34 members of a karate club over a period of two years.\" A conflict split the club in two, and the split followed the friendships he had recorded.</p><p>The club became the standard test for community methods. NetworkX still ships it as <code>nx.karate_club_graph()</code>, with each member labelled by the side they joined.</p>"),
     ("self", "Graph databases are a separate subject", 2, "<p>Storing a graph, querying it with Cypher or SPARQL, and modelling many kinds of entity are covered in <a href=\"https://phoebefu6.github.io/learn-knowledge-graphs-with-phoebe/\">Knowledge Graphs</a>. Its session 5 gives a short tour of centrality and communities.</p><p>Here you go deeper on the analysis: which links to trust, what each score really measures, how to find groups, and how to check the result against the base rate.</p>")],
   story="<strong>A club that split along its friendships.</strong> Wayne Zachary recorded which members of a university karate club met outside the club. When the instructor and the club's officer fell out, the instructor left and started a new club, and about half of the members followed him. Girvan and Newman later showed that a community method, given only the friendships, recovers almost exactly who went where. Zachary's paper was published in 1977. Researchers still use his 34 members to test new methods today."),
  dict(covers="evidence, not proof", h2="A link is evidence, not proof", mins=5,
   lede="Fraud rings share devices and bank accounts. So do families, libraries and shops. Before you rank anything, write down the honest reasons a link could exist, and count how much fraud there is at all. Both numbers decide how good a result really is.",
   fig=fig("a1c", 330, "Left: many people around one library computer, all honest. Right: six accounts that share both a device and a payout account, drawn as nodes around a screen and a stack of coins. Both look like a tight group in the graph.", "the library computer and a ring look alike", [
     label(30, 30, "THE LIBRARY COMPUTER: 22 HONEST ACCOUNTS", "H"),
     screen(150, 110, 110, 70, "soft"),
     person(40, 52, "soft", .7), person(90, 44, "soft", .7), person(150, 40, "soft", .7), person(210, 40, "soft", .7), person(270, 44, "soft", .7), person(320, 52, "soft", .7),
     person(40, 196, "soft", .7), person(96, 210, "soft", .7), person(156, 216, "soft", .7), person(216, 216, "soft", .7), person(276, 210, "soft", .7), person(330, 196, "soft", .7),
     label(205, 284, "one device, shared by people who never met", "S", "middle"),
     line(440, 40, 440, 290, dash=True),
     label(480, 30, "RING 1: SIX ACCOUNTS", "B"),
     stack(626, 46, 54, 44, "mint"), label(694, 72, "one payout account", "S"),
     *net({f"r{i}": (x, 150, "mint") for i, x in enumerate([510, 566, 622, 678, 734, 790])}, [], r=11),
     line(510, 136, 618, 96),
     line(566, 136, 632, 96),
     line(622, 136, 646, 96),
     line(678, 136, 660, 96),
     line(734, 136, 674, 96),
     line(790, 136, 688, 96),
     screen(516, 204, 100, 56, "soft"), screen(684, 204, 100, 56, "soft"),
     line(510, 164, 532, 198),
     line(566, 164, 566, 198),
     line(622, 164, 600, 198),
     line(678, 164, 700, 198),
     line(734, 164, 734, 198),
     line(790, 164, 768, 198),
     label(650, 284, "each shares one of two devices, and all share one payout account", "S", "middle"),
     label(30, 316, "Constructed. In the graph both are tight groups. Only one is a ring.", "N")]),
   cards=[("live", "Honest reasons to share", 3, table(["Honest group at Quillwork", "Shares", "Accounts"], [["Households", "A device, sometimes a joint account or a phone", "40 households of 2 or 3"], ["The library computer", "One device", "22"], ["A market stall", "One shop phone", "6"], ["A selling agency", "One business payout account", "5"]]) + "<p>Researchers at Ant Financial, which runs a large payment platform, found that attackers give themselves away by \"device aggregation\": many accounts on few devices. They also warn: \"It is quite common that normal accounts share the same IP address with malicious accounts\". The same is true of devices and phones.</p>"),
     ("live", "Count against the base rate", 3, "<p>36 of 400 accounts are fraud: 9%. That is the <strong>base rate</strong>. A list of accounts picked at random would be about 9% fraud.</p><p>Two numbers describe any list you hand to the fraud team. <strong>Precision</strong>: how much of the list is fraud. <strong>Recall</strong>: how much of all the fraud is on the list. A list that is 27% fraud sounds poor, and it is three times better than random. A list that is 90% fraud sounds great, and it may hold only a few of the 36.</p>"),
     ("self", "A lead goes to a person", 2, "<p>In practice, a graph method produces leads: accounts a fraud analyst should check. The analyst looks at the orders, the messages and the money before anything is frozen.</p><p>So the useful question is not whether the method is right. It is whether the list it makes is worth a person's day. Session 6 writes that decision down.</p>")],
   story="<strong>The rule that found the library.</strong> At constructed Quillwork, the first graph rule the fraud team tried was simple: flag every account that shares a device with five or more other accounts. It flagged 30 accounts. Eight were fraud, three times the base rate. The other 22 were honest, and most of them had once used the computer in the town library. The fraud analyst stopped the freeze before it went out, and wrote the library down as the first honest reason to share.")],
 demo=dict(h2="Your relationship questions", lede="Use data from your own work: customers, employees, suppliers, accounts or machines, and what they share. If you have none, use Quillwork's. Paper is enough.",
  fig=fig("a1d", 236, "Four steps: list the questions, name the nodes and links, draw one small graph from real rows, and list the honest reasons a link could exist.", "list, name, draw, doubt", [
     doc(60, 30, 66, 84, "soft", 5), label(93, 166, "List questions", "L", "middle"), label(93, 184, "6 min", "S", "middle"), arrow(156, 72, 196, 72),
     *net({"a": (236, 50, "mint"), "b": (290, 50, "soft"), "c": (236, 104, "soft"), "d": (290, 104, "soft")}, [("a", "b"), ("a", "c"), ("b", "d")]),
     label(263, 166, "Nodes and links", "B", "middle"), label(263, 184, "5 min", "S", "middle"), arrow(330, 72, 370, 72),
     screen(390, 34, 110, 76, "soft"), label(445, 166, "Draw one", "L", "middle"), label(445, 184, "6 min", "S", "middle"), arrow(520, 72, 560, 72),
     person(590, 36, "soft"), speech(646, 28, 170, 40, "Could it be honest?"), label(700, 166, "Doubt each link", "L", "middle"), label(700, 184, "5 min", "S", "middle"),
     label(30, 222, "A question you cannot draw is not yet a graph question.", "N")]),
  steps=[("<strong>List the questions.</strong> Six minutes. Write five questions your team asks, or should ask, about who is connected to whom. Use real words from your work. Mark each with one of the four kinds: connected, important, grouped, next link.", "★ Quillwork's list", """
1 Which seller accounts are tied together by
  shared devices or payout accounts?        connected
2 Which account sits in the middle of the
  sharing?                                   important
3 Which groups of accounts act as one?       grouped
4 Which new account will join a ring next?   next link
5 Which buyers keep paying the same sellers? grouped"""),
   ("<strong>Name the nodes and links.</strong> Five minutes. For each question: what is a node, what is a link, and where in your data does the link come from? If a link needs a join of two tables, write the join in words.", "★ Quillwork's answer for question 1", """
Node   a seller account
Link   two accounts share a value in links.csv:
       same device, same phone, or same payout account
From   one row per account and thing used;
       accounts that share a value are linked
Not    messages between accounts: we have none"""),
   ("<strong>Draw one.</strong> Six minutes. Take eight to twelve real records and draw the graph by hand: circles for nodes, lines for links. Mark the group that surprises you.", "★ What a Quillwork drawing showed", """
Accounts 383 to 388 share device dr4.
Account 388 also used d-library.
Through 388, the whole ring touches
22 library users.

Surprise: the ring and the library
look like one big group."""),
   ("<strong>Doubt each link.</strong> Five minutes. For each kind of link, write the honest reasons it could exist, and roughly how often. These become the traps your method must avoid.", "★ Quillwork's honest reasons", """
Same device    a household, the library computer
Same phone     a couple, the market stall's shop phone
Same payout    a joint account, the selling agency
Base rate      36 of 400 accounts are fraud: 9%""")],
  bad=("A question that is really a row", "Which accounts have more than 10 refunds?\nWhich sellers joined this month?\n\nBoth are filters on one table.\nNo link between two records is needed.\nA graph adds nothing to them.")),
 home_h2="Before session 2", home=["Finish your five questions and pick the one that matters most to your team.", "Find the table, or tables, where its links live. Note the columns that hold the shared values.", "Count roughly how many records you have and how many are the kind you hunt for. That is your base rate.", "Bring the honest reasons list. Session 2 decides which links to trust."],
 quiz=[dict(q="A manager asks for a graph showing which sellers have the most refunds. What do you say?", a=1, o=["A graph is a good choice, because refunds are links", "A sorted table answers it, because no link is needed", "A graph is needed, because refunds come from buyers", "A table cannot answer it, because sellers are nodes"], why="Most refunds is a count on each seller's own rows. A graph helps when the answer depends on what records share or how they connect."),
  dict(q="A rule flags 30 accounts, and 8 of them are fraud. In all, 36 of 400 accounts are fraud. How good is the list?", a=3, o=["Poor, because 27% is far below half", "Good, because 8 frauds were found at once", "Useless, because 22 honest accounts were flagged", "About three times better than random, and still mostly honest"], why="The base rate is 9%, so a random list of 30 holds about 3 frauds. 27% is three times better. It is also 73% honest accounts that a person must check."),
  dict(q="Twenty-two accounts share one device. What should you do first?", a=0, o=["Find out what the device is before treating it as a clue", "Freeze all 22, because sharing a device is a sign of fraud", "Delete the device from the data, because it is noise", "Rank the 22 by degree, because the method will decide"], why="A device shared by many can be a library computer or a shop. Knowing the honest reason tells you whether the link is evidence or noise, before any method runs.")],
 sources=[(1, "Zachary observed 34 members of a karate club", "Girvan and Newman, PNAS 2002, summarising Zachary 1977, Journal of Anthropological Research 33(4)"), (1, "Device aggregation as a weakness of attackers; honest accounts share IPs too", "Liu and others, GEM, 2018. The authors work at Ant Financial, which runs the payment platform they study"), (1, "karate_club_graph and its club labels", "NetworkX 3.7 documentation, read 18 December 2026"), (1, "159 linked accounts, the five-device rule and its 30 accounts", "Calculated from the constructed Quillwork data by a written program"), (0, "Graph databases and queries", "In the course Knowledge Graphs"), (0, "Quillwork and its stories", "Constructed for teaching")],
 cheat=[("Node and link", "A record, and what two records share."), ("Rows hide rings", "Each account alone looks fine."), ("Four questions", "Connected, important, grouped, next link."), ("Sharing is normal", "Households, libraries, shops share too."), ("Base rate first", "36 of 400 is 9%: judge every list against it."), ("A lead, not a verdict", "A person checks before anything is frozen.")],
 next="You know which questions need links. Session 2 builds the graph from tables, and shows that choosing which links count matters more than any algorithm.")
