import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from car_sharing.core import compare, demo_result
from car_sharing.web import PAGE
from car_sharing.cli import chart_svg
ROOT = os.path.join(os.path.dirname(__file__), "..")
class CoreTest(unittest.TestCase):
    def setUp(self): self.r = demo_result()
    def test_rows_present(self): self.assertGreaterEqual(len(self.r["rows"]), 3)
    def test_summary_keys(self):
        for k, *_ in [('cheapest_plan', 'Cheapest plan', 'Plano mais barato', 'Plan más barato'), ('cheapest_cost', 'Cheapest cost', 'Custo mais barato', 'Coste más barato'), ('savings_vs_priciest', 'Saving vs priciest', 'Economia vs mais caro', 'Ahorro vs más caro'), ('total_km', 'Total km', 'Km totais', 'Km totales'), ('total_minutes', 'Total minutes', 'Minutos totais', 'Minutos totales'), ('out_of_zone_trips', 'Out-of-zone trips', 'Viagens fora de zona', 'Viajes fuera de zona')]: self.assertIn(k, self.r["summary"])
    def test_notes_present(self): self.assertTrue(self.r["notes"])
    def test_deterministic(self): self.assertEqual(demo_result(), self.r)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(self.r), chart_svg(demo_result()))
        self.assertIn("<svg", chart_svg(self.r))

    def test_out_of_zone_counted(self):
        self.assertEqual(self.r["summary"]["out_of_zone_trips"], 2)
    def test_savings(self):
        vals = [r["value"] for r in self.r["rows"]]
        self.assertAlmostEqual(self.r["summary"]["savings_vs_priciest"], round(max(vals) - min(vals), 2))
    def test_empty_plans_rejected(self):
        with self.assertRaises(ValueError): compare({"trips": [], "plans": []})
    def test_included_minutes_floor(self):
        r = compare({"zones": [], "trips": [{"label": "x", "km": 0, "minutes": 10, "zone": "A"}],
                     "plans": [{"name": "P", "monthly": 5, "per_minute": 1, "per_km": 0, "included_minutes": 60, "zone_fee": 0}]})
        self.assertEqual(r["rows"][0]["value"], 5.0)

class I18nTest(unittest.TestCase):
    def test_three_dictionaries_same_keys(self):
        m = re.search(r"const I18N=(\{.*?\});", PAGE, re.S)
        self.assertIsNotNone(m); d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"])); self.assertEqual(set(d["en"]), set(d["es"]))
    def test_selector_and_storage(self):
        for token in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1850-lang"]:
            self.assertIn(token, PAGE)
    def test_readmes_exist_and_link(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh: text = fh.read()
            for other in ["README.md", "README.pt-BR.md", "README.es.md"]:
                self.assertIn(other, text)
if __name__ == "__main__": unittest.main()
