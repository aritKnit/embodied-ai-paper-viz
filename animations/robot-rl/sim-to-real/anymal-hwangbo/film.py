"""ANYmal: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/anymal-hwangbo.md
Build:   python tools/build_film.py anymal-hwangbo -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "anymal-hwangbo"


class S01(F):
    section, heading = 1, "The robot that can't take a step"

    def blocks(self):
        return [box(n, (x, -.2), 3.4, 1.4, c, 38) for n, x, c in (("bodies", -4.2, GREEN), ("contacts", 0, YELLOW), ("motors", 4.2, RED))]

    def construct(self):
        t = ValueTracker(0)
        g = Line([-6, -1.3, 0], [6, -1.3, 0], color=DIM, stroke_width=4)
        with self.beat(0):
            q = always_redraw(lambda: quad((-3 + t.get_value(), 0), 5 * t.get_value(), 1.6))
            self.show(g, quad((0, .1), 0, 1.6))
            self.cue("Twelve joints", FadeIn(tx("12 joints: motor, gearbox, spring", 38, YELLOW, (0, -2.2))))
        with self.beat(1):
            self.wipe(keep=(g,))
            self.show(q, tx("in simulation", 34, BLUE, (0, 2.2)))
            self.play(t.animate.set_value(3), run_time=2, rate_func=linear)
            self.cue("You copy it", FadeOut(q), FadeIn(tx("on the robot", 34, RED, (0, 1.6))))
            r = quad((0, 0), 1, 1.6)
            self.add(r)
            self.until("a single step before")
            self.play(r.animate.rotate(-.35, about_point=[1, -1.3, 0]).shift(DOWN * .1), run_time=.7)
            self.play(Flash([1.3, -1.3, 0], color=RED), run_time=.4)
        with self.beat(2):
            self.wipe()
            B = self.blocks()
            for b, ph, n, c in zip(B, ("The body:", "The ground contacts", "And the motors"), (r"CAD files, $\pm20\%$", "decent solvers", "``instant and exact''"), (GREEN, YELLOW, RED)):
                b[0].set_stroke(DIM)
                self.cue(ph, FadeIn(b, tx(n, 32, DIM, (b.get_x(), -1.4))))
        with self.beat(3):
            self.cue("The bodies were good", *[b[0].animate.set_stroke(c, 6) for b, c in zip(B[:2], (GREEN, YELLOW))])
            self.cue("The motors were", B[2][0].animate.set_stroke(RED, 9), Circumscribe(B[2], color=RED))


class S02(F):
    section, heading = 2, "Between the command and the torque"

    def construct(self):
        N = ["joint target", "desired torque", "desired current", "motor", "gearbox", "spring"]
        P = [(-4.4, 1.6), (0, 1.6), (4.4, 1.6), (4.4, -.6), (0, -.6), (-4.4, -.6)]
        B = [box(n, p, 3, 1, c, 34) for n, p, c in zip(N, P, (YELLOW, DIM, DIM, BLUE, BLUE, BLUE))]
        with self.beat(0):
            for i, ph in enumerate(("The policy asks", "a desired torque", "a desired current", "The motor accelerates", "The gearbox adds", "The spring compresses")):
                self.cue(ph, FadeIn(B[i], *([arrow(B[i - 1], B[i])] if i else [])), t=.4)
        with self.beat(1):
            self.cue("Each stage has", *[FadeIn(tx(t, 26, RED).next_to(b, UP, buff=.12).shift(RIGHT * (.9 if b is B[3] else 0))) for b, t in zip(B[1:], ("delay", "limits", "friction", "friction", "delay"))])
        with self.beat(2):
            self.cue("A detailed model", FadeIn(tx("equations, tuned for over a week: still falls on step one", 36, RED, (0, -2.3))))
        with self.beat(3):
            self.wipe()
            bb = Rectangle(width=4, height=2.4, color=YELLOW, fill_color=PANEL, fill_opacity=1, stroke_width=5).move_to([0, .2, 0])
            self.show(bb, tx("?", 100, YELLOW, (0, .2)))
            self.cue("what comes out", FadeIn(tx("target and\\\\joint state", 36, at=(-4.8, .2)), Arrow([-3.4, .2, 0], [-2.1, .2, 0], buff=0, color=DIM), Arrow([2.1, .2, 0], [3.4, .2, 0], buff=0, color=DIM), tx("torque", 36, GREEN, (4.5, .2))))


class S03(F):
    section, heading = 3, "Four minutes of wiggling"

    def construct(self):
        t = ValueTracker(0)
        with self.beat(0):
            foot = lambda s: (-3.6 + 1.5 * np.cos(2 * s) * (.6 + .4 * np.sin(.7 * s)), -.6 + .5 * np.sin(3 * s))

            def leg():
                h, f = np.array([-3.6, 1.6]), np.array(foot(t.get_value()))
                d = f - h
                D = np.linalg.norm(d)
                a, b = np.arctan2(d[1], d[0]), np.arccos(min(1, D / 3.2))
                k = h + 1.6 * np.array([np.cos(a - b), np.sin(a - b)])
                return VGroup(limb(h, k, INK, 14), limb(k, f, INK, 11), Dot([*h, 0], color=BLUE, radius=.14), Dot([*k, 0], color=BLUE, radius=.12), Dot([*f, 0], color=YELLOW, radius=.12))
            self.show(RoundedRectangle(width=3.4, height=.8, corner_radius=.15, color=INK, fill_color=PANEL, fill_opacity=1).move_to([-3.6, 2, 0]), always_redraw(leg))
            self.add(TracedPath(lambda: np.array([*foot(t.get_value()), 0]), stroke_color=YELLOW, stroke_width=2, stroke_opacity=.6))
            self.until("let the feet draw")
            self.play(t.animate.set_value(7), run_time=6, rate_func=linear)
            self.cue("Four hundred samples", FadeIn(tx(r"400 Hz $\times$ 12 joints", 40, BLUE, (3.3, 1.2))))
            self.cue("more than a million", FadeIn(tx("under 4 minutes:\\\\over 1M samples", 42, GREEN, (3.3, -.4))))
        with self.beat(1):
            self.wipe()
            n = box(r"3 layers\\of 32", (0, .3), 2.8, 1.8, YELLOW, 38)
            self.cue("three layers of", FadeIn(n))
            I = tx("angle error, joint speed:", 34, at=(-4.8, 1.4))
            self.cue("The difference between", FadeIn(I))
            for i, (s, ph) in enumerate((("now", "Now, one"), ("0.01 s ago", "one hundredth"), ("0.02 s ago", "two hundredths"))):
                self.cue(ph, FadeIn(tx(s, 36, BLUE, (-4.8, .6 - .7 * i)), arrow((-3.7, .6 - .7 * i), n)), t=.35, lead=.1)
            self.show(arrow(n, (3.2, .3), GREEN), tx("torque", 38, GREEN, (4.2, .3)), t=.4)
        with self.beat(2):
            self.cue("you read from history", FadeIn(tx("hidden state (current, spring): read it from the past", 36, YELLOW, (0, -2.3))))
        with self.beat(3):
            self.wipe()
            b = VBars([("ideal motor", 3.55, RED, "3.55"), ("network", .74, GREEN, "0.74"), ("the sensor\\\\itself", .2, DIM, "0.2")], (0, -.4), 1.7, 4, 3.6, 4, 34)
            self.show(tx("torque error (N$\\cdot$m)", 34, DIM, (0, 2.8)), b.base, t=.4)
            self.cue("zero point seven four", *b.grow(1))
            self.cue("The ideal motor is off", *b.grow(0))
            self.cue("The torque sensor", *b.grow(2))


class S04(F):
    section, heading = 4, "The hybrid simulator"

    def construct(self):
        P = [box(n, p, 4, 1.3, c, 36) for n, p, c in (("policy", (-4, 1.6), YELLOW), ("actuator network", (4, 1.6), YELLOW), ("bodies and contacts", (4, -1), BLUE), ("state", (-4, -1), DIM))]
        with self.beat(0):
            self.show(P[0], t=.3)
            self.cue("The actuator network", FadeIn(P[1], arrow(P[0], P[1]), tx("12 targets", 30, DIM, (0, 2))))
            self.cue("An ordinary physics", FadeIn(P[2], arrow(P[1], P[2]), tx("12 torques", 30, DIM, (5.4, .3))))
            self.show(P[3], arrow(P[2], P[3]), arrow(P[3], P[0]), t=.5)
        with self.beat(1):
            self.cue("Physics where we know", FadeIn(tx("known: equations", 34, BLUE, (4, -2.2))), Circumscribe(P[2], color=BLUE))
            self.cue("learning where we", FadeIn(tx("unknown: learned", 34, YELLOW, (4, 2.75))), Circumscribe(P[1], color=YELLOW))
        with self.beat(2):
            self.cue("Half a million steps", FadeIn(tx("500,000 steps/s on one desktop, about 1000$\\times$ real time", 36, GREEN, (0, -3.2))))
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(1)
            R = VGroup(*[quad((-5.4 + 1.2 * (i % 10), 1.7 - 1.35 * (i // 10)), rng.uniform(0, 6), .5 * rng.uniform(.9, 1.1)) for i in range(30)])
            self.cue("Thirty copies", LaggedStart(*[FadeIn(r) for r in R], lag_ratio=.04), t=1.5)
            self.cue("masses changed by", FadeIn(tx(r"mass $\pm15\%$, centre of mass $\pm2$ cm", 38, YELLOW, (0, -2.4))))


class S05(F):
    section, heading = 5, "The policy"

    def construct(self):
        with self.beat(0):
            n = box("256\\\\128", (.6, .4), 2.2, 2, YELLOW, 42)
            for i, (s, ph) in enumerate((("gravity direction", "the direction of gravity"), ("body height, velocity", "the height and"), ("joint angles, speeds, history", "all joint angles"), ("last action", "the last action"), ("command", "the command"))):
                self.cue(ph, FadeIn(tx(s, 32, BLUE if i < 4 else GREEN, (-4.2, 2.1 - .85 * i))), t=.35, lead=.1)
            self.cue("Two hidden layers", FadeIn(n, Arrow([-1.8, .4, 0], [-.6, .4, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.show(Arrow([1.8, .4, 0], [3, .4, 0], buff=0, color=DIM), tx("12 target\\\\angles", 38, YELLOW, (4.6, .4)))
            self.cue("A fixed law turns", Write(eq(r"\tau^{\text{des}}=50\,(q^{\text{target}}-q)-0.1\,\dot q", size=46, color=GREEN, at=(0, -2.9))), t=1.2)
        with self.beat(2):
            self.wipe()
            gy = -1.8
            self.show(Line([-6, gy, 0], [6, gy, 0], color=DIM, stroke_width=5), Rectangle(width=12, height=.9, stroke_width=0, fill_color=DIM, fill_opacity=.15).move_to([0, gy - .45, 0]))
            hip, kn, ft = (-2.6, 1.6), (-3.5, -.1), (-2.4, gy)
            self.show(limb(hip, kn, INK, 14), limb(kn, ft, INK, 11), Dot([*hip, 0], color=BLUE, radius=.14), Dot([*kn, 0], color=BLUE, radius=.12))
            d = ValueTracker(0)
            gh = always_redraw(lambda: VGroup(DashedLine([*kn, 0], [-2.15, gy - .75 * d.get_value(), 0], color=YELLOW, stroke_width=6), Dot([-2.15, gy - .75 * d.get_value(), 0], color=YELLOW)))
            fr = always_redraw(lambda: Arrow([-2.4, gy, 0], [-2.4, gy + .25 + 2 * d.get_value(), 0], buff=0, color=GREEN, stroke_width=8))
            self.until("sets the target below")
            self.add(gh, fr)
            self.play(d.animate.set_value(1), FadeIn(tx("target below the ground", 32, YELLOW, (-3.4, -3.1))), run_time=1.4)
            self.cue("five newton-metres", FadeIn(eq(r"0.1\ \text{rad}\ \to\ 5\ \text{N}\cdot\text{m}", size=48, color=GREEN, at=(3.2, .8))))
            self.cue("It's a spring", FadeIn(tx("a spring whose rest\\\\position the policy moves", 38, at=(3.2, -.5))))
        with self.beat(3):
            self.cue("On the robot, just", FadeIn(tx(r"on the robot: the mean, 25 $\mu$s per step", 34, YELLOW, (2.6, 2.4))))


class S06(F):
    section, heading = 6, "Costs that don't frighten"

    def construct(self):
        K = lambda x: -1 / (np.exp(x) + 2 + np.exp(-x))
        with self.beat(0):
            l = [("velocity", "the commanded velocity"), ("torque", "little torque"), ("slip", "Don't slip"), ("foot lift", "Lift the feet"), ("level body", "Hold the body")]
            for i, (n, ph) in enumerate(l):
                self.cue(ph, FadeIn(box(n, (-5 + 2.5 * i, .6), 2.2, .9, YELLOW if not i else DIM, 32)), t=.35)
        with self.beat(1):
            self.wipe()
            p = Plot((-3.5, 3.5), (0, 6), 5.4, 3.8, (-3.5, -.2), "velocity error", "")
            self.show(tx("squared cost", 36, RED, (-3.5, 2.6)), p, p.fn(lambda x: min(6, x * x), RED, 6, -2.45, 2.45), t=.6)
            self.cue("The robot learns to", FadeIn(walker((-3.5, .2), 0, .9, fallen=True), tx("``learns to die''", 34, RED, (-3.5, -2.9))))
        with self.beat(2):
            q = Plot((-5, 5), (-.27, .02), 5.4, 3.8, (3.5, -.2), "velocity error", "")
            self.show(q, tx("saturating cost", 36, GREEN, (3.5, 2.6)), t=.4)
            self.play(Create(q.fn(K, GREEN, 6)), run_time=1.2)
            for ph, x, s in (("With no error", 0, "-0.25"), ("At one, minus", 1, "-0.20"), ("At three", 3, "-0.045")):
                self.cue(ph, FadeIn(q.dot(x, K(x), YELLOW, .13), *([tx(f"${s}$", 30, YELLOW).next_to(q.p(x, K(x)), RIGHT, buff=.2)] if s else [])), t=.4)
        with self.beat(3):
            self.wipe()
            p = Plot((0, 1500), (0, 1.05), 9, 3.8, (0, .1), "training iteration", "strength of the penalties", xt=(500, 1000, 1500), yt=((.3, "0.3"), 1))
            self.show(p)
            self.play(Create(p.fn(lambda j: .3 ** (.997 ** j), YELLOW, 6)), run_time=1.8)
            self.cue("seventy-six percent", FadeIn(p.dot(500, .3 ** (.997 ** 500), YELLOW, .14), tx(r"76\%", 38, YELLOW).move_to(p.p(560, .62))))
            self.cue("First learn to walk", FadeIn(tx("first walk, then walk nicely", 38, GREEN, (0, -3.2))))


class S07(F):
    section, heading = 7, "Training"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["motor data\\\\4 min", "actuator\\\\network", "policy\\\\$\\approx$ 4 h", "robot"], .9, 2.6, 1.5, .8, [BLUE, YELLOW, YELLOW, GREEN], 36)
            self.show(bs[0], bs[1], ar[0])
            self.cue("two hundred and fifty", FadeIn(bs[2], ar[1], tx("TRPO, 250M steps", 32, DIM, (1.7, -.4))))
            self.cue("one desktop computer", FadeIn(bs[3], ar[2]), FadeIn(tx("one desktop, one GPU", 34, GREEN, (0, -1.5))))
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(3)
            g = Line([-6.5, -2.2, 0], [6.5, -2.2, 0], color=DIM, stroke_width=5)
            R = [quad((-5 + 2 * i, 2.2 + rng.uniform(-.3, .3)), rng.uniform(0, 6), .75).rotate(rng.uniform(-3, 3)) for i in range(6)]
            self.show(g, tx("getting up: about 11 h of training", 34, YELLOW, (0, -3)))
            self.cue("They drop it", *[FadeIn(r) for r in R])
            self.play(*[r.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * (r.get_bottom()[1] + 2.2)) for r in R], run_time=1)
        with self.beat(2):
            self.wipe()
            h = HBars([("walking costs", 2, BLUE, "about 2 days"), ("getting-up costs", 7, RED, "about 1 week")], (0, .9), 6, .7, 1.3, 7, 36)
            self.cue("about two days", *h.grow(0))
            self.cue("about a week", *h.grow(1))
            self.cue("The wishes still", FadeIn(tx("the controller is learned, the wishes are written by hand", 36, YELLOW, (0, -2))))


class S08(F):
    section, heading = 8, "On the real robot"

    def construct(self):
        t = ValueTracker(0)
        with self.beat(0):
            g = Line([-6.5, -1, 0], [6.5, -1, 0], color=DIM, stroke_width=5)
            q = always_redraw(lambda: quad((-4 + 1.2 * t.get_value(), .3 + .06 * np.sin(8 * t.get_value())), 5 * t.get_value(), 1.6))
            self.show(g, q)
            self.play(t.animate.set_value(3), run_time=3, rate_func=linear)
            self.cue("thirty percent less", FadeIn(tx(r"$\approx$ 30\% less torque: 8.2 against 11.7 N$\cdot$m", 38, GREEN, (0, -2.2))))
        with self.beat(1):
            self.wipe()
            h = HBars([("old record", 1.2, DIM, "1.2 m/s"), ("learned", 1.5, YELLOW, "1.5 m/s")], (0, 1), 6.5, .7, 1.3, 1.5, 36)
            self.cue("one point two metres", *h.grow(0))
            self.cue("one and a half", *h.grow(1))
            self.cue("An optimiser goes", FadeIn(tx("a designer keeps a margin, an optimiser goes to the limit", 34, at=(0, -1.8))))
        with self.beat(2):
            self.wipe()
            self.show(tx("getting up from random poses", 36, DIM, (0, 2)), t=.4)
            self.cue("Nine successes", LaggedStart(*[FadeIn(tick((-4.4 + 1.1 * i, .4), s=1.4)) for i in range(9)], lag_ratio=.15), t=1.5)
            self.cue("under three seconds", FadeIn(tx("9 of 9, under 3 s each", 42, GREEN, (0, -1.2))))
        with self.beat(3):
            self.wipe()
            tb = table([("motor model in training", "first step on the robot"), ("ideal motor", ""), ("analytical motor", ""), ("learned motor", "")], (0, .2), (5.5, 5), 1.05, 40)
            self.show(tb)
            self.cue("with the ideal motor", FadeIn(cross((tb[0][1].get_x(), tb[1][0].get_y())), cross((tb[0][1].get_x(), tb[2][0].get_y())), tick((tb[0][1].get_x(), tb[3][0].get_y()))))


class S09(F):
    section, heading = 9, "The limits"

    def construct(self):
        with self.beat(0):
            self.cue("The robot is blind", FadeIn(tx("blind: it feels only itself", 40, at=(0, 1.6))))
            self.cue("each skill is its own", FadeIn(tx("one network per skill", 40, at=(0, .7))))
        with self.beat(1):
            self.cue("treats each motor", FadeIn(tx("each motor on its own: wrong for shared hydraulics", 40, at=(0, -.2))))
            self.cue("wiggle again", FadeIn(tx("new motor: wiggle again for 4 minutes", 40, YELLOW, (0, -1.1))))
        with self.beat(2):
            self.cue("The next two papers", FadeIn(tx("next: rough terrain, Legged Gym", 36, DIM, (0, -2.5))))
        with self.beat(3):
            self.wipe()
            B = S01.blocks(self)
            for b, c in zip(B, (GREEN, YELLOW, RED)):
                b[0].set_stroke(c, 6)
            self.show(*B)
            nb = box("actuator\\\\network", (4.2, -.2), 3.4, 1.4, GREEN, 36)
            nb[0].set_stroke(GREEN, 6)
            self.cue("Find the part", Circumscribe(B[2], color=INK))
            self.cue("replace just that", FadeOut(B[2]), FadeIn(nb))
