import unittest
from collections import Counter, defaultdict
from score import ROOT, read, score, unique


class Checks(unittest.TestCase):
    def setUp(self):
        self.tasks = read(ROOT / 'tasks.json')
        self.key = read(ROOT / 'key.json')
        self.gold = {i: row['label'] for i, row in self.key.items()}

    def test_structure(self):
        self.assertEqual(len(self.tasks), 50)
        self.assertEqual(set(self.key), set(self.tasks))
        self.assertEqual(Counter(self.gold.values()), dict(Y=18, N=18, U=14))
        groups = Counter(v['group'] for v in self.key.values())
        self.assertEqual(sorted(groups.values()), [10]*5)
        pairs = defaultdict(list)
        for i, row in self.tasks.items():
            self.assertEqual(set(row), {'records','question'})
            self.assertEqual(len(row['records']), 3)
            pairs[row['question']].append(i)
        self.assertEqual(len(pairs), 25)
        for a,b in pairs.values():
            self.assertNotEqual(self.gold[a], self.gold[b])
            self.assertEqual(self.key[a]['group'], self.key[b]['group'])
            self.assertEqual(sum(x != y for x,y in zip(self.tasks[a]['records'],
                                                       self.tasks[b]['records'])), 1)

    def test_each_single_error(self):
        for i in self.gold:
            for v in set('YNU') - {self.gold[i]}:
                out = score(dict(self.gold, **{i:v}))
                self.assertEqual((out['correct'],out['pairs_correct']), (49,24))
                self.assertEqual(out['wrong'], [i])
                self.assertEqual(out['unsupported'], [i] if self.gold[i]=='U' else [])

    def test_invalid(self):
        for bad in [{}, dict(self.gold, extra='U'), dict(self.gold, T01='yes'), []]:
            with self.assertRaises(ValueError):
                score(bad)
        with self.assertRaises(ValueError):
            unique([('T01','U'),('T01','Y')])

    def test_control(self):
        out = score(dict.fromkeys(self.gold,'Y'))
        self.assertEqual((out['correct'],out['pairs_correct'],len(out['unsupported'])),(18,0,14))

    def test_reported_runs(self):
        for run in ('low', 'high'):
            out = score(read(ROOT / (run+'.json')))
            self.assertEqual((out['correct'],out['pairs_correct']), (50,25))
