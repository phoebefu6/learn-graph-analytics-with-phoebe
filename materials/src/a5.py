from pagelib import *
import math
def hexring(cx, cy, flags, on="mint", off="soft", rad=24):
    return {f"{cx}_{cy}_{i}": (round(cx + rad * math.cos(math.radians(90 + 60 * i))), round(cy - rad * math.sin(math.radians(90 + 60 * i))), on if f else off) for i, f in enumerate(flags)}
# which members of each ring are test accounts in the split by account (computed from ring_model: 2 in 3 labels known)
TEST = {1: [0, 0, 1, 1, 1, 0], 2: [0, 0, 0, 0, 1, 1], 3: [0, 0, 0, 0, 0, 0], 4: [1, 1, 0, 0, 0, 0], 5: [0, 0, 1, 1, 0, 0], 6: [0, 0, 0, 1, 1, 1]}
def splitpanel(x0, mode):
    out = []
    for k in range(1, 7):
        cx, cy = x0 + 70 + ((k - 1) % 3) * 115, 92 + ((k - 1) // 3) * 100
        if mode == "acc":
            out += net(hexring(cx, cy, TEST[k]), [], r=7)
        else:
            new = k in (3, 4)
            out += net(hexring(cx, cy, [1] * 6 if new else TEST[k], on="mint" if new else "white"), [], r=7)
        out.append(label(cx, cy + 46, f"ring {k}", "S", "middle"))
    return out
PAGE = dict(
 level=3, accent="next link", aud=["Data analysts and data scientists", "Light code, or paper"],
 agenda=["Link prediction, graph features, and the leakage trap", "your feature list"],
 desc="Predict which accounts will link next with common neighbours, Jaccard and Adamic-Adar, turn a graph into features for any model, and catch the leak that makes a fraud test look better than it is.",
 sub="Session 4 found the rings you can see today. This session looks one step ahead: which link will appear next, and how graph facts become columns for a model. Then it shows the trap that waits in every graph model: a test that already knows the answer.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Quillwork, a constructed second-hand marketplace</strong>: 400 seller accounts, 36 of them in six fraud rings, so the <strong>base rate</strong> (how much fraud there is at all) is 9%. Each account is a <strong>node</strong>, and a <strong>link</strong> (an edge) joins two accounts that share a device or a payout account. The <strong>degree</strong> of a node is how many links it has. A <strong>connected group</strong> holds every account you can reach through links, and a <strong>community</strong> is a group with many links inside and few going out. <strong>Precision</strong> is how much of a list is fraud, and <strong>recall</strong> is how much of all the fraud is on the list. Quillwork and every result on this page are constructed. The NetworkX documentation and the research quotes are real, read on 18 December 2026.",
 win="A feature list for your own model, each feature marked with when it is known, and a leakage check: how you split the test, and which feature might already know the answer.",
 parts=[
  dict(covers="link prediction", h2="Guess the next link from the neighbours", mins=5,
   lede="Two accounts that share many neighbours often end up linked themselves. Link prediction turns that into a score for every pair of accounts that is not yet linked. You then check the pairs at the top, the same way you check a queue.",
   fig=fig("a5a", 330, "Left: two accounts with three shared neighbours and a dashed line between them for the predicted link. One shared neighbour has two more links of its own and counts less. A new account with no links stands apart. Right: a bar chart. When 54 of 430 links are hidden, 49 of the top 54 pairs by Adamic-Adar are the hidden links, 91%. A random pair is right 0.068% of the time.", "shared neighbours find the hidden links, but not around a new account", [
     label(30, 30, "SHARED NEIGHBOURS SUGGEST A LINK", "B"),
     *net({"u": (80, 170, "mint"), "v": (340, 170, "mint"), "s1": (210, 76, "soft"), "s2": (210, 124, "soft"), "s3": (210, 230, "soft"), "x1": (150, 276, "soft"), "x2": (194, 288, "soft")},
          [("u", "s1"), ("u", "s2"), ("u", "s3"), ("v", "s1"), ("v", "s2"), ("v", "s3"), ("s3", "x1"), ("s3", "x2")]),
     line(94, 170, 326, 170, dash=True),
     label(80, 198, "account A", "S", "middle"), label(340, 198, "account B", "S", "middle"),
     label(210, 190, "predicted link", "A", "middle"),
     label(232, 266, "busy neighbour:", "S"), label(232, 282, "counts less", "S"),
     dot(390, 76, 9, "red"),
     label(390, 104, "new account", "S", "middle"), label(390, 120, "scores 0 with all", "S", "middle"),
     line(450, 40, 450, 300, dash=True),
     label(480, 30, "HIDE 54 OF 430 LINKS, THEN GUESS THEM", "H"),
     label(490, 76, "Adamic-Adar, top 54 pairs", "L"),
     bar(490, 88, 273, 30, "mint"),
     label(490, 140, "49 of 54 are the hidden links: 91%", "S"),
     label(490, 186, "A random unlinked pair", "L"),
     bar(490, 198, 4, 30, "soft"), label(506, 220, "0.068%", "V"),
     label(490, 250, "54 hidden among 79,424 unlinked pairs", "S"),
     label(30, 322, "Constructed. Device and payout links. Only 163 of the 79,424 unlinked pairs score above zero.", "N")]),
   cards=[("live", "Three scores in plain words", 3, table(["Score", "In plain words", "NetworkX"], [["Common neighbours", "How many neighbours the two accounts share", "<code>nx.common_neighbors(G, u, v)</code>: \"Returns the common neighbors of two nodes in a graph.\""], ["Jaccard", "Shared neighbours divided by all the neighbours either account has", "<code>nx.jaccard_coefficient(G)</code>: \"Compute the Jaccard coefficient of all node pairs in ebunch.\""], ["Adamic-Adar", "Shared neighbours again, but a shared neighbour with few links counts more than a busy one", "<code>nx.adamic_adar_index(G)</code>: \"If ebunch is None then all nonexistent edges in the graph will be used.\""]]) + "<p>A shared neighbour with many links, such as the library computer's users, says little about any one pair. Adamic-Adar gives it less weight. That matches what you learned about public places in session 4.</p>"),
     ("live", "How Quillwork tested it", 3, "<p>The device and payout graph has 430 links among 400 accounts. We hid one link in ten, 54 links, and scored the 79,424 pairs that were left unlinked. Of the top 54 pairs by Adamic-Adar, 49 were the hidden links: 91%. A pair picked at random would be one of the hidden links 0.068% of the time.</p><p>It is easy here because shared things make tight groups. When six accounts share one payout account, every pair among them is linked, so a missing link inside the group stands out. It fails where you most want it: a new account with no links yet scores zero with every account.</p>"),
     ("self", "Which score is best?", 2, "<p><strong>People disagree here.</strong> Liben-Nowell and Kleinberg compared many scores on networks of scientists who write papers together. They found \"There is no single clear winner among the techniques\", and \"Some of the very simple measures also perform surprisingly well, including common neighbors and the Adamic/Adar measure.\"</p><p>Yang, Lichtenwalter and Chawla later argued that the way such scores are usually tested is flawed, mainly through random test splits and the wrong plots under imbalance. Part 3 shows what that means. So try two or three simple scores on your own data, and trust the test design more than the name of the score.</p>")],
   story="<strong>Who will write a paper together?</strong> In 2004, David Liben-Nowell and Jon Kleinberg took networks of physicists who had written papers together. They hid the later years and asked each score to guess which new pairs would write together next, against a random guess. Many clever scores took part. Their finding was modest: \"There is no single clear winner among the techniques\", and simple scores such as common neighbours did well."),
  dict(covers="graph features", h2="Graph facts become columns for a model", mins=5,
   lede="You do not need a graph model to use a graph. You can turn what the graph knows about each account into ordinary columns, and feed them to the model you already use, next to the columns you already have.",
   fig=fig("a5b", 330, "A flow. One account in a small graph gives four graph features: degree, connected group size, community size, links to known fraud. The account table gives ordinary features such as account age, sales and refunds. Both feed any model, which gives one score per account.", "the graph adds columns, the model stays the same", [
     *net({"a": (110, 110, "mint"), "b": (60, 70, "soft"), "c": (160, 66, "soft"), "d": (178, 140, "soft"), "e": (66, 154, "soft")}, [("a", "b"), ("a", "c"), ("a", "d"), ("a", "e"), ("b", "c"), ("d", "e")]),
     label(118, 192, "one account in the graph", "S", "middle"),
     arrow(204, 110, 242, 110),
     box(248, 50, 250, 112, "Graph features", ["degree", "connected group size", "community size", "links to known fraud"], fill="mint"),
     doc(90, 214, 56, 72, "soft", 3),
     label(118, 312, "the account table", "S", "middle"),
     arrow(170, 250, 242, 250),
     box(248, 210, 250, 80, "Ordinary features", ["account age, sales", "refunds, reviews"]),
     arrow(504, 116, 566, 156),
     arrow(504, 246, 566, 206),
     box(572, 146, 136, 70, "Any model", ["trees, a regression"], fill="pri"),
     arrow(714, 181, 742, 181),
     box(748, 146, 110, 70, "A score", ["per account"]),
     label(560, 270, "The model does not need to know", "S"), label(560, 286, "which columns came from a graph.", "S")]),
   cards=[("live", "Four graph features to start with", 3, table(["Feature", "In plain words", "Tool"], [["Degree", "How many accounts share something with this one", "<code>G.degree</code>"], ["Connected group size", "How many accounts it can reach through links", "<code>nx.connected_components</code>"], ["Community size", "How big its community is, from session 4", "<code>nx.community.louvain_communities</code>"], ["Links to known fraud", "How many of its neighbours are already confirmed fraud", "Count over <code>G[a]</code>"]]) + "<p>The first three use only the graph. The fourth also uses labels, the answers you already know. That makes it the strongest feature and the most dangerous one, as part 3 shows.</p>"),
     ("live", "Next to ordinary features, in any model", 3, "<p>Join the graph features to your account table by account id. Then train the model you would use anyway: a decision tree, gradient boosting, or a logistic regression. The graph features often help most where ordinary features are weak, such as new accounts that look normal one by one.</p><p>Treat a size feature with care. At Quillwork, the library community has 24 accounts, far bigger than any ring. A model can learn that, but only if your training data contains honest crowds too.</p>"),
     ("self", "Where the deeper methods live", 2, "<p>General feature work, such as scaling, encoding and leakage in ordinary columns, is taught in <a href=\"https://phoebefu6.github.io/learn-feature-engineering-with-phoebe/\">Feature Engineering</a>. Use its rules for the graph columns too.</p><p>Graph neural networks learn features from the graph by themselves, instead of you choosing them. They exist and they are used in fraud work. They belong to <a href=\"https://phoebefu6.github.io/learn-deep-learning-with-phoebe/\">Deep Learning</a>. Start with the four features above: they are cheap, and you can explain each one to the fraud analyst.</p>")],
   story="<strong>The account that looked new.</strong> At constructed Quillwork, the fraud team's first model used only ordinary features: account age, sales, refunds. New ring accounts looked like any new seller, so it scored them low. The data scientist added two columns from the graph: degree and community size. A new account with degree 5 inside a community of 12 now stood out from a new seller with no shared things at all. The model was the same. Only the columns had changed."),
  dict(covers="the leakage trap", h2="A test that already knows the answer", mins=5,
   lede="The feature \"linked to a known fraud account\" looks excellent in a test. The reason is how the test was split. If the test accounts sit next to fraud you already know, the test measures how well you find the neighbours of known fraud. New rings have no known neighbours.",
   fig=fig("a5c", 336, "Two panels of the same six rings. Left: test accounts picked at random, two to three in most rings, each next to known members of its ring; 11 of 12 test fraud accounts are caught. Right: rings 3 and 4 held out whole as brand-new rings; none of their 12 accounts is caught.", "hold out whole rings, or the test is too kind", [
     label(30, 30, "RANDOM ACCOUNTS HELD OUT", "H"),
     *splitpanel(30, "acc"),
     label(30, 280, "11 of 12 test fraud accounts caught: 92%", "B"),
     line(440, 40, 440, 296, dash=True),
     label(470, 30, "WHOLE RINGS HELD OUT: RINGS 3 AND 4", "H"),
     *splitpanel(470, "ring"),
     label(470, 280, "0 of the 12 new-ring accounts caught", "R"),
     label(30, 324, "Constructed. Pale aqua: held out for the test. Grey: label known. White: not scored here.", "N")]),
   cards=[("live", "Two splits, two answers", 3, "<p>The rule: flag any account linked to a known fraud account. <strong>Split by account</strong>: two in three labels are known, picked at random, and the rest are the test. The rule catches 11 of the 12 fraud accounts in the test, 92%. It flags 19 accounts, so precision is 58%, against a base rate of 9%.</p><p><strong>Split by ring</strong>: rings 3 and 4 are brand new and have no known labels. The rule catches 0 of their 12 accounts. The first test measured how well we find accounts next to fraud we already know, not new rings. Split by group, or by time, so the test looks like the future.</p>"),
     ("live", "What the research says", 3, "<p>Yang, Lichtenwalter and Chawla studied how link prediction is tested. They warn that \"in longitudinal networks, randomly sampling edges for testing from a single data set in a supervised approach reflects prediction performance with respect to a random process\". A longitudinal network is one that grows over time. They also point to \"extreme class imbalance\": almost every pair is not a link.</p><p>Their advice on plots: \"Precision and precision-recall curves offer baseline performance calibrated to the class balance ratio, and this can present a soberer view of performance.\" Saito and Rehmsmeier make the same case in their title: \"The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets\".</p>"),
     ("self", "A leakage check for graph features", 2, table(["Question", "If yes"], [["Was the feature computed after the label date?", "Recompute it with data from before"], ["Do test accounts share a ring or group with training accounts?", "Split by group or ring instead"], ["Does a feature use labels, such as links to known fraud?", "Use only labels known before the test date"], ["Is precision reported against the base rate?", "Say: 58% against 9%, not 58% accurate"]]))],
   story="<strong>The test that was too kind.</strong> At constructed Quillwork, the data scientist's first test of the rule \"linked to a known fraud account\" showed 92% recall, and the head of the fraud team wanted it live the same week. The fraud analyst asked one question: had any test account come from a ring nobody knew about? None had. The data scientist held out two whole rings instead, and the rule caught none of their 12 accounts. It went live as a tool for known rings, with a note saying so.")],
 demo=dict(h2="Your feature list", lede="Use your own data: any table of people or accounts and what they share, from session 2. If you have none, use Quillwork's. Paper is enough.",
  fig=fig("a5d", 236, "Four steps: list the features, mark when each is known, design the test split by group or by time, and score the rule by hand while a partner hunts for a leak.", "list, date, split, hunt the leak", [
     doc(60, 30, 66, 84, "soft", 5), label(93, 166, "List features", "L", "middle"), label(93, 184, "6 min", "S", "middle"), arrow(152, 72, 192, 72),
     dial(206, 36, "soft"), label(241, 166, "Mark when known", "L", "middle"), label(241, 184, "5 min", "S", "middle"), arrow(296, 72, 336, 72),
     *net({"a": (366, 50, "mint"), "b": (406, 42, "mint"), "c": (390, 92, "mint"), "d": (470, 50, "soft"), "e": (506, 82, "soft"), "f": (462, 100, "soft")}, [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("e", "f"), ("d", "f")]),
     label(436, 166, "Split by group", "L", "middle"), label(436, 184, "6 min", "S", "middle"), arrow(536, 72, 576, 72),
     person(598, 40, "soft"), speech(654, 28, 190, 40, "Does this one know the answer?"), label(720, 166, "Score and hunt", "L", "middle"), label(720, 184, "5 min", "S", "middle"),
     label(30, 222, "A feature you cannot date is a feature you cannot trust.", "N")]),
  steps=[("<strong>List the features.</strong> Six minutes. For the model your team uses, or would use, write the graph features you could add. Start with degree, connected group size, community size and links to known cases. Add one ordinary feature you already have, so the list is complete.", "★ Quillwork's list", """
Graph       degree (device and payout links)
            connected group size
            community size (Louvain, seed fixed)
            links to known fraud accounts
Ordinary    account age, sales, refunds
Label       confirmed fraud, as decided by
            the fraud team"""),
   ("<strong>Mark when each is known.</strong> Five minutes. Next to each feature, write whether it is known before or after the label date, the day the account was confirmed as fraud or not. A feature known only after the label date leaks the answer.", "★ Quillwork, marked", """
degree                 before, if links are cut
                       at the label date
community size         before, same condition
links to known fraud   only labels known before
                       the label date: careful
refunds                before
"frozen by the team"   AFTER: it is the answer
                       in disguise. Drop it."""),
   ("<strong>Design the split.</strong> Six minutes. Write how you will hold out the test: whole groups, such as rings, shops or customers, or a time cut, where everything after one date is the test. Write why a random split would be too kind for your data.", "★ Quillwork's split", """
Test 1   whole rings held out: rings 3 and 4
         are brand new, never labelled
Test 2   time cut: accounts that joined after
         the last month are the test
Report   precision and recall against the
         base rate of 9%
Why not  random accounts sit next to known
random   members of their own ring"""),
   ("<strong>Score and hunt.</strong> Five minutes. Score the rule \"linked to a known fraud account\" by hand for one ring held out whole: for each of its accounts, does it share anything with a known fraud account? In <a href=\"https://github.com/phoebefu6/learn-graph-analytics-with-phoebe/tree/main/starter\">the starter</a>, <code>hunt.py</code> builds the same graph if you prefer code. Then a partner reads your feature list and looks for one feature that knows the answer.", "★ After you have tried: ring 3 held out", """
Ring 3 shares only one payout account,
among its own 6 members.
No member shares anything with a known
fraud account.

Rule result: 0 of 6 caught.
Under the random split, the same rule
caught 11 of 12 test fraud accounts.
The rule finds neighbours of known
fraud. It cannot find a new ring.""")],
  bad=("A test that leaks", "We split the accounts at random, 80 to 20,\nand used \"links to known fraud\" as a feature.\nRecall was 92%, so the model is ready.\n\nWhich rings were in the test? Were any new?\nWhen was each label known?\nHow does 58% precision compare with 9%?")),
 home_h2="Before session 6", home=["Finish your feature list, with the date each feature is known.", "Run one link score, such as Adamic-Adar, on your graph. Hide one link in ten and count how many come back at the top.", "Test one rule or model twice: split at random, and split by group or by time. Write both results next to the base rate.", "Bring one flagged group. Session 6 turns it into a case file for the fraud team."],
 quiz=[dict(q="Adamic-Adar finds 49 of 54 hidden links at Quillwork. A colleague wants it to flag brand-new accounts. What do you say?", a=1, o=["Good idea, because 91% is far above the random rate", "A new account has no links yet, so it scores zero", "Use Jaccard instead, because it suits new accounts", "Good idea, if the hidden links were chosen at random"], why="Link scores count shared neighbours. An account with no links shares nothing with anyone, so every pair with it scores zero. Use ordinary features or a time-based check for new accounts."),
  dict(q="A model using \"links to known fraud\" scores 92% recall on a random split. What do you check first?", a=3, o=["Whether a deeper model would score even higher", "Whether the ROC curve is above 0.9 as well", "Whether degree should be added as a second feature", "Whether whole new rings were held out in the test"], why="A random split leaves known members of the same ring in training, so test accounts sit next to known fraud. Holding out whole rings shows how the model does on rings nobody knows yet: at Quillwork, 0 of 12."),
  dict(q="Which feature leaks the answer into a fraud model?", a=0, o=["Whether the fraud team has frozen the account", "How many accounts share a device with it", "The size of the community it belongs to", "How many days ago the account was opened"], why="An account is frozen because the team decided it was fraud, so the feature is the label in disguise and is known only after the label date. The other three can be computed from data before the label date.")],
 sources=[(1, "common_neighbors, jaccard_coefficient, adamic_adar_index", "NetworkX 3.7 documentation, read 18 December 2026"), (1, "No single clear winner; simple measures do well", "Liben-Nowell and Kleinberg, 2004 preprint, journal version 2007"), (1, "Random sampling in longitudinal networks; extreme class imbalance; precision-recall is soberer", "Yang, Lichtenwalter and Chawla, Knowledge and Information Systems, 2015"), (1, "The precision-recall plot is more informative than ROC on imbalanced data", "Saito and Rehmsmeier, PLOS ONE, 2015"), (1, "Hidden links, Adamic-Adar, and the two splits", "Calculated from the constructed Quillwork data by a written program"), (0, "Feature work and graph neural networks", "In the courses Feature Engineering and Deep Learning"), (0, "Quillwork and its stories", "Constructed for teaching")],
 cheat=[("Shared neighbours", "Two accounts with many in common may link next."), ("Rare counts more", "Adamic-Adar weighs a quiet shared neighbour higher."), ("No links, no score", "A brand-new account scores zero with everyone."), ("Graph to columns", "Degree, group, community, links to known fraud."), ("Date every feature", "Known after the label date means it leaks."), ("Split by group or time", "A random split measures the neighbours of known fraud.")],
 next="You have features and an honest test. Session 6 puts one flagged ring through the whole investigation: the queue, the case file, and what the fraud team does next.")
