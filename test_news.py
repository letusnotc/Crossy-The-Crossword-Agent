"""Run: python test_news.py (no key or network needed)"""
import news

news.time.sleep = lambda s: None
calls = []


def fake_get(params):
    calls.append(params)
    c = params["categories"]
    item = lambda title, when="2026-12-30 10:00:00", text="x" * 600: dict(title=title, text=text, url="https://e.com", publish_date=when)
    return {"news": [item(c), item(c), item("shared"), item("wrong day " + c, "2026-12-29 23:59:59"),
                     item("stub " + c, text="short"), item("empty " + c, text=None)]}


news._get = fake_get
got = news.fetch_day("2026-12-30")
assert [a["title"] for a in got] == ["sports", "shared", "entertainment", "politics,business,technology"]
assert [a["topic"] for a in got] == ["sports", "sports", "entertainment", "current_affairs"]
assert len(calls) == 3 and all(a["published_date"] == "2026-12-30" for a in got)


def stops(f):
    try:
        f()
    except SystemExit:
        return True


assert stops(lambda: news.fetch_day("2999-01-01")), "unfinished day must be refused"
news._get = lambda p: {"news": []}
assert stops(lambda: news.fetch_day("2026-12-30")), "a topic with no news must stop the run"
print("news tests passed")
