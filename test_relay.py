"""Run with python -m unittest -v. No model or network needed."""

import csv
import io
import unittest
from pathlib import Path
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

    def test_ambiguous_columns_rejected_even_with_complete_roster(self):
        for header in (["id","answer","answer"],["id","id","answer"],
                       ["id","answer",""],["id","answer","id"]):
            with self.subTest(header=header):
                buf=io.StringIO()
                w=csv.writer(buf);w.writerow(header)
                for k,_,_,_,truth,order in self.rows:
                    answer="ABC"[order.index(truth)]
                    w.writerow([k,"invalid",answer] if header[1]!="id" else ["wrong",k,answer])
                buf.seek(0)
                with self.assertRaisesRegex(ValueError,"exactly one"):
                    relay.read_answers(buf,self.keys)

    def test_reordered_columns_and_malformed_csv(self):
        buf=io.StringIO(); w=csv.writer(buf);w.writerow(["answer","id","prompt_tokens"])
        expected={}
        for k,_,_,_,truth,order in self.rows:
            expected[k]="ABC"[order.index(truth)]
            w.writerow([expected[k],k,10])
        buf.seek(0)
        self.assertEqual(relay.read_answers(buf,self.keys),expected)
        k=next(iter(self.keys))
        for raw in [f'id,answer\n{k},"A',f'id,answer\n{k},"A"x\n']:
            with self.assertRaises(csv.Error):
                relay.read_answers(io.StringIO(raw),self.keys)
        buf=io.StringIO()
        buf.write("id,answer\n\n")
        for k,v in expected.items():buf.write(f"{k},{v}\n")
        buf.seek(0)
        with self.assertRaisesRegex(ValueError,"field count"):
            relay.read_answers(buf,self.keys)

    def test_saved_scores_with_optional_metadata(self):
        root=Path(__file__).resolve().parent
        for name,words,expected in (("letters",False,[(19,0),(18,0),(18,0)]),
                                     ("words",True,[(18,0),(18,1),(18,1)])):
            rows=relay.trials(words)
            with (root/"examples"/(name+".csv")).open(encoding="utf-8-sig",newline="") as source:
                answers=relay.read_answers(source,{r[0] for r in rows})
            result=relay.score(rows,answers,words)
            self.assertEqual([(result["arms"][arm]["correct"],result["arms"][arm]["robust"])
                              for arm in relay.TIPS],expected)

    def test_incomplete_duplicate_or_foreign_results_rejected(self):
        k = self.rows[0][0]
        for content in [f"{k},A", f"{k},A\n{k},B", "wrong,A", f"{k},A,C"]:
            with self.subTest(content=content), self.assertRaises(ValueError):
                relay.read_answers(io.StringIO("id,answer\n" + content), self.keys)


if __name__ == "__main__":
    unittest.main()
