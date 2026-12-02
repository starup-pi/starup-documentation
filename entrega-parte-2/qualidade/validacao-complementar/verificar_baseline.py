"""Verificações isoladas da cópia histórica; não requer Django ou PostgreSQL."""
import ast, math, json, sys, hashlib, pathlib, unittest
from typing import Any
root=pathlib.Path(sys.argv.pop(1)) if len(sys.argv)>1 else pathlib.Path('.')
p=root/'src/starup_backend/matchmaking.py'
tree=ast.parse(p.read_text(encoding='utf-8')); names={'calculate_match_score','_startup_sort_key'}
# Executa as funções puras originais, sem importar os componentes Django/ORM.
node=ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[])
ns={'math':math,'Any':Any}; exec(compile(node,str(p),'exec'),ns)
score=ns['calculate_match_score']; rank=ns['_startup_sort_key']
class TestScore(unittest.TestCase):
 def test_cold_start_compatible(self): self.assertEqual(score(True,None,0)['score'],52.5)
 def test_cold_start_incompatible(self): self.assertEqual(score(False,None,0)['score'],32.5)
 def test_reviewed_completion(self):
  r=score(True,5,3); self.assertAlmostEqual(r['score'],96.7); self.assertTrue(r['has_seal'])
 def test_threshold_seal(self):
  self.assertTrue(score(True,4,1)['has_seal']); self.assertFalse(score(True,3.9,1)['has_seal']); self.assertFalse(score(True,5,0)['has_seal'])
 def test_sector_weight(self): self.assertAlmostEqual(score(True,4,2)['score']-score(False,4,2)['score'],20.0)
 def test_monotonic_history(self): self.assertEqual(sorted([score(True,4,n)['score'] for n in range(8)]),[score(True,4,n)['score'] for n in range(8)])
 def test_normalization(self):
  for n in (0,1,3,10,100):
   for rating in (None,1,3,5):
    for compatible in (True,False): self.assertTrue(0<=score(compatible,rating,n)['score']<=100)
 def test_rank_tie(self):
  rows=[{'score':80,'average_rating':4,'completed_tests':2,'startup_name':'Beta','startup_id':'2'},{'score':80,'average_rating':4,'completed_tests':2,'startup_name':'Alfa','startup_id':'1'},{'score':90,'average_rating':3,'completed_tests':1,'startup_name':'Gamma','startup_id':'3'}]
  self.assertEqual([r['startup_name'] for r in sorted(rows,key=rank)],['Gamma','Alfa','Beta'])
if __name__=='__main__':
 print('SHA256 fonte:',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True); unittest.main(verbosity=2)
