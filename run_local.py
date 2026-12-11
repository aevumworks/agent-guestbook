"""Optional adapter for a local llama.cpp server. Sends only built-in prompts."""

import argparse
import csv
import http.client
import json
from pathlib import Path

from relay import trials


def predict(port, prompt, words=False):
    body = json.dumps({
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0, "seed": 42, "max_tokens": 4 if words else 1, "cache_prompt": False,
        "grammar": 'root ::= "Yes" | "No" | "Unknown"' if words else "root ::= [ABC]",
    })
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=120)
    try:
        conn.request("POST", "/v1/chat/completions", body, {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f"llama.cpp returned HTTP {response.status}: {response.read(300)!r}")
        result = json.load(response)
    finally:
        conn.close()
    return result["choices"][0]["message"]["content"], result["usage"]["prompt_tokens"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new CSV file, never overwritten")
    parser.add_argument("--port", type=int, default=9931)
    parser.add_argument("--words", action="store_true", help="ask for a verdict word")
    args = parser.parse_args()
    rows = trials(args.words)
    with args.output.open("x", newline="", encoding="utf-8") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(["id", "answer", "prompt_tokens"])
        for key, prompt, *_ in rows:
            writer.writerow([key, *predict(args.port, prompt, args.words)])
    print(f"Wrote {len(rows)} answers to {args.output}")


if __name__ == "__main__":
    main()
