import json
import unittest
from pathlib import Path
from oracle import score,oracle,unique
root=Path(__file__).parent

class BoundsTests(unittest.TestCase):
    def test_runs(self):
        for run,errors,verdicts in [('low',['B02','B07'],['B07']),('high',[],[])]:
            p=json.loads((root/(run+'15.json')).read_text(),object_pairs_hook=unique)
            self.assertEqual(score(p),dict(case_errors=errors,range_errors=errors,verdict_errors=verdicts))

    def test_key(self):
        self.assertEqual(oracle(),json.loads((root/'gold.json').read_text()))
        self.assertEqual(len(oracle()),15)

    def test_errors(self):
        for i,v in oracle().items():
            for j in range(3):
                x=oracle()
                x[i][j]=(v[j]+(-1 if j==0 else 1)) if j<2 else ('N' if v[j]=='Y' else 'Y')
                self.assertEqual(score(x)['case_errors'],[i])

    def test_format(self):
        for v in ([True,2,'N'],[1,2,'n'],[2,1,'U'],[2,'Y']):
            with self.assertRaises(ValueError):
                score(dict(oracle(),B01=v))
        with self.assertRaises(ValueError):
            score({})
        with self.assertRaises(ValueError):
            unique([('B01',0),('B01',1)])

    def test_independent_witnesses(self):
        # B02 evaluate true elapsed time directly across possible clock readings.
        expiries=set()
        for start in range(97,107):
            for true in range(129,137):
                if true-start==31 and true+9-start==40:
                    expiries.add(start+45)
        self.assertEqual(expiries,set(range(143,151)))
        # B07 construct three sets from the seven disjoint Venn regions.
        a=set(range(20))
        b=set(range(9))|set(range(20,31))
        c=set(range(4))|set(range(9,13))|set(range(20,23))|set(range(31,40))
        self.assertEqual([len(s) for s in [a,b,c,a&b,a&c,b&c,a|b|c]], [20,20,20,9,8,7,40])
        self.assertEqual(sum(sum(i in s for s in [a,b,c])==1 for i in a|b|c),24)
