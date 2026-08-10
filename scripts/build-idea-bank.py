#!/usr/bin/env python3
"""
Generate pages/13-idea-bank.html.

Ideas are data. Scores are data. The ranking is computed, so it cannot drift
from the numbers the way a hand-written table does.

    python3 scripts/build-idea-bank.py

Scales, all 1-5, all from the player's or builder's point of view:

  rep   Repeatability   does the loop manufacture a reason to come back
                        tomorrow? 5 = daily return is baked into the mechanic
  play  Playability     does the first session land? 5 = fun inside 60 seconds
  cash  Income          revenue ceiling. 5 = proven top-chart earner mechanics
  ease  Build ease      5 = a week with the kit; 1 = a quarter or more
  pop   Popularity      proven demand right now. 5 = charting today;
                        1 = nobody has tested it

Status is separate from score, because popularity cuts both ways:
  proven    charting now. Real demand, brutal competition.
  emerging  a fusion of proven loops. Some demand, less crowding.
  open      untested. No competition and no proof either.
"""

from __future__ import annotations

import html
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "pages" / "13-idea-bank.html"

DIMS = [
    ("rep", "Repeat", "Repeatability", 1.5,
     "Does the loop give a reason to return tomorrow? The 2026 algorithm ranks on session return rate, so this is the most under-weighted number on the page."),
    ("play", "Play", "Playability", 1.0,
     "Does the first session land? A game nobody enjoys in the first minute never gets to show its other numbers."),
    ("cash", "Income", "Income ceiling", 1.5,
     "How much money the mechanics can carry. Collect-and-upgrade loops monetise; pure exploration mostly does not."),
    ("ease", "Ease", "Build ease", 2.0,
     "5 means about a week on top of the kit. 1 means a quarter. Weighted highest because the portfolio strategy only works if each attempt is cheap."),
    ("pop", "Demand", "Popularity", 1.0,
     "Proven demand today. High is safer and far more crowded — read it alongside the status tag, not instead of it."),
]

# name, status, archetype, pitch, rep, play, cash, ease, pop, note
IDEAS: list[tuple] = [
    # ---------------- proven ----------------
    ("Idle-grow", "proven", "Grow", "Plant, wait, harvest, sell, better seed.",
     5, 4, 5, 5, 5,
     "Currently number one by concurrent players. Also the easiest big earner on the platform — almost pure config, timers and data. Its mutation system is a weighted loot table, which the kit needs anyway."),
    ("Steal-and-defend tycoon", "proven", "Steal", "Base earns, rivals raid it, you buy locks.",
     5, 5, 5, 4, 5,
     "A tycoon plus one interaction. You are already building a tycoon — this is roughly a week of extra work to land in the hottest genre on the platform."),
    ("Collect-and-rebirth simulator", "proven", "Simulator", "Collect, upgrade, collect faster, reset for a multiplier.",
     4, 4, 5, 4, 4,
     "The most reliably profitable genre on Roblox, and the single highest kit reuse on this page — this is what the kit was designed for."),
    ("Merge / evolve", "proven", "Merge", "Combine two of a thing to get a better thing.",
     4, 4, 4, 4, 4,
     "Merge logic is trivial; all the content is config. Pairs well with almost anything else here."),
    ("Tower defence", "proven", "Defence", "Place units, survive waves, gacha for better units.",
     4, 4, 5, 2, 4,
     "Unit gacha monetises brilliantly. Pathing and wave balancing are real engineering, which is what drops the ease score."),
    ("Classic tycoon", "proven", "Tycoon", "Buy droppers, earn, expand, rebirth.",
     3, 4, 4, 5, 3,
     "The safest thing to build and the hardest to stand out with. Fine as a pipeline proof, weak as a bet on its own."),
    ("Co-op horror survival", "proven", "Survival", "Survive nights together, scavenge, upgrade camp.",
     4, 5, 3, 2, 4,
     "The clearest recent breakout in horror. Excellent retention through group play, but AI, night cycles and balance make it expensive."),
    ("Roleplay sandbox", "proven", "Social", "A town, a job, a house, and other people.",
     5, 4, 3, 1, 5,
     "Astonishing retention and longevity. Also years of content work — the wrong shape entirely for a solo builder in year one."),
    ("Fashion / dress-up", "proven", "Social", "Dress to a theme, get rated by the room.",
     4, 4, 5, 1, 4,
     "Monetises extremely well through cosmetics, but needs a UGC pipeline you do not have and cannot cheaply build."),
    ("Anime battlegrounds", "proven", "Combat", "Fight with flashy abilities in an arena.",
     4, 4, 4, 1, 4,
     "Fastest-growing genre, and the worst fit here. Real-time combat netcode is the single most expensive thing to get right on Roblox."),
    ("Find-the-X collectathon", "proven", "Collect", "Hidden things in a map, a counter, badges.",
     2, 3, 1, 5, 3,
     "The cheapest game on the platform to build and it shows in the revenue. Genuinely useful for learning the publish pipeline once."),
    ("Obby / tower climb", "proven", "Obby", "Climb, fall, climb again.",
     2, 3, 2, 5, 3,
     "Same trade as find-the-X. Trivial to build, monetises through skips, and almost nobody returns on day two."),

    # ---------------- emerging / fusions ----------------
    ("Steal a Garden", "emerging", "Fusion", "Grow crops, raid other people's plots.",
     5, 5, 5, 3, 3,
     "A fusion of the two biggest loops on the platform. Historically the winning move is fusing two proven loops rather than inventing one — that is exactly what the current chart-topper did."),
    ("Simulator + async raid", "emerging", "Fusion", "Collect while online, get robbed while offline.",
     5, 4, 4, 3, 2,
     "Adds the strongest return mechanic there is to the most reliably profitable genre."),
    ("Merge and steal", "emerging", "Fusion", "Merge for better units, raid to take theirs.",
     4, 4, 4, 3, 2,
     "Merging gives the theft real stakes — losing a tier-8 unit hurts in a way losing currency does not."),
    ("Grow your defence army", "emerging", "Fusion", "Farm units, then defend waves with them.",
     4, 4, 4, 2, 2,
     "Two proven loops that feed each other, at the cost of building both."),
    ("Collect and display", "emerging", "Museum", "Collect rare things, other players walk through your collection.",
     4, 3, 3, 4, 2,
     "Most collection games have no display layer at all — items sit in a menu nobody sees. Showing off becomes the loop, and visits become free discovery."),

    # ---------------- open / white space ----------------
    ("Asynchronous raiding", "open", "Steal", "Rivals raid a snapshot of your base while you sleep.",
     5, 4, 4, 3, 2,
     "Enormous on mobile, rare on Roblox because Roblox PvP is almost always real-time. Quietly solves the empty-server problem — you raid data, not people. 'You were robbed overnight' is the best reason to reopen a game that exists."),
    ("Real-time clock gating", "open", "Modifier", "Content that only exists at certain real hours or dates.",
     5, 3, 2, 5, 1,
     "Not a game — a modifier you bolt onto anything. It is os.date() and config, so it is nearly free, and scarcity is what makes people set alarms and post about it."),
    ("Idle with a replay", "open", "Grow", "Set a strategy, log off, return to a story of what happened.",
     5, 3, 3, 3, 1,
     "Offline progress is common. Offline progress you watch as a narrative is not. Turns the return visit into the reward instead of a chore."),
    ("Reverse tycoon", "open", "Tycoon", "Everything is decaying and you are slowing it down.",
     3, 4, 3, 4, 1,
     "Identical architecture to a normal tycoon, opposite verb, completely different feel. Explains in four words."),
    ("One shared world", "open", "Social", "Every server digs the same hole, forever.",
     4, 3, 2, 4, 1,
     "'We are four million blocks deep' is inherently postable. Griefing is the real risk and needs designing for from day one."),
    ("Messages for the next player", "open", "Social", "Leave a note, a gift or a trap for whoever comes after.",
     3, 4, 2, 4, 1,
     "Generates emergent stories, which is the most clippable content there is, for almost no engineering."),
    ("Deep incremental", "open", "Idle", "Prestige layers that change the rules, not just the numbers.",
     4, 2, 3, 5, 1,
     "Roblox idles are almost universally shallow. 'It becomes a different game at layer three' is highly shareable. Weakest fit for a spectacle-first audience, and the cheapest thing here."),
    ("Asymmetric roles", "open", "Social", "One player owns the business, others work in it.",
     3, 4, 3, 3, 1,
     "Interests are not quite aligned, which generates social drama, which is what gets clipped."),
    ("Apprentice system", "open", "Social", "New players attach to a veteran; both earn from it.",
     5, 4, 3, 3, 1,
     "Solves onboarding and gives veterans a reason to return, in one mechanic. Almost nobody does this deliberately."),
    ("Neighbourhood plots", "open", "Tycoon", "Your plot borders real players and upgrades spill over.",
     4, 4, 3, 3, 1,
     "Turns a solitary tycoon into a social one without adding combat or trading."),
    ("Rental economy", "open", "Tycoon", "Build something others pay to use; earn while offline.",
     5, 3, 4, 3, 1,
     "Offline earnings tied to other people's activity is a strong return hook and a natural monetisation surface."),
    ("Inheritance loop", "open", "Idle", "You retire and pass the base to an heir with a permanent bonus.",
     4, 4, 3, 4, 1,
     "Prestige with a narrative skin. The same maths as rebirth, but people care about it more."),
    ("Weather economy", "open", "Modifier", "Global conditions change what is profitable this week.",
     5, 3, 3, 4, 1,
     "Forces players to adapt on a weekly cadence, which is a return mechanic disguised as flavour."),
    ("Streak as the currency", "open", "Modifier", "The daily streak is the main currency, not a bonus.",
     5, 3, 3, 5, 1,
     "Most games bolt a streak on as a reward. Making it the actual economy aligns the whole design with the metric the algorithm ranks on."),
    ("Time capsule", "open", "Modifier", "Bury something now; it opens in seven real days.",
     5, 3, 2, 5, 1,
     "A scheduled reason to return, at effectively zero build cost."),
    ("Server-wide co-op goal", "open", "Social", "Everyone's idle output feeds one shared objective.",
     4, 4, 3, 4, 1,
     "Makes a full server feel better than an empty one, which most idle games fail at entirely."),
    ("Sabotage economy", "open", "Steal", "Spend currency to slow a rival down.",
     4, 4, 4, 4, 1,
     "Soft PvP with no combat code. All the friction of stealing, none of the netcode."),
    ("Restoration", "open", "Tycoon", "Restore a ruined place; before and after are visible.",
     3, 4, 3, 4, 1,
     "The visual arc is the marketing. Strong thumbnails, strong short-form video, same architecture as a tycoon."),
    ("Contract board", "open", "Simulator", "NPCs post timed jobs; picking well is the skill.",
     4, 4, 3, 4, 1,
     "Adds decision-making to an idle loop without adding twitch skill. Contracts are pure config."),
    ("Ecosystem balance", "open", "Simulator", "Your creatures interact and the balance is the puzzle.",
     4, 3, 3, 3, 1,
     "Systems-driven rather than content-driven, so it scales without art. Harder to make legible in an icon."),
    ("Mystery vending with pity", "open", "Merge", "Gacha, but with a visible pity counter.",
     4, 4, 4, 5, 1,
     "The pity timer is a trust signal in a market full of opaque odds. Your loot simulator already models exactly this."),
    ("Two-screen asymmetry", "open", "Social", "Mobile and desktop players hold different roles.",
     3, 4, 2, 2, 1,
     "Genuinely novel on a platform where most of the audience is on phones. Also the hardest thing here to balance."),

    # ---------------- ruled out ----------------
    ("Player trading economy", "excluded", "Excluded", "Players trade items with each other.",
     5, 4, 5, 2, 4,
     "Ruled out by your own constraints, and correctly — trading brings scamming, moderation load and account risk. Scored here only to show what you are choosing to give up."),
    ("Wager or gambling mechanics", "excluded", "Excluded", "Bet currency on an outcome.",
     4, 3, 5, 4, 3,
     "Do not build this. Roblox restricts gambling-adjacent mechanics heavily and it is a fast route to losing the account the whole business sits on."),
]


def esc(s) -> str:
    return html.escape(str(s), quote=False)


STATUS = {
    "proven":   ("Proven", "Charting now. Real demand, brutal competition."),
    "emerging": ("Emerging", "A fusion of proven loops. Some demand, less crowding."),
    "open":     ("Open", "Untested. No competition, and no proof either."),
    "excluded": ("Ruled out", "Listed so the decision is visible, not to be built."),
}


def main() -> None:
    rows = []
    for name, status, arch, pitch, rep, play, cash, ease, pop, note in IDEAS:
        scores = {"rep": rep, "play": play, "cash": cash, "ease": ease, "pop": pop}
        data = " ".join(f'data-{k}="{v}"' for k, v in scores.items())
        cells = "".join(f'<td class="num s" data-k="{k}">{v}</td>' for k, v in scores.items())
        rows.append(
            f'      <tr data-status="{status}" data-arch="{esc(arch)}" {data}>'
            f'<td class="rank"></td>'
            f'<td><b>{esc(name)}</b><span class="pitch">{esc(pitch)}</span>'
            f'<span class="why">{esc(note)}</span></td>'
            f'<td><span class="st st--{status}">{STATUS[status][0]}</span>'
            f'<span class="arch">{esc(arch)}</span></td>'
            f'{cells}'
            f'<td class="num total"></td></tr>'
        )

    heads = "".join(
        f'<th class="num sortable" data-sort="{k}" title="{esc(full)}">{esc(short)}</th>'
        for k, short, full, _, _ in DIMS
    )
    weights = "".join(
        f'<div class="field"><label for="w-{k}">{esc(full)}'
        f'<span class="hint" id="wv-{k}">{w}&times;</span></label>'
        f'<input type="range" id="w-{k}" data-w="{k}" min="0" max="3" step="0.5" value="{w}">'
        f'<p class="tiny muted" style="margin:6px 0 0;font-size:var(--t-sm);line-height:1.45">{esc(why)}</p></div>'
        for k, _, full, w, why in DIMS
    )
    counts = {s: sum(1 for i in IDEAS if i[1] == s) for s in STATUS}

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>13 &#183; The Idea Bank &#8212; BLOXFORGE</title>
<meta name="description" content="{len(IDEAS)} Roblox game concepts scored on repeatability, playability, income ceiling, build ease and current demand — sortable, re-weightable, and split into proven, emerging and untested.">
<link rel="stylesheet" href="../assets/css/core.css">
<link rel="stylesheet" href="../assets/css/docs.css">
<link rel="stylesheet" href="../assets/css/tools.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='18' fill='%231C1A17'/><path d='M30 72V28h40M30 50h30' stroke='%23E0A458' stroke-width='11' fill='none'/></svg>">
</head>
<body data-assets="../assets/">

<a class="skip" href="#main">Skip to content</a>

<header class="dtop">
  <a class="brand" href="../index.html">Bloxforge</a>
  <a class="back" href="../index.html">&#8592; Build log</a>
</header>

<main class="tool" id="main" style="max-width:1180px">
  <div class="crumb">Chapter 13</div>
  <h1>The Idea Bank</h1>
  <p class="standfirst">
    {len(IDEAS)} concepts, scored on five axes and sorted by whichever ones you actually care about.
    Nothing here is a recommendation on its own &#8212; the weighting is where the decision lives, and
    the weighting is yours.
  </p>

  <div class="verified">
    <span><b>Market data</b> checked 10 Aug 2026</span>
    <span class="unver">Roblox charts move in weeks &#8212; re-check demand before committing</span>
  </div>

  <div class="rig" style="grid-template-columns:minmax(0,300px) minmax(0,1fr)">
    <div>
      <div class="panelbox">
        <h3>What you are optimising for</h3>
        <p class="tiny muted" style="font-size:var(--t-sm);margin-bottom:16px">
          Defaults lean on build ease and repeatability: the portfolio strategy only works if each
          attempt is cheap, and the 2026 algorithm ranks on return rate rather than concurrents.
        </p>
        {weights}
        <button class="btn ghost" type="button" id="w-reset" style="margin-top:14px">Reset weights</button>
      </div>

      <div class="panelbox">
        <h3>Show</h3>
        <div class="seg" role="group" aria-label="Filter by status" style="margin-bottom:12px">
          <button type="button" data-f="all" aria-pressed="true">All</button>
          <button type="button" data-f="proven" aria-pressed="false">Proven</button>
          <button type="button" data-f="emerging" aria-pressed="false">Emerging</button>
          <button type="button" data-f="open" aria-pressed="false">Open</button>
        </div>
        <dl class="statuskey">
          <dt><span class="st st--proven">Proven</span></dt><dd>{esc(STATUS['proven'][1])} &mdash; {counts['proven']} here.</dd>
          <dt><span class="st st--emerging">Emerging</span></dt><dd>{esc(STATUS['emerging'][1])} &mdash; {counts['emerging']} here.</dd>
          <dt><span class="st st--open">Open</span></dt><dd>{esc(STATUS['open'][1])} &mdash; {counts['open']} here.</dd>
          <dt><span class="st st--excluded">Ruled out</span></dt><dd>{esc(STATUS['excluded'][1])} &mdash; {counts['excluded']} here.</dd>
        </dl>
      </div>
    </div>

    <div>
      <div class="headline">
        <span class="lbl">Top ranked under your weighting</span>
        <span class="big" id="winner">&#8212;</span>
        <span class="sub" id="verdict"></span>
      </div>

      <div class="tw" style="max-width:none">
        <table class="dt ideas" id="tbl">
          <thead><tr>
            <th class="num">#</th>
            <th class="sortable" data-sort="name">Idea</th>
            <th>Status</th>
            {heads}
            <th class="num sortable" data-sort="total">Score</th>
          </tr></thead>
          <tbody id="rows">
{chr(10).join(rows)}
          </tbody>
        </table>
      </div>
      <p class="tiny muted" style="font-size:var(--t-sm);margin-top:12px">
        Click any column to sort. Scores are 1&#8211;5 and are my estimates, not measurements &#8212;
        argue with them, that is what the sliders are for.
      </p>
    </div>
  </div>

  <h2 id="reading">How to read this</h2>
  <p>
    <strong>High demand is not the same as a good bet.</strong> The proven rows have real, provable
    appetite and brutal competition &#8212; hundreds of clones chase every chart-topper and almost all
    of them earn nothing. The open rows have no competition and no evidence anyone wants them.
    Neither column is safe; they are different kinds of risk.
  </p>
  <p>
    What makes either survivable is cost. Everything scoring 4 or 5 on build ease is roughly a week
    on top of the kit, which means you can be wrong three times and still be inside the plan. That is
    the actual portfolio strategy, and it is why build ease carries the heaviest default weight.
  </p>

  <h2 id="whitespace">Where the white space actually is</h2>
  <p>
    The algorithm rewards <strong>session return rate and play days per user</strong>. Almost nobody
    designs for that deliberately &#8212; they design for the first session and hope. So the opening is
    not a new theme, it is a mechanic that manufactures a reason to come back: asynchronous raiding,
    real-time gating, streak-as-currency, time capsules, rental income. Several of those are modifiers
    you can bolt onto a proven loop rather than games in their own right, which is the cheapest edge
    on this page.
  </p>

  <h2 id="next">What this means for prototype-01</h2>
  <p>
    You have already chosen a tycoon. <strong>A steal-and-defend tycoon is that same build plus one
    interaction</strong> &#8212; rivals raid your base, you buy locks &#8212; and it lands you in the
    hottest genre on the platform for about a week of extra work. Add asynchronous raiding on top and
    you have the strongest return mechanic here, in a genre that is proven, without shipping a clone.
  </p>

  <nav class="toolnav">
    <a href="05-games.html"><span class="dir">Related</span>05 &#183; Game concepts</a>
    <a href="../tools/concept-scorer.html"><span class="dir">Tool</span>Concept scorer</a>
  </nav>
</main>

<script src="../assets/js/ideas.js"></script>
</body>
</html>
"""
    OUT.write_text(page)
    print(f"wrote {OUT.relative_to(OUT.parent.parent)}")
    print(f"  {len(IDEAS)} ideas — " + " · ".join(f"{STATUS[s][0].lower()}={c}" for s, c in counts.items()))


if __name__ == "__main__":
    main()
