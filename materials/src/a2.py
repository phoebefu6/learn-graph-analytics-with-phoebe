from pagelib import *
PAGE = dict(
 level=2, accent="from tables", aud=["Data analysts and data scientists", "Light code, or the exercise alone"],
 agenda=["Rows to a graph, which links count, what to drop", "the link table"],
 desc="Turn a table of accounts and the things they use into a graph: two-part graphs and their projection, which kinds of link find rings and which bring in honest sharing, weights, and what to drop before any method runs.",
 sub="Nobody hands you a graph. You build it from tables, and every choice you make while building it decides what any method can find later. Today you turn rows into links, test which kinds of link find Quillwork's rings, and write down which links you trust and which you drop.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Quillwork, a constructed second-hand marketplace</strong>: 400 seller accounts, 36 of them in six fraud rings, so the <strong>base rate</strong> (how much fraud there is at all) is 9%. A <strong>node</strong> is one account or one thing, and a <strong>link</strong> (or edge) is a connection between two nodes. A <strong>connected group</strong> holds the nodes that can reach each other through links. <strong>Precision</strong> is how much of the fraud team's queue is fraud, and <strong>recall</strong> is how much of the fraud is in the queue. Quillwork, its accounts, rings and all results are constructed. The NetworkX documentation and the research quotes are real, read on 18 December 2026.",
 win="A link table for your own data: each kind of link, where it comes from, the honest reasons it could exist, and whether you trust it, weight it down or drop it, with one line on why.",
 parts=[
  dict(covers="rows to a graph", h2="From rows to a graph", mins=5,
   lede="Quillwork's data has one row for each account and each thing it uses: a device, a phone or a payout account. That table is already a graph with two kinds of node. You turn it into a graph of accounts by linking two accounts whenever they share a thing.",
   fig=fig("a2a", 320, "Left: rows of a table with three columns, account, kind and value. Middle: the same rows as a two-part graph, four accounts on the left and three things on the right, a device, a phone and a payout account. Right: the account graph after projection. Accounts A and B share two things, so their link has weight 2 and is drawn thicker.", "a table of rows becomes a two-part graph, then a graph of accounts", [
     label(30, 30, "1 ROWS", "H"),
     *[x for r in range(6) for x in (bar(30, 50 + r * 32, 50, 22, "soft"), bar(88, 50 + r * 32, 50, 22, "soft"), bar(146, 50 + r * 32, 60, 22, "soft"))],
     label(55, 264, "account", "S", "middle"), label(113, 264, "kind", "S", "middle"), label(176, 264, "value", "S", "middle"),
     arrow(222, 140, 262, 140),
     label(280, 30, "2 TWO-PART GRAPH", "H"),
     *net({"A": (312, 70, "soft"), "B": (312, 120, "soft"), "C": (312, 170, "soft"), "D": (312, 220, "soft")}, []),
     label(294, 74, "A", "L", "end"), label(294, 124, "B", "L", "end"), label(294, 174, "C", "L", "end"), label(294, 224, "D", "L", "end"),
     screen(460, 52, 64, 44, "soft"), phone(476, 118, 32, 50, "soft"), stack(460, 190, 64, 44, "soft"),
     line(325, 70, 455, 74), line(325, 75, 455, 206), line(325, 117, 455, 80), line(325, 124, 455, 212),
     line(325, 166, 455, 86), line(325, 172, 471, 140), line(325, 218, 471, 152),
     label(312, 264, "accounts", "S", "middle"), label(492, 264, "things", "S", "middle"),
     arrow(548, 140, 590, 140),
     label(620, 30, "3 ACCOUNT GRAPH", "B"),
     path("M682 90 L786 90", color="#1D4ED8", w=5),
     line(674, 102, 732, 158), line(796, 102, 748, 158), line(740, 182, 740, 214),
     *net({"A": (664, 90, "mint"), "B": (806, 90, "mint"), "C": (740, 170, "mint"), "D": (740, 226, "mint")}, []),
     label(650, 94, "A", "L", "end"), label(822, 94, "B", "L"), label(756, 174, "C", "L"), label(756, 230, "D", "L"),
     label(735, 76, "weight 2", "A", "middle"), label(688, 140, "1", "A", "end"), label(792, 140, "1", "A"), label(728, 202, "1", "A", "end"),
     label(735, 264, "linked if they share a thing", "S", "middle"),
     label(30, 304, "Schematic. A and B share a device and a payout account; C shares the device with them and a phone with D.", "N")]),
   cards=[("live", "Two kinds of node, then one", 3, "<p>A graph with two kinds of node, where links only join one kind to the other, is called <strong>bipartite</strong>, or two-part. Here one side is accounts, the other side is things. Account 1 uses device <code>dh0</code>: that row is one link.</p><p>The fraud team asks about accounts, so you <strong>project</strong> the graph onto accounts. The NetworkX guide says the accounts \"are connected in G if they have a common neighbor in B.\" In plain words: two accounts are linked when they share a thing. In NetworkX that is <code>bipartite.projected_graph</code>.</p>"),
     ("live", "Quillwork in numbers", 3, table(["Step", "Count", "What it means"], [["Rows in <code>links.csv</code>", "1,208", "408 device rows, 400 phone rows, 400 payout rows"], ["Different things", "1,058", "Most things are used by one account only"], ["Things shared by two or more accounts", "81", "Only these make links"], ["Account links, all three kinds", "445", "After projection onto accounts"], ["Account links, device and payout only", "430", "The graph sessions 3 and 4 use"]]) + "<p>Notice how few things are shared. A thing used by one account makes no link at all. The whole graph comes from 81 shared things.</p>"),
     ("self", "Weights: how much two accounts share", 2, "<p>Two accounts can share more than one thing. <code>bipartite.weighted_projected_graph</code> keeps that count, \"with weights representing the number of shared neighbors\". A weight of 2 means two shared things.</p><p>If you build the links yourself with a join of the table to itself on kind and value, you get the same graph: one row for each pair of accounts and shared thing. Joins in pandas are taught in <a href=\"https://phoebefu6.github.io/learn-python-data-analysis-with-phoebe/\">Python Data Analysis</a>. Count the rows for each pair, and you have the weight.</p>")],
   story="<strong>The links nobody had built.</strong> At constructed Quillwork, the data scientist was asked for a graph of seller accounts. There was no table of links to load. There were three tables: devices seen at login, phones used to sign up, and payout accounts. The data scientist stacked them into one long table, one row per account and thing, and let the projection do the rest. The first version took an afternoon. Deciding which of the three kinds to keep took the next two weeks."),
  dict(covers="which links count", h2="Which links count", mins=5,
   lede="Every kind of link brings in rings, and every kind also brings in people who share for honest reasons. Which links you keep decides what any method can find. Choosing them matters more than choosing the method.",
   fig=fig("a2b", 320, "Three columns, one for each kind of thing: a device, a phone and a payout account. Under each, a small ring of fraud accounts and a small group of honest accounts both connect to the thing. Device: rings 1, 2, 4 and 6, and households and the library. Phone: ring 5, and the market stall and some couples. Payout: rings 1, 2, 3, 5 and 6, and joint accounts and the selling agency. On the right, a bar chart: with device links alone and a queue of 40, 30% of the queue is fraud and 33% of the fraud is caught, against 9% at random.", "every kind of link brings rings and honest sharing", [
     *[x for cx, head, obj, rings, honest in [
        (110, "DEVICE", screen(75, 46, 70, 46, "soft"), "rings 1, 2, 4, 6", "households, library"),
        (290, "PHONE", phone(274, 42, 32, 52, "soft"), "ring 5", "stall, some couples"),
        (470, "PAYOUT ACCOUNT", stack(438, 46, 64, 46, "soft"), "rings 1, 2, 3, 5, 6", "joint accounts, agency")]
       for x in [label(cx, 30, head, "H", "middle"), obj,
                 line(cx - 6, 102, cx - 40, 132), line(cx + 6, 102, cx + 40, 132),
                 *net({"a": (cx - 48, 144, "mint"), "b": (cx - 66, 176, "mint"), "c": (cx - 30, 176, "mint")}, [("a", "b"), ("a", "c"), ("b", "c")], r=7),
                 *net({"a": (cx + 48, 144, "soft"), "b": (cx + 30, 176, "soft"), "c": (cx + 66, 176, "soft")}, [("a", "b"), ("a", "c"), ("b", "c")], r=7),
                 label(cx - 48, 206, "ring", "B", "middle"), label(cx + 48, 206, "honest", "S", "middle"),
                 label(cx, 236, rings, "L", "middle"), label(cx, 254, honest, "S", "middle")]],
     line(580, 40, 580, 270, dash=True),
     label(604, 30, "DEVICE LINKS ALONE, QUEUE 40", "H"),
     label(604, 66, "at random", "S"), bar(604, 74, 20, 22, "tint"), label(632, 90, "9%", "A"),
     label(604, 124, "precision: queue that is fraud", "S"), bar(604, 132, 66, 22, "mint"), label(678, 148, "30%", "A"),
     label(604, 182, "recall: fraud that is caught", "S"), bar(604, 190, 73, 22, "soft"), label(685, 206, "33%", "A"),
     label(30, 304, "Constructed. Connected groups, groups over 15 score 0. Better than random, and far from the bar.", "N")]),
   cards=[("live", "Each kind, and its honest twin", 3, table(["Kind of link", "Rings that share it", "Honest groups that share it"], [["Device", "Rings 1, 2, 4 and 6", "40 households (2 or 3 accounts), the library computer (22 accounts)"], ["Phone", "Ring 5", "The market stall's shop phone (6 accounts), some couples"], ["Payout account", "Rings 1, 2, 3, 5 and 6", "Joint accounts in 14 households, the selling agency (5 accounts)"]]) + "<p>No kind is clean. The question is which kind gives you most rings for the fewest honest groups, and whether a method can tell them apart.</p>"),
     ("live", "One number, read against the base rate", 3, "<p>Take device links alone. Rank connected groups by size, with groups over 15 counted as public places, and send the top 40 accounts to the fraud team. 30% of that queue is fraud, and it holds 33% of all fraud.</p><p>30% is more than three times the base rate of 9%, so device links carry real signal. It is still far from the bar of 60% precision and 75% recall. The library computer joins two rings into one large group, and households fill the queue. You will find the other six choices yourself in the exercise below.</p>"),
     ("self", "Two shared things are stronger than one", 2, "<p>Use the weights. With all three kinds, 48 of Quillwork's 445 account links have a weight of 2 or more. 29 of those 48 are inside rings, and the other 19 are households. Among the 397 links of weight 1, only 52 are inside rings.</p><p>So a link of weight 2 is far more often a ring than a link of weight 1. It is not proof: a couple with one laptop and a joint account shares two things too. Weight is a way to rank links, and the honest reasons still apply.</p>")],
   story="<strong>The phone that was a shop.</strong> At constructed Quillwork, the fraud analyst added phone links to the graph because a phone number is harder to fake than a device. The first new group to appear had six accounts on one phone. It looked like a ring. It was a market stall: six family members who each sold under their own name and used the stall's phone for every sign-up. The fraud analyst wrote the stall into the honest reasons list, next to the library."),
  dict(covers="what to drop", h2="What to drop, and how to check", mins=5,
   lede="Some links tell you nothing about fraud, because they join everybody. Find them before any method runs. Four kinds are common: public things, very common values, stale links, and groups too big to be a ring.",
   fig=fig("a2c", 300, "Four panels. A public thing: a library computer with many people around it. A very common value: a phone with the number 000 linked to many accounts. A stale link: a device joined to an account by a dashed line, last used two years ago. A group too big: eighteen accounts inside a dashed outline, which counts as a public place.", "four kinds of link that join everybody", [
     label(30, 30, "PUBLIC THING", "H"),
     screen(94, 90, 62, 42, "soft"),
     *[person(x, y, "soft", .5) for x, y in [(36, 52), (72, 44), (156, 44), (192, 52), (36, 144), (72, 152), (156, 152), (192, 144)]],
     label(125, 214, "the library computer:", "S", "middle"), label(125, 232, "24 accounts use it", "S", "middle"), label(125, 260, "drop the thing", "B", "middle"),
     label(250, 30, "COMMON VALUE", "H"),
     phone(314, 46, 36, 58, "soft"), label(362, 82, "000", "V"),
     *[line(332, 110, x, 156) for x in (262, 290, 318, 346, 374, 402)],
     *[dot(x, 166, 7, "soft") for x in (262, 290, 318, 346, 374, 402)],
     label(332, 214, "a default phone, 000,", "S", "middle"), label(332, 232, "typed by many sellers", "S", "middle"), label(332, 260, "drop the value", "B", "middle"),
     label(456, 30, "STALE LINK", "H"),
     screen(470, 56, 64, 44, "soft"),
     line(538, 104, 598, 156, dash=True), dot(608, 166, 9, "soft"),
     label(520, 140, "2 years", "A", "end"),
     label(546, 214, "a device last used", "S", "middle"), label(546, 232, "two years ago", "S", "middle"), label(546, 260, "drop or weight down", "B", "middle"),
     label(662, 30, "TOO BIG A GROUP", "H"),
     path("M664 48 L850 48 L850 184 L664 184 Z", dash=True),
     *[dot(684 + 30 * i, 72 + 34 * j, 6, "soft") for i in range(6) for j in range(3)],
     label(757, 214, "a group over 15 is", "S", "middle"), label(757, 232, "a public place", "S", "middle"), label(757, 260, "score it 0", "B", "middle"),
     label(30, 290, "The library is in the Quillwork data. The 000 phone and the stale device are constructed examples.", "N")]),
   cards=[("live", "Four kinds of link to drop", 3, table(["Kind", "How to find it", "At Quillwork"], [["Public thing", "Count accounts per thing; look at the biggest", "The library computer, used by 24 accounts"], ["Very common value", "Look at the most frequent values of each kind", "A default phone such as 000 (constructed example)"], ["Stale link", "Keep the date a thing was last used", "A device last used two years ago (constructed example)"], ["Group too big to be a ring", "Set a ceiling above the largest ring you know", "Over 15 accounts scores 0 in the exercise"]]) + "<p>Dropping a public thing removes its links. Some of them belonged to rings: one ring 4 mule and one ring 6 member also used the library computer. That is acceptable, because their other links remain.</p>"),
     ("live", "Researchers met the same trap", 3, "<p>Researchers at Ant Financial built a graph method to find malicious accounts on their payment platform. They name \"two fundamental weaknesses of attackers, i.e. device aggregation and activity aggregation\": many accounts on few devices, acting at the same time.</p><p>They also warn: \"It is quite common that normal accounts share the same IP address with malicious accounts due to the noisy data, or the IP address comes from a common proxy.\" A common proxy is the network version of the library computer. The authors work at the payment platform they study, so they describe their own system and their own data.</p>"),
     ("self", "Check before and after you drop", 2, "<p>Before: list the 20 things shared by the most accounts, for each kind. Look at each one. A name such as a library, a shop or an office explains most of them.</p><p>After: count how many fraud accounts you know of lost all their links. If a confirmed ring disappears, your drop rule was too wide. Write the rule and the count into the link table, so the next person can check it.</p>")],
   story="<strong>Shared IP addresses at a payment platform.</strong> In 2018, a team at Ant Financial published GEM, a method that finds malicious accounts from the devices and activity they share. Their data came from their own payment platform. They found that attackers give themselves away by using many accounts on few devices. In the same paper they warned that honest accounts often share an IP address with malicious ones, through noisy data or a common proxy. The clue that finds attackers also links honest people.")],
 demo=dict(h2="The link table", lede="First guess which links work best, and test all seven choices in the exercise. Then write the link table for your own data: any table of people or accounts and what they share. If you have none, use Quillwork's. Paper is enough.",
  fig=fig("a2d", 236, "Four steps: predict which links will work best, try all seven link choices in the exercise, write the link table for your own data, and let a partner challenge one link you trust.", "predict, try, write, challenge", [
     person(50, 36, "soft"), speech(104, 28, 96, 40, "Payout?"), label(105, 166, "Predict", "L", "middle"), label(105, 184, "3 min", "S", "middle"), arrow(212, 72, 248, 72),
     *net({"a": (276, 50, "mint"), "b": (330, 44, "mint"), "c": (304, 100, "mint"), "d": (366, 96, "soft")}, [("a", "b"), ("b", "c"), ("a", "c"), ("c", "d")]),
     label(320, 166, "Try all seven", "B", "middle"), label(320, 184, "6 min", "S", "middle"), arrow(392, 72, 428, 72),
     doc(450, 28, 70, 88, "soft", 5), label(485, 166, "Write the table", "L", "middle"), label(485, 184, "9 min", "S", "middle"), arrow(540, 72, 576, 72),
     person(596, 36, "soft"), speech(652, 28, 170, 40, "Could it be honest?"), label(710, 166, "Challenge one", "L", "middle"), label(710, 184, "4 min", "S", "middle"),
     label(30, 222, "A link you cannot defend should not reach the method.", "N")]),
  widget='    <div id="gra-bench" data-mode="links"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Predict.</strong> Three minutes. Before you click, write down which choice of links you expect to work best, and which worst, and why. Use what you know about the honest groups.", "★ One Quillwork prediction", """
Best   payout accounts: hardest to share by accident
Worst  phones: the market stall shares one
Unsure device links: rings 4 and 6 need them,
       and the library comes in with them"""),
   ("<strong>Try all seven.</strong> Six minutes. In the exercise, switch the link choices one at a time: each kind alone, each pair, all three. Note the precision and recall for each, and compare them with 9%. With Python, <a href=\"https://github.com/phoebefu6/learn-graph-analytics-with-phoebe/tree/main/starter\">the starter</a> gives the same numbers: run <code>hunt.py</code> with <code>--method component --queue 40</code> and a different <code>--links</code> each time.", "★ All seven, after you have tried", """
Connected groups, queue 40, groups over 15 score 0.
Links                  Precision  Recall  Caught
payout                    68%      75%    27/36
phone + payout            68%      75%    27/36
device + payout           60%      67%    24/36
all three                 60%      67%    24/36
device + phone            40%      44%    16/36
device                    30%      33%    12/36
phone                     15%      17%     6/36
At random: 9%.

Payout links pass the bar alone, and miss ring 4
and half of ring 6. Device links bring in the
library, which swallows rings 4 and 6 here.
Session 4 shows a method that splits them out."""),
   ("<strong>Write the link table.</strong> Nine minutes. One row for each kind of link in your own data. Where does it come from, what honest reasons could explain it, and do you trust it, weight it down, or drop it? Add one line on why, with a number where you have one.", "★ Quillwork's link table", """
Kind     From             Honest reasons          Decision
device   login records    households, library     trust; drop
                          computer (24 accounts)  the library
phone    sign-up form     couples, market stall   weight down
                          (6 on one shop phone)
payout   payout settings  joint accounts (14      trust
                          households), agency (5)
any      -                a value used by many,   drop over 15
                          such as 000             accounts
Why      payout alone: 68% of the queue is fraud,
         against 9% at random"""),
   ("<strong>Challenge one.</strong> Four minutes. A partner picks one link you trust and names an honest reason it could exist that you did not list. Add it to the table, and say whether it changes your decision.",)],
  bad=("A link table that trusts everything", "Kind     Decision\nall      trust: more links, more signal\n\nNo honest reasons, no counts, no drop rule.\nThe library computer and the market stall\nare now inside the graph as if they were rings.")),
 scripts='<script src="../assets/ring-data.js?v=1"></script>\n<script src="../assets/ring-live.js?v=1"></script>\n',
 home_h2="Before session 3", home=["Build the long table for your own data: one row per record and thing used, with three columns: id, kind, value.", "For each kind, list the 20 values shared by the most records. Name what each one is, if you can.", "Project the table onto records, with weights. Count the links of weight 1 and of weight 2 or more.", "Bring your link table. Session 3 ranks the records in this graph and asks what each score really means."],
 quiz=[dict(q="Payout links alone give a queue that is 68% fraud. Device links alone give 30%. What should you conclude?", a=2, o=["Device links are useless, so remove them from every design", "Payout links are proof of fraud, so freeze every shared account", "Payout links work better here, and device links still beat random", "Both numbers are wrong, because 68% is below the 75% recall bar"], why="The base rate is 9%, so 30% is more than three times better than random. Payout links work better at Quillwork because few honest groups share one. Neither number makes a single link proof."),
  dict(q="One device is used by 24 accounts. Two of them are in known rings. What do you do with the device?", a=0, o=["Drop the device, and check the two ring accounts keep other links", "Keep the device, because two ring accounts make it a fraud device", "Freeze all 24 accounts, because rings use public computers", "Give the device weight 2, because it is used by many accounts"], why="A thing used by many people links everybody, so it tells you little. The two ring accounts are linked to their rings through other things, so dropping the public device costs little."),
  dict(q="Two accounts share a device and a payout account. How strong is that link?", a=3, o=["Proof of fraud, because honest people never share two things", "As strong as one shared thing, because a link is a link", "Weak, because two shared things usually mean a data error", "Stronger than one shared thing, and a couple could share both"], why="At Quillwork, 29 of the 48 links of weight 2 or more are inside rings. The other 19 are households. A higher weight ranks a link higher. It does not prove anything.")],
 sources=[(1, "Projection: connected if they have a common neighbour; weights as the number of shared neighbours", "NetworkX 3.7 documentation, bipartite projection, read 18 December 2026"), (1, "Device aggregation as a weakness of attackers; honest accounts share IPs and proxies", "Liu and others, GEM, 2018. The authors work at Ant Financial, which runs the payment platform they study"), (1, "1,208 rows, 81 shared things, 445 and 430 links, weights, and all seven link choices", "Calculated from the constructed Quillwork data by a written program; NetworkX gives the same results"), (0, "Joins and grouping in pandas", "In the course Python Data Analysis"), (0, "Quillwork, the 000 phone, the stale device and the stories", "Constructed for teaching")],
 cheat=[("Rows are a graph", "One row per account and thing used."), ("Project onto accounts", "Linked when they share a thing."), ("Weights", "How many things two accounts share."), ("Every kind is mixed", "Rings and honest groups share it."), ("Drop what joins everyone", "Public things, common values, stale links."), ("Read against 9%", "30% is three times random, not 30% accurate.")],
 next="You have a graph and a table of the links you trust. Session 3 ranks the accounts in it four ways, and shows that the most important account is often not the most suspicious.")
