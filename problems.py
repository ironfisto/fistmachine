"""Original machine-design problems, organised by the topics of a standard
machine-element course. Every numeric key is computed here.

Each generator takes a random.Random and returns (question, answers), where
answers is a list of (key, description, unit, value). All data needed to solve
the problem is stated in the question, so no design-data handbook is assumed.
"""
import math
import random

pi, sqrt = math.pi, math.sqrt
TEMPLATES = []
SUBJECTS = {}


def problem(topic, difficulty, subject="machine_design"):
    def register(fn):
        SUBJECTS[fn.__name__] = subject
        TEMPLATES.append((fn.__name__, topic, difficulty, fn))
        return fn
    return register


def A(key, desc, unit, value):
    return (key, desc, unit, value)


# ---------- tolerances, static and fatigue strength ----------

@problem("limits_fits", "easy")
def fit_clearance(r):
    d = r.choice([25, 40, 50, 60, 80])
    th, ts, c = r.choice([25, 30, 39, 46]), r.choice([16, 19, 25]), r.choice([9, 20, 25, 30])
    q = (f"A {d} mm hole-basis clearance fit has a hole of {d} mm with limits +0 / +{th} um "
         f"and a shaft with upper deviation -{c} um and tolerance {ts} um. "
         "Find the maximum and minimum clearance.")
    return q, [A("c_max", "maximum clearance", "um", th + c + ts), A("c_min", "minimum clearance", "um", c)]


@problem("static_failure", "easy")
def rod_tension(r):
    P, Syt, n = r.randrange(20, 101, 5), r.choice([250, 320, 400]), r.choice([2, 2.5, 3, 4])
    q = (f"A round steel rod carries a static axial tensile load of {P} kN. Yield strength is {Syt} MPa "
         f"and the factor of safety on yield is {n}. Find the minimum diameter (no stress concentration).")
    return q, [A("d", "minimum diameter", "mm", sqrt(4 * P * 1000 * n / (pi * Syt)))]


@problem("static_failure", "medium")
def combined_theories(r):
    sx, sy, t = r.randrange(60, 141, 10), r.randrange(10, 51, 10), r.randrange(30, 81, 5)
    Syt = r.choice([300, 380, 450])
    centre, R = (sx + sy) / 2, sqrt(((sx - sy) / 2) ** 2 + t ** 2)
    s1, s2 = centre + R, centre - R
    tmax = (max(s1, s2, 0) - min(s1, s2, 0)) / 2
    vm = sqrt(sx**2 - sx * sy + sy**2 + 3 * t**2)
    q = (f"A ductile component (yield strength {Syt} MPa) is in plane stress with sigma_x = {sx} MPa, "
         f"sigma_y = {sy} MPa, tau_xy = {t} MPa. Find the factor of safety by the maximum shear stress "
         "theory and by the distortion energy theory.")
    return q, [A("n_mss", "FoS, maximum shear stress theory", "-", Syt / (2 * tmax)),
               A("n_de", "FoS, distortion energy theory", "-", Syt / vm)]


@problem("fatigue", "medium")
def goodman(r):
    lo, hi = r.randrange(20, 61, 5), r.randrange(120, 221, 10)
    Se, Sut = r.choice([180, 200, 240, 270]), r.choice([600, 700, 800])
    Sy = r.choice([400, 450, 500])
    sa, sm = (hi - lo) / 2, (hi + lo) / 2
    q = (f"A part sees an axial stress that fluctuates from {lo} MPa to {hi} MPa (both tensile). The fully "
         f"corrected endurance limit is {Se} MPa, ultimate strength {Sut} MPa, yield strength {Sy} MPa. "
         "Find the fatigue factor of safety by the modified Goodman line (sa/Se + sm/Sut = 1/n) and the "
         "first-cycle yield factor of safety.")
    return q, [A("n_f", "Goodman factor of safety", "-", 1 / (sa / Se + sm / Sut)),
               A("n_y", "yield factor of safety", "-", Sy / hi)]


@problem("fatigue", "hard")
def finite_life(r):
    Sut, Se = r.choice([600, 700, 800]), r.choice([220, 250, 280])
    sf = r.randrange(int(Se) + 40, int(0.8 * Sut), 10)
    x3, x6 = math.log10(0.9 * Sut), math.log10(Se)
    N = 10 ** (3 + 3 * (x3 - math.log10(sf)) / (x3 - x6))
    q = (f"A steel has ultimate strength {Sut} MPa and corrected endurance limit {Se} MPa. Its S-N curve is "
         "a straight line on log-log axes from 0.9*Sut at 1e3 cycles to the endurance limit at 1e6 cycles. "
         f"Estimate the life under a completely reversed stress amplitude of {sf} MPa.")
    return q, [A("N", "life", "cycles", N)]


@problem("fatigue", "medium")
def miner(r):
    N1, N2, N3 = r.choice([2e4, 4e4]), r.choice([1e5, 2e5]), r.choice([5e5, 8e5])
    a1 = r.choice([0.1, 0.2])
    a2 = r.choice([0.3, 0.4])
    a3 = 1 - a1 - a2
    N = 1 / (a1 / N1 + a2 / N2 + a3 / N3)
    q = (f"A component spends {a1:.0%} of its cycles at a stress level with life {N1:.0f} cycles, {a2:.0%} at "
         f"a level with life {N2:.0f} cycles and {a3:.0%} at a level with life {N3:.0f} cycles. "
         "Using Miner's rule, find the total life.")
    return q, [A("N", "total life", "cycles", N)]


# ---------- screws and joints ----------

@problem("power_screws", "medium")
def square_screw(r):
    d, p = r.choice([(30, 6), (40, 7), (50, 8), (60, 9)])
    starts, W, mu = r.choice([1, 2]), r.randrange(10, 61, 5), r.choice([0.10, 0.12, 0.15])
    dm = d - p / 2
    lead = starts * p
    a, phi = math.atan(lead / (pi * dm)), math.atan(mu)
    Tr = W * 1000 * dm / 2 * math.tan(phi + a) / 1000
    Tl = W * 1000 * dm / 2 * math.tan(phi - a) / 1000
    q = (f"A {starts}-start square-thread screw of nominal diameter {d} mm and pitch {p} mm raises a load of "
         f"{W} kN. Thread friction coefficient is {mu}; neglect collar friction. Find the torque to raise "
         "the load, the torque to lower it (negative if the load would overhaul the screw) and the "
         "efficiency while raising.")
    return q, [A("T_raise", "raising torque", "N.m", Tr), A("T_lower", "lowering torque", "N.m", Tl),
               A("eta", "raising efficiency", "%", 100 * math.tan(a) / math.tan(a + phi))]


@problem("threaded_joints", "medium")
def bolted_preload(r):
    Pi, P, kr = r.randrange(15, 41, 5), r.randrange(6, 31, 2), r.choice([2, 3, 4, 5])
    At, Sp = r.choice([(84.3, 600), (157, 600), (245, 600), (353, 830)])
    C = 1 / (1 + kr)
    Fb = Pi + C * P
    P0 = Pi / (1 - C)
    q = (f"A preloaded bolted joint has initial preload {Pi} kN and external separating load {P} kN per bolt. "
         f"The clamped members are {kr} times as stiff as the bolt. The bolt tensile stress area is {At} mm^2. "
         "Find the resultant bolt load, the bolt tensile stress and the external load at which the joint "
         "just separates.")
    return q, [A("F_b", "resultant bolt load", "kN", Fb), A("sigma", "bolt stress", "MPa", Fb * 1000 / At),
               A("P_sep", "separation load", "kN", P0)]


@problem("welded_joints", "easy")
def parallel_fillet(r):
    P, h, tau = r.randrange(40, 201, 10), r.choice([6, 8, 10, 12]), r.choice([70, 80, 94, 100])
    q = (f"Two plates are joined by two equal parallel fillet welds of leg size {h} mm, loaded by a tensile "
         f"force of {P} kN parallel to the welds. Allowable shear stress on the throat is {tau} MPa. Using "
         "throat = 0.707*leg, find the required length of each weld (ignore end allowance).")
    return q, [A("l", "length of each weld", "mm", P * 1000 / (2 * 0.707 * h * tau))]


@problem("welded_joints", "hard")
def eccentric_weld(r):
    P, l, b, e, h = (r.randrange(10, 41, 5), r.choice([80, 100, 120]), r.choice([60, 80, 100]),
                     r.choice([150, 200, 250]), r.choice([6, 8, 10]))
    t = 0.707 * h
    A_, J = 2 * l * t, 2 * t * l * (l**2 / 12 + (b / 2) ** 2)
    F, M = P * 1000, P * 1000 * e
    t1 = F / A_
    tx, ty = M * (b / 2) / J, M * (l / 2) / J
    q = (f"A bracket is welded by two horizontal fillet welds, each {l} mm long, spaced {b} mm apart "
         f"vertically, leg size {h} mm (throat 0.707*leg). A vertical load of {P} kN acts at a horizontal "
         f"distance of {e} mm from the centroid of the weld group, in the plane of the welds. Treat the welds "
         "as lines of throat thickness t, with polar moment of area about the centroid J = 2*t*l*(l^2/12 + "
         "(b/2)^2). Find the maximum resultant shear stress in the weld.")
    return q, [A("tau_max", "maximum shear stress", "MPa", sqrt(tx**2 + (ty + t1) ** 2))]


@problem("riveted_joints", "medium")
def lap_joint(r):
    t, d, p = r.choice([(8, 17, 55), (10, 19, 60), (12, 21, 65)])
    n = r.choice([1, 2])
    st, tau, sc = 80, 60, 120
    Pt, Ps, Pc = (p - d) * t * st, n * pi / 4 * d**2 * tau, n * d * t * sc
    eff = 100 * min(Pt, Ps, Pc) / (p * t * st)
    q = (f"A {'single' if n == 1 else 'double'}-riveted lap joint joins {t} mm plates with rivet hole diameter "
         f"{d} mm and pitch {p} mm ({n} rivet(s) per pitch). Allowable stresses: tension {st} MPa, shear "
         f"{tau} MPa, crushing {sc} MPa. Find the joint efficiency.")
    return q, [A("eta", "joint efficiency", "%", eff)]


# ---------- shafts, keys, couplings, springs ----------

@problem("shafts", "medium")
def shaft_equivalent(r):
    M, T, tau = r.randrange(200, 1001, 50), r.randrange(200, 1001, 50), r.choice([40, 50, 60])
    kb, kt = r.choice([1.5, 2.0]), r.choice([1.0, 1.5])
    Te = sqrt((kb * M) ** 2 + (kt * T) ** 2)
    q = (f"A solid shaft carries a bending moment of {M} N.m and a torque of {T} N.m. Combined shock and "
         f"fatigue factors are kb = {kb} (bending) and kt = {kt} (torsion); allowable shear stress is "
         f"{tau} MPa. Using the maximum shear stress theory (ASME code form), find the minimum diameter.")
    return q, [A("d", "minimum shaft diameter", "mm", (16 * Te * 1000 / (pi * tau)) ** (1 / 3))]


@problem("shafts", "medium")
def hollow_shaft(r):
    P, N, tau, k = r.randrange(10, 81, 5), r.choice([200, 300, 480, 720]), r.choice([40, 50, 60]), r.choice([0.5, 0.6, 0.8])
    T = P * 1000 * 60 / (2 * pi * N)
    do = (16 * T * 1000 / (pi * tau * (1 - k**4))) ** (1 / 3)
    q = (f"A hollow shaft with inside-to-outside diameter ratio {k} transmits {P} kW at {N} rpm in pure "
         f"torsion. Allowable shear stress is {tau} MPa. Find the minimum outside diameter and the mass "
         "saving compared with a solid shaft of the same material and allowable stress.")
    ds = (16 * T * 1000 / (pi * tau)) ** (1 / 3)
    return q, [A("d_o", "outside diameter", "mm", do),
               A("saving", "mass saving", "%", 100 * (1 - do**2 * (1 - k**2) / ds**2))]


@problem("keys_couplings", "easy")
def flat_key(r):
    T, d = r.randrange(200, 1201, 100), r.choice([40, 50, 60])
    b, h = {40: (12, 8), 50: (14, 9), 60: (18, 11)}[d]
    tau, sc = r.choice([50, 60]), r.choice([100, 120, 140])
    ls, lc = 2 * T * 1000 / (tau * d * b), 4 * T * 1000 / (sc * d * h)
    q = (f"A {b} x {h} mm (width x height) key on a {d} mm shaft transmits {T} N.m. Allowable shear stress "
         f"is {tau} MPa and allowable crushing stress {sc} MPa. Find the minimum key length.")
    return q, [A("l", "minimum key length", "mm", max(ls, lc))]


@problem("keys_couplings", "medium")
def flange_coupling(r):
    T, n, D, tau = r.randrange(500, 3001, 250), r.choice([4, 6]), r.choice([120, 150, 180]), r.choice([30, 40, 50])
    d = sqrt(8 * T * 1000 / (pi * D * n * tau))
    q = (f"A rigid flange coupling transmits {T} N.m through {n} finger-tight fitted bolts on a pitch circle "
         f"of diameter {D} mm, all sharing the load equally in single shear. Allowable shear stress is {tau} "
         "MPa. Find the minimum bolt shank diameter.")
    return q, [A("d", "bolt diameter", "mm", d)]


@problem("springs", "medium")
def helical_spring(r):
    d, C, n = r.choice([4, 5, 6, 8]), r.choice([5, 6, 8]), r.randrange(8, 17, 2)
    F, G = r.randrange(200, 1001, 100), r.choice([79300, 81370])
    D = C * d
    K = (4 * C - 1) / (4 * C - 4) + 0.615 / C
    q = (f"A helical compression spring has wire diameter {d} mm, mean coil diameter {D} mm, {n} active coils "
         f"and G = {G} MPa. Under an axial load of {F} N find the maximum shear stress (use the Wahl factor), "
         "the deflection and the stiffness.")
    delta = 8 * F * D**3 * n / (G * d**4)
    return q, [A("tau", "maximum shear stress", "MPa", K * 8 * F * D / (pi * d**3)),
               A("delta", "deflection", "mm", delta), A("k", "stiffness", "N/mm", F / delta)]


@problem("springs", "easy")
def leaf_spring(r):
    P, L, n, b, t = (r.randrange(2, 9), r.randrange(350, 751, 25), r.choice([6, 8, 10, 12]),
                     r.choice([50, 60, 70]), r.choice([6, 7, 8, 9]))
    q = (f"A cantilever leaf spring of uniform strength (all graduated leaves, no extra full-length leaves) has "
         f"{n} leaves, each {b} mm wide and {t} mm thick, effective length {L} mm, end load {P} kN, "
         "E = 207000 MPa. Find the bending stress and the end deflection.")
    F = P * 1000
    return q, [A("sigma", "bending stress", "MPa", 6 * F * L / (n * b * t**2)),
               A("delta", "deflection", "mm", 6 * F * L**3 / (207000 * n * b * t**3))]


# ---------- clutches, brakes, drives ----------

@problem("clutches", "medium")
def plate_clutch(r):
    Ro, Ri = r.choice([(120, 80), (150, 100), (180, 100), (200, 120)])
    mu, W, z = r.choice([0.25, 0.3, 0.35]), r.randrange(3, 9), r.choice([1, 2])
    F = W * 1000
    Ru = 2 / 3 * (Ro**3 - Ri**3) / (Ro**2 - Ri**2)
    Rw = (Ro + Ri) / 2
    q = (f"A plate clutch with {z} pair(s) of contact surfaces has outer radius {Ro} mm, inner radius {Ri} mm, "
         f"friction coefficient {mu} and axial clamping force {W} kN. Find the torque capacity by the uniform "
         "pressure theory and by the uniform wear theory.")
    return q, [A("T_up", "torque, uniform pressure", "N.m", z * mu * F * Ru / 1000),
               A("T_uw", "torque, uniform wear", "N.m", z * mu * F * Rw / 1000)]


@problem("brakes", "medium")
def band_brake(r):
    D, mu, deg, T = r.choice([300, 400, 500]), r.choice([0.25, 0.3, 0.35]), r.choice([210, 240, 270]), r.randrange(300, 1201, 100)
    ratio = math.exp(mu * math.radians(deg))
    dF = 2 * T * 1000 / D
    F2 = dF / (ratio - 1)
    q = (f"A simple band brake on a {D} mm diameter drum has a wrap angle of {deg} degrees and friction "
         f"coefficient {mu}. It must apply a braking torque of {T} N.m. Find the tight-side and slack-side "
         "band tensions.")
    return q, [A("F1", "tight side tension", "N", F2 * ratio), A("F2", "slack side tension", "N", F2)]


@problem("brakes", "medium")
def brake_energy(r):
    m, v, t = r.randrange(800, 2001, 100), r.choice([54, 72, 90]), r.choice([4, 5, 6])
    u = v / 3.6
    E = 0.5 * m * u**2
    q = (f"A vehicle of mass {m} kg is brought from {v} km/h to rest with uniform deceleration in {t} s on a "
         "level road. Neglecting rotating inertia and other resistances, find the energy absorbed by the "
         "brakes and the average braking power.")
    return q, [A("E", "energy", "kJ", E / 1000), A("P", "average power", "kW", E / t / 1000)]


@problem("belt_drives", "hard")
def flat_belt(r):
    v, mu, deg = r.choice([10, 15, 20]), r.choice([0.25, 0.3, 0.35]), r.choice([160, 170, 180])
    Tmax, m = r.randrange(1500, 3001, 250), r.choice([0.8, 1.0, 1.2])
    Tc = m * v**2
    ratio = math.exp(mu * math.radians(deg))
    P = (Tmax - Tc) * (1 - 1 / ratio) * v / 1000
    q = (f"A flat belt of mass {m} kg/m runs at {v} m/s with a wrap angle of {deg} degrees on the smaller "
         f"pulley and friction coefficient {mu}. Maximum permissible total belt tension is {Tmax} N, including "
         "centrifugal tension. Find the power transmitted at this speed and the belt speed at which the "
         "transmittable power is greatest.")
    return q, [A("P", "power", "kW", P), A("v_opt", "speed for maximum power", "m/s", sqrt(Tmax / (3 * m)))]


@problem("chain_drives", "easy")
def chain_drive(r):
    z1, z2, p, N, a = r.choice([17, 19, 21, 23, 25]), r.choice([38, 45, 57, 76]), r.choice([9.525, 12.7, 15.875, 19.05, 25.4]), r.randrange(300, 1501, 20), r.randrange(30, 61)
    L = 2 * a + (z1 + z2) / 2 + ((z2 - z1) / (2 * pi)) ** 2 / a
    q = (f"A roller chain of pitch {p} mm connects a {z1}-tooth driver at {N} rpm to a {z2}-tooth sprocket with "
         f"a centre distance of {a} pitches. Find the average chain speed and the theoretical chain length in "
         "pitches (do not round to an even number).")
    return q, [A("v", "chain speed", "m/s", z1 * p * N / 60000), A("L", "length", "pitches", L)]


# ---------- bearings ----------

@problem("rolling_bearings", "medium")
def ball_life(r):
    Fr, Fa, N = r.randrange(3, 9), r.randrange(2, 6), r.choice([720, 960, 1440])
    X, Y, C = 0.56, r.choice([1.2, 1.4, 1.6]), r.choice([35.1, 43.6, 52.7, 61.8])
    Pe = X * Fr + Y * Fa
    L = (C / Pe) ** 3
    q = (f"A deep groove ball bearing with dynamic load rating {C} kN carries a radial load {Fr} kN and axial "
         f"load {Fa} kN at {N} rpm, with inner ring rotating, X = {X}, Y = {Y}, load factor 1. Find the "
         "equivalent dynamic load and the L10 life in hours.")
    return q, [A("P", "equivalent load", "kN", Pe), A("L10h", "rating life", "h", L * 1e6 / (60 * N))]


@problem("rolling_bearings", "hard")
def bearing_reliability(r):
    F, N, h, R = r.randrange(3, 10), r.choice([600, 960, 1440]), r.choice([8000, 10000, 15000]), r.choice([0.95, 0.96, 0.98])
    b = 1.17
    L = 60 * N * h / 1e6
    L10 = L / (math.log(1 / R) / math.log(1 / 0.9)) ** (1 / b)
    q = (f"A ball bearing must give {h} hours at {N} rpm under an equivalent load of {F} kN with {R:.0%} "
         f"reliability. Take the Weibull relation L/L10 = (ln(1/R)/ln(1/0.9))^(1/{b}) and life exponent 3. "
         "Find the required basic dynamic load rating.")
    return q, [A("C", "dynamic load rating", "kN", F * L10 ** (1 / 3))]


@problem("sliding_bearings", "medium")
def petroff(r):
    d, l, c = r.choice([(50, 50, 0.04), (60, 60, 0.05), (80, 80, 0.06), (100, 100, 0.08)])
    mu, N, W = r.choice([20, 30, 40]), r.choice([900, 1200, 1800]), r.randrange(3, 13)
    r_, ns = d / 2, N / 60
    p = W * 1000 / (l * d)
    S = (r_ / c) ** 2 * (mu * 1e-9) * ns / p
    f = 2 * pi**2 * (mu * 1e-9) * ns / p * (r_ / c)
    Pf = f * W * 1000 * (pi * d / 1000 * ns)
    q = (f"A full journal bearing has diameter {d} mm, length {l} mm, radial clearance {c} mm, speed {N} rpm, "
         f"radial load {W} kN and oil viscosity {mu} mPa.s. Find the Sommerfeld number and, using Petroff's "
         "equation, the coefficient of friction and the friction power loss.")
    return q, [A("S", "Sommerfeld number", "-", S), A("f", "coefficient of friction", "-", f),
               A("P_f", "power loss", "W", Pf)]


# ---------- gears, flywheel, vessels, statistics ----------

@problem("spur_gears", "medium")
def spur_forces(r):
    m, z1, z2, P, N = r.choice([3, 4, 5]), r.choice([18, 20, 24]), r.choice([45, 54, 72]), r.randrange(5, 26), r.choice([720, 960, 1440])
    T = P * 1000 * 60 / (2 * pi * N)
    Ft = 2 * T * 1000 / (m * z1)
    q = (f"A {z1}-tooth pinion (module {m} mm, 20 degree full-depth involute) rotates at {N} rpm, drives a "
         f"{z2}-tooth gear and transmits {P} kW. Find the centre distance, tangential tooth force and radial "
         "force.")
    return q, [A("a", "centre distance", "mm", m * (z1 + z2) / 2), A("F_t", "tangential force", "N", Ft),
               A("F_r", "radial force", "N", Ft * math.tan(math.radians(20)))]


@problem("spur_gears", "hard")
def gear_strength(r):
    m, z, b, Sut = r.choice([4, 5, 6]), r.choice([18, 20, 24]), r.choice([40, 50, 60]), r.choice([600, 750, 900])
    Y = {18: 0.308, 20: 0.320, 24: 0.337}[z]
    v, Cs, n = r.choice([3, 5, 8]), r.choice([1.25, 1.5]), r.choice([1.5, 2])
    Cv = 3 / (3 + v)
    Sb = m * b * (Sut / 3) * Y
    q = (f"A steel spur pinion has module {m} mm, {z} teeth, face width {b} mm, ultimate strength {Sut} MPa and "
         f"Lewis form factor Y = {Y}. Take permissible bending stress Sut/3, service factor {Cs}, velocity "
         f"factor Cv = 3/(3+v) at pitch line velocity v = {v} m/s and factor of safety {n}. Find the beam "
         "strength and the rated power it can transmit against tooth bending.")
    return q, [A("S_b", "beam strength", "N", Sb), A("P", "rated power", "kW", Sb * Cv / (Cs * n) * v / 1000)]


@problem("helical_gears", "medium")
def helical_forces(r):
    mn, z, psi, P, N = r.choice([3, 4, 5]), r.choice([20, 25, 30]), r.choice([15, 23, 30]), r.randrange(5, 31), r.choice([720, 960, 1440])
    c = math.cos(math.radians(psi))
    d = z * mn / c
    Ft = 2 * P * 1000 * 60 / (2 * pi * N) * 1000 / d
    q = (f"A helical pinion with {z} teeth, normal module {mn} mm, normal pressure angle 20 degrees and helix "
         f"angle {psi} degrees transmits {P} kW at {N} rpm. Find the pitch circle diameter, axial force and "
         "radial force.")
    return q, [A("d", "pitch diameter", "mm", d), A("F_a", "axial force", "N", Ft * math.tan(math.radians(psi))),
               A("F_r", "radial force", "N", Ft * math.tan(math.radians(20)) / c)]


@problem("bevel_gears", "medium")
def bevel_geometry(r):
    m, z1, z2 = r.randrange(3, 11), r.randrange(17, 31), r.randrange(32, 73)
    q = (f"A pair of straight bevel gears with shafts at 90 degrees has module {m} mm (large end), {z1} pinion "
         f"teeth and {z2} gear teeth. Find the pinion pitch cone angle, the cone distance and the formative "
         "(virtual) number of teeth on the pinion.")
    g = math.atan(z1 / z2)
    return q, [A("gamma", "pinion pitch angle", "deg", math.degrees(g)),
               A("A0", "cone distance", "mm", m / 2 * sqrt(z1**2 + z2**2)),
               A("z_v", "formative teeth", "-", z1 / math.cos(g))]


@problem("worm_gears", "hard")
def worm_efficiency(r):
    z1, qf, m, mu = r.choice([1, 2, 4]), r.choice([8, 10, 12]), r.choice([5, 8, 10]), r.choice([0.03, 0.04, 0.06])
    lam = math.atan(z1 / qf)
    an = math.radians(20)
    eta = (math.cos(an) - mu * math.tan(lam)) / (math.cos(an) + mu / math.tan(lam))
    q = (f"A worm drive has {z1} start(s), diametral quotient {qf}, module {m} mm, normal pressure angle 20 "
         f"degrees and friction coefficient {mu}. The worm drives. Find the lead angle and the efficiency.")
    return q, [A("lambda", "lead angle", "deg", math.degrees(lam)), A("eta", "efficiency", "%", 100 * eta)]


@problem("flywheel", "medium")
def flywheel(r):
    dE, N, Cs, R = r.randrange(2000, 12001, 1000), r.choice([150, 200, 300]), r.choice([0.02, 0.03, 0.05]), r.choice([0.4, 0.5, 0.6])
    w = 2 * pi * N / 60
    I = dE / (w**2 * Cs)
    q = (f"A flywheel must limit the total coefficient of speed fluctuation (w_max - w_min)/w_mean to {Cs} at a "
         f"mean speed of {N} rpm, with a maximum fluctuation of energy of {dE} J. Find the required moment of "
         f"inertia, and the rim mass if all of it is concentrated at a mean radius of {R} m.")
    return q, [A("I", "moment of inertia", "kg.m^2", I), A("m", "rim mass", "kg", I / R**2)]


@problem("pressure_vessels", "easy")
def thin_cylinder(r):
    D, p, s, eta, ca = r.randrange(500, 1501, 100), r.choice([1, 1.5, 2, 2.5]), r.choice([90, 100, 120]), r.choice([0.7, 0.8, 0.85]), r.choice([1.5, 2, 3])
    q = (f"A thin cylindrical pressure vessel of inside diameter {D} mm holds {p} MPa. Allowable stress is {s} "
         f"MPa, longitudinal weld efficiency {eta} and corrosion allowance {ca} mm. Using t = pD/(2*sigma*eta "
         "- p) + corrosion allowance, find the required wall thickness (not rounded to a plate size).")
    return q, [A("t", "wall thickness", "mm", p * D / (2 * s * eta - p) + ca)]


@problem("pressure_vessels", "medium")
def thick_cylinder(r):
    di, p, s = r.choice([100, 150, 200, 250]), r.randrange(10, 41, 5), r.choice([80, 100, 120])
    t = di / 2 * (sqrt((s + p) / (s - p)) - 1)
    q = (f"A closed thick cylinder of inside diameter {di} mm carries an internal pressure of {p} MPa. The "
         f"permissible maximum tensile (hoop) stress is {s} MPa. Using Lame's equations (maximum principal "
         "stress criterion), find the minimum wall thickness.")
    return q, [A("t", "wall thickness", "mm", t)]


@problem("statistics", "medium")
def interference(r):
    ms, ss, ml, sl = r.choice([280, 300, 320]), r.choice([30, 35, 40]), r.choice([220, 230, 240]), r.choice([20, 25, 30])
    z = (ms - ml) / sqrt(ss**2 + sl**2)
    q = (f"Strength is normally distributed with mean {ms} MPa and standard deviation {ss} MPa; applied stress "
         f"is independently normal with mean {ml} MPa and standard deviation {sl} MPa. Find the reliability as a percentage, to at least two decimals.")
    return q, [A("R", "reliability", "%", 100 * 0.5 * (1 + math.erf(z / sqrt(2))))]


def load_all():
    import machine_extra  # noqa: F401  (registers templates)
    import vibration  # noqa: F401


def build(seed=0, total=10000):
    """Round-robin over templates, so any prefix of the dataset is balanced across them."""
    load_all()
    state = [(t, random.Random(f"{seed}:{t[0]}"), set()) for t in TEMPLATES]
    items = []
    while state and len(items) < total:
        for entry in list(state):
            if len(items) >= total:
                break
            (name, topic, difficulty, fn), rng, seen = entry
            for _ in range(200):
                question, answers = fn(rng)
                if question not in seen:
                    break
            else:
                state.remove(entry)  # parameter space used up
                continue
            seen.add(question)
            item = {"id": f"{name}-{len(seen)}", "subject": SUBJECTS[name], "topic": topic,
                    "difficulty": difficulty, "question": question,
                    "answers": [{"key": k, "desc": d, "unit": u, "value": v} for k, d, u, v in answers]}
            for a in item["answers"]:
                if a["key"] == "R":  # 2% relative would be meaningless near 100%
                    a["abs_tol"] = 0.1
                elif name == "coulomb" and a["key"] == "n":
                    a["abs_tol"] = 0.01  # a count must be exact
            items.append(item)
    return items
