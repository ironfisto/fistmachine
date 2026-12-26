"""Further original machine-element problems, including inverse and design-direction ones."""
import math

from problems import A, problem

pi, sqrt = math.pi, math.sqrt


@problem("manufacturing", "easy")
def interference_fit(r):
    hu, su, it = r.randrange(16, 64), r.randrange(40, 121), r.randrange(10, 26)
    sl = su - it
    if sl <= hu:
        sl, su = hu + r.randrange(1, 30), 0
        su = sl + it
    q = (f"A hole has limits +0 / +{hu} um and its shaft +{sl} / +{su} um on the same basic size. Find the maximum and "
         "minimum interference.")
    return q, [A("i_max", "maximum interference", "um", su), A("i_min", "minimum interference", "um", sl - hu)]


@problem("static_failure", "medium")
def shaft_von_mises(r):
    d, M, T, Syt = r.randrange(25, 81), r.randrange(100, 1501, 10), r.randrange(100, 1501, 10), r.choice([300, 380, 450, 530])
    sb, t = 32 * M * 1000 / (pi * d**3), 16 * T * 1000 / (pi * d**3)
    vm = sqrt(sb**2 + 3 * t**2)
    q = (f"A solid shaft of diameter {d} mm carries a bending moment {M} N.m and torque {T} N.m; yield strength {Syt} MPa. "
         "Find the von Mises stress and factor of safety at the critical point.")
    return q, [A("sigma_vm", "von Mises stress", "MPa", vm), A("n", "factor of safety", "-", Syt / vm)]


@problem("static_failure", "easy")
def stress_concentration(r):
    w, t, P = r.randrange(50, 121, 5), r.randrange(5, 21), r.randrange(10, 101)
    d, Kt = r.randrange(8, 31), r.randrange(20, 29) / 10
    s = P * 1000 / ((w - d) * t)
    q = (f"A flat plate {w} mm wide and {t} mm thick with a central hole of {d} mm carries an axial load of {P} kN. The "
         f"theoretical stress concentration factor based on net section is {Kt}. Find the nominal and maximum stress.")
    return q, [A("s_nom", "nominal stress", "MPa", s), A("s_max", "maximum stress", "MPa", Kt * s)]


@problem("fatigue", "medium")
def marin(r):
    Sut = r.randrange(400, 1001, 10)
    ka, kb = r.randrange(65, 91) / 100, r.choice([0.85, 0.8, 0.75])
    kc, kt, q_ = r.choice([0.897, 0.868, 0.814]), r.randrange(15, 31) / 10, r.randrange(70, 96) / 100
    kf = 1 + q_ * (kt - 1)
    Se = 0.5 * Sut * ka * kb * kc / kf
    q = (f"A rotating steel specimen has ultimate strength {Sut} MPa and S'e = 0.5 Sut. Surface factor {ka}, size factor "
         f"{kb}, reliability factor {kc}, theoretical stress concentration factor {kt}, notch sensitivity {q_}. Find the "
         "fatigue stress concentration factor and the corrected endurance strength (use 1/Kf as the modifying factor).")
    return q, [A("K_f", "fatigue stress concentration factor", "-", kf), A("S_e", "endurance strength", "MPa", Se)]


@problem("fatigue", "hard")
def soderberg_diameter(r):
    lo, hi = r.randrange(5, 41), r.randrange(60, 201, 2)
    Sy, Se, n = r.choice([350, 420, 500]), r.choice([180, 220, 260]), r.choice([1.5, 2, 2.5])
    Pm, Pa = (hi + lo) * 500, (hi - lo) * 500
    d = sqrt(4 * n * (Pm / Sy + Pa / Se) / pi)
    q = (f"A bar carries an axial load fluctuating from {lo} kN to {hi} kN tension. Yield strength {Sy} MPa, corrected "
         f"endurance limit {Se} MPa, required factor of safety {n}. Using the Soderberg line, find the minimum diameter.")
    return q, [A("d", "diameter", "mm", d)]


@problem("threaded_joints", "easy")
def eyebolt(r):
    P, Syt, n = r.randrange(5, 101), r.choice([300, 380, 400]), r.choice([3, 4, 5, 6])
    q = (f"An eye bolt lifts a static load of {P} kN. Yield strength {Syt} MPa, factor of safety {n}. Find the minimum "
         "tensile stress area of the thread.")
    return q, [A("A_t", "stress area", "mm^2", P * 1000 * n / Syt)]


@problem("threaded_joints", "hard")
def bolt_circle_pressure(r):
    D, p, z, pre, C = (r.randrange(150, 401, 10), r.randrange(5, 31) / 10, r.choice([6, 8, 10, 12, 16]),
                       r.randrange(15, 61), r.randrange(15, 41) / 100)
    At, Se_ = r.choice([157, 245, 353, 561]), None
    P = p * pi * D**2 / 4 / z / 1000
    q = (f"A cylinder cover with {z} bolts seals a pressure fluctuating from 0 to {p} MPa over an effective diameter of {D} "
         f"mm. Each bolt has stress area {At} mm^2, preload {pre} kN and stiffness fraction C = {C}. The joint stays "
         "closed. Find the external load per bolt at peak pressure, and the mean and alternating bolt stresses.")
    return q, [A("P", "external load per bolt", "kN", P),
               A("s_m", "mean stress", "MPa", (pre + C * P / 2) * 1000 / At),
               A("s_a", "alternating stress", "MPa", C * P / 2 * 1000 / At)]


@problem("power_screws", "medium")
def acme_screw(r):
    d, p, W = r.randrange(24, 81, 2), r.choice([5, 6, 7, 8, 9, 10]), r.randrange(5, 81)
    mu, muc, dc = r.randrange(10, 19) / 100, r.randrange(5, 16) / 100, r.randrange(40, 101, 5)
    dm = d - p / 2
    a, phi = math.atan(p / (pi * dm)), math.atan(mu / math.cos(math.radians(14.5)))
    Tt = W * dm / 2 * math.tan(phi + a)
    Tc = muc * W * dc / 2
    q = (f"A single-start ACME screw (29 degree included angle) has nominal diameter {d} mm, pitch {p} mm, thread friction "
         f"{mu}, collar friction {muc} and collar mean diameter {dc} mm. It raises {W} kN. Find the total torque and "
         "overall efficiency.")
    return q, [A("T", "total torque", "N.m", Tt + Tc), A("eta", "efficiency", "%", 100 * W * p / (2 * pi * (Tt + Tc)))]


@problem("welded_joints", "medium")
def circular_weld_torsion(r):
    d, h, T = r.randrange(30, 151, 5), r.randrange(4, 13), r.randrange(5, 151) / 10
    t = 0.707 * h
    q = (f"A solid rod of diameter {d} mm is fillet welded all round to a rigid plate with leg size {h} mm (throat "
         f"0.707*leg) and carries a torque of {T} kN.m. Using thin-ring theory, find the shear stress in the weld throat.")
    return q, [A("tau", "shear stress", "MPa", 2 * T * 1e6 / (pi * t * d**2))]


@problem("riveted_joints", "medium")
def eccentric_rivets(r):
    P, e, a = r.randrange(5, 51), r.randrange(100, 401, 10), r.randrange(40, 121, 5)
    F1 = P / 3
    F2 = P * e / (2 * a)
    q = (f"Three rivets lie on a vertical line at spacing {a} mm. A bracket load of {P} kN acts vertically at horizontal "
         f"distance {e} mm from the middle rivet. Find the resultant shear force on the most heavily loaded rivet.")
    return q, [A("F", "resultant force", "kN", sqrt(F1**2 + F2**2))]


@problem("shafts", "easy")
def torsion_stiffness(r):
    P, N, L, th = r.randrange(5, 101), r.randrange(150, 1501, 10), r.randrange(500, 2501, 100), r.randrange(5, 31) / 10
    T = P * 60000 / (2 * pi * N)
    d = (32 * T * 1000 * L / (pi * 80000 * math.radians(th))) ** 0.25
    q = (f"A solid steel shaft (G = 80 GPa) transmits {P} kW at {N} rpm. The twist over a length of {L} mm must not exceed "
         f"{th} degrees. Find the torque and the minimum diameter based on torsional rigidity.")
    return q, [A("T", "torque", "N.m", T), A("d", "diameter", "mm", d)]


@problem("keys_couplings", "medium")
def muff_coupling(r):
    P, N, tau = r.randrange(10, 101), r.randrange(200, 1001, 10), r.choice([35, 40, 45, 50])
    d = (16 * P * 60000 / (2 * pi * N) * 1000 / (pi * tau)) ** (1 / 3)
    ds = 5 * math.ceil(d / 5)
    D = 2 * ds + 13
    T = P * 60000 / (2 * pi * N) * 1000
    q = (f"A muff coupling connects shafts transmitting {P} kW at {N} rpm; allowable shaft shear stress {tau} MPa. Find the "
         "minimum shaft diameter; then round it up to the next multiple of 5 mm, take sleeve outer diameter D = 2d + 13 "
         "mm, and find the shear stress in the hollow sleeve.")
    return q, [A("d_min", "minimum shaft diameter", "mm", d),
               A("tau_s", "sleeve shear stress", "MPa", 16 * T / (pi * D**3 * (1 - (ds / D) ** 4)))]


@problem("springs", "hard")
def spring_design_load(r):
    d, C, tau = r.randrange(3, 13), r.randrange(4, 11), r.randrange(300, 701, 10)
    defl = r.randrange(10, 61)
    K = (4 * C - 1) / (4 * C - 4) + 0.615 / C
    F = tau * pi * d**2 / (8 * K * C)
    n = defl * 81370 * d / (8 * F * C**3)
    q = (f"A helical spring of wire diameter {d} mm and spring index {C} may reach a shear stress of {tau} MPa (Wahl factor), "
         f"at which its deflection is to be {defl} mm. G = 81370 MPa. Find the maximum load and the required number of "
         "active coils (do not round).")
    return q, [A("F", "load", "N", F), A("n", "active coils", "-", n)]


@problem("springs", "medium")
def concentric_springs(r):
    k1, k2, F, gap = r.randrange(20, 101), r.randrange(10, 81), r.randrange(1000, 8001, 100), r.randrange(2, 9)
    if F <= k1 * gap:
        F = k1 * gap + r.randrange(200, 3001, 100)
    x = (F - k1 * gap) / (k1 + k2)
    q = (f"An outer spring ({k1} N/mm) is {gap} mm longer in free length than a concentric inner spring ({k2} N/mm). A "
         f"compressive load of {F} N is applied to the pair. Find the load carried by each spring.")
    return q, [A("F_o", "outer spring load", "N", k1 * (x + gap)), A("F_i", "inner spring load", "N", k2 * x)]


@problem("clutches", "medium")
def cone_clutch(r):
    Do, Di, al = r.randrange(200, 401, 10), r.randrange(100, 191, 10), r.choice([8, 10, 12.5, 15])
    mu, T = r.randrange(15, 36) / 100, r.randrange(50, 601, 10)
    rm = (Do + Di) / 4
    F = T * 1000 * math.sin(math.radians(al)) / (mu * rm)
    q = (f"A cone clutch has friction diameters {Do} mm and {Di} mm, semi-cone angle {al} degrees and friction coefficient "
         f"{mu}. Using uniform wear theory, find the axial force needed to transmit {T} N.m.")
    return q, [A("F", "axial force", "N", F)]


@problem("clutches", "medium")
def multiplate_clutch(r):
    Ro, Ri = r.randrange(80, 161, 5), r.randrange(40, 76, 5)
    n, mu, pmax = r.randrange(3, 13), r.randrange(6, 16) / 100, r.randrange(2, 13) / 10
    N = r.randrange(500, 2001, 50)
    F = 2 * pi * pmax * Ri * (Ro - Ri)
    T = n * mu * F * (Ro + Ri) / 2 / 1000
    q = (f"A wet multi-plate clutch has {n} pairs of contact surfaces, outer radius {Ro} mm, inner radius {Ri} mm, friction "
         f"coefficient {mu} and maximum lining pressure {pmax} MPa. Under uniform wear, find the axial force and the "
         f"power transmitted at {N} rpm.")
    return q, [A("F", "axial force", "kN", F / 1000), A("P", "power", "kW", T * 2 * pi * N / 60000)]


@problem("brakes", "medium")
def block_brake(r):
    R, mu, a, L, c, F = (r.randrange(100, 251, 10), r.randrange(20, 46) / 100, r.randrange(150, 351, 10),
                         r.randrange(500, 901, 10), r.randrange(20, 81, 5), r.randrange(100, 601, 10))
    N = F * L / (a - mu * c)
    q = (f"A short-shoe block brake on a drum of radius {R} mm has a lever pivoted at O. The actuating force {F} N acts {L} "
         f"mm from O; the normal reaction acts {a} mm from O; the friction force has a moment arm of {c} mm about O in "
         f"the self-energising sense. Friction coefficient {mu}. Find the normal force and braking torque.")
    return q, [A("N", "normal force", "N", N), A("T", "braking torque", "N.m", mu * N * R / 1000)]


@problem("belt_drives", "medium")
def vbelt(r):
    mu, deg, ang = r.randrange(20, 36) / 100, r.randrange(150, 201), r.choice([34, 36, 38, 40])
    T1, v, z = r.randrange(400, 1201, 20), r.randrange(8, 26), r.randrange(1, 6)
    ratio = math.exp(mu * math.radians(deg) / math.sin(math.radians(ang / 2)))
    q = (f"A V-belt drive with {z} belt(s), groove angle {ang} degrees, wrap angle {deg} degrees and friction coefficient "
         f"{mu} runs at {v} m/s with tight side tension {T1} N per belt. Neglect centrifugal tension. Find the tension "
         "ratio and total power.")
    return q, [A("ratio", "tension ratio", "-", ratio), A("P", "power", "kW", z * T1 * (1 - 1 / ratio) * v / 1000)]


@problem("belt_drives", "medium")
def belt_length(r):
    d, D, C = r.randrange(100, 301, 10), r.randrange(320, 801, 10), r.randrange(900, 2501, 50)
    L = 2 * C + pi * (D + d) / 2 + (D - d) ** 2 / (4 * C)
    wrap = 180 - 2 * math.degrees(math.asin((D - d) / (2 * C)))
    q = (f"An open belt drive has pulleys of {d} mm and {D} mm diameter at a centre distance of {C} mm. Find the belt length "
         "(standard approximate formula) and the wrap angle on the smaller pulley.")
    return q, [A("L", "belt length", "mm", L), A("alpha", "wrap angle", "deg", wrap)]


@problem("rolling_bearings", "medium")
def variable_load(r):
    F1, F2, F3 = r.randrange(2, 13), r.randrange(2, 13), r.randrange(2, 13)
    a, b = r.choice([20, 30, 40]), r.choice([20, 30, 40])
    c, C = 100 - a - b, r.randrange(30, 91)
    Fe = ((a * F1**3 + b * F2**3 + c * F3**3) / 100) ** (1 / 3)
    q = (f"A ball bearing with C = {C} kN carries {F1} kN for {a}% of revolutions, {F2} kN for {b}% and {F3} kN for the rest. "
         "Find the equivalent load and L10 life.")
    return q, [A("F_e", "equivalent load", "kN", Fe), A("L10", "life", "million rev", (C / Fe) ** 3)]


@problem("rolling_bearings", "medium")
def roller_selection(r):
    P, N, h = r.randrange(2, 31), r.randrange(300, 2001, 20), r.randrange(5000, 30001, 1000)
    q = (f"A cylindrical roller bearing must achieve an L10 life of {h} hours at {N} rpm under a radial load of {P} kN. Find "
         "the required dynamic load rating.")
    return q, [A("C", "dynamic load rating", "kN", P * (60 * N * h / 1e6) ** 0.3)]


@problem("sliding_bearings", "medium")
def bearing_heat(r):
    d, l, W = r.randrange(40, 151, 5), r.randrange(40, 151, 5), r.randrange(2, 41)
    N, f = r.randrange(500, 3001, 50), r.randrange(2, 16) / 1000
    q = (f"A journal bearing of diameter {d} mm and length {l} mm supports {W} kN at {N} rpm with coefficient of friction "
         f"{f}. Find the bearing pressure and the heat generated per second.")
    return q, [A("p", "bearing pressure", "MPa", W * 1000 / (l * d)), A("H", "heat generation", "W", f * W * 1000 * pi * d * N / 60000)]


@problem("spur_gears", "hard")
def gear_wear(r):
    m, zp, zg, b = r.randrange(3, 9), r.randrange(18, 31), r.randrange(40, 101), r.randrange(30, 91, 5)
    bhn = r.randrange(250, 451, 10)
    Q = 2 * zg / (zg + zp)
    K = 0.16 * (bhn / 100) ** 2
    q = (f"A steel spur pair has module {m} mm, {zp} pinion teeth, {zg} gear teeth, face width {b} mm and surface hardness "
         f"{bhn} BHN. Using Buckingham's wear equation Sw = b*Q*dp*K with K = 0.16*(BHN/100)^2 (N/mm^2) and Q = "
         "2zg/(zg+zp), find the ratio factor and wear strength.")
    return q, [A("Q", "ratio factor", "-", Q), A("S_w", "wear strength", "N", b * Q * m * zp * K)]


@problem("worm_gears", "medium")
def worm_geometry(r):
    z1, z2, qf, m, N = r.choice([1, 2, 3, 4]), r.randrange(25, 71), r.randrange(8, 17), r.randrange(3, 13), r.randrange(500, 1501, 20)
    q = (f"A worm drive is designated {z1}/{z2}/{qf}/{m} (worm starts / wheel teeth / diametral quotient / module in mm). "
         f"The worm turns at {N} rpm. Find the centre distance and wheel speed.")
    return q, [A("a", "centre distance", "mm", m * (qf + z2) / 2), A("N2", "wheel speed", "rpm", N * z1 / z2)]


@problem("flywheel", "medium")
def flywheel_punch(r):
    d, t, tau = r.randrange(10, 41), r.randrange(4, 17), r.randrange(250, 401, 10)
    N, drop, frac = r.randrange(150, 401, 10), r.randrange(5, 21), r.choice([0.75, 0.8, 0.85, 0.9])
    E = 0.5 * pi * d * t * tau * t / 1000
    w1 = 2 * pi * N / 60
    w2 = w1 * (1 - drop / 100)
    q = (f"A press punches a {d} mm hole in a {t} mm plate with ultimate shear strength {tau} MPa. Punching energy is half "
         f"of (maximum force x thickness). The flywheel supplies {frac:.0%} of this energy while its speed falls from "
         f"{N} rpm by {drop}%. Find the punching energy and flywheel moment of inertia.")
    return q, [A("E", "punching energy", "J", E), A("I", "moment of inertia", "kg.m^2", 2 * frac * E / (w1**2 - w2**2))]


@problem("pressure_vessels", "medium")
def press_fit(r):
    d, D, delta, L, mu = r.randrange(30, 101, 5), r.randrange(130, 251, 10), r.randrange(20, 81), r.randrange(40, 121, 5), r.randrange(8, 21) / 100
    E = 207000
    p = E * (delta / 1000) / (2 * d**3) * (d**2) * (D**2 - d**2) / D**2
    q = (f"A steel hub of outer diameter {D} mm is press fitted on a solid steel shaft of diameter {d} mm with diametral "
         f"interference {delta} um over length {L} mm. E = 207 GPa, friction coefficient {mu}. Find the contact pressure "
         "and the torque capacity.")
    return q, [A("p", "contact pressure", "MPa", p), A("T", "torque capacity", "N.m", mu * p * pi * d * L * d / 2 / 1000)]


@problem("statistics", "easy")
def tolerance_stack(r):
    s1, s2, s3 = (r.randrange(5, 101) / 1000 for _ in range(3))
    m1, m2, m3 = (r.randrange(10, 201) for _ in range(3))
    q = (f"Three independent normally distributed lengths are stacked end to end: means {m1}, {m2}, {m3} mm and standard "
         f"deviations {s1}, {s2}, {s3} mm. Find the mean and standard deviation of the assembly length.")
    return q, [A("mu", "mean", "mm", m1 + m2 + m3), A("sigma", "standard deviation", "mm", sqrt(s1**2 + s2**2 + s3**2))]
