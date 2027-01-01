"""Independent finite controls; parent oracles used only after construction."""
import ast
import itertools
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F
from observational_succ import talisman_ternary_intertextion as t
from observational_succ import talisman_terminal_borwein as c
from observational_succ.talisman_origin_geodesic import cdf_uniform_sum, budget_tape

class TernaryIntertextion(unittest.TestCase):
    def test_forms(self):
        for z in range(15):
            for p in range(41):
                for k in range(4):
                    f=t.ternary_form(z,p,k)
                    for name in ('cylinder','atom'):
                        s=f[name];lo=f['lower']-f['coordinate'];hi=lo+s['width']
                        self.assertEqual(s['value'],cdf_uniform_sum(hi,f['widths'])-cdf_uniform_sum(lo,f['widths']))
        f=t.ternary_form(13,40,3)
        self.assertEqual((f['cylinder']['value'],f['atom']['value']),(1,0))
        self.assertEqual(t.ternary_form(13)['widths'],(F(2,81),F(2,243),F(2,729),F(1,729)))
        self.assertNotEqual(f['atom']['phase'],0)

    def test_unit_lifts(self):
        for k in range(1,7):
            m=3**k
            a=[t.log2_ternary(r,k)[0] for r in range(m) if r%3]
            self.assertEqual(set(a),set(range(2*3**(k-1))))
            for r in range(m):
                if r%3:self.assertEqual(pow(2,t.log2_ternary(r,k)[0],m),r)
                else:
                    with self.assertRaises(ValueError):t.log2_ternary(r,k)

    def test_windows(self):
        for L in range(1,9):
            for r,E in enumerate(t.window_table(L)):
                self.assertEqual(r,sum(pow(3,-i,2**L)*2**e for i,e in enumerate(E))%2**L)
        for b in range(1,9):
            for k in range(b+1):
                for E in itertools.combinations(range(b),k):
                    C=t.polynomial_carry(E)
                    for L in (1,3,8):
                        self.assertEqual(t.window_decode(k,b,C,L)['exps'],E)
        # Full tiny spectrum including absence, not just positive examples.
        for b in range(1,6):
            for k in range(b+1):
                exact={t.polynomial_carry(E):E for E in itertools.combinations(range(b),k)}
                for C in range(max(exact,default=0)+2):
                    self.assertEqual(t.window_decode(k,b,C,2)['exps'],exact.get(C))

    def test_candidate_lattice(self):
        for n in range(1,7):
            for A in range(n+3,15):
                spec=c.terminal_catalog(n,A)
                for x in set(range(1,50,2))|set(spec):
                    for q in (None,2,4):
                        r=t.chain_solve(x,n,A,200000,q,3)
                        self.assertEqual(r['status'],'FOUND' if x in spec else 'ABSENT',(x,n,A,q))
                        self.assertEqual(r['exps'],spec.get(x))
        for x in range(1,64,2):
            got=t.construct(x,45,5000,4)
            self.assertEqual(got['status'],'FOUND')
            C=got['chain'];p=c.certificate(x,C['n'],C['A'],C['exps'])
            for u,v in zip(got['unfold']['states'],p['states']):
                for key in ('x','Q','W','B','r','s','q','unspent','canonical'):
                    self.assertEqual(u[key],v[key])
            if C['n']:
                native=budget_tape(x,C['n'])
                self.assertEqual(tuple(st['x'] for st in native['states']),tuple(st['x'] for st in got['unfold']['states']))
                self.assertEqual(got['unfold']['first_exhaustion'],native['first_exhaustion'])
                self.assertEqual(tuple(row['a'] for row in native['rows']),C['word'])
            for u,v in zip(got['unfold']['rows'],p['rows']):
                for key in ('digit','p','minus','plus','Y','E','form','pair_max'):
                    self.assertEqual(u[key],v[key])
                self.assertEqual(u['purchase'],v['buy'])

    def test_limits_mutations_and_join(self):
        self.assertEqual(t.construct(27,10,5000,4)['status'],'NO_HIT_BY_CAP')
        self.assertEqual(t.construct(871,70,5000,None)['status'],'UNRESOLVED')
        self.assertEqual(t.construct(27,45,1,4)['status'],'UNRESOLVED')
        c7=t.construct(7,10,5000,4)['chain']
        self.assertEqual([(r['exponent'],r['digit'],r['incoming'],r['outgoing']) for r in c7['rows']],
                         [(7,2,0,42),(4,1,42,19),(2,2,19,7),(1,0,7,3),(0,1,3,1)])
        with self.assertRaises(ValueError):t.carry_chain(5,c7['n'],c7['A'],c7['exps'])
        with self.assertRaises(ValueError):t.carry_chain(7,c7['n'],c7['A'],tuple(reversed(c7['exps'])))
        r=t.construct(871,70,5000,4)
        self.assertEqual((r['chain']['n'],r['chain']['A']),(65,113))
        self.assertEqual(r['attempts'][-1]['join']['j'],4)
        self.assertEqual(r['unfold']['states'][-1]['x'],1)
        native=budget_tape(871,65)
        self.assertEqual(tuple(st['x'] for st in native['states']),tuple(st['x'] for st in r['unfold']['states']))

    def test_standalone(self):
        src=pathlib.Path(t.__file__).read_text()
        imported={a.name for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Import) for a in n.names}
        imported|={n.module for n in ast.walk(ast.parse(src)) if isinstance(n,ast.ImportFrom)}
        self.assertEqual(imported,{'fractions','functools','json','sys'})
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'constructor.py';p.write_text(src)
            inp=dict(x=27,max_clock=45,max_nodes=5000,ternary_rows=4,L=8)
            result=subprocess.run([sys.executable,'-I','-S',str(p)],cwd=d,input=json.dumps(inp),text=True,capture_output=True,check=True)
            r=json.loads(result.stdout)
            self.assertEqual((r['chain']['n'],r['chain']['A']),(41,70))
            self.assertEqual(c.certificate(27,41,70,r['chain']['exps'])['word'],tuple(r['chain']['word']))
if __name__=='__main__':unittest.main()
