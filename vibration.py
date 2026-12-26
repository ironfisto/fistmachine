"""Original mechanical-vibration problems. SI units; data stated in each question."""
import math

from problems import A, problem

pi, sqrt, exp, log = math.pi, math.sqrt, math.exp, math.log
G9 = 9.81


def vib(topic, difficulty):
    return problem("vib_" + topic, difficulty, subject="vibration")


def spring_mass(r):
    return r.randrange(5, 101), r.randrange(2000, 50001, 500)  # m [kg], k [N/m]


# ---------- free undamped ----------

@vib("free", "easy")
def natural_frequency(r):
    m, k = spring_mass(r)
    w = sqrt(k / m)
    q = f"A mass of {m} kg hangs on a spring of stiffness {k} N/m. Find the undamped natural frequency and period."
    return q, [A("f_n", "natural frequency", "Hz", w / (2 * pi)), A("T", "period", "s", 2 * pi / w)]


@vib("free", "easy")
def static_deflection(r):
    d = r.randrange(5, 801) / 10
    q = (f"A machine settles {d} mm on its elastic supports under its own weight. Taking g = 9.81 m/s^2, estimate "
         "the natural frequency of vertical vibration.")
    return q, [A("f_n", "natural frequency", "Hz", sqrt(G9 / (d / 1000)) / (2 * pi))]


@vib("free", "easy")
def springs_combination(r):
    k1, k2, k3 = (r.randrange(2, 41) * 1000 for _ in range(3))
    m = r.randrange(5, 61)
    keq = 1 / (1 / (k1 + k2) + 1 / k3)
    q = (f"Springs of stiffness {k1} N/m and {k2} N/m are in parallel; this pair is in series with a spring of "
         f"{k3} N/m, which carries a mass of {m} kg. Find the equivalent stiffness and natural circular frequency.")
    return q, [A("k_eq", "equivalent stiffness", "N/m", keq), A("w_n", "natural frequency", "rad/s", sqrt(keq / m))]


@vib("free", "easy")
def initial_conditions(r):
    m, k = spring_mass(r)
    x0, v0 = r.randrange(5, 41), r.randrange(50, 801, 10)
    w = sqrt(k / m)
    X = sqrt(x0**2 + (v0 / w) ** 2)
    q = (f"An undamped spring-mass system (m = {m} kg, k = {k} N/m) is given an initial displacement of {x0} mm and "
         f"initial velocity of {v0} mm/s in the same direction. Find the amplitude, maximum velocity and maximum "
         "acceleration.")
    return q, [A("X", "amplitude", "mm", X), A("v_max", "maximum velocity", "mm/s", w * X),
               A("a_max", "maximum acceleration", "m/s^2", w**2 * X / 1000)]


@vib("free", "medium")
def cantilever_mass(r):
    L, b, t, m = r.randrange(300, 901, 25), r.choice([30, 40, 50, 60]), r.randrange(5, 13), r.randrange(2, 31)
    E = 200000
    k = 3 * E * (b * t**3 / 12) / L**3 * 1000
    q = (f"A mass of {m} kg is fixed at the free end of a steel cantilever of length {L} mm and rectangular section "
         f"{b} mm wide x {t} mm thick (bending in the thickness direction), E = 200 GPa. Neglect beam mass and "
         "gravity effects. Find the end stiffness and natural frequency.")
    return q, [A("k", "stiffness", "N/m", k), A("f_n", "natural frequency", "Hz", sqrt(k / m) / (2 * pi))]


@vib("free", "medium")
def spring_with_mass(r):
    m, k = spring_mass(r)
    ms = r.randrange(5, 60) / 10
    q = (f"A mass of {m} kg is supported by a spring of stiffness {k} N/m whose own mass is {ms} kg. Using the energy "
         "(Rayleigh) method with a linear velocity distribution along the spring, find the natural frequency.")
    return q, [A("f_n", "natural frequency", "Hz", sqrt(k / (m + ms / 3)) / (2 * pi))]


@vib("free", "easy")
def pendulum(r):
    L = r.randrange(20, 301) / 100
    a = r.randrange(5, 96) / 100
    d = a * L
    q = (f"A uniform slender rod of length {L} m is pivoted at a point {d:.4g} m from its centre and swings with "
         "small amplitude under gravity (g = 9.81 m/s^2). Find the natural circular frequency.")
    d = float(f"{d:.4g}")
    return q, [A("w_n", "natural frequency", "rad/s", sqrt(G9 * d / (L**2 / 12 + d**2)))]


@vib("free", "medium")
def rolling_cylinder(r):
    m, k = r.randrange(5, 81), r.randrange(1000, 30001, 500)
    q = (f"A uniform solid cylinder of mass {m} kg rolls without slipping on a horizontal plane. A spring of stiffness "
         f"{k} N/m is attached horizontally between its axle and a wall. Find the natural circular frequency.")
    return q, [A("w_n", "natural frequency", "rad/s", sqrt(2 * k / (3 * m)))]


@vib("free", "medium")
def pulley_mass(r):
    M, m, k = r.randrange(4, 41), r.randrange(2, 31), r.randrange(1000, 20001, 500)
    q = (f"A uniform disc pulley of mass {M} kg is on a fixed frictionless axle. An inextensible cord over it carries a "
         f"hanging mass of {m} kg on one side; the other side is anchored to ground through a spring of stiffness {k} "
         "N/m. The cord does not slip. Find the natural circular frequency.")
    return q, [A("w_n", "natural frequency", "rad/s", sqrt(k / (m + M / 2)))]


@vib("torsional", "medium")
def disc_on_shaft(r):
    d, L = r.randrange(15, 61), r.randrange(300, 1501, 50)
    J = r.randrange(5, 201) / 100
    G = 80000
    kt = G * pi * d**4 / 32 / L / 1000
    q = (f"A disc with mass moment of inertia {J} kg.m^2 is at the end of a steel shaft of diameter {d} mm and length "
         f"{L} mm, fixed at the other end. G = 80 GPa; neglect shaft inertia. Find the torsional stiffness and natural "
         "frequency.")
    return q, [A("k_t", "torsional stiffness", "N.m/rad", kt), A("f_n", "natural frequency", "Hz", sqrt(kt / J) / (2 * pi))]


@vib("torsional", "medium")
def two_rotor(r):
    I1, I2 = r.randrange(2, 41) / 10, r.randrange(2, 61) / 10
    d, L = r.randrange(30, 81), r.randrange(500, 2001, 100)
    kt = 80000 * pi * d**4 / 32 / L / 1000
    q = (f"Two rotors of inertia {I1} and {I2} kg.m^2 are connected by a shaft of diameter {d} mm and length {L} mm "
         "(G = 80 GPa), free to rotate in bearings. Find the torsional natural frequency and the distance of the "
         f"node from the {I1} kg.m^2 rotor.")
    return q, [A("f_n", "natural frequency", "Hz", sqrt(kt * (I1 + I2) / (I1 * I2)) / (2 * pi)),
               A("l1", "node distance", "mm", L * I2 / (I1 + I2))]


@vib("torsional", "medium")
def geared_system(r):
    I1, I2 = r.randrange(5, 51) / 10, r.randrange(2, 31) / 10
    k = r.randrange(2000, 40001, 1000)
    n = r.choice([1.5, 2, 2.5, 3, 4])
    I2e = n**2 * I2
    q = (f"Rotor A ({I1} kg.m^2) drives rotor B ({I2} kg.m^2) through a shaft of torsional stiffness {k} N.m/rad on the "
         f"A side and a rigid, massless gear pair; B turns at {n} times the speed of A. Find the torsional natural "
         "circular frequency of the free system.")
    return q, [A("w_n", "natural frequency", "rad/s", sqrt(k * (I1 + I2e) / (I1 * I2e)))]


# ---------- damped free ----------

@vib("damped", "medium")
def damped_parameters(r):
    m, k = spring_mass(r)
    z = r.randrange(5, 61) / 100
    c = round(2 * z * sqrt(k * m), 1)
    z = c / (2 * sqrt(k * m))
    wd = sqrt(k / m) * sqrt(1 - z**2)
    q = (f"A system has mass {m} kg, stiffness {k} N/m and viscous damping coefficient {c} N.s/m. Find the critical "
         "damping coefficient, damping ratio, damped natural frequency and logarithmic decrement.")
    return q, [A("c_c", "critical damping", "N.s/m", 2 * sqrt(k * m)), A("zeta", "damping ratio", "-", z),
               A("w_d", "damped frequency", "rad/s", wd), A("delta", "logarithmic decrement", "-", 2 * pi * z / sqrt(1 - z**2))]


@vib("damped", "medium")
def log_decrement(r):
    x1, n = r.randrange(80, 301) / 10, r.randrange(2, 11)
    xn = round(x1 * r.randrange(5, 70) / 100, 2)
    d = log(x1 / xn) / n
    q = (f"In a free-vibration test of a viscously damped system the peak amplitude falls from {x1} mm to {xn} mm over "
         f"{n} complete cycles. Find the logarithmic decrement and damping ratio (do not use the small-damping "
         "approximation).")
    return q, [A("delta", "logarithmic decrement", "-", d), A("zeta", "damping ratio", "-", d / sqrt(4 * pi**2 + d**2))]


@vib("damped", "hard")
def overshoot(r):
    m, k = spring_mass(r)
    z, x0 = r.randrange(5, 61) / 100, r.randrange(10, 101)
    wd = sqrt(k / m) * sqrt(1 - z**2)
    q = (f"A mass-spring-damper (m = {m} kg, k = {k} N/m, damping ratio {z}) is pulled {x0} mm from equilibrium and "
         "released from rest. Find the magnitude of the first overshoot on the opposite side and the time at which "
         "it occurs.")
    return q, [A("x1", "first overshoot", "mm", x0 * exp(-z * pi / sqrt(1 - z**2))), A("t", "time", "s", pi / wd)]


@vib("damped", "hard")
def critical_recoil(r):
    m, k = spring_mass(r)
    v0 = r.randrange(2, 101) / 10
    w = sqrt(k / m)
    q = (f"A critically damped recoil system of mass {m} kg and stiffness {k} N/m starts from equilibrium with an "
         f"initial velocity of {v0} m/s. Find the maximum displacement and the time at which it occurs.")
    return q, [A("x_max", "maximum displacement", "mm", v0 / (w * math.e) * 1000), A("t", "time", "s", 1 / w)]


@vib("damped", "hard")
def coulomb(r):
    m, k, mu = r.randrange(5, 41), r.randrange(2000, 20001, 500), r.randrange(5, 26) / 100
    x0 = r.randrange(30, 201)
    a = mu * m * G9 / k * 1000  # mm
    half, x = 0, x0
    while x > a:  # motion restarts only if spring force exceeds friction
        x -= 2 * a
        half += 1
    q = (f"A mass of {m} kg on a horizontal surface (static and kinetic friction coefficient {mu}) is attached to a "
         f"spring of {k} N/m, displaced {x0} mm and released. g = 9.81 m/s^2. Find the loss of amplitude per cycle and "
         "the number of half-cycles completed before the mass stops.")
    ans = [A("dX", "amplitude loss per cycle", "mm", 4 * a), A("n", "number of half-cycles", "-", half)]
    return q, ans


# ---------- forced ----------

def forced_case(r):
    m, k = spring_mass(r)
    z = r.randrange(5, 51) / 100
    ratio = r.choice([r.randrange(30, 91), r.randrange(110, 301)]) / 100
    wn = sqrt(k / m)
    return m, k, z, round(ratio * wn, 2), wn


@vib("forced", "medium")
def harmonic_force(r):
    m, k, z, w, wn = forced_case(r)
    F = r.randrange(20, 501, 10)
    s = w / wn
    X = F / k / sqrt((1 - s**2) ** 2 + (2 * z * s) ** 2)
    phi = math.degrees(math.atan2(2 * z * s, 1 - s**2))
    q = (f"A system with m = {m} kg, k = {k} N/m and damping ratio {z} is driven by a force {F} sin({w} t) N. Find the "
         "steady-state amplitude and the phase lag (0 to 180 degrees).")
    return q, [A("X", "amplitude", "mm", X * 1000), A("phi", "phase lag", "deg", phi)]


@vib("forced", "medium")
def resonance_peak(r):
    m, k = spring_mass(r)
    z, F = r.randrange(5, 61) / 100, r.randrange(20, 501, 10)
    q = (f"A system (m = {m} kg, k = {k} N/m, damping ratio {z}) is excited by a harmonic force of constant amplitude "
         f"{F} N and variable frequency. Find the circular frequency of maximum displacement amplitude and that "
         "maximum amplitude.")
    return q, [A("w_p", "peak frequency", "rad/s", sqrt(k / m * (1 - 2 * z**2))),
               A("X_max", "maximum amplitude", "mm", F / k / (2 * z * sqrt(1 - z**2)) * 1000)]


@vib("forced", "easy")
def half_power(r):
    fn = r.randrange(100, 2001) / 10
    bw = round(fn * r.randrange(2, 16) / 100, 2)
    f1, f2 = round(fn - bw / 2, 2), round(fn + bw / 2, 2)
    q = (f"A lightly damped structure has a resonance at {fn} Hz with half-power points at {f1} Hz and {f2} Hz. Estimate "
         "the damping ratio and quality factor using the half-power bandwidth method.")
    return q, [A("zeta", "damping ratio", "-", (f2 - f1) / (2 * fn)), A("Q", "quality factor", "-", fn / (f2 - f1))]


@vib("forced", "hard")
def unbalance(r):
    M, me = r.randrange(40, 301, 5), r.randrange(5, 101) / 100
    k, z = r.randrange(50, 801, 10) * 1000, r.randrange(5, 41) / 100
    N = r.randrange(300, 3001, 30)
    wn, w = sqrt(k / M), 2 * pi * N / 60
    s = w / wn
    X = me / M * s**2 / sqrt((1 - s**2) ** 2 + (2 * z * s) ** 2)
    q = (f"A machine of total mass {M} kg on mounts of total stiffness {k} N/m and damping ratio {z} runs at {N} rpm with "
         f"a rotating unbalance m*e = {me} kg.m. Find the frequency ratio and steady-state amplitude.")
    return q, [A("r", "frequency ratio", "-", s), A("X", "amplitude", "mm", X * 1000)]


@vib("isolation", "hard")
def transmissibility(r):
    m, k, z, w, wn = forced_case(r)
    F = r.randrange(50, 1001, 10)
    s = w / wn
    TR = sqrt((1 + (2 * z * s) ** 2) / ((1 - s**2) ** 2 + (2 * z * s) ** 2))
    q = (f"A machine of mass {m} kg on an isolator (k = {k} N/m, damping ratio {z}) generates a harmonic force of "
         f"amplitude {F} N at {w} rad/s. Find the force transmissibility and the amplitude of force transmitted to "
         "the foundation.")
    return q, [A("TR", "transmissibility", "-", TR), A("F_T", "transmitted force", "N", TR * F)]


@vib("isolation", "medium")
def isolator_design(r):
    m, N, iso = r.randrange(20, 501, 5), r.randrange(600, 3601, 60), r.randrange(60, 96)
    w = 2 * pi * N / 60
    TR = 1 - iso / 100
    wn = w / sqrt(1 + 1 / TR)
    q = (f"A machine of mass {m} kg running at {N} rpm needs {iso}% force isolation on undamped mounts. Find the maximum "
         "total mount stiffness and the corresponding static deflection (g = 9.81 m/s^2).")
    return q, [A("k", "stiffness", "N/m", m * wn**2), A("delta", "static deflection", "mm", G9 / wn**2 * 1000)]


@vib("isolation", "hard")
def base_excitation(r):
    m, k, z, w, wn = forced_case(r)
    Y = r.randrange(1, 31)
    s = w / wn
    den = sqrt((1 - s**2) ** 2 + (2 * z * s) ** 2)
    q = (f"A mass of {m} kg is mounted on a base through a spring {k} N/m and damper of ratio {z}. The base moves as "
         f"{Y} sin({w} t) mm. Find the amplitude of absolute motion of the mass and of motion relative to the base.")
    return q, [A("X", "absolute amplitude", "mm", Y * sqrt(1 + (2 * z * s) ** 2) / den),
               A("Z", "relative amplitude", "mm", Y * s**2 / den)]


@vib("isolation", "hard")
def road_profile(r):
    m, k = r.randrange(800, 2001, 50), r.randrange(200, 801, 10) * 100
    z, lam, v, Y = r.randrange(10, 61) / 100, r.randrange(4, 21), r.randrange(20, 121, 5), r.randrange(10, 81, 5)
    w, wn = 2 * pi * (v / 3.6) / lam, sqrt(k / m)
    s = w / wn
    X = Y * sqrt((1 + (2 * z * s) ** 2) / ((1 - s**2) ** 2 + (2 * z * s) ** 2))
    q = (f"A vehicle modelled as a single degree of freedom (m = {m} kg, k = {k} N/m, damping ratio {z}) travels at {v} "
         f"km/h over a sinusoidal road of amplitude {Y} mm and wavelength {lam} m. Find the excitation frequency and "
         "the amplitude of the vehicle body.")
    return q, [A("f", "excitation frequency", "Hz", w / (2 * pi)), A("X", "body amplitude", "mm", X)]


@vib("instruments", "medium")
def seismic_instrument(r):
    fn, f = r.randrange(10, 101) / 10, r.randrange(120, 1001) / 10
    z, Y = r.randrange(10, 71) / 100, r.randrange(1, 51) / 10
    s = f / fn
    Z = Y * s**2 / sqrt((1 - s**2) ** 2 + (2 * z * s) ** 2)
    q = (f"A seismic instrument with natural frequency {fn} Hz and damping ratio {z} is mounted on a body vibrating at "
         f"{f} Hz with amplitude {Y} mm. Find the recorded relative amplitude and its percentage error as a "
         "vibrometer, 100*(Z - Y)/Y in absolute value.")
    return q, [A("Z", "recorded amplitude", "mm", Z), A("err", "absolute error", "%", abs(Z - Y) / Y * 100)]


@vib("transient", "medium")
def step_response(r):
    m, k = spring_mass(r)
    z, F = r.randrange(5, 71) / 100, r.randrange(50, 1001, 10)
    wd = sqrt(k / m) * sqrt(1 - z**2)
    q = (f"A system at rest (m = {m} kg, k = {k} N/m, damping ratio {z}) has a constant force of {F} N suddenly applied. "
         "Find the peak displacement and the time of the peak.")
    return q, [A("x_peak", "peak displacement", "mm", F / k * (1 + exp(-z * pi / sqrt(1 - z**2))) * 1000),
               A("t_p", "peak time", "s", pi / wd)]


@vib("transient", "hard")
def impulse(r):
    m, k = spring_mass(r)
    z, I = r.randrange(5, 61) / 100, r.randrange(5, 201) / 10
    wn = sqrt(k / m)
    wd = wn * sqrt(1 - z**2)
    tp = math.atan2(sqrt(1 - z**2), z) / wd
    xm = I / (m * wd) * exp(-z * wn * tp) * sin_(wd * tp)
    q = (f"A system at rest (m = {m} kg, k = {k} N/m, damping ratio {z}) is struck by an impulse of {I} N.s. Find the "
         "maximum displacement and the time at which it occurs.")
    return q, [A("x_max", "maximum displacement", "mm", xm * 1000), A("t", "time", "s", tp)]


sin_ = math.sin


# ---------- whirling, approximate and multi-DOF ----------

@vib("critical_speed", "medium")
def critical_speed(r):
    d, L, m = r.randrange(15, 61), r.randrange(300, 1201, 50), r.randrange(5, 81)
    k = 48 * 200000 * pi * d**4 / 64 / L**3 * 1000
    w = sqrt(k / m)
    q = (f"A disc of mass {m} kg is at midspan of a shaft of diameter {d} mm on simple supports {L} mm apart, E = 200 GPa. "
         "Neglect shaft mass. Find the critical speed.")
    return q, [A("N_c", "critical speed", "rpm", w * 60 / (2 * pi))]


@vib("critical_speed", "hard")
def whirl_amplitude(r):
    Nc, e = r.randrange(600, 3001, 50), r.randrange(2, 51) / 100
    N = round(Nc * r.choice([r.randrange(40, 86), r.randrange(120, 251)]) / 100)
    s = N / Nc
    q = (f"A rotor with critical speed {Nc} rpm and mass-centre eccentricity {e} mm runs at {N} rpm with negligible "
         "damping. Find the magnitude of the shaft whirl deflection.")
    return q, [A("y", "deflection", "mm", abs(e * s**2 / (1 - s**2)))]


@vib("approximate", "medium")
def dunkerley(r):
    f1, f2, f3 = r.randrange(200, 901, 5) / 10, r.randrange(300, 1501, 5) / 10, r.randrange(400, 2001, 5) / 10
    f = 1 / sqrt(1 / f1**2 + 1 / f2**2 + 1 / f3**2)
    q = (f"A shaft carries two discs. With only the first disc (massless shaft) its natural frequency is {f1} Hz; with only "
         f"the second it is {f2} Hz; the bare shaft alone has {f3} Hz. Estimate the fundamental frequency of the "
         "complete system by Dunkerley's method.")
    return q, [A("f", "fundamental frequency", "Hz", f)]


@vib("approximate", "medium")
def rayleigh(r):
    m1, m2, m3 = (r.randrange(10, 101, 5) for _ in range(3))
    y1, y2, y3 = (r.randrange(10, 201) / 100 for _ in range(3))
    s1 = m1 * y1 + m2 * y2 + m3 * y3
    s2 = m1 * y1**2 + m2 * y2**2 + m3 * y3**2
    q = (f"A shaft carries masses of {m1}, {m2} and {m3} kg whose static deflections under gravity are {y1}, {y2} and {y3} "
         "mm respectively. Using Rayleigh's method (g = 9.81 m/s^2), find the fundamental natural circular frequency.")
    return q, [A("w", "natural frequency", "rad/s", sqrt(G9 * s1 / (s2 / 1000)))]


def two_dof_roots(m1, m2, k1, k2, k3=0):
    a, b, c = m1 * m2, -(m1 * (k2 + k3) + m2 * (k1 + k2)), (k1 + k2) * (k2 + k3) - k2**2
    d = sqrt(b * b - 4 * a * c)
    return sqrt((-b - d) / (2 * a)), sqrt((-b + d) / (2 * a))


@vib("two_dof", "hard")
def two_dof_chain(r):
    m1, m2 = r.randrange(2, 31), r.randrange(2, 31)
    k1, k2 = r.randrange(2, 41) * 500, r.randrange(2, 41) * 500
    w1, w2 = two_dof_roots(m1, m2, k1, k2)
    q = (f"A two-degree-of-freedom chain: ground - spring k1 = {k1} N/m - mass m1 = {m1} kg - spring k2 = {k2} N/m - mass "
         f"m2 = {m2} kg (m2 end free). Find both natural circular frequencies and the amplitude ratio X2/X1 in the "
         "first mode.")
    return q, [A("w1", "first frequency", "rad/s", w1), A("w2", "second frequency", "rad/s", w2),
               A("ratio", "X2/X1 in mode 1", "-", k2 / (k2 - m2 * w1**2))]


@vib("two_dof", "hard")
def two_dof_three_springs(r):
    m1, m2 = r.randrange(2, 31), r.randrange(2, 31)
    k1, k2, k3 = (r.randrange(2, 31) * 500 for _ in range(3))
    w1, w2 = two_dof_roots(m1, m2, k1, k2, k3)
    q = (f"Two masses m1 = {m1} kg and m2 = {m2} kg are arranged as wall - k1 - m1 - k2 - m2 - k3 - wall, with k1 = {k1}, "
         f"k2 = {k2}, k3 = {k3} N/m. Find the two natural circular frequencies.")
    return q, [A("w1", "first frequency", "rad/s", w1), A("w2", "second frequency", "rad/s", w2)]


@vib("absorber", "hard")
def absorber(r):
    M, F, f = r.randrange(20, 301, 5), r.randrange(50, 1001, 10), r.randrange(100, 601, 5) / 10
    allow = r.randrange(1, 11)
    w = 2 * pi * f
    k2 = F / (allow / 1000)
    m2 = k2 / w**2
    q = (f"A machine of mass {M} kg has a large resonant response at its operating frequency {f} Hz under a force of {F} "
         f"N. Design an undamped tuned vibration absorber so that the machine amplitude is zero and the absorber "
         f"amplitude does not exceed {allow} mm. Find the absorber stiffness, mass and mass ratio.")
    return q, [A("k2", "absorber stiffness", "N/m", k2), A("m2", "absorber mass", "kg", m2), A("mu", "mass ratio", "-", m2 / M)]


# ---------- continuous systems ----------

@vib("continuous", "easy")
def string(r):
    L, T, rho, n = r.randrange(5, 51) / 10, r.randrange(50, 2001, 10), r.randrange(2, 101) / 1000, r.randrange(1, 6)
    q = (f"A taut string of length {L} m, mass per unit length {rho} kg/m and tension {T} N is fixed at both ends. Find the "
         f"natural frequency of mode {n}.")
    return q, [A("f", "frequency", "Hz", n / (2 * L) * sqrt(T / rho))]


@vib("continuous", "medium")
def bar_longitudinal(r):
    L, n = r.randrange(5, 101) / 10, r.randrange(1, 6)
    E, rho = r.choice([(200, 7850), (70, 2700), (110, 8900), (116, 4500), (100, 7200)])
    bc = r.choice(["fixed-free", "fixed-fixed"])
    c = sqrt(E * 1e9 / rho)
    f = (2 * n - 1) * c / (4 * L) if bc == "fixed-free" else n * c / (2 * L)
    q = (f"A uniform bar of length {L} m (E = {E} GPa, density {rho} kg/m^3) is {bc}. Find the frequency of longitudinal "
         f"vibration mode {n}.")
    return q, [A("f", "frequency", "Hz", f)]


@vib("continuous", "hard")
def beam_bending(r):
    L, d, n = r.randrange(50, 301, 5) / 100, r.randrange(10, 101), r.randrange(1, 4)
    case = r.choice(["simply supported", "cantilever"])
    bl = n * pi if case == "simply supported" else [1.875104, 4.694091, 7.854757][n - 1]
    EI = 200e9 * pi * (d / 1000) ** 4 / 64
    m = 7850 * pi * (d / 1000) ** 2 / 4
    q = (f"A {case} uniform solid circular steel beam has length {L} m and diameter {d} mm (E = 200 GPa, density 7850 "
         f"kg/m^3). Using Euler-Bernoulli theory, find the frequency of bending mode {n}.")
    return q, [A("f", "frequency", "Hz", bl**2 / (2 * pi) * sqrt(EI / (m * L**4)))]


@vib("balancing", "medium")
def static_balance(r):
    masses = [(r.randrange(1, 21), r.randrange(50, 301, 10), r.randrange(0, 360, 5)) for _ in range(3)]
    x = sum(m * rr * math.cos(math.radians(a)) for m, rr, a in masses)
    y = sum(m * rr * math.sin(math.radians(a)) for m, rr, a in masses)
    R = r.randrange(100, 301, 10)
    text = "; ".join(f"{m} kg at radius {rr} mm and angle {a} deg" for m, rr, a in masses)
    q = (f"Three masses rotate in one plane: {text}. Find the single balancing mass required at radius {R} mm and its "
         "angular position (0 to 360 degrees, same reference).")
    return q, [A("m_b", "balancing mass", "kg", sqrt(x * x + y * y) / R),
               A("theta", "angular position", "deg", math.degrees(math.atan2(-y, -x)) % 360)]
