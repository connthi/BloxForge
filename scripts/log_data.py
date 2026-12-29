"""
The build log, as data.

The homepage is generated from this file. Edit here, run
`python3 scripts/build-home.py`, and the log, the status strip, the week
number and the Phase 0 readout all update together.

Why this is data and not HTML: the log is the only part of the site that is
supposed to change every week. Hand-editing index.html means the day the
first game is chosen, the entry saying it is undecided quietly stays up —
which is exactly what happened before this file existed.

Why the entries are still written by hand: a log generated from commit
messages is a changelog, and a changelog is the thing that made this site
read as machine-written in the first place. The mechanical parts are
computed; the judgement is not.

  status   ok | open | fail   — shipped, in progress, or it broke
  proof    links and evidence. Use ("missing", "...") for evidence that
           does not exist yet; it renders as a visible gap.
"""

import datetime

# Week 00 began the day the project started.
START_DATE = datetime.date(2026, 8, 9)

# The honest numbers. These are the first thing a visitor reads, so they are
# the last thing that should ever be out of date.
STATUS = [
    ("Games shipped", "0", "pending",
     "The first game is a private test, and its launch list is down to what only a person can do."),
    ("Revenue", "$0", "pending",
     "The first game has 4 passes and 19 products set up, plus Christmas spins and Robux weapons designed but not created yet. No player can buy any of them yet."),
    ("Studio MCP bridge", "Working", "ok",
     "Connected 18 Dec 2026. An agent opened the starter game and played it through to a rebirth."),
    ("Products for sale", "0", "pending",
     "The kit exists as code with two modules implemented, not as a product."),
]

# Newest first.
LOG = [
    dict(
        id="2026-12-29-sculpted",
        date="29 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="Two old demos became full games, then got real models",
        body=[
            "Two small demos from the start, a night motel and a tornado, were rebuilt as full games with saving, a shop and "
            "something to come back for. The owner called the graphics &#8220;basically just shapes&#8221;, and that was fair.",
            "So the agent wrote a small model factory on top of Blender and replaced everything: more than 200 sculpted, "
            "painted models, from a dragon to a Ferris wheel. Both games run at 60 fps on a Mac. Neither is on Roblox yet.",
        ],
        proof=[("pages/29-from-shapes-to-sculpted.html", "Read it &rarr;"),
               ("missing", "not on Roblox yet, and not tried on a phone")],
    ),
    dict(
        id="2026-12-23-graphics",
        date="23 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="A graphics update: real light instead of rectangles",
        body=[
            "Every flat effect in <strong>Saviors vs Nightmares</strong> is now soft 3D light: pillars and god rays built from "
            "Roblox&#8217;s own glow texture, cards that break into real shards, and titles with chunky extruded letters.",
            "The town went Christmas: snow, presents, string lights, a tree on the wheel tower, pedestals that glow by rarity, "
            "and a different sky for each event night. Nothing was uploaded, and it runs at 60 fps. Not live yet.",
        ],
        proof=[("pages/28-a-graphics-update.html", "Read it &rarr;"),
               ("missing", "not in the live game yet")],
    ),
    dict(
        id="2026-12-23-christmas-wheel",
        date="23 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="The Christmas monsters moved onto their own wheel",
        body=[
            "Challenges now give spins on a separate Christmas wheel instead of handing over a monster, with three small "
            "quests a day and Santa guaranteed for finishing every milestone. All 40 new monsters join the normal wheel at once.",
            "Daily quests, a monster book and money while you&#8217;re away are built and held for January. A simulation of 200 "
            "players found the slow stretch after the first hour.",
        ],
        proof=[("pages/27-the-christmas-wheel.html", "Read it &rarr;"),
               ("missing", "not in the live game yet")],
    ),
    dict(
        id="2026-12-22-christmas",
        date="22 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="A Christmas update, built overnight",
        body=[
            "<strong>Saviors vs Nightmares</strong> now has ten winter monsters you unlock with challenges, like rolling 50 "
            "times or surviving 10 nights. Four come out for Christmas, and fans vote on the order of the rest.",
            "The boxing glove has company: a sword, frying pan, baseball bat, paintball gun and bow, each with one twist and a "
            "Robux version that keeps your levels. Three narrated videos are ready to post. None of it is live yet.",
        ],
        proof=[("pages/26-a-christmas-update.html", "Read it &rarr;"),
               ("missing", "not in the live game yet")],
    ),
    dict(
        id="2026-12-21-forty-monsters",
        date="21 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="Forty new monsters, drawn overnight",
        body=[
            "The <strong>Saviors vs Nightmares</strong> roster now has all 40 new monsters drawn, in eight drops of five, "
            "each with a little story scene that shows on its pedestal and card but stays out of fights.",
            "The owner caught the quality slipping after two drops, so detail now climbs with rarity and every drop is "
            "checked against the original cast. The Mac locked overnight, so the cards were drawn in Blender from data "
            "the game saved. None of it is in the live game yet.",
        ],
        proof=[("pages/25-forty-new-monsters.html", "Read it &rarr;"),
               ("missing", "not in the live game yet")],
    ),
    dict(
        id="2026-12-20-voice",
        date="20 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="The videos got a narrator",
        body=[
            "Two friends tested <strong>Saviors vs Nightmares</strong>. The first one's list is fixed. The second "
            "said it feels like a one day game, so the roster is planned to grow from 24 monsters to 64.",
            "The short videos now have a horror-storyteller voice made with a free model on the Mac, and the "
            "midnight wheels now look like the videos the game is based on. It took a fix for a voice that "
            "slowly went muffled.",
        ],
        proof=[("pages/24-a-voice-for-the-videos.html", "Read it &rarr;"),
               ("missing", "nothing posted yet")],
    ),
    dict(
        id="2026-12-19-clips-codes",
        date="19 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="Thirteen videos before the first player",
        body=[
            "<strong>Saviors vs Nightmares</strong> now has 13 short videos, codes, a reward for inviting "
            "friends, a channel banner and a plan for what to post and when.",
            "Testing found one more hidden problem: the thank-you for joining a friend appeared during the "
            "victory scene, when nobody could see it.",
        ],
        proof=[("pages/23-clips-codes-and-community.html", "Read it &rarr;"),
               ("missing", "nothing posted yet")],
    ),
    dict(
        id="2026-12-19-launch-prep",
        date="19 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="From finished to ready",
        body=[
            "<strong>Saviors vs Nightmares</strong> got its trailer, five covers, 23 shop icons, a daily "
            "reward and tracking. Eight simulated players filled a server without slowing it down.",
            "A careful pass also found seven problems in a game that looked finished, "
            "including a paid chat tag that never showed up. What is left needs a person: an age check, "
            "a real phone and real testers.",
        ],
        proof=[("pages/22-getting-ready-to-launch.html", "Read it &rarr;"),
               ("missing", "private test, no players")],
    ),
    dict(
        id="2026-12-19-feel-alive",
        date="19 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="Still screens out, living moments in",
        body=[
            "<strong>Saviors vs Nightmares</strong>, a monster tycoon, went from working to alive. "
            "Monsters burst out of their cards, lightning strikes your manor on a rebirth, and "
            "midnight builds up for ten seconds before the clock strikes.",
            "The new chapter covers the recipe, the sound levels and the seven bugs that only "
            "showed up on film. The game is a private test, so no player has judged it yet.",
        ],
        proof=[("pages/21-making-it-feel-alive.html", "Watch it &rarr;"),
               ("missing", "private test, no players")],
    ),
    dict(
        id="2026-12-18-build-lab",
        date="18 Dec 2026",
        status="ok",
        tags=["Shipped", "Game", "Research"],
        title="A prototype that moves, and a map of where the gaps are",
        body=[
            "An overnight session produced the first prototype that feels like a game. "
            "Exhibits earn money by day, then <strong>grow legs and run at midnight</strong>. "
            "It was played in Studio from the first crate to a rebirth at 60 frames a second.",
            "Alongside it, live data on about 1,700 games shows which themes are crowded and "
            "which are nearly empty, and Roblox's own documentation shows what its "
            "recommendations reward.",
            "Running the game also exposed two faults in the style kit published earlier the "
            "same day. Both are fixed. Nobody else has played it yet.",
        ],
        proof=[("pages/19-build-lab.html", "Watch it &rarr;"),
               ("pages/17-untapped-niches.html", "The gaps &rarr;"),
               ("pages/18-getting-players.html", "Getting players &rarr;"),
               ("missing", "one tester, not published")],
    ),
    dict(
        id="2026-12-18-build-lab",
        date="18 Dec 2026",
        status="ok",
        tags=["Shipped", "Game", "Research"],
        title="A prototype that moves, and a map of where the gaps are",
        body=[
            "An overnight session produced the first three prototypes that feel like games. "
            "Museum exhibits <strong>grow legs and run at midnight</strong>, a tornado eats a "
            "town, and a motel clerk has to spot which guests are not human.",
            "Alongside them, live data on about 1,700 games shows which themes are crowded or "
            "nearly empty, and what 428 of those games really charge.",
            "Running the game also exposed two faults in the style kit published earlier the "
            "same day. Both are fixed. Nobody else has played it yet.",
        ],
        proof=[("pages/19-build-lab.html", "Watch it &rarr;"),
               ("pages/17-untapped-niches.html", "The gaps &rarr;"),
               ("pages/18-getting-players.html", "Getting players &rarr;"),
               ("pages/20-what-top-games-sell.html", "Real prices &rarr;"),
               ("missing", "one tester, not published")],
    ),
    dict(
        id="2026-12-18-art-styles",
        date="18 Dec 2026",
        status="ok",
        tags=["Shipped", "Art"],
        title="Five Roblox art styles, measured and rebuilt",
        body=[
            "The 45 most-played games were sorted by how they look, and the colours in their "
            "store art were measured. <strong>Most of the tycoons on the list use bright "
            "studs</strong>, which is also the cheapest style to build.",
            "Five styles were then rebuilt in Studio from one set of code, using the same "
            "small museum each time. Comparing them with the real games in numbers showed "
            "that two were clearly off, so those were fixed.",
            "The menus do not work yet, nothing has been tried on a phone, and the tycoon "
            "itself has not been re-skinned.",
        ],
        proof=[("pages/16-art-styles.html", "All five, with recipes &rarr;"),
               ("missing", "not used in a game yet")],
    ),
    dict(
        id="2026-12-18-first-playtest",
        date="18 Dec 2026",
        status="ok",
        tags=["Shipped", "Game"],
        title="The starter game runs, and the first playtest found what the tests missed",
        body=[
            "The starter kit now ships a small tycoon. An agent opened it in Studio and "
            "played it from claiming a plot to the first rebirth. The bridge that was "
            "&ldquo;unverified&rdquo; since August works.",
            "Every automated check had passed, and the real playtest <strong>still found two "
            "bugs</strong>: waiting on the collect pad paid only once, and the machine names "
            "overlapped. Both are fixed. It also showed that closing a place in Studio "
            "overwrites a newer build without saying so.",
            "It is not a finished game. There is no saving, no theme, about two minutes of "
            "new content, and no person has played it yet.",
        ],
        proof=[("pages/15-first-build.html", "Field notes &rarr;"),
               ("pages/14-fast-path.html", "Build it yourself &rarr;"),
               ("missing", "not published, no human players")],
    ),
    dict(
        id="2026-08-10-selfcheck",
        date="10 Aug 2026",
        status="ok",
        tags=["Shipped", "Site"],
        title="The docs now check themselves, because I won't",
        body=[
            "I start building tomorrow and I am not going to re-read any of this. Anything "
            "that needs maintaining will rot, so the last useful work was making things "
            "self-checking rather than writing more to read.",
            "A monthly job now re-verifies every third-party video reference and flags any "
            "dated claim past 120 days, and <strong>opens an issue</strong> when something "
            "rots &mdash; a red X on a repo nobody is looking at is the same as no check. "
            "It also inventories every hard-coded platform rate with file and line, so when "
            "Roblox moves the DevEx number it is one sweep instead of a hunt.",
            "This page is now generated from a data file for the same reason. The entry "
            "below saying the first game was undecided had already been false for a day.",
        ],
        proof=[("scripts/check-freshness.py", "check-freshness.py"),
               ("done", "3 dated claims tracked, 25 rate references indexed")],
    ),
    dict(
        id="2026-08-10-tycoon",
        date="10 Aug 2026",
        status="ok",
        tags=["Decided", "Game"],
        title="First game is a tycoon. The theme is deliberately not chosen.",
        body=[
            "A tycoon's architecture is theme-independent &mdash; currency, generators, "
            "purchase prompts, rebirth and persistence behave identically whether it is a "
            "bakery or a spaceship. So the whole system layer gets built now and skinned "
            "later, with nothing rewritten.",
            "The concept scorer actually ranked collector simulator higher, at 92% against "
            "82%. That is not being ignored: prototype-01 is a pipeline proof, not the bet. "
            "Written down so a later reading does not look like I overruled my own tool.",
            "<strong>Kill criteria are now written</strong> &mdash; 60-second bounce above "
            "60%, D1 below 8%, median session under four minutes. Any two trip and it stops. "
            "Set today, before a line of game code, specifically so the version of me who is "
            "attached to this game did not choose them.",
        ],
        proof=[("pages/13-idea-bank.html", "The idea bank &rarr;"),
               ("tools/concept-scorer.html", "Concept scorer &rarr;"),
               ("missing", "theme &mdash; not chosen")],
    ),
    dict(
        id="2026-08-10-prep",
        date="10 Aug 2026",
        status="ok",
        tags=["Shipped", "Prep"],
        title="Two repos, a scorer, and links that finally look like something",
        body=[
            "The scaffold exists. <strong>bloxforge-kit</strong> is its own repo &mdash; the "
            "framework as a package, so &ldquo;extractable and sellable&rdquo; is enforced by "
            "a boundary instead of by discipline. <strong>prototype-01</strong> consumes it, "
            "and the starter kit is finally instantiated: five subagents, four commands and "
            "the hooks are live in a real project rather than sitting as templates.",
            "<strong>Analytics is implemented first</strong>, because it is the only system "
            "that cannot be retrofitted &mdash; session tracking, the first-minute funnel and "
            "the 60-second bounce. The other five modules are documented stubs that "
            "<em>raise</em>. A stub returning nil gets found in month three by a player; one "
            "that shouts gets found today.",
        ],
        proof=[("pages/00-phase-zero.html", "Phase 0 &rarr;"),
               ("missing", "nothing run in Studio yet")],
    ),
    dict(
        id="2026-08-09-tools",
        date="09 Aug 2026",
        status="ok",
        tags=["Shipped", "Tools"],
        title="Two calculators, because the maths was only ever written down",
        body=[
            "The guide asserted that roughly a quarter of what a player spends reaches me, "
            "and that a drop table needs a pity timer. Both are now things you can put your "
            "own numbers into.",
            "<strong>Robux &rarr; dollars</strong> models the full chain in either direction, "
            "with every rate editable, because Roblox changes them. <strong>The loot "
            "simulator</strong> runs a real Monte Carlo against your weights and tells you "
            "how long the unluckiest tenth of players wait, in minutes. It exports a Luau "
            "config you can paste straight into the game.",
        ],
        proof=[("tools/robux-calculator.html", "Robux &rarr; dollars &rarr;"),
               ("tools/loot-simulator.html", "Loot simulator &rarr;"),
               ("done", "both verified against hand-computed values")],
    ),
    dict(
        id="2026-08-09-phase0",
        date="09 Aug 2026",
        status="open",
        tags=["In progress", "Phase 0"],
        title="The setup checklist, before any game code",
        body=[
            "Forty-nine things that have to exist first &mdash; accounts, channels, "
            "boundaries and decisions &mdash; sorted by whether they block the build, sit in "
            "someone else's queue, or can run alongside it. The ones that genuinely can't be "
            "deferred are tagged as such, and the rest must not stop me building.",
            "Includes the things that are cheap today and expensive later: the account "
            "topology, whether this is one brand or two, and where the package boundary goes.",
        ],
        proof=[("pages/00-phase-zero.html", "Work through it &rarr;")],
    ),
    dict(
        id="2026-08-09-redesign",
        date="09 Aug 2026",
        status="ok",
        tags=["Shipped", "Site"],
        title="Rebuilt the guide around evidence instead of cards",
        body=[
            "Audited the old site: thirteen pages, ~33,000 words, <strong>zero screenshots "
            "and zero video</strong>. It described enabling a toggle in Studio and never "
            "showed the toggle. That's why it read as machine-written &mdash; not the "
            "typography, the missing proof.",
            "New structure: this log is the spine and carries only footage I shot myself. "
            "The chapters became a reference system with real wayfinding. Third-party video "
            "is allowed there as sourcing, never here as evidence.",
        ],
        proof=[("pages/02-setup.html", "Chapter 02, rebuilt &rarr;"),
               ("missing", "devlog clip &mdash; not filmed")],
    ),
    dict(
        id="2026-08-09-stack",
        date="09 Aug 2026",
        status="fail",
        tags=["Blocked", "Toolchain"],
        title="Studio isn't installed, and the setup instructions were wrong anyway",
        body=[
            "Tried to verify the toolchain and failed before step one: <strong>Roblox Studio "
            "wasn't installed on this machine at all.</strong>",
            "The more useful failure is the second one. The old guide said to enable the "
            "bridge under <em>Studio Settings &rarr; Beta Features</em> and connect over SSE "
            "on <code>localhost:3004</code>. Roblox's own documentation says otherwise: it's "
            "under <strong>Assistant &rarr; &hellip; &rarr; Manage MCP Servers</strong>, it "
            "isn't flagged as beta, and it speaks <strong>stdio &mdash; not a TCP port</strong>. "
            "So my first check, &ldquo;is anything listening on 3004&rdquo;, was testing "
            "something that was never going to be true. It proved nothing, and I reported it "
            "as evidence.",
            "Both mistakes are the same mistake: writing down a procedure nobody had run. "
            "Every instruction in the chapters now carries a verification date and a source, "
            "or it's marked unverified.",
        ],
        cast=dict(
            bar="bash &mdash; stack verification, 9 Aug 2026",
            lines=[
                ('$ <u>ls -d /Applications/RobloxStudio.app</u>', None),
                ('<i>RobloxStudio.app NOT in /Applications</i>', None),
                ('', None),
                ('<b># the path Roblox\'s docs specify for the macOS MCP client</b>', None),
                ('$ <u>ls /Applications/RobloxStudio.app/Contents/MacOS/StudioMCP</u>', None),
                ('<i>not found &mdash; Studio not installed</i>', None),
                ('', None),
                ('$ <u>which rojo</u>', None),
                ('<i>rojo not found</i>', None),
            ],
            caption=("Cast 01", "Real output. Three failures, no cube, and one retracted claim."),
        ),
        proof=[("pages/02-setup.html#bridge", "The corrected procedure &rarr;"),
               ("missing", "Studio screenshots &mdash; needs capture")],
    ),
]
