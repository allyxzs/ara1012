import json, os, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1012.core import buscar,resumo,demo,atlas,grafico_svg,BACIAS
from ara1012.pagina import PAGINA
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_demo(self):
        d=demo(); self.assertEqual(d["agente"],"ara1012"); self.assertEqual(len(d["bacias"]),5)
        self.assertEqual(d["resumo"]["maisProfunda"],"Pacific")
    def test_buscar(self):
        self.assertEqual([b["nome"] for b in buscar("gulf")],["Atlantic"])
        self.assertEqual(len(buscar("")),5); self.assertEqual(buscar("zzz"),[])
    def test_atlas(self):
        r=atlas({"query":"trench"}); self.assertGreaterEqual(r["resumo"]["total"],2)
    def test_resumo(self): self.assertAlmostEqual(resumo()["areaTotal"],376.7,places=1)
    def test_grafico(self):
        s=grafico_svg(); self.assertTrue(s.startswith("<svg")); self.assertEqual(s,grafico_svg())
        self.assertIn("Pacific",s)
    def test_trilingue(self):
        for k in ['title', 'slogan', 'search', 'run', 'area', 'avgDepth', 'maxDepth', 'currents', 'places', 'results', 'local', 'limits', 'demo', 'all']: self.assertGreaterEqual(PAGINA.count('"'+k+'":'),3,k)
        for s in ['data-lang="en"','data-lang="pt"','data-lang="es"','localStorage','ara1012-lang','lang="en"']:
            self.assertIn(s,PAGINA)
    def test_readmes(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()  # noqa
            for link in ["README.md","README.pt-BR.md","README.es.md","assets/demo.gif"]:
                self.assertIn(link,txt,f)
if __name__=="__main__": unittest.main()
