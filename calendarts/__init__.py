"""Darts data from calendarts.com: results, throws, statistics, rankings and forecasts.

    from calendarts import Calendarts
    darts = Calendarts("YOUR_KEY")
    print(darts.get_player("luke-littler")["data"]["nickname"])
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
import re
import time
from collections.abc import Iterator, Mapping
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from ._endpoints import LISTS, Endpoints

__version__ = "1.0.0"
__all__ = ["Calendarts", "CalendartsError", "verify_webhook"]

# Longer than this nobody waits inside one call: the error says how long it would be.
_PATIENCE = 65


class CalendartsError(Exception):
    """`code` is a word such as `not_found`, `request_id` the number to tell us when you ask."""

    def __init__(self, status: int, code: str, message: str, request_id: str | None = None,
                 retry_after: int | None = None) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.request_id = request_id
        self.retry_after = retry_after


class Calendarts(Endpoints):
    """A key is free: https://calendarts.com/account/api"""

    def __init__(self, key: str, *, base_url: str = "https://api.calendarts.com", timeout: float = 30,
                 retries: int = 2) -> None:
        if not key:
            raise ValueError("A key is needed. They are free: https://calendarts.com/account/api")
        self._key = key
        self._base = base_url.rstrip("/")
        self._timeout = timeout
        self._retries = retries
        self.left: int | None = None
        """What is left of this month, from the last answer."""

    def _ask(self, method: str, path: str, given: dict[str, Any]) -> Any:
        rest = {k: v for k, v in given.items() if v is not None}

        def fill(found: re.Match[str]) -> str:
            return quote(str(rest.pop(found.group(1))), safe="")

        url = self._base + "/v1" + re.sub(r"\{(\w+)\}", fill, path)
        headers = {"Authorization": f"Bearer {self._key}", "User-Agent": "python"}
        body = None
        if method == "POST":
            body = json.dumps(rest).encode()
            headers["Content-Type"] = "application/json"
        elif rest:
            url += "?" + urlencode({k: str(v).lower() if isinstance(v, bool) else v for k, v in rest.items()})
        tries = 0
        while True:
            try:
                with urlopen(Request(url, data=body, headers=headers, method=method), timeout=self._timeout) as answer:
                    self._note(answer.headers)
                    return json.load(answer)
            except HTTPError as err:
                self._note(err.headers)
                after = err.headers.get("retry-after")
                seconds = int(after) if after and after.isdigit() else None
                if err.code in (429, 503) and tries < self._retries and (seconds or 1) <= _PATIENCE:
                    time.sleep(seconds or 2**tries)
                    tries += 1
                    continue
                try:
                    said = json.load(err)["error"]
                except (ValueError, KeyError, TypeError):
                    said = {}
                raise CalendartsError(err.code, said.get("code", "our_fault"),
                                      said.get("message", f"The API answered {err.code}"),
                                      said.get("request_id"), seconds) from None
            except (URLError, TimeoutError) as err:
                # What changes something is not sent a second time: it may have arrived.
                if method != "GET" or tries >= self._retries:
                    raise CalendartsError(0, "no_answer", "The API could not be reached") from err
                time.sleep(2**tries)
                tries += 1

    def _note(self, headers: Any) -> None:
        left = headers.get("x-ratelimit-remaining")
        if left and left.isdigit():
            self.left = int(left)

    def pages(self, name: str, *given: Any, **options: Any) -> Iterator[Any]:
        """All pages of a list: `for page in darts.pages("list_events", series="european-tour")`."""
        if name not in LISTS:
            raise ValueError(f"{name} has no pages. These have: {', '.join(sorted(LISTS))}")
        cursor = options.pop("cursor", None)
        while True:
            answer = getattr(self, name)(*given, **options, cursor=cursor)
            following = (answer.get("page") or {}).get("next")
            # The list of changes never ends: an empty page means that there is nothing new.
            if name == "list_changes" and not answer["data"]:
                return
            yield answer
            if not following or following == cursor:
                return
            cursor = following


def verify_webhook(secret: str, headers: Mapping[str, str], body: bytes | str) -> bool:
    """Is this call from Calendarts, and not older than five minutes? `body` is the raw body."""
    low = {k.lower(): v for k, v in headers.items()}
    ident, at, signatures = (low.get(f"webhook-{x}", "") for x in ("id", "timestamp", "signature"))
    if not ident or not at.isdigit() or abs(time.time() - int(at)) > 300:
        return False
    raw = body.encode() if isinstance(body, str) else body
    try:
        key = base64.b64decode(secret.removeprefix("whsec_"))
    except binascii.Error:
        return False
    good = base64.b64encode(hmac.new(key, f"{ident}.{at}.".encode() + raw, hashlib.sha256).digest()).decode()
    return any(hmac.compare_digest(f"v1,{good}", one) for one in signatures.split(" "))
