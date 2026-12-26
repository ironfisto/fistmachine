"""Checks the answer keys against hand-worked cases and physical invariants,
independently of the generator code, and checks the grader."""
import math
import random
import re
import unittest

from bench import correct, grade, parse_answer
from problems import TEMPLATES, build, load_all

load_all()


def sample(name, seed):
    fn = next(t[3] for t in TEMPLATES if t[0] == name)
    q, ans = fn(random.Random(seed))
    return q, {k: v for k, _, _, v in ans}


def nums(q):
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?(?:e\d+)?", q)]


class Keys(unittest.TestCase):
    def test_all_finite_and_positive(self):
        for seed in range(3):
            for item in build(seed, 3000):
                for a in item["answers"]:
                    self.assertTrue(math.isfinite(a["value"]), item["id"])
                    if a["key"] not in ("T_lower", "theta", "n", "err"):  # may be <= 0
                        self.assertGreater(a["value"], 0, item["id"])

    def test_rod_stress_recovers_allowable(self):
        for s in range(30):
            q, a = sample("rod_tension", s)
            P, Syt, n = nums(q)[:3]
            self.assertAlmostEqual(P * 1000 / (math.pi * a["d"] ** 2 / 4), Syt / n)

    def test_thick_cylinder_hoop_stress(self):
        for s in range(30):
            q, a = sample("thick_cylinder", s)
            di, p, st = nums(q)[:3]
            ri, ro = di / 2, di / 2 + a["t"]
            self.assertAlmostEqual(p * (ro**2 + ri**2) / (ro**2 - ri**2), st)

    def test_distortion_energy_never_below_tresca(self):
        for s in range(100):
            _, a = sample("combined_theories", s)
            self.assertGreaterEqual(a["n_de"], a["n_mss"] - 1e-9)

    def test_band_brake_torque(self):
        for s in range(30):
            q, a = sample("band_brake", s)
            D, T = nums(q)[0], nums(q)[3]
            self.assertAlmostEqual((a["F1"] - a["F2"]) * D / 2000, T)

    def test_uniform_pressure_exceeds_wear(self):
        for s in range(30):
            _, a = sample("plate_clutch", s)
            self.assertGreater(a["T_up"], a["T_uw"])

    def test_finite_life_within_range(self):
        for s in range(100):
            _, a = sample("finite_life", s)
            self.assertTrue(1e3 < a["N"] < 1e6)


class Grader(unittest.TestCase):
    def test_parse_last_answer(self):
        self.assertEqual(parse_answer('ANSWER: {"d": 1}\nrevised\n**ANSWER:** {"d": 2}'), {"d": 2})
        self.assertEqual(parse_answer('ANSWER:\n```json\n{"d": 3.5}\n```'), {"d": 3.5})
        self.assertIsNone(parse_answer("the diameter is 42 mm"))

    def test_tolerance(self):
        self.assertTrue(correct(101.9, 100))
        self.assertFalse(correct(102.1, 100))
        self.assertFalse(correct("100", 100))
        self.assertFalse(correct(None, 100))
        self.assertTrue(correct(-5.0, -5.0))

    def test_grade_partial(self):
        item = {"answers": [{"key": "a", "value": 1.0}, {"key": "b", "value": 2.0}]}
        self.assertEqual(grade(item, 'ANSWER: {"a": 1.0, "b": 9}'), {"a": True, "b": False})


if __name__ == "__main__":
    unittest.main()
