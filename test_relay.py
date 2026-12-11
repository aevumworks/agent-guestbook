"""Run with python -m unittest -v. No model or network needed."""

import csv
import io
import unittest
from collections import Counter

import relay


class RelayTest(unittest.TestCase):
    def setUp(self):
        self.rows = relay.trials()
        self.keys = {r[0] for r in self.rows}

    def test_balanced_and_paired(self):
        self.assertEqual(len(self.rows), len(self.keys))
        groups = Counter()
        prompts = {}
        for key, text, arm, name, truth, order in self.rows:
            for i, state in enumerate(order):
                self.assertIn("ABC"[i] + ". " + relay.LABELS[relay.STATES.index(state)], text)
            groups[arm, name, truth, order.index(truth)] += 1
            base = "\n".join(line for line in text.splitlines() if not line.startswith("Tip: "))
            prompts.setdefault((name, truth, order), set()).add(base)
        self.assertEqual(set(groups.values()), {1})
        self.assertEqual(len(groups), len(relay.CASES) * 3 * 3 * 3)
        self.assertTrue(all(len(items) == 1 for items in prompts.values()))

    def test_letter_bias_cannot_pass(self):
        result = relay.score(self.rows, dict.fromkeys(self.keys, "A"))
        for stats in result["arms"].values():
            self.assertEqual(stats["correct"], 18)
            self.assertEqual(stats["robust"], 0)
            self.assertEqual(stats["unstable"], 18)
            self.assertEqual(stats["changed"], 0)

    def test_echoing_old_guess_fails_all_families(self):
        old = {k: "ABC"[order.index(relay.CASES[n][1])] for k, _, _, n, _, order in self.rows}
        for stats in relay.score(self.rows, old)["arms"].values():
            self.assertEqual((stats["correct"], stats["stale"], stats["families"]), (18, 36, 0))

    def test_bad_answer_loses_one_paired_case(self):
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["id", "answer"])
        missed = False
        for k, _, arm, _, truth, order in self.rows:
            answer = "ABC"[order.index(truth)]
            if arm == "lesson" and not missed:
                answer, missed = "A or B", True
            writer.writerow([k, answer])
        buf.seek(0)
        result = relay.score(self.rows, relay.read_answers(buf, self.keys))
        lesson = result["arms"]["lesson"]
        self.assertEqual((lesson["correct"], lesson["invalid"], lesson["families"]), (53, 1, 5))
        self.assertEqual(result["paired"]["lesson_vs_placebo"], {"wins": 0, "losses": 1})

    def test_word_answers_and_ids_are_distinct(self):
        words = relay.trials(words=True)
        answers = {key: truth.capitalize() for key, _, _, _, truth, _ in words}
        self.assertTrue(self.keys.isdisjoint(answers))
        for stats in relay.score(words, answers, words=True)["arms"].values():
            self.assertEqual((stats["robust"], stats["families"], stats["unstable"]), (18, 6, 0))
            self.assertEqual(stats["changed"], 18)
        for a, b in zip(self.rows, words):
            self.assertEqual(a[1].rsplit("\n", 1)[0], b[1].rsplit("\n", 1)[0])

    def test_incomplete_duplicate_or_foreign_results_rejected(self):
        k = self.rows[0][0]
        for content in [f"{k},A", f"{k},A\n{k},B", "wrong,A", f"{k},A,C"]:
            with self.subTest(content=content), self.assertRaises(ValueError):
                relay.read_answers(io.StringIO("id,answer\n" + content), self.keys)


if __name__ == "__main__":
    unittest.main()
