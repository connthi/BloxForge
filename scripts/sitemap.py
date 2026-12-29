"""
The site's one source of truth.

build-nav.py, build-meta.py and build-og.py all read this, so a page added
here gets navigation, share metadata and a share card without any of them
drifting apart.
"""

SITE_URL = "https://connthi.github.io/BloxForge"
SITE_NAME = "BLOXFORGE"

# path            repo-root relative
# group           which column it sits in, in the jump menu
# label           nav label (may contain entities)
# title           share-card headline and og:title
# kicker          small line above the headline on the card
# desc            og:description — one sentence, written for a stranger
PAGES: list[dict] = [
    dict(path="index.html", group="Start", label="Build log",
         kicker="Week 00 &middot; building in public",
         title="Building a Roblox studio in public",
         desc="One year of shipping Roblox games with Claude, and selling every system built along the way. Filmed from day zero, including the weeks where nothing works."),

    dict(path="pages/00-phase-zero.html", group="Start", label="Phase 0 setup",
         kicker="Phase 0 &middot; 45 items",
         title="Everything to set up before the first game",
         desc="Accounts, channels, boundaries and decisions — sorted by what blocks the build, what queues on someone else, and what can wait."),

    dict(path="pages/14-fast-path.html", group="Start", label="14 &#183; Fast path",
         kicker="Chapter 14", title="The Fast Path",
         desc="The shortest route from nothing to a playable Roblox game built by an AI agent, and what changed between August and December 2026."),

    dict(path="pages/15-first-build.html", group="Start", label="15 &#183; First build",
         kicker="Chapter 15", title="The First Build",
         desc="What building a first Roblox game with an AI agent is actually like: what worked, every bug the first playtest found, how the pacing maths held up, and what is still unproven."),

    dict(path="pages/16-art-styles.html", group="Start", label="16 &#183; Art styles",
         kicker="Chapter 16", title="Art Styles",
         desc="Which art styles the most-played Roblox games use, measured from their store art, and five of them rebuilt in Studio with full recipes for colour, lighting and UI."),

    dict(path="pages/17-untapped-niches.html", group="Start", label="17 &#183; Untapped niches",
         kicker="Chapter 17", title="Untapped Niches",
         desc="Which Roblox niches are crowded, which are nearly empty, which new games are breaking out and which types earn the most, from live data on 1,700 games."),

    dict(path="pages/18-getting-players.html", group="Start", label="18 &#183; Getting players",
         kicker="Chapter 18", title="Getting Players",
         desc="How Roblox decides which games to recommend, what ads cost, how to use short video, and a launch plan for a solo developer on a small budget."),

    dict(path="pages/19-build-lab.html", group="Start", label="19 &#183; The build lab",
         kicker="Chapter 19", title="The Build Lab",
         desc="How to make a Roblox game feel interactive: a playable prototype, a reusable game feel kit, and every bug that only showed up in a running game."),

    dict(path="pages/20-what-top-games-sell.html", group="Start", label="20 &#183; What top games sell",
         kicker="Chapter 20", title="What Top Games Sell",
         desc="Real game pass prices from 428 live Roblox games: what the top earners sell, how much they charge, and a starting shop for a small tycoon."),

    dict(path="pages/21-making-it-feel-alive.html", group="Start", label="21 &#183; Making it feel alive",
         kicker="Chapter 21", title="Making It Feel Alive",
         desc="How still screens in a Roblox game became living moments: reveals, midnight, fight endings, quiet music, and the bugs only real play exposed."),

    dict(path="pages/22-getting-ready-to-launch.html", group="Start", label="22 &#183; Getting ready to launch",
         kicker="Chapter 22", title="Getting Ready to Launch",
         desc="The last steps before a Roblox launch: trailer, covers, shop icons, tracking, an eight-player test with one person, and which publishing steps only the owner can do."),

    dict(path="pages/23-clips-codes-and-community.html", group="Start", label="23 &#183; Clips, codes and community",
         kicker="Chapter 23", title="Clips, Codes and Community",
         desc="What to prepare before anyone can play your Roblox game: short videos, codes, friend rewards, a banner, a community and a first group of testers."),

    dict(path="pages/24-a-voice-for-the-videos.html", group="Start", label="24 &#183; A voice for the videos",
         kicker="Chapter 24", title="A Voice for the Videos",
         desc="Two testers, wheels copied from the videos players already know, and a storyteller narrator made with a free voice model on a Mac. What worked, what went muddy, and how it was fixed."),

    dict(path="pages/25-forty-new-monsters.html", group="Start", label="25 &#183; Forty new monsters",
         kicker="Chapter 25", title="Forty New Monsters",
         desc="How an agent drew 40 new monsters for a Roblox game in eight drops overnight: a detail budget that climbs with rarity, story props that stay off the battlefield, and card pictures made with the screen locked."),

    dict(path="pages/26-a-christmas-update.html", group="Start", label="26 &#183; A Christmas update",
         kicker="Chapter 26", title="A Christmas Update",
         desc="A Christmas update built overnight: winter monsters you unlock with challenges, a fan vote run through narrated videos, and five weapons with one twist each and a Robux version that is mostly about looks."),

    dict(path="pages/27-the-christmas-wheel.html", group="Start", label="27 &#183; The Christmas wheel",
         kicker="Chapter 27", title="The Christmas Wheel",
         desc="Christmas monsters moved from one-time challenge prizes to a Christmas wheel with spins from quests, daily quests and money while away held for January, and a simulation that found the slow middle of a tycoon."),

    dict(path="pages/28-a-graphics-update.html", group="Start", label="28 &#183; A graphics update",
         kicker="Chapter 28", title="A Graphics Update",
         desc="Flat neon rectangles replaced with soft 3D light, real shards and chunky lettering, using only textures inside Roblox: how soft rays are built from Beams, a snowy town with glowing pedestals, and skies for event nights."),

    dict(path="pages/29-from-shapes-to-sculpted.html", group="Start", label="29 &#183; From shapes to sculpted",
         kicker="Chapter 29", title="From Shapes to Sculpted",
         desc="Two old demos rebuilt as full games, called “basically just shapes” by the owner the same night, and then given more than 200 sculpted models made by scripts in Blender: how the models are made, painted and kept light enough for phones."),

    dict(path="pages/01-strategy.html", group="Get started", label="01 &#183; Strategy",
         kicker="Chapter 01", title="The Strategy",
         desc="The business model, the three revenue lines, the honest maths on what this actually requires, and the decision gates that say when to stop."),

    dict(path="pages/02-setup.html", group="Get started", label="02 &#183; Stack &amp; Setup",
         kicker="Chapter 02", title="The Stack &amp; Setup",
         desc="Claude Code, Roblox Studio's built-in MCP server, Rojo and git — installed, connected and verified, written for someone who has never opened Studio."),

    dict(path="pages/03-vibecoding.html", group="Get started", label="03 &#183; Vibecoding",
         kicker="Chapter 03", title="The Vibecoding Playbook",
         desc="How to run Claude so it builds what you meant: CLAUDE.md, subagents, plan mode, hooks, and the review gates that stop it drifting for six hours."),

    dict(path="pages/05-games.html", group="Build", label="05 &#183; Game concepts",
         kicker="Chapter 05", title="Game Concepts",
         desc="Which genres actually earn, why, and eight concepts scored on build effort against revenue ceiling."),

    dict(path="pages/06-timeline.html", group="Build", label="06 &#183; 52-week timeline",
         kicker="Chapter 06", title="The 52-Week Timeline",
         desc="A year, week by week: what you build, what your collaborators do in parallel, and the go/no-go gate at the end of every phase."),

    dict(path="pages/13-idea-bank.html", group="Build", label="13 &#183; Idea bank",
         kicker="Chapter 13 &middot; 41 concepts", title="The Idea Bank",
         desc="Forty-one Roblox game concepts scored on repeatability, playability, income ceiling, build ease and current demand &#8212; sortable, re-weightable, and split into proven, emerging and untested."),

    dict(path="pages/10-luau.html", group="Build", label="10 &#183; Luau for reviewers",
         kicker="Chapter 10", title="Luau for Reviewers",
         desc="You don't need to write it, you need to catch it lying. The primer that lets you read an agent's output and spot the five failure modes."),

    dict(path="pages/04-prompts.html", group="Reference", label="04 &#183; Prompt library",
         kicker="Chapter 04 &middot; 38 prompts", title="The Prompt Library",
         desc="Copy-paste prompts for every system you'll build — persistence, economy, rebirth, trading, anti-exploit, UI, monetization."),

    dict(path="pages/12-resources.html", group="Reference", label="12 &#183; Resources",
         kicker="Chapter 12", title="Resource Library",
         desc="Every link in one place — official docs, libraries, marketplaces, communities and tools — organised by when you'll need them."),

    dict(path="pages/07-monetization.html", group="Business", label="07 &#183; Money",
         kicker="Chapter 07", title="Money &amp; Robux Economics",
         desc="Passes versus developer products, the 30% cut, DevEx maths, and what a given player count is actually worth in dollars."),

    dict(path="pages/08-growth.html", group="Business", label="08 &#183; Growth",
         kicker="Chapter 08", title="Discovery &amp; Growth",
         desc="What the 2026 algorithm rewards, the 60-second bounce trap, icon click-through, and the short-form video play that beats paid ads on cost per player."),

    dict(path="pages/09-backend.html", group="Business", label="09 &#183; The product",
         kicker="Chapter 09", title="The Product Business",
         desc="Turning a codebase into four things you can sell, where to sell each, and how the Creator Store's 100% net proceeds changes the calculus."),

    dict(path="pages/11-costs.html", group="Business", label="11 &#183; Costs",
         kicker="Chapter 11", title="Costs &amp; Budget",
         desc="Every line item, three budget tiers, when to spend and when not to, and the break-even table for ad spend."),

    dict(path="tools/concept-scorer.html", group="Tools", label="Concept scorer",
         kicker="Free tool", title="Game concept scorer",
         desc="Score concepts against build speed, content scaling, monetization fit, hook clarity and product yield &#8212; then weight what your business actually needs and get a ranked answer."),

    dict(path="tools/robux-calculator.html", group="Tools", label="Robux &#8594; dollars",
         kicker="Free tool", title="Robux &#8594; dollars calculator",
         desc="What a game pass actually pays you after the 30% cut and DevEx conversion. Model it forwards from a price or backwards from an income target. Every rate editable."),

    dict(path="tools/loot-simulator.html", group="Tools", label="Loot simulator",
         kicker="Free tool", title="Loot table simulator",
         desc="Turn drop weights into what players actually feel: real odds, a Monte Carlo run, how long the unluckiest tenth wait — and a Luau config you can paste straight in."),
]

GROUP_ORDER = ["Start", "Get started", "Build", "Reference", "Business", "Tools"]


def by_group() -> list[tuple[str, list[dict]]]:
    return [(g, [p for p in PAGES if p["group"] == g]) for g in GROUP_ORDER]


def slug(path: str) -> str:
    """assets/og filename stem for a page path."""
    if path == "index.html":
        return "home"
    return path.rsplit("/", 1)[-1].removesuffix(".html")


def rel(target: str, from_page: str) -> str:
    """Path to `target` as seen from `from_page`, both repo-root relative."""
    return "../" * from_page.count("/") + target
