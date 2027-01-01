"""One day's news, by topic, from World News API. Try it: python news.py 2026-12-30"""
import html, http.client, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

API = "https://api.worldnewsapi.com/search-news"
TOPICS = {"sports": "sports", "entertainment": "entertainment", "current_affairs": "politics,business,technology"}
PER_TOPIC = 30   # costs 1.3 points per topic; the free plan has 50 points a day
MIN_CHARS = 700  # shorter ones are stubs, or a 625-character notice one Hindi site returns


def load_env():
    path = Path(__file__).with_name(".env")
    for line in path.read_text(encoding="utf-8-sig").splitlines() if path.exists() else []:
        key, sep, value = line.partition("=")
        if sep and value.strip() and not key.startswith("#"):
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


class _IPv4(urllib.request.HTTPSHandler):
    """The API's IPv6 address times out on some networks; an IPv4 source address skips it."""
    def https_open(self, request):
        return self.do_open(http.client.HTTPSConnection, request, source_address=("0.0.0.0", 0))


def _get(params):
    load_env()
    key = os.environ.get("WORLD_NEWS_API_KEY")
    if not key:
        raise SystemExit("Add WORLD_NEWS_API_KEY to the .env file first.")
    request = urllib.request.Request(f"{API}?{urllib.parse.urlencode(params)}",
                                     headers={"x-api-key": key, "User-Agent": "news-crossword/1.0"})
    try:
        with urllib.request.build_opener(_IPv4).open(request, timeout=30) as response:
            print("News API points left today:", response.headers.get("X-API-Quota-Left"), file=sys.stderr)
            return json.load(response)
    except urllib.error.HTTPError as error:
        reason = {401: "the key was rejected", 402: "today's points are used up (they reset at midnight UTC)",
                  429: "too many requests at once"}.get(error.code, error.reason)
        raise SystemExit(f"World News API error {error.code}: {reason}")


def fetch_day(day):
    """Articles published on `day` (UTC). Kept in memory only: the API's terms forbid storing them."""
    if date.fromisoformat(day) >= datetime.now(timezone.utc).date():
        raise SystemExit(f"{day} isn't over yet (UTC), so its news is incomplete.")
    articles, seen = [], set()
    for topic, categories in TOPICS.items():
        found = _get({"categories": categories, "source-country": "in", "language": "en", "number": PER_TOPIC,
                      "earliest-publish-date": f"{day} 00:00:00", "latest-publish-date": f"{day} 23:59:59"})["news"]
        time.sleep(1.1)  # free plan: 1 request a second
        kept = 0
        for item in found:
            title, text = html.unescape(item["title"]), html.unescape(item.get("text") or "")
            english = text.lower().count(" the ") >= 3  # the API's language filter lets Hindi and French through
            if item["publish_date"][:10] != day or len(text) < MIN_CHARS or not english or title in seen:
                continue
            seen.add(title)
            kept += 1
            articles.append({"topic": topic, "title": title, "text": text,
                             "url": item["url"], "published_date": day})
        if not kept:
            raise SystemExit(f"No usable {topic} articles for {day}.")
    return articles


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in fetch_day(sys.argv[1]):
        print(f"{a['topic']:16}{len(a['text']):6} chars  {a['title']}")
