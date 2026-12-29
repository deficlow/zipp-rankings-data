"""Fetch the monthly top-100 CSVs from zippfeed.com into data/.

Only finished months are stored. A month already on disk is left alone,
so the history in this repository never changes after it is written.
Standard library only.
"""
import json
import pathlib
import sys
import urllib.request

BASE = "https://zippfeed.com/api/v1/news/rankings/monthly"
PROVIDERS = ("coingecko", "coinmarketcap")
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
UA = "zipp-rankings-data/1.0 (+https://github.com/deficlow/zipp-rankings-data)"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def main() -> int:
    months = json.loads(get(BASE))["items"]
    written = 0
    for item in months:
        if not item.get("complete"):
            continue
        month = item["month"]
        for provider in PROVIDERS:
            target = DATA / month / f"{provider}.csv"
            if target.exists():
                continue
            body = get(f"{BASE}/{month}/csv?provider={provider}")
            if not body.startswith(b"month,provider,"):
                print(f"skip {month} {provider}: unexpected response", file=sys.stderr)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body)
            written += 1
            print(f"wrote {target.relative_to(DATA.parent)}")
    print(f"{written} new file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
