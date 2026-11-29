import math
import tempfile
import unittest
from pathlib import Path

from etudes.flettner.rotor_model import Parameters, estimate, break_even_wind_m_s
from etudes.eau_atmospherique.gravity_budget import recovered_wh_per_day, needed_liters_per_day
from etudes.dessalement_vagues.ro_pressure_budget import raw_hydraulic_kwh_per_feed_m3, gross_pump_kwh_per_product_m3
from etudes.combinaisons.hybrid_budgets import gravity_wh_day
from etudes.combinaisons.frontier import necessary_water_l_day
from tools.check_results import compare_csv


class InputIntegrity(unittest.TestCase):
    def test_nonfinite_inputs(self):
        for bad in (math.nan, math.inf, -math.inf):
            for fn, args in (
                (Parameters, (bad,)), (estimate, (bad, 90)),
                (break_even_wind_m_s, (bad,)),
                (recovered_wh_per_day, (bad, 200, .6)),
                (recovered_wh_per_day, (1, bad, .6)),
                (needed_liters_per_day, (bad, 24, 200, .6)),
                (raw_hydraulic_kwh_per_feed_m3, (bad,)),
                (gross_pump_kwh_per_product_m3, (bad, .4, .85)),
                (gravity_wh_day, (bad, 200, .6)),
                (necessary_water_l_day, (200, .6, bad)),
            ):
                with self.subTest(fn=fn.__name__, bad=bad), self.assertRaises(ValueError):
                    fn(*args)

    def test_gravity_single_model(self):
        for v in (0, 4.25, 1000):
            self.assertEqual(gravity_wh_day(v, 200, .6),
                             recovered_wh_per_day(v, 200, .6))
        self.assertEqual(necessary_water_l_day(200, .6, 1),
                         needed_liters_per_day(1, 24, 200, .6))
        self.assertTrue(math.isinf(necessary_water_l_day(0, .6, 1)))

    def test_rotor_no_lift_crosswind(self):
        self.assertIsNone(break_even_wind_m_s(90, Parameters(lift_coefficient=0)))
        self.assertAlmostEqual(estimate(10, -90)["net_saving_percent"],
                               estimate(10, 270)["net_saving_percent"])


class ResultIntegrity(unittest.TestCase):
    def test_semantic_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            p, q = (Path(directory) / x for x in ("a.csv", "b.csv"))
            p.write_text("scenario,value\na,1.0\n", encoding="utf-8")
            q.write_text('"scenario","value"\n"a","1.00000000001"\n', encoding="utf-8")
            compare_csv(p, q, {"value"})
            for bad in ("a,2", "b,1", "a,nan", "a,inf", "a,1\nb,2", "a,1,3"):
                q.write_text("scenario,value\n" + bad + "\n", encoding="utf-8")
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    compare_csv(p, q, {"value"})
