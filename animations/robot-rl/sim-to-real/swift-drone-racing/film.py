"""Swift: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/swift-drone-racing.md
Build:   python tools/build_film.py swift-drone-racing -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "swift-drone-racing"


GATES = [(-4.6, -1.4), (-3.2, 1.5), (-.2, .4), (2.2, 1.9), (4.8, .8), (3.4, -1.7), (-.6, -1.9)]


def loop_pt(s, dev=0.0):
    """A smooth closed lap through the seven gates; s in [0, 7)."""
    P = np.array(GATES)
    i = int(s) % 7
    t = s % 1
    a, b, c, d = P[i - 1], P[i], P[(i + 1) % 7], P[(i + 2) % 7]
    p = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
    return np.array([p[0] + dev * np.sin(3 * s), p[1] + dev * np.cos(2 * s + 1), 0])


def gate(x, y, s=.62, c=YELLOW):
    return Square(s, color=c, stroke_width=6).move_to([x, y, 0])


class S01(F):
    section, heading = 1, "Seven gates"

    def construct(self):
        with self.beat(0):
            G = VGroup(*[VGroup(gate(*g, .5), tx(str(i + 1), 26, YELLOW, (g[0] - .5, g[1]) if i == 0 else (g[0], g[1] + .5))) for i, g in enumerate(GATES)])
            self.cue("Seven square gates", LaggedStart(*[FadeIn(g) for g in G], lag_ratio=.15), t=1.2)
            v = ValueTracker(0)
            S = np.linspace(0, 7, 200)
            self.show(curve([loop_pt(s, .0) for s in S], GREEN, 2, .5), curve([loop_pt(s, .16) for s in S], BLUE, 2, .5), t=.4)
            a = always_redraw(lambda: drone(loop_pt(v.get_value() % 7)[:2], 0, .5, GREEN))
            b = always_redraw(lambda: drone(loop_pt((v.get_value() * .96) % 7, .16)[:2], 0, .5, BLUE))
            self.add(a, b)
            self.until("as fast as possible")
            self.play(v.animate.set_value(7), run_time=5, rate_func=linear)
            self.cue("flown by a human", FadeIn(tx("human champion", 32, BLUE, (-4.6, 2.8)), tx("machine", 32, GREEN, (-1.6, 2.8))))
        with self.beat(1):
            self.play(v.animate.set_value(14), run_time=5, rate_func=linear)
        with self.beat(2):
            self.cue("its own camera", FadeIn(tx("everything on board, no external tracking", 36, YELLOW, (0, -3))))
        with self.beat(3):
            self.cue("The image blurs", v.animate.set_value(17), FadeIn(tx("blur, drift", 34, RED, (4.6, 2.8))), t=2.5)


class S02(F):
    section, heading = 2, "The classical plan, and why it breaks"

    def construct(self):
        path = lambda x: -.9 + .05 * (x + 6) ** 2 * .35
        with self.beat(0):
            ln = curve([[x, path(x), 0] for x in np.linspace(-6, 3, 50)], BLUE, 6)
            gt = Line([3, path(3) - .8, 0], [3, path(3) + .8, 0], color=YELLOW, stroke_width=9)
            self.show(gt)
            self.cue("compute the fastest", Create(ln), t=1.3)
            d = drone((-6, path(-6)), 0, .8)
            self.cue("follows this trajectory", FadeIn(d))
        with self.beat(1):
            fr = Rectangle(width=.6, height=3.4, color=DIM, stroke_width=4).move_to([5.6, .2, 0])
            fl = Rectangle(width=.54, height=3.34, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to(fr)
            self.cue("uses the full thrust", FadeIn(fr, fl, tx(r"thrust 100\%", 32, RED, (5.6, 2.3))))
            self.cue("If a gust pushes", MoveAlongPath(d, curve([[x, path(x) + max(0, (x + 2)) * .33, 0] for x in np.linspace(-6, 2.9, 50)])), GrowArrow(Arrow([-1.6, -2, 0], [-1.6, -.7, 0], buff=0, color=PURPLE)), FadeIn(tx("gust", 32, PURPLE, (-1.6, -2.3))), t=2)
            self.cue("already at the maximum", Flash([3, path(3) + .8, 0], color=RED), FadeIn(tx("nothing left to correct", 32, RED, (1, -2.9))))
        with self.beat(2):
            self.wipe()
            t = table([("time-optimal path + controller", "completes a lap"), ("perfect model", ""), ("realistic aerodynamics", ""), ("noisy position estimate", "")], (0, .2), (6.4, 4), 1, 38)
            self.show(t[0])
            for i, ph, m in ((1, "that method is excellent", tick), (2, "Add realistic", cross), (3, "a noisy position", cross)):
                self.cue(ph, FadeIn(t[i][0], m((t[0][1].get_x(), t[i][0].get_y()))), t=.4)
        with self.beat(3):
            self.wipe()
            self.cue("an answer for each state", FadeIn(gate(4.8, 0, 1.3)), LaggedStart(*[GrowArrow(Arrow(ORIGIN, .75 * (np.array([4.8, 0, 0]) - [x, y, 0]) / np.linalg.norm([4.8 - x, y]), buff=0, color=GREEN, stroke_width=4).shift([x, y, 0])) for x in np.arange(-6, 3.6, 1.2) for y in np.arange(-2.4, 2.5, 1.2)], lag_ratio=.02), t=1.8)
            self.cue("A policy", FadeIn(tx("a policy", 50, GREEN, (0, -3.4))))


class S03(F):
    section, heading = 3, "The policy and its reward"

    def construct(self):
        with self.beat(0):
            I = [box(n, (-4.6, y), 3.8, .85, BLUE, 30) for n, y in (("own motion: 15", 2.2), ("next gate's corners: 12", 1.1), ("last command: 4", 0))]
            n = box("128\\\\128", (0, 1.1), 2, 1.8, YELLOW, 42)
            self.show(n[0], t=.4)
            for b, ph in zip(I, ("Position, velocity", "the four corners", "the last command")):
                self.cue(ph, FadeIn(b, arrow(b, n)), t=.4)
        o = box("thrust,\\\\3 turning rates", (4.4, 1.1), 3.2, 1.3, GREEN, 34)
        with self.beat(1):
            self.show(o, arrow(n, o))
        with self.beat(2):
            self.cue("Two layers of", FadeIn(n[1:]), Circumscribe(n, color=YELLOW))
            self.cue("eight milliseconds", FadeIn(tx("8 ms", 34, YELLOW, (0, -.2))))
        with self.beat(3):
            e = eq(r"r^{\text{prog}}_t=\lambda_1\big(d_{t-1}-d_t\big)", size=50, color=YELLOW, at=(-3.4, -1.5))
            self.cue("The reward", Write(e), t=1)
            v = ValueTracker(0)
            self.add(gate(6.2, -1.9, .8), always_redraw(lambda: drone((.4 + 4.8 * v.get_value(), -1.9), -.15, .8)), always_redraw(lambda: DashedLine([.9 + 4.8 * v.get_value(), -2.3, 0], [6.2, -2.3, 0], color=DIM)))
            self.cue("The sum telescopes", v.animate.set_value(1), FadeIn(tx("paid once for the distance covered", 32, GREEN, (-3.4, -2.4))), t=1.6)
            self.cue("Speed follows from", FadeIn(tx("discounting: sooner is better", 32, GREEN, (-3.4, -3.1))))


class S04(F):
    section, heading = 4, "Looking where it matters"

    def cone(self, x, y, a, c=YELLOW):
        return Polygon([x, y, 0], [x + 4 * np.cos(a + .42), y + 4 * np.sin(a + .42), 0], [x + 4 * np.cos(a - .42), y + 4 * np.sin(a - .42), 0], stroke_width=0, fill_color=c, fill_opacity=.25)

    def construct(self):
        a = ValueTracker(.1)
        g = gate(-1.4, 1.2, .8)
        with self.beat(0):
            C = always_redraw(lambda: self.cone(-5.2, .9, a.get_value()))
            self.show(C, drone((-5.2, .9), 0, 1), g)
        with self.beat(1):
            lost = tx("gate lost: position drifts", 32, RED, (-4, 2.6))
            self.cue("If you turn away", a.animate.set_value(-.9), FadeIn(lost), t=1.1)
            self.cue("The flight itself", a.animate.set_value(.1), FadeOut(lost), t=1)
        with self.beat(2):
            self.cue("active perception", FadeIn(tx("active perception", 40, YELLOW, (3.4, 2.5))))
            self.cue("one term in the reward", FadeIn(eq(r"r^{\text{perc}}=\lambda_2\,e^{\lambda_3\delta^4}", size=50, color=YELLOW, at=(3.4, 1.4))))
        with self.beat(3):
            p = Plot((-1.6, 1.6), (0, 1.1), 7.5, 2.6, (2, -1.6), r"angle $\delta$ to the gate (shape only)", "")
            self.play(FadeIn(p), Create(p.fn(lambda x: np.exp(-1.2 * x ** 4), GREEN, 6)), run_time=1.2)
            self.cue("costs practically nothing", FadeIn(Line(p.p(-.45, 1.06), p.p(.45, 1.06), color=YELLOW, stroke_width=7)))
            self.cue("near the edge", *[FadeIn(p.dot(x, np.exp(-1.2 * x ** 4), RED, .13)) for x in (-1.1, 1.1)])


class S05(F):
    section, heading = 5, "How the drone knows where it is"

    def construct(self):
        T = lambda x: .8 * np.sin(.7 * x)
        dr = lambda x: .0125 * (x + 6) ** 2
        xs = np.linspace(-6, 6, 80)
        with self.beat(0):
            self.show(curve([[x, T(x), 0] for x in xs], INK, 4, .6), tx("truth", 30, INK, (5.9, -1.5)))
            self.cue("smooth, but it drifts", Create(curve([[x, T(x) + dr(x), 0] for x in xs], RED, 6)), FadeIn(tx("tracking camera, 100 Hz: drifts", 32, RED, (2, 2.5))), t=1.8)
        rng = np.random.default_rng(3)
        X = np.linspace(-5, 5.4, 9)
        with self.beat(1):
            P = [np.array([x + rng.normal(0, .12), T(x) + rng.normal(0, .25), 0]) for x in X]
            self.cue("four corners in the image", LaggedStart(*[FadeIn(VGroup(Dot(p, color=BLUE, radius=.09), Circle(.35, color=BLUE, stroke_width=2).move_to(p))) for p in P], lag_ratio=.15), t=1.4)
            self.cue("That's noisy", FadeIn(tx("gate corners, 40 ms: noisy, no drift", 32, BLUE, (-3.2, -1.9))))
        with self.beat(2):
            self.cue("it's the drift", *[Create(Line([x, T(x), 0], [x, T(x) + dr(x), 0], color=YELLOW, stroke_width=5)) for x in X], FadeIn(eq(r"\hat p=p_{\text{VIO}}-p_d", size=50, color=YELLOW, at=(-3.2, -2.7))))
            self.cue("average over many", FadeIn(tx("the filter's state is the drift", 34, YELLOW, (2.8, -2.7))))
        with self.beat(3):
            self.cue("a loop closure", FadeIn(tx("a loop closure with a map of seven gates", 34, GREEN, (0, -3.5))))


class S06(F):
    section, heading = 6, "Fifty seconds of truth"

    def construct(self):
        with self.beat(0):
            self.show(tx("simulation $\\to$ reality: flies, but not at the limit", 40, at=(0, 2.4)))
        with self.beat(1):
            self.cue("we know its price", FadeIn(tx("randomise everything? caution loses races", 38, RED, (0, 1.5))))
        f = lambda x: -.9 + .75 * np.sin(.8 * x)
        h = lambda x: f(x) + .1 * (x + 6) * .55
        xs = np.linspace(-6, 6, 70)
        with self.beat(2):
            self.cue("Fly three times", Create(curve([[x, h(x), 0] for x in xs], GREEN, 6)), FadeIn(tx("measured, 50 s of flight", 30, GREEN, (-4, .8))), t=1.4)
            self.cue("what did the simulator", Create(curve([[x, f(x), 0] for x in xs], BLUE, 6)), FadeIn(tx("predicted", 30, BLUE, (5, -2.2))), t=1.2)
            self.cue("only learn the difference", LaggedStart(*[GrowArrow(Arrow([x, f(x), 0], [x, h(x), 0], buff=0, color=YELLOW, stroke_width=4, max_tip_length_to_length_ratio=.3)) for x in np.linspace(-3, 6, 12)], lag_ratio=.08), t=1.3)
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(8)
            pts = rng.uniform(-1, 1, (55, 2)) * [2.6, 1.7] + [-3.6, 0]
            q = np.array([-3.4, .1])
            near = np.argsort(np.linalg.norm(pts - q, axis=1))[:5]
            self.cue("nearest neighbours", FadeIn(*[Dot([*p, 0], color=DIM, radius=.07) for p in pts], Dot([*q, 0], color=RED, radius=.15), tx("forces: 5 nearest neighbours", 34, YELLOW, (-3.6, 2.4))))
            self.cue("the five most similar", *[FadeIn(Dot([*pts[i], 0], color=YELLOW, radius=.13), Line([*q, 0], [*pts[i], 0], color=YELLOW)) for i in near])
            self.cue("Take the average", FadeIn(eq(r"a^{\text{res}}=\tfrac15\sum_{i\in NN_5}a_i", size=42, at=(-3.6, -2.6))))
            m = lambda x: .5 * np.sin(1.6 * x)
            s = lambda x: .25 + .16 * np.sin(2.1 * x + 1) ** 2
            X = np.linspace(-2.6, 2.6, 60)
            band = Polygon(*[[3.6 + x, m(x) + 2 * s(x), 0] for x in X], *[[3.6 + x, m(x) - 2 * s(x), 0] for x in X[::-1]], stroke_width=0, fill_color=PURPLE, fill_opacity=.3)
            self.cue("Gaussian processes", FadeIn(band, curve([[3.6 + x, m(x), 0] for x in X], PURPLE, 6), tx("position estimate: Gaussian process", 34, PURPLE, (3.6, 2.4))))
            self.cue("draw different plausible", *[Create(curve([[3.6 + x, m(x) + s(x) * np.sin(k * x + 2 * k), 0] for x in X], INK, 3, .8)) for k in (1.3, 2.2, 3.1)], FadeIn(tx("three samples", 30, DIM, (3.6, -2.4))), t=1.2)


class S07(F):
    section, heading = 7, "Then fine-tune"

    def construct(self):
        N = ["train\\\\$10^8$ steps", "fly\\\\50 s", "fit\\\\residuals", "fine-tune\\\\$2\\times10^7$", "race"]
        bs, ar = flow(N, 1.3, 2.2, 1.4, .55, [BLUE, GREEN, PURPLE, YELLOW, RED], 34)
        with self.beat(0):
            self.show(bs[:3], ar[:2])
            self.cue("a fifth of the original", FadeIn(bs[3], ar[2]))
        with self.beat(1):
            self.cue("a hundred drones", FadeIn(tx("PPO, 100 drones in parallel, 50 minutes on one desktop", 36, at=(0, -.4))))
            self.cue("during the race", FadeIn(bs[4], ar[3]))
        with self.beat(2):
            self.cue("a second round", Create(CurvedArrow(bs[3].get_bottom() + DOWN * .05, bs[1].get_bottom() + DOWN * .05, angle=-.5, color=DIM)), FadeIn(tx("second round: lap time changes by 0.02 s", 36, YELLOW, (0, -1.6))))
        with self.beat(3):
            self.cue("With fifty seconds of", FadeIn(tx("50 s of data measures most of the gap", 38, GREEN, (0, -2.7))))


class S08(F):
    section, heading = 8, "The race"

    def construct(self):
        with self.beat(0):
            t = table([("", "Swift", "human"), ("first champion", "5", "4"), ("second champion", "4", "3"), ("third champion", "6", "3")], (0, .7), (4.6, 2.4, 2.4), .95, 42)
            self.show(t[0], t=.3)
            for r, ph in zip(t[1:], ("Five out of nine", "four of seven", "six of nine")):
                self.cue(ph, FadeIn(r), t=.4)
            self.cue("Fifteen wins", FadeIn(tx("15 wins out of 25", 50, GREEN, (0, -2.4))))
        with self.beat(1):
            self.wipe()
            self.cue("a hundred and twenty milliseconds", FadeIn(tx("start: 120 ms earlier", 38, GREEN, (0, 2.6))))
            h = HBars([("Swift", .6, GREEN, "40 ms, 0.6 m"), ("human", 3.3, BLUE, "220 ms, 3.3 m")], (0, .5), 6, .7, 1.4, 3.3, 36)
            self.cue("it takes forty", *h.grow(0))
            self.cue("a human two hundred", *h.grow(1))
            self.cue("At fifteen metres", FadeIn(tx("from image to command, at 15 m/s", 32, DIM, (0, -1.3))))
        with self.beat(2):
            self.wipe()
            b = VBars([("hit the\\\\opponent", 4, RED, "4"), ("hit a gate", 4, RED, "4"), ("slower", 2, BLUE, "2")], (0, -.3), 1.7, 3.6, 3.2, 4.6, 34)
            self.show(tx("the ten defeats", 36, DIM, (0, 2.8)), b.base, t=.4)
            for i, ph in enumerate(("four times a collision", "four times with a gate", "twice it was simply")):
                self.cue(ph, *b.grow(i), t=.4)
            self.cue("It doesn't know that", FadeIn(tx("it doesn't know it's in a race", 36, YELLOW, (0, -3.4))))


class S09(F):
    section, heading = 9, "What wasn't solved"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("crash and fly on: never trained", "The pilots crash"), ("bright light: the gate detector fails", "a bright light"), ("another track: train again", "For another track"))):
                self.cue(ph, FadeIn(tx(n, 40, RED, (0, 1.4 - 1 * i))))
        with self.beat(1):
            self.cue("superhuman in a very", FadeIn(tx("superhuman, in a very narrow sense", 42, YELLOW, (0, -2.2))))
        with self.beat(2):
            self.wipe()
            C = [("randomise", "the hand", BLUE, "Randomise if you"), ("replace a part", "ANYmal", YELLOW, "Learn a component"), ("learn the remainder", "Swift", GREEN, "measure what's left")]
            self.show(Arrow([-6, -2, 0], [6, -2, 0], buff=0, color=DIM), tx("how good is my model already?", 34, DIM, (0, -2.5)))
            for i, (a, b, c, ph) in enumerate(C):
                self.cue(ph, FadeIn(box(a, (-4.2 + 4.2 * i, .6), 3.8, 1.3, c, 36), tx(b, 34, c, (-4.2 + 4.2 * i, -.6))))
