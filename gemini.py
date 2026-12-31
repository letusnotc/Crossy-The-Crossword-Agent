"""The only file that talks to Gemini. The key comes from .env and is sent in a header, never in a URL, log or error."""
import json
import os
import time
import urllib.error
import urllib.request

from news import load_env

MODEL = "gemini-3.6-flash"
MAX_CALLS = 300  # per run, so a bug can't run up a bill
used = {"calls": 0, "input_tokens": 0, "output_tokens": 0}


def _post(body):
    load_env()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Add GEMINI_API_KEY to the .env file first.")
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        message = error.read().decode("utf-8", "replace")[:300].replace(key, "***")
        if error.code == 429 or error.code >= 500:
            raise ConnectionError(f"{error.code} {message}") from None
        raise SystemExit(f"Gemini error {error.code}: {message}") from None


def ask(prompt, schema, thinking="low"):
    """Gemini's answer as data matching the JSON schema."""
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseJsonSchema": schema,
                                 "thinkingConfig": {"thinkingLevel": thinking}}}
    for wait in (2, 8, 30, None):
        if used["calls"] >= MAX_CALLS:
            raise SystemExit(f"Stopped: this run reached its limit of {MAX_CALLS} Gemini calls.")
        used["calls"] += 1
        try:
            reply = _post(body)
            usage = reply.get("usageMetadata", {})
            used["input_tokens"] += usage.get("promptTokenCount", 0)
            used["output_tokens"] += usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
            return json.loads("".join(p.get("text", "") for p in reply["candidates"][0]["content"]["parts"]))
        except (OSError, KeyError, IndexError, ValueError) as error:  # busy, timed out, or a cut-off reply
            if wait is None:
                raise SystemExit(f"Gemini failed 4 times. Last problem: {type(error).__name__}: {error}")
            time.sleep(wait)
