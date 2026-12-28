# Calendarts for Python

The [Calendarts darts API](https://calendarts.com/darts-api) as one small library: results since 1992, every visit and dart where a source has them, player statistics, checkouts, rankings, TV channels and forecasts. Python 3.10 and newer, no dependencies.

```bash
pip install calendarts
```

Begin with a free key, no card: <https://calendarts.com/account/api>

```python
import os
from calendarts import Calendarts

darts = Calendarts(os.environ["CALENDARTS_API_KEY"])

# Who is next?
for m in darts.get_live()["data"]["next"]:
    print(m["starts_at"], " v ".join(s["player"]["name"] for s in m["sides"] if s["player"]))

# How often does Gary Anderson hit each double, and how often does the tour?
for d in darts.get_player_doubles("gary-anderson")["data"]["doubles"][:5]:
    print(f'{d["double"]:>4}  {d["rate"]:.0%}  tour {d["tour_rate"]:.0%}')

# Every dart of a match, for pandas
rows = [
    {"leg": leg["leg"], "side": v["side"], "left": v["before"], "score": v["score"], "darts": v["darts"]}
    for leg in darts.get_match_visits(856)["data"] for v in leg["visits"]
]
```

## Good to know

- **One method for each endpoint**, named as in the [reference](https://api.calendarts.com/docs) but with underscores: `getPlayerForm` is `get_player_form("luke-humphries", last=5)`. `from` is a word of Python, so it is `from_`.
- **Names work.** `luke-littler`, `world-matchplay-2026`, or `world-championship` for the edition that is running, next or last.
- **Answers** are dictionaries with `data`, `page` and `meta`. For all pages of a list: `for page in darts.pages("list_events", series="european-tour"):`
- **Errors** are a `CalendartsError` with `status`, `code`, a message that says what to do, and `request_id`. When you are too fast or the API is busy, the library waits and tries again by itself, twice.
- **Every dart live.** At the television events of the PDC a WebSocket sends each dart as it is thrown, in the plans Pro and Business: [how it works](https://calendarts.com/darts-api/live), [an example](https://github.com/Calendarts/darts-api/blob/main/python/live.py).
- **`darts.left`** is what is left of the month.

## Webhooks

```python
from calendarts import verify_webhook

@app.post("/darts")
def darts_webhook():
    if not verify_webhook(SECRET, request.headers, request.get_data()):
        return "", 401
    change = request.get_json()
    if change["kind"] == "match.finished":
        print(change["data"]["sides"])
    return "", 204
```

JavaScript: [calendarts-typescript](https://github.com/Calendarts/calendarts-typescript). Examples: [darts-api](https://github.com/Calendarts/darts-api). For AI programs: [calendarts-mcp](https://github.com/Calendarts/calendarts-mcp).

Calendarts is independent and does not belong to the PDC, the WDF or any other tour. Say where the data is from with a link to [calendarts.com](https://calendarts.com). Forecasts and odds are for information, not advice to bet. The code is under the MIT licence.

This repository is a mirror and is made from the API itself. Tell us in the [issues](https://github.com/Calendarts/calendarts-python/issues) what is wrong or missing.
