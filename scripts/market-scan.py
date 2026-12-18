#!/usr/bin/env python3
"""
Where is there room on Roblox right now?

    python3 scripts/market-scan.py museum aquarium "claw machine"
    python3 scripts/market-scan.py --breakouts

With themes, it searches Roblox for each one and shows total players, how many
games are live, and the gap between first and second place. With --breakouts it
lists games created in the last 75 days that already have 2,500+ players.

Reads public Roblox pages only. These addresses are not an official API, so
they can change. It waits between requests on purpose: please keep it that way.
"""

import datetime
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

SESSION = str(uuid.uuid4())


def get(url: str) -> dict:
    """Raises ConnectionError instead of returning nothing: a failed lookup must
    never look like an empty niche."""
    for _ in range(15):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return json.load(urllib.request.urlopen(request, timeout=15))
        except urllib.error.HTTPError as error:
            if error.code != 429:
                raise ConnectionError(f"Roblox answered {error.code}") from error
            time.sleep(12)
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5)
    raise ConnectionError("no connection to Roblox")


def clean(name: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]|[^ -~]", "", name)).strip()


def scan(themes: list) -> None:
    print(f"{'theme':18}{'players':>10}{'live':>6}{'second':>9}  biggest")
    for theme in themes:
        query = urllib.parse.quote(theme)
        try:
            found = get(f"https://apis.roblox.com/search-api/omni-search?searchQuery={query}&sessionId={SESSION}&pageType=all")
            if "searchResults" not in found:
                raise ConnectionError("unexpected answer")
        except ConnectionError as error:
            print(f"{theme[:17]:18}{'?':>10}{'?':>6}{'?':>9}  could not check ({error})")
            continue
        games = {}
        for group in found.get("searchResults", []):
            for game in group.get("contents", []) if group.get("contentGroupType") == "Game" else []:
                if game.get("name") and theme.lower().rstrip("s") in game["name"].lower() and not game.get("isSponsored"):
                    games[game["universeId"]] = game
        ranked = sorted(games.values(), key=lambda g: -(g.get("playerCount") or 0))
        players = [g.get("playerCount") or 0 for g in ranked] + [0, 0]
        biggest = f"{clean(ranked[0]['name'])[:34]} ({players[0]:,})" if ranked else "none found"
        print(f"{theme[:17]:18}{sum(players):>10,}{sum(p >= 100 for p in players):>6}{players[1]:>9,}  {biggest}")
        time.sleep(1.1)


def breakouts() -> None:
    ids, token = set(), ""
    while True:
        page = get(f"https://apis.roblox.com/explore-api/v1/get-sorts?sessionId={SESSION}&device=computer&country=all" + (f"&sortsPageToken={urllib.parse.quote(token)}" if token else ""))
        for sort in page.get("sorts", []):
            ids.update(g["universeId"] for g in sort.get("games") or [])
        token = page.get("nextSortsPageToken") or ""
        if not token:
            break
        time.sleep(1)
    today, rows, ids = datetime.datetime.now(), [], list(ids)
    for start in range(0, len(ids), 30):
        batch = ",".join(map(str, ids[start:start + 30]))
        for game in get(f"https://games.roblox.com/v1/games?universeIds={batch}").get("data", []):
            age = (today - datetime.datetime.fromisoformat(game["created"][:19])).days
            if age <= 75 and (game.get("playing") or 0) >= 2500:
                rows.append((game["playing"], age, game.get("genre_l2") or game.get("genre_l1") or "", clean(game["name"])))
        time.sleep(0.6)
    print(f"{'players':>9}{'days':>6}  {'type':26}name")
    for players, age, kind, name in sorted(rows, reverse=True):
        print(f"{players:>9,}{age:>6}  {kind[:25]:26}{name[:44]}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    breakouts() if sys.argv[1] == "--breakouts" else scan(sys.argv[1:])
