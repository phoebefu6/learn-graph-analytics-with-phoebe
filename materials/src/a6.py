from pagelib import *
import math
def spoke(p, c, near=12, far=26):
    """A line from node p toward centre c, stopping short of both."""
    (x1, y1), (x2, y2) = p, c
    d = math.hypot(x2 - x1, y2 - y1)
    return line(round(x1 + (x2 - x1) / d * near, 1), round(y1 + (y2 - y1) / d * near, 1), round(x2 - (x2 - x1) / d * far, 1), round(y2 - (y2 - y1) / d * far, 1))
# rings 1 and 2 of Quillwork (accounts 365 to 376, from ring_model); path 365, 368, 371, 376 from nx.shortest_path
R1 = {365: (470, 176), 366: (482, 240), 367: (548, 264), 368: (606, 156), 369: (582, 118), 370: (532, 104)}
R2 = {371: (714, 156), 372: (772, 108), 373: (832, 150), 374: (834, 226), 375: (780, 266), 376: (718, 240)}
PATH = {365, 368, 371, 376}
C1, C2, DEV = (540, 190), (776, 190), (668, 62)
def casegraph():
    out = [stack(518, 172, 44, 36, "soft"), stack(754, 172, 44, 36, "soft"), screen(644, 44, 48, 34, "soft")]
    out += [spoke(p, C1) for p in R1.values()] + [spoke(p, C2) for p in R2.values()]
    out += [spoke(R1[a], DEV, 12, 24) for a in (368, 369, 370)] + [spoke(R2[371], DEV, 12, 24)]
    out += [dot(x, y, 9, "mint" if a in PATH else "soft") for a, (x, y) in {**R1, **R2}.items()]
    return out
PAGE = dict(
 level=3, accent="end to end", aud=["Data analysts and data scientists", "Light code, or the exercise alone"],
 agenda=["The queue, the evidence, and what happens next", "a case file for the fraud team"],
 desc="Take one flagged fraud ring from the queue to a decision: choose a queue the team can check, write the evidence into a case file, say how sure you are, and feed confirmed cases back without leaking them into the next test.",
 sub="Sessions 4 and 5 found the rings and tested the method honestly. Now one ring goes all the way: into a queue the fraud team can actually check, into a case file a person can follow, and into a decision someone takes.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Quillwork, a constructed second-hand marketplace</strong>: 400 seller accounts, 36 of them in six fraud rings, so the <strong>base rate</strong>, how much fraud there is at all, is 9%. Each account is a <strong>node</strong>, and a <strong>link</strong> (an edge) joins two accounts that share a device or a payout account. The <strong>degree</strong> of a node is how many links it has. A <strong>connected group</strong> holds every account you can reach through links, and a <strong>community</strong> is a group with many links inside and few going out. <strong>Precision</strong> is how much of the queue is fraud, and <strong>recall</strong> is how much of the fraud is in the queue. Quillwork, its fraud team and all results are constructed. The NetworkX documentation and the research quotes are real, read on 18 December 2026.",
 win="A case file for the fraud team: the accounts, the shared things that link them, the path between them, the group size, whether other seeds agree, the honest reasons you ruled out, how sure you are, and the next step.",
 parts=[
  dict(covers="the queue", h2="Start from what the team can check", mins=5,
   lede="A ranked list has no natural end. The end is set by people: how many accounts the fraud team can check in a day. Choose the queue from that number first, and only then ask how good it is.",
   fig=fig("a6a", 320, "Left: two fraud analysts and a row of case files waiting for them. Right: bars on one scale. There are 36 fraud accounts in all. Queues of 20, 40 and 60 accounts are drawn against them, with a dashed line at 40, what the two analysts can check in a day. The queue of 20 is shorter than the 36.", "the team's day sets the queue, and a short queue cannot hold every ring", [
     person(110, 40, "soft"), person(176, 40, "soft"),
     label(236, 70, "two fraud analysts", "S"), label(236, 86, "40 accounts a day", "S"),
     arrow(172, 186, 172, 122),
     *[doc(40 + i * 64, 196, 46, 58, "soft", 3) for i in range(5)],
     label(176, 280, "the queue: one case file per account", "S", "middle"),
     line(420, 40, 420, 290, dash=True),
     label(460, 52, "36 fraud accounts in all", "L"), bar(460, 62, 180, 22, "mint"),
     label(460, 112, "a queue of 20", "L"), bar(460, 122, 100, 22, "soft"),
     label(460, 172, "a queue of 40", "L"), bar(460, 182, 200, 22, "soft"),
     label(460, 232, "a queue of 60", "L"), bar(460, 242, 300, 22, "soft"),
     line(660, 40, 660, 276, dash=True, color="#1D4ED8"),
     label(672, 112, "the team's day", "A"),
     label(30, 306, "Constructed. One account is 5 pixels wide. At random, about 9% of any queue would be fraud.", "N")]),
   cards=[("live", "How many the team can check", 3, "<p>At constructed Quillwork, two fraud analysts check accounts. Each check means reading orders, messages and payouts, so together they get through about 40 accounts a day. That number is the queue, the list the method hands over each morning.</p><p>A queue longer than the team's day is not a bigger result. The bottom of it is never read, and the method gets the blame for leads nobody checked.</p>"),
     ("live", "Short queues are pure, long queues are complete", 3, "<p>The method ranks accounts. A short queue takes only the top, where the method is most sure, so more of it is fraud: precision is high. A long queue reaches further down, so more of the fraud is in it, and more honest accounts come in too: recall rises and precision falls.</p><p>Some limits are plain arithmetic. A queue of 20 cannot hold all 36 fraud accounts, however good the method is. In the exercise below, try each queue and watch both numbers move.</p>"),
     ("self", "Always against the base rate", 2, "<p>9% of Quillwork's accounts are fraud, so a queue picked at random would be about 9% fraud. Say every precision next to it: a queue that is 45% fraud is five times better than random, and it is still more than half honest accounts.</p><p>The same holds for recall. Catching 20 fraud accounts sounds good. It is 20 of 36, and the other 16 are still selling.</p>")],
   story="<strong>The queue nobody finished.</strong> At constructed Quillwork, the first ring hunt handed the fraud team a queue of 60 accounts a day. The two fraud analysts checked the top 40 each day and left the rest. After two weeks, the data scientist counted: every account the analysts had confirmed came from the top of the list, and the bottom 20 had never been opened. The next version of the queue was cut at 40, and the head of the fraud team signed off the number."),
  dict(covers="the evidence", h2="A case file a person can follow", mins=5,
   lede="A flagged group is not yet evidence. Evidence is what a fraud analyst can check: which accounts, which shared things link them, the path from one to another, how big the group is, whether it stays when the seed changes, and which honest reasons were ruled out.",
   fig=fig("a6b", 340, "Left: a case file drawn as a page, with its fields listed beside it. Right: the group it describes. Rings 1 and 2, twelve accounts. Ring 1's six accounts all pay out to payout account pr1, drawn as a drum; ring 2's six pay out to pr2. Three ring 1 accounts and one ring 2 account share device dr11, drawn as a screen. The path 365, 368, 371, 376 is highlighted.", "every line of the case file points at something in the graph", [
     label(30, 30, "CASE FILE: RINGS 1 AND 2", "B"),
     doc(40, 52, 116, 220, "white", 12),
     label(176, 64, "Accounts", "L"), label(176, 80, "365 to 376: twelve", "S"),
     label(176, 108, "Links", "L"), label(176, 124, "payout pr1 and pr2", "S"), label(176, 140, "devices dr10, dr11, dr20, dr21", "S"),
     label(176, 168, "Path", "L"), label(176, 184, "365, 368, 371, 376", "S"),
     label(176, 212, "Size and seeds", "L"), label(176, 228, "12; seeds 0, 1, 2 agree", "S"),
     label(176, 256, "Honest reasons", "L"), label(176, 272, "household, library, agency: none fit", "S"),
     *casegraph(),
     label(668, 34, "device dr11", "S", "middle"),
     label(452, 180, "365", "A", "end"), label(622, 172, "368", "A"), label(698, 160, "371", "A", "end"), label(718, 270, "376", "A", "middle"),
     label(540, 300, "payout pr1", "S", "middle"), label(776, 300, "payout pr2", "S", "middle"),
     label(30, 328, "Constructed. Only device dr11 is drawn: dr10, dr20 and dr21 also link accounts inside each ring.", "N")]),
   cards=[("live", "What goes in the case file", 3, table(["Field", "Question it answers", "Rings 1 and 2 at Quillwork"], [["Accounts", "Who is in the group?", "Accounts 365 to 376, a Louvain community of 12"], ["Links", "Which shared things hold it?", "Payout accounts pr1 and pr2; devices dr10, dr11, dr20, dr21"], ["Path", "How is one account tied to another?", "<code>nx.shortest_path(G, 365, 376)</code>: 365, 368, 371, 376"], ["Size", "Is it bigger than any ring seen?", "12, under the cap of 15 for a public place"], ["Seeds", "Does it stay with another seed?", "Seeds 0, 1 and 2 give the same group"]])),
     ("live", "Honest reasons, ruled out one by one", 3, "<p>Write each honest reason and why it does not fit. <strong>A household</strong> has 2 or 3 accounts, and this group has 12. <strong>The library computer</strong> is not among its devices. <strong>The selling agency</strong> is the closest match: five honest accounts on one business payout account. Here there are two payout accounts, joined by device dr11, which accounts from both groups use.</p><p>The path makes that readable: 365 shares payout pr1 with 368, 368 shares device dr11 with 371, and 371 shares payout pr2 with 376. A fraud analyst can check each step in the account records.</p>"),
     ("self", "Degree inside the case", 2, "<p>Degrees in this group run from 5 to 8. Account 371 has the most, 8, because it shares a device with ring 1 as well as everything inside ring 2. In session 3 terms, it is the bridge.</p><p>Note it in the case file, and do not let it decide the case alone. A high degree says where to start reading, not who is guilty.</p>")],
   story="<strong>Device aggregation at Alipay.</strong> In 2018, researchers at Ant Financial, which runs the Alipay payment platform, described a system called GEM for finding malicious accounts. It rests on what they call \"two fundamental weaknesses of attackers, i.e. device aggregation and activity aggregation\": many accounts on few devices, acting together. They report on their own platform's fraud, and they also warn: \"It is quite common that normal accounts share the same IP address with malicious accounts\". That is the case file's last field. Shared things are the evidence, and honest sharing is the reason to check it."),
  dict(covers="what happens next", h2="How sure you are, and what happens next", mins=5,
   lede="A case file ends with a confidence and a proposed next step, and then it goes to a person. The fraud analyst checks it by hand. The head of the fraud team decides. Whatever is confirmed feeds the next model, and must not leak into the next test.",
   fig=fig("a6c", 300, "A flow. A lead from the queue goes to the fraud analyst, who checks orders, messages and money. Three decisions: freeze, watch or drop. A household is dropped with the reason written down. Frozen cases are confirmed and stored with their dates. They train the next model, and a closed door keeps them apart from the next test, which holds out whole new rings.", "confirmed cases train the next model, never its test", [
     doc(40, 60, 60, 76, "soft", 4), label(70, 160, "a lead", "S", "middle"),
     arrow(112, 98, 152, 98),
     person(166, 64, "soft"), speech(222, 30, 160, 40, "Orders, messages, money"),
     label(236, 160, "the fraud analyst checks", "S", "middle"),
     arrow(392, 98, 432, 98),
     box(440, 36, 120, 34, "Freeze", center=True), box(440, 82, 120, 34, "Watch", center=True), box(440, 128, 120, 34, "Drop", center=True),
     label(440, 186, "a household: drop it,", "S"), label(440, 202, "and write down why", "S"),
     arrow(566, 53, 640, 53),
     stack(646, 28, 64, 54, "mint"),
     label(722, 50, "confirmed cases,", "S"), label(722, 66, "with their dates", "S"),
     arrow(678, 92, 678, 218),
     box(610, 222, 140, 44, "Train the next model", center=True),
     door(530, 206, True, "soft", .8),
     box(250, 222, 260, 44, "Next test: whole new rings, held out", center=True, fill="mint"),
     label(30, 290, "Constructed. The door is the rule from session 5: split by ring or by time.", "N")]),
   cards=[("live", "A lead goes to a person", 3, "<p>Nothing is frozen because of a graph. The fraud analyst opens the case file and checks the accounts by hand, using constructed Quillwork's own records: the <strong>orders</strong> (do the same buyers keep paying the same sellers?), the <strong>messages</strong> (do the accounts write alike, or send buyers to the same outside contact?), and the <strong>money</strong> (does every payout land in the same bank account within hours?).</p><p>Then the head of the fraud team decides one of three things. <strong>Freeze</strong> the accounts. <strong>Watch</strong> them for a set time. Or <strong>drop</strong> the case, with the reason written down.</p>"),
     ("live", "A false lead is still useful", 3, "<p>At Quillwork, the honest accounts that reach the device and payout queue are the five accounts of the selling agency and members of households. All of them are false leads. Each one, once checked, adds a line to the honest reasons list: this payout account is a business, this device is a family's.</p><p>Write the reason into the data, for example a note on the device or the payout account. The next ring hunt can then skip it, and the fraud analyst does not check the same family twice.</p>"),
     ("self", "Feeding confirmed cases back", 2, "<p>Confirmed cases are the best labels you will ever have. Use them to train the next model, with the date each was confirmed. Then test the next model the way <a href=\"a5-predict-the-next-link.html\">session 5</a> showed: hold out whole rings, or everything after one date. A random split would put members of the same ring on both sides.</p><p>Research agrees the graph view is central here. A survey by Pourhabibi and others found that \"Graph-based anomaly detection (GBAD) approaches are among the most popular techniques used to analyze connectivity patterns in communication networks and identify suspicious behaviors.\" General anomaly scoring, such as isolation forests, is taught in <a href=\"https://phoebefu6.github.io/learn-anomaly-detection-with-phoebe/\">Anomaly Detection</a>.</p>")],
   story="<strong>The household in the queue.</strong> At constructed Quillwork, the queue of 40 one morning held account 47. It shared a device with two other accounts, so it sat in a community of three, at the very bottom of the queue. The fraud analyst read its orders and messages: a parent and two grown-up children, selling old books from one laptop. The head of the fraud team dropped the case. The fraud analyst wrote \"household\" on the device record, and the next queue skipped it.")],
 demo=dict(h2="A case file for the fraud team", lede="First choose the queue in the exercise. Then write a case file for one Quillwork ring, or for one group from your own data, and hand it to a partner who decides.",
  fig=fig("a6d", 236, "Four steps: choose the queue with a dial, write the case file, add the path and how sure you are, and let a partner playing the head of the fraud team decide freeze, watch or drop.", "choose, write, weigh, decide", [
     dial(70, 34, "soft"), label(105, 166, "Choose the queue", "L", "middle"), label(105, 184, "5 min", "S", "middle"), arrow(166, 70, 206, 70),
     doc(226, 28, 70, 88, "soft", 5), label(261, 166, "Write the case file", "L", "middle"), label(261, 184, "8 min", "S", "middle"), arrow(326, 70, 366, 70),
     *net({"a": (392, 46, "mint"), "b": (440, 70, "mint"), "c": (488, 46, "mint"), "d": (440, 112, "soft")}, [("a", "b"), ("b", "c"), ("b", "d")]),
     label(440, 166, "Path and confidence", "L", "middle"), label(440, 184, "5 min", "S", "middle"), arrow(516, 70, 556, 70),
     person(580, 40, "soft"), speech(636, 28, 190, 40, "Freeze, watch or drop?"), label(700, 166, "Decide", "L", "middle"), label(700, 184, "4 min", "S", "middle"),
     label(30, 222, "A case file that a person cannot check should not reach the head of the fraud team.", "N")]),
  widget='    <div id="gra-bench" data-mode="queue"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Choose the queue.</strong> Five minutes. The fraud team checks 40 accounts a day. Before you click, guess how precision and recall will move as the queue grows. Try 20, 40 and 60, and write each result next to the base rate of 9%.", "★ After you have tried: the three queues", """
Device and payout links, Louvain, seed fixed

Queue  Caught   Recall  Precision  Against 9%
20     20/36     56%     100%      every one fraud
40     34/36     94%      85%      about 9 times
60     34/36     94%      57%      more work, no
                                   more fraud

A queue of 20 cannot hold all 36.
A queue of 60 adds 20 more accounts to check
and finds no more fraud.
40 matches the team's day and passes the bar."""),
   ("<strong>Write the case file.</strong> Eight minutes. Pick one flagged group: a Quillwork ring from the exercise, or a group from your own graph. In <a href=\"https://github.com/phoebefu6/learn-graph-analytics-with-phoebe/tree/main/starter\">the starter</a>, <code>hunt.py</code> builds the graph and the queue. Write the accounts, the shared things that link them, the group size, and whether other seeds agree. On paper, use the figure above.", "★ Quillwork, rings 1 and 2", """
Accounts   365 to 376: twelve, one Louvain
           community
Links      payout pr1 (365 to 370)
           payout pr2 (371 to 376)
           device dr11 (368, 369, 370 and 371)
           devices dr10, dr20, dr21 inside rings
Size       12, under the public-place cap of 15
Seeds      0, 1 and 2 give the same group"""),
   ("<strong>Add the path, the reasons and how sure you are.</strong> Five minutes. Find the path between two accounts at opposite ends of the group with <code>nx.shortest_path</code>, and write each step as a shared thing. List the honest reasons you ruled out, and why. End with a confidence (high, medium or low) and the next step you propose.", "★ Quillwork, rings 1 and 2, continued", """
Path        365 -pr1- 368 -dr11- 371 -pr2- 376
Honest      household: no, 12 accounts, not 2 or 3
reasons     library: no, d-library not used
            agency: closest, but two payout
            accounts joined by one device
Confidence  high: two payout accounts, four
            devices, stable across seeds
Next step   freeze, after the fraud analyst checks
            orders, messages and money"""),
   ("<strong>Decide.</strong> Four minutes. A partner plays the head of the fraud team. Hand over the case file. They may ask about any line, and then decide: freeze, watch or drop. If they ask a question the file cannot answer, add that field to your template.",)],
  bad=("A case file nobody can act on", "Community 17 scored high on the model.\nPlease freeze all its accounts.\n\nWhich accounts? What links them?\nHow big is it, and does it stay with another seed?\nCould a household or a shop explain it?\nHow sure are you, and compared with what?")),
 scripts='<script src="../assets/ring-data.js?v=1"></script>\n<script src="../assets/ring-live.js?v=1"></script>\n',
 home_h2="After the six sessions", home=["Write one real case file from your own data, with every field filled in, and show it to the person who would act on it.", "Agree the queue size with the team that checks it, and write it next to the precision you expect and the base rate.", "Start an honest reasons list for your data: every false lead, with what it turned out to be.", "Set up the next test before the next model: whole groups held out, or everything after one date."],
 quiz=[dict(q="The fraud team can check 40 accounts a day. A colleague wants a queue of 60 to catch more fraud. What do you answer?", a=2, o=["Agree, because a longer queue always raises recall", "Agree, if the extra 20 are sent to another team", "Check first: past 40 it may add work and little fraud", "Disagree, because a shorter queue is always better"], why="At Quillwork, going from 40 to 60 adds 20 accounts to check and catches no more fraud. And a queue longer than the team's day is never fully read."),
  dict(q="A case file says \"community 17, degree 8, high score\". What is missing for the fraud analyst?", a=0, o=["The shared things and the path that tie the accounts", "A higher resolution, so the community gets smaller", "A second model, to confirm the first model's score", "The PageRank of each account, to rank them again"], why="A fraud analyst checks evidence in records: which device, which payout account, and how account A reaches account B. Scores say where to look. The shared things say what to check."),
  dict(q="Twenty confirmed ring accounts come back from the fraud team. How do you use them for the next model?", a=1, o=["Add them to the test set, so the test has more fraud", "Train on them, and test on whole rings or later dates", "Use them only as a feature: links to known fraud", "Mix them into a random split, so both sides have some"], why="Confirmed cases are good training labels. The test must look like the future: rings the model has never seen, or accounts after a date. A random split puts members of the same ring on both sides, as session 5 showed.")],
 sources=[(1, "shortest_path, louvain_communities and its random order", "NetworkX 3.7 documentation, read 18 December 2026"), (1, "Device aggregation and activity aggregation; honest accounts share IPs too", "Liu and others, GEM, CIKM 2018. The authors work at Ant Financial, which runs the payment platform they study"), (1, "Graph-based anomaly detection is among the most popular fraud techniques", "Pourhabibi and others, Decision Support Systems, 2020, abstract"), (1, "Queues of 20, 40 and 60; the case file for rings 1 and 2", "Calculated in the page by written rules, and checked with NetworkX"), (0, "General anomaly scoring", "In the course Anomaly Detection"), (0, "Quillwork, its fraud team and their stories", "Constructed for teaching")],
 cheat=[("The team sets the queue", "Count what people can check, then rank."), ("Short or long", "Short: more of it is fraud. Long: more fraud in it."), ("Against 9%", "Every precision next to the base rate."), ("Evidence is checkable", "Shared things and a path, not a score."), ("Rule out honest reasons", "Household, library, shop, agency."), ("Feed back, do not leak", "Train on confirmed cases; test on new rings.")],
 next="Where next: to store a graph and query it with Cypher or SPARQL, go to <a href=\"https://phoebefu6.github.io/learn-knowledge-graphs-with-phoebe/\">Knowledge Graphs</a>. To score unusual accounts without a graph, go to <a href=\"https://phoebefu6.github.io/learn-anomaly-detection-with-phoebe/\">Anomaly Detection</a>. To turn more of your data into honest features, go to <a href=\"https://phoebefu6.github.io/learn-feature-engineering-with-phoebe/\">Feature Engineering</a>.")
