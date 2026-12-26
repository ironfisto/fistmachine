"""Independent checks of vibration keys: integrate the equation of motion numerically
and solve eigen-equations, instead of reusing the closed-form expressions."""
import math
import random
import re
import unittest

from problems import TEMPLATES, load_all

load_all()


def sample(name, seed):
    fn = next(t[3] for t in TEMPLATES if t[0] == name)
    q, ans = fn(random.Random(seed))
    return [float(x) for x in re.findall(r"(?<![A-Za-z_^\d.])\d+(?:\.\d+)?", q)], {k: v for k, _, _, v in ans}


def simulate(m, c, k, force, x0, v0, t_end, steps):
    """RK4; returns [(t, x)]."""
    h, x, v, t, out = t_end / steps, x0, v0, 0.0, []
    acc = lambda t, x, v: (force(t) - c * v - k * x) / m
    for _ in range(steps):
        k1x, k1v = v, acc(t, x, v)
        k2x, k2v = v + h / 2 * k1v, acc(t + h / 2, x + h / 2 * k1x, v + h / 2 * k1v)
        k3x, k3v = v + h / 2 * k2v, acc(t + h / 2, x + h / 2 * k2x, v + h / 2 * k2v)
        k4x, k4v = v + h * k3v, acc(t + h, x + h * k3x, v + h * k3v)
        x += h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += h
        out.append((t, x))
    return out


class Vibration(unittest.TestCase):
    def close(self, a, b, rel=0.01):
        self.assertLess(abs(a - b), rel * abs(b) + 1e-9, (a, b))

    def test_impulse(self):
        for s in range(8):
            (m, k, z, I), a = sample("impulse", s)
            wn = math.sqrt(k / m)
            path = simulate(m, 2 * z * m * wn, k, lambda t: 0, 0, I / m, 2 * math.pi / wn, 4000)
            t, x = max(path, key=lambda p: p[1])
            self.close(a["x_max"], x * 1000)
            self.close(a["t"], t)

    def test_step_and_overshoot(self):
        for s in range(8):
            (m, k, z, F), a = sample("step_response", s)
            wn = math.sqrt(k / m)
            path = simulate(m, 2 * z * m * wn, k, lambda t: F, 0, 0, 2 * math.pi / wn, 4000)
            self.close(a["x_peak"], max(x for _, x in path) * 1000)
            (m, k, z, x0), a = sample("overshoot", s)
            wn = math.sqrt(k / m)
            path = simulate(m, 2 * z * m * wn, k, lambda t: 0, x0, 0, 2 * math.pi / wn, 4000)
            self.close(a["x1"], -min(x for _, x in path))

    def test_harmonic_steady_state(self):
        for s in range(8):
            values, a = sample("harmonic_force", s)
            m, k, z, F, w = values[:5]
            wn = math.sqrt(k / m)
            T = 2 * math.pi / w
            settle = math.ceil(12 / (z * wn) / T) * T + 3 * T
            path = simulate(m, 2 * z * m * wn, k, lambda t: F * math.sin(w * t), 0, 0, settle, 100000)
            self.close(a["X"], max(abs(x) for t, x in path if t > settle - 2 * T) * 1000)

    def test_two_dof_determinant(self):
        for s in range(30):
            (m1, m2, k1, k2, k3), a = sample_three(s)
            for w in (a["w1"], a["w2"]):
                det = (k1 + k2 - m1 * w * w) * (k2 + k3 - m2 * w * w) - k2 * k2
                self.assertLess(abs(det), 1e-6 * (k1 + k2) * (k2 + k3))

    def test_coulomb_stops_inside_dead_band(self):
        for s in range(50):
            (m, mu, k, x0, g), a = sample("coulomb", s)
            band = mu * m * g / k * 1000
            end = x0 - a["n"] * 2 * band
            self.assertLessEqual(abs(end), band + 1e-9)


def sample_three(seed):
    fn = next(t[3] for t in TEMPLATES if t[0] == "two_dof_three_springs")
    q, ans = fn(random.Random(seed))
    pick = lambda name: float(re.search(name + r" = (\d+)", q).group(1))
    return [pick(n) for n in ("m1", "m2", "k1", "k2", "k3")], {k: v for k, _, _, v in ans}


if __name__ == "__main__":
    unittest.main()
