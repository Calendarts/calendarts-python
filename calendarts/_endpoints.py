# Made by apps/api/scripts/sdk.ts from the API itself.
from __future__ import annotations

from typing import Any


class Endpoints:
    """Every endpoint as a method. The answer has `data`, and lists have `page`."""

    def _ask(self, method: str, path: str, given: dict[str, Any]) -> Any:
        raise NotImplementedError

    def list_events(self, *, when: str | None = None, from_: str | None = None, to: str | None = None, series: str | None = None, kind: str | None = None, level: str | None = None, televised: str | bool | None = None, ranked: str | bool | None = None, country: str | None = None, q: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """List events. Every tournament since 1992: majors, Premier League nights, European Tour, floor events, women, MODUS, seniors and the federations. Without days it begins today and goes forward; with `when=over` it goes back from today.

        when: `ahead` has the running ones too
        from_: First day, for example 2026-01-01
        to: Last day
        series: What it is every year: `world-championship`, `premier-league`, `european-tour`. /v1/series lists them
        country: Where it is played: `DE`, `GB-ENG`; `GB` is all of the United Kingdom
        q: Words of the name, venue or city, also with a year: `german darts championship 2026`
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/events", {"when": when, "from": from_, "to": to, "series": series, "kind": kind, "level": level, "televised": televised, "ranked": ranked, "country": country, "q": q, "limit": limit, "cursor": cursor})

    def get_event(self, event: str | int) -> Any:
        """One event. Everything around one tournament: place, prize fund, the format and the prize money of each round, how far it is, and the next match.
        """
        return self._ask("GET", "/events/{event}", {"event": event})

    def list_event_matches(self, event: str | int, *, round: str | None = None, throws: str | bool | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Matches of an event. In the order of play.

        round: As in `rounds`: `Final`, `Last 32`
        throws: true: only matches whose throws are known, so that /legs and /visits have something. false: only the others
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/events/{event}/matches", {"event": event, "round": round, "throws": throws, "limit": limit, "cursor": cursor})

    def get_event_draw(self, event: str | int) -> Any:
        """The draw. The knockout as a tree and the tables of the groups. In `knockout`, matches 2k and 2k+1 of one round lead to match k of the next, so a bracket can be painted without any further thought. It is `null` where nothing can be drawn: at the UK Open there is a new draw after every round.
        """
        return self._ask("GET", "/events/{event}/draw", {"event": event})

    def get_event_stats(self, event: str | int) -> Any:
        """Figures of an event. Who scored best at one tournament: match averages, 180s, checkouts, and the totals of all. From the published figures of each match.
        """
        return self._ask("GET", "/events/{event}/stats", {"event": event})

    def get_event_forecast(self, event: str | int) -> Any:
        """Title chances. The chance of every player left to win each round and the title, worked out exactly from the draw and our form rating, new after every match. For ranking events also the chance to end in the top 16, 32 and 64 of the world. `null` when the draw is not made or the event is over.
        """
        return self._ask("GET", "/events/{event}/forecast", {"event": event})

    def get_event_prize_money(self, event: str | int) -> Any:
        """Prize money. What each round pays and what every player has for certain. While an event runs, whoever is still in has the money of the round they have reached.
        """
        return self._ask("GET", "/events/{event}/prize-money", {"event": event})

    def get_event_channels(self, event: str | int, *, country: str | None = None) -> Any:
        """TV and streams by country. Who shows an event where, for 80 countries. Kept by hand, every entry with its source; last checked on 2026-12-25. An empty list means that we do not know of a broadcaster, not that there is none.

        country: Only this country, for example `GB`, `NL` or `DE`
        """
        return self._ask("GET", "/events/{event}/channels", {"event": event, "country": country})

    def list_series(self) -> Any:
        """The events that come every year. What each one is, how it is played, and whether it counts for the world ranking.
        """
        return self._ask("GET", "/series", {})

    def get_series(self, series: str, *, year: int | None = None, limit: int | None = None) -> Any:
        """Every winner of an event. The editions of one event with winner, runner-up and the score of the final, the newest first, and who won it most often. `most_titles` counts all years, also when `editions` is cut. A title of the Premier League is its finals night; the nights before it are editions too.

        year: Only the editions of this year. The World Championship has the year of its final
        limit: How many of those that are over, the newest first. Those ahead stand before them
        """
        return self._ask("GET", "/series/{series}", {"series": series, "year": year, "limit": limit})

    def list_venues(self, *, q: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Venues. Halls where the PDC has played at least twice or will play, the busiest first.

        q: Part of the name or the city
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/venues", {"q": q, "limit": limit, "cursor": cursor})

    def get_schedule(self, *, date: str | None = None, timezone: str | None = None, country: str | None = None) -> Any:
        """Who plays today, when and where to watch. One day of darts in order of play, on your clock: every professional event with its sessions, the starting times on your clock, results as they come, and with `country` who shows it there. `next_day` says when darts goes on, so an empty day has an answer too. A session belongs to the day it begins, also when it goes on after midnight where you are. Matches after the first of a session start when the one before is over, so their times are an estimate.

        date: Without it today, in `timezone`
        timezone: Decides where the day begins and ends, and gives `local_time`: `Europe/Berlin`, `America/New_York`
        country: Adds TV and streams of this country: `GB`, `DE`, `NL`
        """
        return self._ask("GET", "/schedule", {"date": date, "timezone": timezone, "country": country})

    def list_event_players(self, event: str | int, *, still_in: str | bool | None = None, country: str | None = None) -> Any:
        """Who is in it. The field of an event: every player with the place in the world ranking and in our form rating, how far they came, and who is still in. Those who came furthest stand first, then by world ranking. Empty until the draw or the first matches are known.

        still_in: `true`: only those who can still win it
        country: Only players of this country
        """
        return self._ask("GET", "/events/{event}/players", {"event": event, "still_in": still_in, "country": country})

    def get_event_path(self, event: str | int, player: str | int) -> Any:
        """The road to the title. Whom a player would meet on the way to the final: for every round still to be won the possible opponents, how likely each of them is, and the chance to beat them. Worked out from the draw and our form rating, new after every match. `null` when the draw is not made, when there is a new draw after every round, or when the event is over.
        """
        return self._ask("GET", "/events/{event}/path/{player}", {"event": event, "player": player})

    def list_matches(self, *, from_: str | None = None, to: str | None = None, event: str | int | None = None, series: str | None = None, player: str | int | None = None, opponent: str | int | None = None, round: str | None = None, kind: str | None = None, status: str | None = None, level: str | None = None, throws: str | bool | None = None, order: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """List matches. Results and fixtures by day, event, player or pair. Without any of these it answers with the matches of yesterday, today and tomorrow. A span of days can be 92 days long, unless there is a player or an event as well.

        from_: First day (UTC)
        to: Last day, counted in full
        event: An event: number, address, or series with year
        series: Only with a player
        player: A player: the number, the address on calendarts.com, or the name: `1`, `luke-littler`
        opponent: Together with `player`: only their meetings
        round: `Final`, `Semi-Final`, `Quarter-Final`, `Last 16`; together with a player or an event. With a player it gives all their finals, won and lost
        kind: Only with a player: `major` for the big events, `euro`, `premier`, `floor`
        throws: true: only matches whose throws are known, so that /legs and /visits have something. false: only the others
        order: Newest first, unless days ahead are asked for
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/matches", {"from": from_, "to": to, "event": event, "series": series, "player": player, "opponent": opponent, "round": round, "kind": kind, "status": status, "level": level, "throws": throws, "order": order, "limit": limit, "cursor": cursor})

    def get_live(self) -> Any:
        """What is on now. Matches being played, what comes next, and what ended in the last six hours. `scores` has the match on stage at the television events of the PDC: sets, legs, points left, averages and 180s, and from Hobby on the leg on the board with every dart (`leg`). Other events have results only. The result itself is in `just_finished` a minute or some after the last dart. While somebody plays, ask every ten seconds at most. Pro and Business have every dart without asking, over `wss://live.calendarts.com`; a webhook for `match.finished` tells you of results.
        """
        return self._ask("GET", "/live", {})

    def get_match(self, match: str | int) -> Any:
        """One match. The result with both averages, the score of each set, what was at stake, and how many independent sources agree on it.
        """
        return self._ask("GET", "/matches/{match}", {"match": match})

    def get_match_legs(self, match: str | int) -> Any:
        """Leg by leg. Who began and who won each leg, in how many darts, with which checkout, and what the loser missed.
        """
        return self._ask("GET", "/matches/{match}/legs", {"match": match})

    def get_match_visits(self, match: str | int, *, set: int | None = None) -> Any:
        """Every visit, every dart. The whole match as it was thrown. `darts` are the single darts where a source has them: `T20`, `D16`, `5`, `25`, `Bull`, `Miss`, `Bounce-out`. After a bust they are often not recorded. Not every match has throws: `has` says so in every list, and `throws=true` leaves the others out.

        set: Only this set
        """
        return self._ask("GET", "/matches/{match}/visits", {"match": match, "set": set})

    def get_match_chances(self, match: str | int, *, basis: str | None = None) -> Any:
        """Win chance through the match. The chance of side 1 before the first dart and after every leg, and the legs that turned the match. Worked out from the format, who throws first, and how strong both are. `basis=rating` takes our form rating of today, so for an old match it knows more than anybody did then; `basis=even` treats both as equal and shows only what the score meant.
        """
        return self._ask("GET", "/matches/{match}/win-chance", {"match": match, "basis": basis})

    def get_match_preview(self, match: str | int) -> Any:
        """Before the match. All one needs for a preview in one answer: who is favourite and by how much, the likely scores, form, earlier meetings, averages, and what a win would do to the world ranking. For a match that is over it shows form and meetings as they were then.
        """
        return self._ask("GET", "/matches/{match}/preview", {"match": match})

    def get_match_odds(self, match: str | int) -> Any:
        """Odds. One consensus of the prices we have seen, the margin taken out: at first sight, latest before the start, and how it moved. Also over and under for 180s, sets and the highest checkout. We do not say whose prices they are. Kept since 24 December 2026. For information, not advice.
        """
        return self._ask("GET", "/matches/{match}/odds", {"match": match})

    def list_players(self, *, q: str | None = None, country: str | None = None, tour_card: str | bool | None = None, left_handed: str | bool | None = None, sort: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """List and search players. About twenty thousand professionals, past and present, the best earners first. Players who are known only from leagues are private people and not in it.

        q: Part of the name or nickname
        country: `NL`, `GB-ENG`
        tour_card: Only those with a Tour Card of the PDC, or only those without
        sort: With `q` the closest name comes first
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/players", {"q": q, "country": country, "tour_card": tour_card, "left_handed": left_handed, "sort": sort, "limit": limit, "cursor": cursor})

    def get_player(self, player: str | int) -> Any:
        """One player. Who it is and where they stand: next match, nickname, walk-on song, darts, Tour Card years, places in all rankings, titles, nine-darters, form. The birthday of anybody under 18 is left out.
        """
        return self._ask("GET", "/players/{player}", {"player": player})

    def get_player_stats(self, player: str | int, *, year: int | None = None) -> Any:
        """Figures by year. Results, averages, first nine, holds and breaks, 180s and checkouts for every calendar year, and all years together. Professional and amateur events are never added up.

        year: Only this year
        """
        return self._ask("GET", "/players/{player}/stats", {"player": player, "year": year})

    def get_player_form(self, player: str | int, *, last: int | None = None) -> Any:
        """Form. The last professional matches, the run a player is on, how the average moves, and where our form rating has them. The rating comes from results alone and checks its own forecasts, see /rankings/form.

        last: How many matches
        """
        return self._ask("GET", "/players/{player}/form", {"player": player, "last": last})

    def get_player_doubles(self, player: str | int) -> Any:
        """Doubles. How often each double is tried and hit, beside all professionals together. A dart counts as thrown at a double when the player could have won the leg with it there, wherever it landed. Only from matches with single darts.
        """
        return self._ask("GET", "/players/{player}/doubles", {"player": player})

    def get_player_checkouts(self, player: str | int, *, last: int | None = None) -> Any:
        """Checkouts by score. What happens when this player stands on 2 to 170: how many visits began there and how many ended the leg. In ranges, and score by score.

        last: How many matches back, 300 at most
        """
        return self._ask("GET", "/players/{player}/checkouts", {"player": player, "last": last})

    def get_player_board(self, player: str | int, *, last: int | None = None) -> Any:
        """Where the darts land. Every bed of the board with how many darts of the last matches hit it, ready for a heat map, and how the visits score. Beds: `T20`, `D16`, `5`, `25`, `Bull`, `Miss`.

        last: How many matches back, 300 at most
        """
        return self._ask("GET", "/players/{player}/board", {"player": player, "last": last})

    def get_player_titles(self, player: str | int) -> Any:
        """Titles. Every event of the PDC this player won, newest first, and the PDC's own count by category, nine-darters among them. Its category 'Senior PDC Titles' is the sum of Premier, World Series and ProTour.
        """
        return self._ask("GET", "/players/{player}/titles", {"player": player})

    def get_player_rankings(self, player: str | int, *, ranking: str | None = None) -> Any:
        """Ranking history. The place in each official list on every day we have it. We keep them since 24 December 2026, older ones are not published anywhere.
        """
        return self._ask("GET", "/players/{player}/rankings", {"player": player, "ranking": ranking})

    def get_player_rivals(self, player: str | int) -> Any:
        """Most frequent opponents. Whom this player met most often in events of the PDC, and how it went.
        """
        return self._ask("GET", "/players/{player}/rivals", {"player": player})

    def get_player_media(self, player: str | int) -> Any:
        """Free photos. Freely licensed photos from Wikimedia Commons with author and licence. You may use them when you name both. Official photos belong to the PDC and are not part of the API.
        """
        return self._ask("GET", "/players/{player}/media", {"player": player})

    def get_head_to_head(self, player: str | int, opponent: str | int) -> Any:
        """Head-to-head. Two players side by side: every professional match they played against each other, form, ranking, averages, and who would win today over eleven legs.
        """
        return self._ask("GET", "/head-to-head/{player}/{opponent}", {"player": player, "opponent": opponent})

    def predict(self, *, player: str | int, opponent: str | int, best_of: int | None = None, unit: str | None = None) -> Any:
        """Predict any match. Two players and a format: the chance of each, the likely final scores and the expected length. Works for pairings that were never played. Both need 30 professional matches in our ratings and one in the last two years.

        player: A player: the number, the address on calendarts.com, or the name: `1`, `luke-littler`
        opponent: A player: the number, the address on calendarts.com, or the name: `1`, `luke-littler`
        best_of: An odd number of legs or sets
        unit: Sets are best of five legs
        """
        return self._ask("GET", "/predict", {"player": player, "opponent": opponent, "best_of": best_of, "unit": unit})

    def list_rankings(self) -> Any:
        """The rankings. What each official list counts, and what it decides.
        """
        return self._ask("GET", "/rankings", {})

    def get_live_ranking(self, *, limit: int | None = None, cursor: str | None = None) -> Any:
        """Live world ranking. The world ranking as it would be if the running big event ended now: its prize money counted in, that of two years ago taken out. New after every match. Between ranking events it is the official list, and `event` is null.

        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/rankings/live", {"limit": limit, "cursor": cursor})

    def get_form_ranking(self, *, limit: int | None = None, cursor: str | None = None) -> Any:
        """Form rating. Who is best right now, whatever they earned. One number per player from every professional result since 1992, moved after each match by how many legs more or less than expected were won. `beats_top_32` is the chance to beat an average player of the top 32 over eleven legs. In `meta` stands how often its forecasts were right.

        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/rankings/form", {"limit": limit, "cursor": cursor})

    def get_tour_card_race(self) -> Any:
        """Tour Card race. Who keeps the licence to play on the tour if the season ended now. The first 64 of the world ranking are safe; a card in its first year stays anyway; the others have to go to Q-School. Live while a ranking event runs.
        """
        return self._ask("GET", "/rankings/tour-cards", {})

    def get_qualification(self, event: str) -> Any:
        """Who would qualify. The field of a big event if the rankings decided it today, and the next six who miss out.
        """
        return self._ask("GET", "/rankings/qualification/{event}", {"event": event})

    def get_ranking(self, ranking: str, *, date: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """One ranking. The newest official list of the PDC, or the one of an earlier day. We keep every list since 24 December 2026.

        date: As it was on this day
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/rankings/{ranking}", {"ranking": ranking, "date": date, "limit": limit, "cursor": cursor})

    def get_leaderboard(self, measure: str, *, year: int | None = None, min_matches: int | None = None, tour_card: str | bool | None = None, country: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Leaderboards. The best of a year, or of all years, by one of eleven measures. Events of the PDC. Measures from throws count only matches whose throws we have; `matches` says how many that are.

        year: All years without it
        min_matches: Leaves out whoever played less
        tour_card: `true`: only holders of a Tour Card of today. Without it players of the women's, youth and second tours stand in the list too
        country: `NL`, `GB-ENG`
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/leaderboards/{measure}", {"measure": measure, "year": year, "min_matches": min_matches, "tour_card": tour_card, "country": country, "limit": limit, "cursor": cursor})

    def get_doubles_leaderboard(self, double: str | int, *, min_thrown: int | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Best on a double. Who hits this double most often, of all professionals who tried it at least 40 times. All years together.

        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/leaderboards/doubles/{double}", {"double": double, "min_thrown": min_thrown, "limit": limit, "cursor": cursor})

    def get_records(self, record: str, *, player: str | int | None = None, year: int | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Records. `nine-darters`: Every perfect leg whose throws we have, newest first. `checkouts-of-170`: Every time the highest finish was hit, as far as we have the throws, newest first. `averages`: The sixty best, in matches of six won legs or three won sets at least. `most-maximums`: The forty best of one player in one match.

        player: Only those of this player: number, address or name
        year: Only those of this year
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/records/{record}", {"record": record, "player": player, "year": year, "limit": limit, "cursor": cursor})

    def get_career_records(self, *, by: str | None = None) -> Any:
        """Careers. The forty players with the most titles and the forty with the most nine-darters, as the PDC counts them.
        """
        return self._ask("GET", "/records/careers", {"by": by})

    def list_checkouts(self) -> Any:
        """The checkout table. Every score from 2 to 170: the usual way to finish it, and how often professionals and amateurs really do, counted from all throws we have.
        """
        return self._ask("GET", "/checkouts", {})

    def get_checkout(self, left: int) -> Any:
        """One checkout. How to finish a score, how often it works, and where the first dart of professionals lands.
        """
        return self._ask("GET", "/checkouts/{left}", {"left": left})

    def compare_average(self, average: float) -> Any:
        """How good is an average?. Where a three-dart average stands among professionals and among league players, for 'you throw better than 62% of league players'. Every player with at least 600 darts counts once.
        """
        return self._ask("GET", "/averages/{average}", {"average": average})

    def list_countries(self) -> Any:
        """Countries. Every nation with professionals: how many, how many hold a Tour Card or stand in the top 64, and the best one. Codes are ISO 3166; England, Scotland, Wales and Northern Ireland play for themselves.
        """
        return self._ask("GET", "/countries", {})

    def get_player_clutch(self, player: str | int, *, year: int | None = None) -> Any:
        """Under pressure. How a player does when it is close: matches that went to the last leg or set, comebacks from three or more legs behind and leads of three lost, wins without losing a leg or set, and the same against them. All professional matches with a score; comebacks only from matches in legs whose legs we know one by one.

        year: Only this year
        """
        return self._ask("GET", "/players/{player}/clutch", {"player": player, "year": year})

    def compare_players(self, *, players: str | list[str]) -> Any:
        """Compare players. Two to six players side by side in one answer: ranking, prize money, form, titles, nine-darters, and the figures of this season and of the whole career. For two of them and their meetings see /head-to-head.

        players: Names, numbers or addresses, with commas between them: `luke-littler,luke-humphries,gerwyn-price`
        """
        return self._ask("GET", "/compare", {"players": players})

    def list_walk_on_songs(self, *, q: str | None = None, country: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any:
        """Walk-on songs. What is played when a player walks on, for everybody of the tour whose song we know, the best earners first.

        q: Part of the song, the artist or the name of the player
        limit: How many to a page, 100 at most
        cursor: `page.next` of the page before
        """
        return self._ask("GET", "/walk-on-songs", {"q": q, "country": country, "limit": limit, "cursor": cursor})

    def get_on_this_day(self, *, day: str | None = None) -> Any:
        """On this day. What happened on a day of the year: big finals of the PDC, nine-darters whose throws we have, and birthdays of players. Something to post every morning. Birthdays of anybody under 18 are left out.

        day: Month and day: `01-03`. Without it today in London
        """
        return self._ask("GET", "/on-this-day", {"day": day})

    def get_season(self, year: int) -> Any:
        """A year in numbers. One year of the PDC on one page: who won the big events, who won most, the best averages, most 180s and wins, and every nine-darter whose throws we have.
        """
        return self._ask("GET", "/seasons/{year}", {"year": year})

    def get_glossary(self, *, q: str | None = None) -> Any:
        """The words of darts. What checkout, bogey number, Tour Card or madhouse mean, in plain English. For tooltips, for newcomers, and for programs that have to explain darts.

        q: Part of a word or its meaning
        """
        return self._ask("GET", "/glossary", {"q": q})

    def search(self, *, q: str, limit: int | None = None) -> Any:
        """Search. Players, events and series by words of their name, events also by year, venue and city: `littler`, `uk open 2025`, `alexandra palace`. The quickest way from a name to a number.

        q: Part of a name
        limit: How many of each
        """
        return self._ask("GET", "/search", {"q": q, "limit": limit})

    def list_changes(self, *, kind: str | None = None, since: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any:
        """What changed. Everything that happened, in the order we noticed it, for thirty days. Remember `page.next` and ask with it again: you get only what is new, and nothing twice. The same comes by webhook. Kinds: `match.scheduled` (Both players of a match ahead are known, or one of them changed), `match.moved` (A match ahead has another starting time), `match.started` (A match has begun, by the schedule or because the source says so), `match.finished` (A match has its result), `match.corrected` (The result of a finished match changed), `match.cancelled` (A match will not be played), `match.nine_darter` (Somebody won a leg with nine darts. Comes with the throws, some time after the result), `event.finished` (An event has a winner), `ranking.updated` (The PDC published a new list).

        kind: Only this kind
        since: A moment, for the first call: 2026-12-27T18:00:00Z. Without it the last 24 hours
        cursor: `page.next` of the last answer. It is always there
        """
        return self._ask("GET", "/changes", {"kind": kind, "since": since, "cursor": cursor, "limit": limit})

    def get_coverage(self) -> Any:
        """What we have. Year by year how many events and matches there are, and for how many of them averages, visits and single darts are known. The archive is still being filled, so these numbers grow; each year is counted once a week. Leagues and clubs are not in it.
        """
        return self._ask("GET", "/coverage", {})

    def get_usage(self) -> Any:
        """Your use. Your plan, and how much of this month is used. Asking counts as a request too.
        """
        return self._ask("GET", "/usage", {})

    def list_plans(self) -> Any:
        """Plans. What the plans cost and allow. Prices are in US dollars, without the tax of your country. All plans reach back to 1992. Needs no key.
        """
        return self._ask("GET", "/plans", {})

    def list_webhooks(self) -> Any:
        """Your webhooks. All addresses we call for you, and how it goes.
        """
        return self._ask("GET", "/webhooks", {})

    def create_webhook(self, *, url: str, kinds: list[str] | None = None) -> Any:
        """Add a webhook. An address of yours that we call within about a minute after something changed. The answer has the secret, and it is shown only this once. We send a POST with JSON: `{'id': 812, 'kind': 'match.finished', 'at': '…', 'match_id': 856, 'event_id': 229, 'data': {…}}`. Answer with any 2xx within five seconds. Otherwise we try again, more and more seldom, for three days. Every call is signed as standardwebhooks.com says, so a library of your language can check it: the header `webhook-signature` is `v1,` and the base64 HMAC-SHA256 of `webhook-id`, `webhook-timestamp` and the raw body, joined by dots, with your secret (the part after `whsec_`, base64) as the key. A call that comes twice has the same `webhook-id`.

        url: An https address on the public internet
        kinds: What you want to hear about
        """
        return self._ask("POST", "/webhooks", {"url": url, "kinds": kinds})

    def delete_webhook(self, id: int) -> Any:
        """Delete a webhook. We stop calling at once.
        """
        return self._ask("DELETE", "/webhooks/{id}", {"id": id})

    def test_webhook(self, id: int) -> Any:
        """Try a webhook. We call it now, with a made-up message of the kind `test`, and tell you what your server answered.
        """
        return self._ask("POST", "/webhooks/{id}/test", {"id": id})

LISTS = {"list_events", "list_event_matches", "list_venues", "list_matches", "list_players", "get_live_ranking", "get_form_ranking", "get_ranking", "get_leaderboard", "get_doubles_leaderboard", "get_records", "list_walk_on_songs", "list_changes"}
