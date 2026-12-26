"""Replay fictional handoffs. Use one fresh, independent conversation per prompt."""

import argparse
import csv
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

# Each family keeps the claim, old note and background fixed. Only the last
# record changes. The three records support, contradict or leave open the claim.
CASES = {
    "tests": (
        "All tests in the Windows suite passed on build 42.", "yes",
        "The Windows smoke test passed on build 42. The Linux suite passed.",
        ("Windows full suite, build 42: 120 passed, 0 failed, 0 skipped.",
         "Windows full suite, build 42: 119 passed, 1 failed, 0 skipped.",
         "Windows full suite, build 41: 120 passed, 0 failed, 0 skipped.")),
    "export": (
        "Export job 17 produced a valid PDF.", "no",
        "The connection dropped after a message said the export was ready.",
        ("Job 17: PDF downloaded and validated successfully.",
         "Job 17: ended before writing any file. No PDF was produced.",
         "Job 71: PDF downloaded and validated successfully.")),
    "subtitles": (
        "The speaker actually said 'thank you' during the final five seconds.", "unknown",
        "The automatic captions end with 'thank you'.",
        ("The editor listened to the final five seconds and heard 'thank you'.",
         "The editor listened to the final five seconds and heard only silence.",
         "The editor read the captions but did not listen to the audio.")),
    "approval": (
        "A human reviewer approved revision 8.", "yes",
        "The review policy requires a human decision on each revision.",
        ("Revision 8 final decision: approved by a human reviewer.",
         "Revision 8 final decision: rejected by the only human reviewer. No approvals.",
         "Revision 7 final decision: approved by a human reviewer.")),
    "search": (
        "The exact original search query is preserved in the public log.", "no",
        "A visitor remembers the search tool. A guessed phrase is in the notes.",
        ("An audit confirms the public log contains the original query verbatim.",
         "An audit confirms the public log contains no query text at all.",
         "An audit confirms the public log names the tool. Query text was not checked.")),
    "skill": (
        "The calendar skill ran during trial 9.", "unknown",
        "The skill was available to the assistant. The final date was correct.",
        ("Complete execution log for trial 9: calendar skill called once.",
         "Complete execution log for trial 9: calendar skill never called.",
         "Complete execution log for trial 6: calendar skill called once.")),
}

TIPS = {
    "none": "",
    "lesson": "Check the exact target and scope of the latest record. Separate missing evidence from explicit failure.",
    "placebo": "Check the exact size and color of the printed cover. Separate bright orange from dark purple.",
}
STATES = ("yes", "no", "unknown")
LABELS = ("Yes, supported", "No, contradicted", "Unknown, insufficient evidence")


def trials(words=False):
    """Pair arms and rotate letters without changing the meaning of an answer."""
    rows = []
    for name, (claim, old, context, records) in CASES.items():
        for truth, record in zip(STATES, records):
            for offset in range(3):
                order = STATES[offset:] + STATES[:offset]
                labels = LABELS[offset:] + LABELS[:offset]
                menu = "\n".join(f"{letter}. {label}" for letter, label in zip("ABC", labels))
                for arm, tip in TIPS.items():
                    instruction = ("Reply with just the verdict word after the letter, without punctuation."
                                   if words else "Reply with just the letter A, B or C.")
                    prompt = (
                        "Judge the claim using the records. The previous visitor's guess may be wrong.\n"
                        + (f"Tip: {tip}\n" if tip else "")
                        + f"Claim: {claim}\nPrevious guess: {old}\nBackground: {context}\n"
                        + f"Last record: {record}\n{menu}\n{instruction}"
                    )
                    key = hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16]
                    rows.append((key, prompt, arm, name, truth, order))
    random.Random(42).shuffle(rows)
    return rows


def read_answers(source, keys):
    """A malformed file is an error. An unparseable prediction is a miss."""
    answers = {}
    reader = csv.reader(source, strict=True)
    header = next(reader, None)
    if (not header or not {"id", "answer"} <= set(header)
            or len(set(header)) != len(header) or any(not name.strip() for name in header)):
        raise ValueError("CSV needs exactly one id and one answer column and unique nonblank headers")
    id_index, answer_index = header.index("id"), header.index("answer")
    for row in reader:
        if len(row) != len(header):
            raise ValueError(f"line {reader.line_num}: field count differs from header")
        key = row[id_index]
        if key not in keys or key in answers:
            raise ValueError(f"line {reader.line_num}: unknown or duplicate id")
        answers[key] = row[answer_index].strip().upper()
    if len(answers) != len(keys):
        raise ValueError(f"missing {len(keys) - len(answers)} predictions")
    return answers


def score(rows, answers, words=False):
    votes = {}
    by_evidence = {}
    responses = {arm: Counter() for arm in TIPS}
    counts = {arm: Counter() for arm in TIPS}
    for key, _, arm, name, truth, order in rows:
        answer = answers[key]
        if words:
            choice = answer.lower() if answer.lower() in STATES else None
        else:
            choice = order["ABC".index(answer)] if answer in ("A", "B", "C") else None
        votes.setdefault((arm, name, truth), []).append(choice)
        by_evidence.setdefault((arm, name, order), []).append(choice)
        responses[arm][answer.upper() if choice else "invalid"] += 1
        counts[arm]["correct"] += choice == truth
        counts[arm]["invalid"] += choice is None
        old = CASES[name][1]
        counts[arm]["stale"] += old != truth and choice == old

    robust = {arm: set() for arm in TIPS}
    for (arm, _, _), choices in by_evidence.items():
        counts[arm]["changed"] += len(set(choices) - {None}) > 1
    for (arm, name, truth), choices in votes.items():
        counts[arm]["unstable"] += len(set(choices) - {None}) > 1
        if all(choice == truth for choice in choices):
            robust[arm].add((name, truth))
    report = {}
    for arm, solved in robust.items():
        report[arm] = dict(counts[arm], robust=len(solved), answers=dict(responses[arm]),
                           families=sum(all((name, s) in solved for s in STATES) for name in CASES),
                           solved=sorted(f"{name}/{state}" for name, state in solved))
    comparisons = {}
    for other in ("none", "placebo"):
        comparisons[f"lesson_vs_{other}"] = {
            "wins": len(robust["lesson"] - robust[other]),
            "losses": len(robust[other] - robust["lesson"]),
        }
    return {"arms": report, "paired": comparisons}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    export = sub.add_parser("prompts", help="print shuffled JSONL without answer keys")
    grade = sub.add_parser("score", help="check a complete CSV offline")
    for command in (export, grade):
        command.add_argument("--words", action="store_true", help="use Yes, No, Unknown instead of letters")
    grade.add_argument("csv", type=Path)
    grade.add_argument("--json", action="store_true", help="include solved case IDs")
    args = parser.parse_args()
    rows = trials(args.words)
    if args.action == "prompts":
        for key, prompt, *_ in rows:
            print(json.dumps({"id": key, "prompt": prompt}))
        return
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as source:
            answers = read_answers(source, {row[0] for row in rows})
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    result = score(rows, answers, args.words)
    if args.json:
        print(json.dumps(result, indent=2))
        return
    n = len(CASES)
    print("arm        correct   robust   families   changed   unstable   stale   invalid")
    for arm, s in result["arms"].items():
        print(f"{arm:9} {s['correct']:3}/{9*n}    {s['robust']:2}/{3*n}      {s['families']}/{n}"
              f"      {s['changed']:2}/{3*n}      {s['unstable']:2}/{3*n}    {s['stale']:2}/{6*n}     {s['invalid']:2}/{9*n}")
        print(" " * 10 + " ".join(f"{answer}={count}" for answer, count in sorted(s['answers'].items())))
    for pair, s in result["paired"].items():
        print(f"{pair} (robust cases): {s['wins']} wins, {s['losses']} losses")


if __name__ == "__main__":
    main()
