#!/usr/bin/env python3
"""
Generate pages/00-phase-zero.html from the item list below.

The items are data, not markup, so the summary counts are computed rather
than typed. (Hand-counting them the first time produced four wrong numbers.)
Edit ITEMS and re-run:

    python3 scripts/build-phase-zero.py
"""

from __future__ import annotations

import html
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "pages" / "00-phase-zero.html"

# when: go | queue | block | oneway | parallel | later
TAGS = {
    "go":       ("do now",   "go"),
    "queue":    ("queues",   "queue"),
    "block":    ("blocks",   "block"),
    "oneway":   ("one-way",  "oneway"),
    "parallel": ("parallel", "parallel"),
    "later":    ("later",    "later"),
}

# Anything in BLOCKING cannot be deferred: it either stops the build or is
# waiting on a third party whose clock starts when you start it.
BLOCKING = {"block", "queue", "oneway"}

SECTIONS: list[dict] = [
    {
        "id": "thegame",
        "title": "What you are actually building",
        "intro": "This was missing from earlier versions of this list, which was an omission: "
                 "everything downstream waits on it.",
        "items": [
            ("genre", "Choose the genre", "Two different first games were written down and only one can be first. The concept scorer settles it with numbers rather than another round of discussion.", "oneway", "you",
             "Decided 10 Aug 2026: a tycoon. Recorded in prototype-01/docs/decisions.md, with why it does not contradict the scorer."),
            ("spec", "Fill in the spec", "A spec written after the code is a description, not a decision. Nothing beyond the bootstrap gets built until this exists.", "block", "you + me",
             "Filled for everything above the theme layer: core loop, first-60-seconds table, build order and out-of-scope list."),
            ("theme", "Choose the theme", "Deferred on purpose \u2014 a tycoon's architecture is theme-independent. But it must be chosen before any art, icon or thumbnail work, because the icon is a ranking input and cannot be themed after the fact.", "queue", "you"),
        ],
    },
    {
        "id": "accounts",
        "title": "Identity, accounts & money",
        "intro": "Boring, and some of it queues for days. That combination is why people skip it and "
                 "discover in month four that they cannot get paid.",
        "items": [
            ("2fa", "2FA on the Roblox account", "Authenticator app, not SMS. This account will hold real money and SIM-swap is the common attack.", "go", "you"),
            ("agever", "Age / ID verification", "Gates DevEx payouts and the higher verified-18+ earning rate. Can take days. Start it long before you need it.", "queue", "you"),
            ("publish-gate", "Qualify to reach under-16 players", "A new game starts with 16+ only. Younger players need 2FA, ID or age check, the full maturity questionnaire, a refundable 1,000 Robux (or two months of Plus or Premium) and an evaluation period. Checked 18 Dec 2026.", "queue", "you"),
            ("devex-req", "Re-check DevEx requirements", "Minimums, eligibility and rates change. Verify against Roblox's own page before planning around any number in this guide.", "go", "you"),
            ("topology", "Account topology decision", "Games publish under the group; the Creator Store sells from an individual account only. Pick the split before anything is published.", "oneway", "you"),
            ("group", "Create the Roblox group", "100 Robux. Professional home for the games, scoped collaborator permissions, and a growth channel in its own right.", "go", "you"),
            ("bank", "Separate bank account + card", "Free, and it makes the first tax season clerical instead of forensic. Do it before any money moves.", "go", "you"),
            ("tax", "Tax posture", "DevEx income is reportable. Set aside a fixed percentage from the first payout. No entity yet.", "later", "you"),
            ("alt-account", "Second Roblox account", "The only way to see your real new-player experience. Your main account has progress, group permissions and saved data that hide the first 60 seconds from you.", "go", "you"),
        ],
    },
    {
        "id": "brand",
        "title": "Name and brand",
        "intro": "You may have a naming problem: BLOXFORGE reads as a developer-tools name, not a game-studio "
                 "name. Kids installing a simulator and developers buying infrastructure are different buyers, "
                 "and one name rarely serves both.",
        "items": [
            ("brand-split", "One brand or two?", "Game studio versus tools brand. Splitting later means abandoning whichever audience was attached to the old name.", "oneway", "you"),
            ("handles", "Availability sweep, all at once", "Roblox group name, GitHub org, domain, TikTok, YouTube, Discord vanity, X. Check them in one sitting — partial availability is what forces awkward names.", "go", "you"),
            ("logo", "Logo and icon set", "First real task for the designer, and it unblocks every channel below.", "go", "UNOWNED"),
            ("design-owner", "Nobody owns visual design", "The team is Connor (build), CJ (video and social) and Jackson (business). Logo, game icon and thumbnails have no owner. Icon click-through is a ranking input, so this is not cosmetic \u2014 decide whether CJ absorbs it, you buy it in, or you accept a weaker icon and say so out loud.", "oneway", "you"),
            ("thumbs", "Game icon & thumbnail templates", "Icon click-through is a ranking input, not decoration. A reusable template lets you A/B rather than redraw.", "parallel", "UNOWNED"),
        ],
    },
    {
        "id": "channels",
        "title": "Channels — the ones that compound",
        "intro": "These cost nothing and are worth more the earlier they start. An account with six months of "
                 "history behaves differently on launch day than one created that morning. Highest return on "
                 "the page, and almost entirely unglamorous.",
        "items": [
            ("tiktok", "Studio TikTok", "Your cheapest acquisition channel by an order of magnitude. Start posting build footage before there is a game to promote.", "queue", "CJ"),
            ("youtube", "YouTube channel", "Long-form devlog for developers, Shorts for players. The devlog is the marketing for the product you sell in month eight.", "queue", "CJ"),
            ("discord", "Discord server", "Player retention now; delivery and support for licence subscribers later. Set moderation up front — your player audience includes minors.", "go", "you"),
            ("x", "X account", "Where the Roblox dev-tools conversation happens. Low effort, wrong to skip.", "parallel", "you"),
            ("email", "Email list", "The only audience asset you own outright. Every other channel is rented and can change its algorithm on you. Free tier is plenty.", "go", "you"),
            ("group-grow", "Grow the Roblox group", "Group members can be notified of updates — a free re-engagement channel most solo devs never build.", "parallel", "CJ"),
        ],
    },
    {
        "id": "engineering",
        "title": "Engineering foundation",
        "intro": "This is where the Prime Directive is either real or quietly abandoned.",
        "items": [
            ("mcp", "Verify the MCP bridge", "The gate. Studio is installed but the server is not registered with Claude Code yet. Nothing downstream is real until a red cube appears.", "block", "you + me"),
            ("api-services", "Enable API Services", "Without it every DataStore call fails silently in Studio. Costs an afternoon to discover.", "block", "you"),
            ("rojo", "Install Rojo, verify sync", "Without it your code is trapped in a binary .rbxl — unversionable, undiffable, unsellable.", "block", "me"),
            ("repo", "Game repo + starter kit", "The CLAUDE.md, five subagents and four commands currently exist only as templates in the site repo. None are active in a project.", "block", "me", 'prototype-01 pushed. Five subagents, four commands and the hooks are live in a real project instead of sitting as templates.'),
            ("cwd", "Resolve the working directory", "The folder this project runs from is empty and carries settings from an unrelated Lens Studio project.", "block", "me"),
            ("arch", "Repo & package architecture", "Framework as its own package from day one; games consume it at a pinned version. Decide before the first module, not after.", "oneway", "you + me", 'bloxforge-kit is its own private repo; the game consumes it. One-way door, closed and recorded in docs/decisions.md.'),
            ("wally", "Dependency manager + ProfileStore", "Never write a custom DataStore layer. Wire the package manager before the first dependency, not around it.", "block", "me"),
            ("ci", "Minimal CI: lint + type-check on push", "You do not read Luau. Automated checks are your proxy for code review — the thing that catches the agent quietly breaking something.", "block", "me", 'Workflows in both repos. selene, stylua and luau-lsp analyze all pass locally against both. Confirm the Actions tab is green.'),
            ("private-repo", "Private repo for subscribers", "The delivery mechanism for the paid framework. Should exist before the first sale, not after it.", "later", "me", 'bloxforge-kit is private and is the subscriber repo. Access is a collaborator invite.'),
            ("backup", "Backup & recovery plan", ".rbxl is binary and Studio can corrupt it. Accounts also get actioned. Decide now what losing the place file costs.", "parallel", "me"),
        ],
    },
    {
        "id": "measurement",
        "title": "Measurement — before launch, never after",
        "intro": "You cannot retrofit a baseline. If the first game launches without instrumentation, its first "
                 "week — the only week that tells you whether the concept works — is unrecoverable.",
        "items": [
            ("events", "Event schema", "Decide what you log before the first playtest: session start, first-60-second milestones, funnel steps, every purchase.", "block", "you + me", 'session_start, first_minute{mark}, session_end{seconds, bounced_60s, bounced_180s}, plus track/trackServer. Defined before any game code.'),
            ("bounce", "60-second bounce instrumentation", "The strongest negative ranking signal there is. It needs a custom event; nothing gives it to you for free.", "block", "me", "Implemented in the kit's Analytics module and fired automatically, not left to the game."),
            ("sheet", "One tracking sheet", "D1, D7, play days per user, median session, revenue per DAU. One sheet updated weekly, or you will argue from vibes.", "parallel", "you"),
            ("kill", "Kill criteria, written as numbers", "Write them now, while you have no emotional investment in any concept. In month five you will rationalise, and past-you is the only honest negotiator.", "oneway", "you", 'Written into prototype-01/docs/spec.md on 10 Aug, before any game code — 60s bounce above 60%, D1 below 8%, median session under 4 minutes. Framed as floors to stop at, not targets to clear.'),
        ],
    },
    {
        "id": "people",
        "title": "People — the part everyone skips",
        "intro": "Three people are building a business together and nothing is written down. Least fun item on "
                 "the page; most likely to end the project badly.",
        "items": [
            ("agreement", "Written agreement: IP & revenue split", "Drafts now exist in bloxforge-ops: IP assignment, plus collaborator and contractor versions. Sign the IP assignment first — it is needed either way and covers work already done.", "oneway", "all three"),
            ("cadence", "Weekly cadence", "What each person delivers each week, and what happens when someone's week disappears. You have 15–25 hours; they have less.", "go", "all three"),
            ("assets", "Shared asset location + naming", "Where visual assets are delivered and what they are called. Trivial now, miserable to retrofit across three prototypes.", "parallel", "UNOWNED"),
            ("decisions", "Decision log habit", "The template exists. Using it is what stops you re-litigating the same argument in month seven.", "parallel", "you", 'docs/decisions.md in both code repos, carrying the reasoning rather than just the outcome.'),
        ],
    },
    {
        "id": "product",
        "title": "Validate the product before building it",
        "intro": "Your own plan lists “building the expensive product before validating anyone wants the cheap "
                 "one” as a way you expect to fail. The fix is cheap and belongs here.",
        "items": [
            ("waitlist", "Waitlist on the site", "You already have the site. An email capture saying “the kit, when it's ready” is the cheapest demand test in existence. Zero signups is information worth having now.", "go", "me"),
            ("seller", "Creator Store seller setup", "On the individual account. Do it before you have something to sell, so paperwork is never the blocker.", "parallel", "you"),
            ("cheap-thing", "Ship one cheap thing early", "A small paid model or plugin teaches you the whole listing, moderation, pricing and payout pipeline for a fraction of the cost of learning it with the flagship.", "parallel", "you + me"),
            ("licence", "Licence terms + refund policy", "Must exist before the first sale, not after the first dispute. What buyers may and may not do with the code.", "later", "you"),
            ("pricing", "Price research", "What comparable kits and plugins actually sell for. Note the plugin ceiling sits far above the model ceiling.", "parallel", "you"),
        ],
    },
    {
        "id": "pipeline",
        "title": "Asset & content pipeline",
        "intro": "",
        "items": [
            ("moderation", "Test the moderation loop early", "Upload a throwaway asset and watch what happens. Uploads get moderated, moderation can fail, and you want to learn its timing on something that does not matter.", "queue", "you"),
            ("audio", "Audio policy", "Roblox's library and external audio have different licensing rules. Decide once rather than per game.", "parallel", "you"),
            ("toolbox", "Toolbox model policy", "Never install a free model without reading its scripts — already a hard rule in your CLAUDE.md. Backdoored models are common and the damage lands on your account.", "go", "me", 'A hard rule in both CLAUDE.md files: never install a free model without reading its scripts.'),
            ("devlog", "Devlog capture habit", "Film from week one. You cannot go back and shoot the beginning later, and the beginning is the most interesting part of the story you will sell.", "queue", "CJ"),
        ],
    },
]

DONT = [
    ("An LLC", "Costs money annually to protect revenue you do not have. Form it when there is income to shelter."),
    ("Paid ads", "Roblox ads run several times the cost of short-form seeding, and paid traffic into a game people leave in 60 seconds turns a small loss into a large one."),
    ("Hosted backend", "Already cut for year one, correctly. Uptime obligations for other people's games and costs that scale with their success rather than yours."),
    ("A premium domain", "GitHub Pages is free and already live. Buy one when something needs to look permanent."),
    ("The full framework product", "Build it as a by-product of shipping games, exactly as planned. Do not front-load it before anyone has asked."),
    ("A second prototype", "Not until the first is published and instrumented. The portfolio strategy needs data, and data needs a launch."),
]

WEEK_ZERO = [
    ("Start age / ID verification", "It queues, it gates getting paid, and it costs nothing to begin today."),
    ("Decide account topology and the brand split", "Group publishes games, individual account sells on the Creator Store. One brand or two. Both are one-way doors and both are free to decide now."),
    ("Run the name availability sweep", "All seven handles in one sitting, then register them even if they sit empty for a month."),
    ("Verify the MCP bridge end to end", "Studio is installed. Register the server, run the smoke test, watch a red cube appear. Everything else waits behind this."),
    ("Point a camera at it", "The editor films the verification session. It is devlog 01 and it costs an afternoon you are already spending."),
]


def esc(s: str) -> str:
    return html.escape(str(s), quote=False)


def main() -> None:
    total = sum(len(s["items"]) for s in SECTIONS)
    counts: dict[str, int] = {}
    for s in SECTIONS:
        for item in s["items"]:
            when = item[3]
            counts[when] = counts.get(when, 0) + 1
    blocking = sum(counts.get(k, 0) for k in BLOCKING)

    body: list[str] = []
    for s in SECTIONS:
        body.append(f'    <h2 class="ck-sec" id="{s["id"]}">{esc(s["title"])}'
                    f'<span class="done-of" data-for="{s["id"]}"></span></h2>')
        if s["intro"]:
            body.append(f'    <p>{esc(s["intro"])}</p>')
        body.append(f'    <ul class="ck" data-section="{s["id"]}">')
        for item in s["items"]:
            iid, title, why, when, who = item[:5]
            done = item[5] if len(item) > 5 else None
            label, cls = TAGS[when]
            key = f'{s["id"]}-{iid}'
            checked = ' checked data-default="1"' if done else ""
            evidence = (
                f'<span class="ev">{esc(done)}</span>' if done else ""
            )
            body.append(
                f'      <li data-when="{when}">'
                f'<input type="checkbox" id="{key}" data-key="{key}"{checked}>'
                f'<span><label class="t" for="{key}">{esc(title)}</label>'
                f'<span class="w">{esc(why)}</span>{evidence}</span>'
                f'<span class="meta"><span class="tagx {cls}">{label}</span>'
                f'<span class="who">{esc(who)}</span></span></li>'
            )
        body.append("    </ul>")

    dont_html = "\n".join(
        f'      <div><div class="t">{esc(t)}</div><div class="r">{esc(r)}</div></div>'
        for t, r in DONT
    )
    wz_html = "\n".join(
        f"      <li><b>{esc(t)}</b>{esc(r)}</li>" for t, r in WEEK_ZERO
    )
    rail_items = "\n".join(
        f'    <a href="#{s["id"]}">{esc(s["title"].split(" — ")[0])}</a>' for s in SECTIONS
    )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Phase 0 &#183; Setup checklist &#8212; BLOXFORGE</title>
<meta name="description" content="Everything to set up before the first game: accounts, channels, boundaries and decisions, sorted by what blocks the build, what queues on someone else, and what can wait.">
<link rel="stylesheet" href="../assets/css/core.css">
<link rel="stylesheet" href="../assets/css/docs.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='18' fill='%231C1A17'/><path d='M30 72V28h40M30 50h30' stroke='%23E0A458' stroke-width='11' fill='none'/></svg>">
</head>
<body data-assets="../assets/">

<a class="skip" href="#main">Skip to content</a>

<header class="dtop">
  <a class="brand" href="../index.html">Bloxforge</a>
  <a class="back" href="../index.html">&#8592; Build log</a>
  <div class="right"><a class="ghlink" href="https://github.com/connthi/BloxForge">GitHub</a></div>
</header>

<div class="shell">

  <nav class="rail" aria-label="Chapters">
    <div class="grp">Before you build</div>
    <a href="00-phase-zero.html" aria-current="page"><span class="dot"></span>00 &#183; Phase 0 setup</a>
    <a href="14-fast-path.html"><span class="dot"></span>14 &#183; The fast path</a>
    <a href="15-first-build.html"><span class="dot"></span>15 &#183; The first build</a>
    <a href="16-art-styles.html"><span class="dot"></span>16 &#183; Art styles</a>
    <a href="17-untapped-niches.html"><span class="dot"></span>17 &#183; Untapped niches</a>
    <a href="18-getting-players.html"><span class="dot"></span>18 &#183; Getting players</a>
    <a href="19-build-lab.html"><span class="dot"></span>19 &#183; The build lab</a>
    <a href="20-what-top-games-sell.html"><span class="dot"></span>20 &#183; What top games sell</a>
    <a href="21-making-it-feel-alive.html"><span class="dot"></span>21 &#183; Making it feel alive</a>
    <a href="22-getting-ready-to-launch.html"><span class="dot"></span>22 &#183; Getting ready to launch</a>
    <a href="23-clips-codes-and-community.html"><span class="dot"></span>23 &#183; Clips, codes and community</a>
    <a href="24-a-voice-for-the-videos.html"><span class="dot"></span>24 &#183; A voice for the videos</a>

    <div class="grp">Get started</div>
    <a href="01-strategy.html"><span class="dot"></span>01 &#183; Strategy</a>
    <a href="02-setup.html"><span class="dot"></span>02 &#183; Stack &amp; Setup</a>
    <a href="03-vibecoding.html"><span class="dot"></span>03 &#183; Vibecoding</a>

    <div class="grp">Build</div>
    <a href="05-games.html"><span class="dot"></span>05 &#183; Game concepts</a>
    <a href="06-timeline.html"><span class="dot"></span>06 &#183; 52-week timeline</a>
    <a href="10-luau.html"><span class="dot"></span>10 &#183; Luau for reviewers</a>

    <div class="grp">Reference</div>
    <a href="04-prompts.html"><span class="dot"></span>04 &#183; Prompt library</a>
    <a href="12-resources.html"><span class="dot"></span>12 &#183; Resources</a>

    <div class="grp">Business</div>
    <a href="07-monetization.html"><span class="dot"></span>07 &#183; Money</a>
    <a href="08-growth.html"><span class="dot"></span>08 &#183; Growth</a>
    <a href="09-backend.html"><span class="dot"></span>09 &#183; The product</a>
    <a href="11-costs.html"><span class="dot"></span>11 &#183; Costs</a>

    <div class="grp">Tools</div>
    <a href="../tools/robux-calculator.html"><span class="dot"></span>Robux &#8594; dollars</a>
    <a href="../tools/loot-simulator.html"><span class="dot"></span>Loot simulator</a>

    <div class="progress">
      <span class="lbl">Phase 0 complete</span>
      <div class="bar"><i data-rail-bar></i></div>
      <span class="lbl" style="margin-top:8px;display:block" data-rail-count>0 of {total}</span>
    </div>
  </nav>

  <main class="doc" id="main">
    <div class="crumb">Phase 0 &#183; before the first game</div>
    <h1>Setup checklist</h1>
    <p class="standfirst">
      Not documentation &#8212; accounts, channels, boundaries and decisions. {total} items, sorted by
      whether they block you, wait on someone else, or can happen while you build.
    </p>

    <div class="ck-progress">
      <span class="count" data-count>0 / {total}</span>
      <div class="bar"><i data-bar></i></div>
      <span class="blockers" data-blockers></span>
      <button class="ck-reset" type="button" data-reset>Reset</button>
    </div>

    <div class="note note--warn">
      <span class="lbl">Read this first</span>
      <p><strong>Setup is the most comfortable way to avoid shipping.</strong> This list is real, but only
      <strong>{blocking} of the {total}</strong> genuinely cannot be deferred &#8212; the ones that block the
      build, plus the ones sitting in someone else's queue. Everything else runs alongside building. If
      Phase 0 is still going in October, it stopped being setup.</p>
    </div>

    <div class="legend">
      <span class="k"><span class="tagx block">blocks</span> stops the build</span>
      <span class="k"><span class="tagx queue">queues</span> waits on someone else</span>
      <span class="k"><span class="tagx oneway">one-way</span> expensive to reverse</span>
      <span class="k"><span class="tagx go">do now</span> cheap and unblocked</span>
      <span class="k"><span class="tagx parallel">parallel</span> alongside building</span>
    </div>

{chr(10).join(body)}

    <h2 id="dont">What not to set up yet</h2>
    <p>Each of these is a real thing you will eventually want. Doing it now costs money or time that
    should go into shipping.</p>
    <div class="dont">
{dont_html}
    </div>

    <h2 id="week-zero">If you only do five things this week</h2>
    <ol class="steps">
{wz_html}
    </ol>

    <div class="note">
      <span class="lbl">The measure of success for Phase 0</span>
      <p>Not that the list is finished &#8212; it never will be. It is that <strong>you are building a game
      by the end of the month</strong>, with the queues started, the one-way doors closed behind you, and
      the measurement already running.</p>
    </div>

    <nav class="pagenav" aria-label="Chapter navigation">
      <a href="../index.html"><span class="dir">Back</span><span class="t">Build log</span></a>
      <a class="next" href="02-setup.html"><span class="dir">Next</span><span class="t">02 &#183; The Stack &amp; Setup</span></a>
    </nav>
  </main>

  <aside class="onthis" aria-label="On this page">
    <span class="lbl">On this page</span>
{rail_items}
    <a href="#dont">What not to do yet</a>
    <a href="#week-zero">This week</a>
  </aside>

</div>

<script src="../assets/js/media.js"></script>
</body>
</html>
"""
    OUT.write_text(page)
    print(f"wrote {OUT.relative_to(OUT.parent.parent)}")
    print(f"  {total} items across {len(SECTIONS)} sections")
    print("  " + " · ".join(f"{TAGS[k][0]}={v}" for k, v in sorted(counts.items())))
    print(f"  cannot be deferred: {blocking}")


if __name__ == "__main__":
    main()
