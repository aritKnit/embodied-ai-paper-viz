"""SERL: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/real-world-rl/serl.md
Build:   python tools/build_film.py serl -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "serl"


def board(at, s=1.0, c=GREEN, gap=.62):
    """A board with a hole, in section."""
    x, y = at
    return VGroup(*[Rectangle(width=2.2 * s, height=.7 * s, stroke_width=0, fill_color=c, fill_opacity=.75).move_to([x + d * (1.1 + gap / 2) * s, y, 0]) for d in (-1, 1)])


def pin(at, s=1.0, c=YELLOW):
    return VGroup(Rectangle(width=1.2 * s, height=.6 * s, stroke_width=0, fill_color=INK, fill_opacity=.8).shift(UP * .7 * s), Rectangle(width=.5 * s, height=.9 * s, stroke_width=0, fill_color=c, fill_opacity=.95)).move_to([*at, 0])


class S01(F):
    section, heading = 1, "The last millimetre"

    def construct(self):
        b = board((0, -1), 1.4)
        p = pin((0, 1.6), 1.4)
        with self.beat(0):
            self.show(b, p)
        with self.beat(1):
            self.cue("It gets close", p.animate.move_to([.35, .32, 0]), FadeIn(tx("100 demonstrations, copied", 34, BLUE, (-4.3, 1.6))))
            self.cue("the pin sits on", Flash([.65, -.5, 0], color=RED), FadeIn(tx("stuck on the edge", 34, RED, (4, .2))))
        with self.beat(2):
            self.cue("Touch, slip", p.animate.shift(LEFT * .2 + UP * .12), t=.5)
            self.play(p.animate.shift(LEFT * .15), run_time=.4)
            self.play(p.animate.shift(DOWN * .95), run_time=.6)
            self.show(tx("its own experience", 34, GREEN, (-4.3, .9)), t=.4)
        with self.beat(3):
            self.cue("it takes twenty minutes", FadeIn(tx("20 minutes", 50, YELLOW, (-3.4, -2.9))))
            self.cue("A hundred successes", FadeIn(tx("100 / 100", 50, GREEN, (3.4, -2.9))))


class S02(F):
    section, heading = 2, "The learner: SAC with a head start"

    def construct(self):
        with self.beat(0):
            t = tx("SAC: a critic on stored data, a policy that climbs it and stays random", 34, at=(0, 2.8))
            self.show(t)
        rng = np.random.default_rng(2)
        dot = lambda x, y, c: Dot([x, y, 0], color=c, radius=.08)
        big_ = Rectangle(width=4, height=2.6, color=DIM, stroke_width=4).move_to([-3.6, .6, 0])
        grey = VGroup(*[dot(-3.6 + rng.uniform(-1.8, 1.8), .6 + rng.uniform(-1.1, 1.1), DIM) for _ in range(150)])
        gold = VGroup(*[dot(-3.6 + rng.uniform(-1.8, 1.8), .6 + rng.uniform(-1.1, 1.1), YELLOW) for _ in range(20)])
        with self.beat(1):
            self.cue("twenty demonstrations", FadeIn(gold, tx("20 demonstrations", 32, YELLOW, (-3.6, 2.2))))
            self.cue("put them in the memory", Create(big_))
            self.cue("they've drowned among", LaggedStart(*[FadeIn(d) for d in grey], lag_ratio=.01), t=1.5)
        with self.beat(2):
            sm = Rectangle(width=2, height=1.4, color=YELLOW, stroke_width=4).move_to([.8, .6, 0])
            self.cue("Demonstrations in one", Create(sm), gold.animate.arrange_in_grid(4, 5, buff=.15).move_to([.8, .6, 0]), FadeIn(tx("demos", 28, YELLOW, (.8, -.4)), tx("own experience", 28, DIM, (-3.6, -1))), t=1)
            B = VGroup(*[Square(.32, stroke_width=0, fill_color=YELLOW if i < 4 else DIM, fill_opacity=.95).move_to([4 + .37 * (i % 4), .8 - .37 * (i // 4), 0]) for i in range(8)])
            self.cue("exactly half from each", LaggedStart(*[FadeIn(q) for q in B], lag_ratio=.1), FadeIn(tx("each batch: half and half", 32, GREEN, (4.5, 1.6))), t=1)
        with self.beat(3):
            self.wipe()
            self.cue("many learning steps", FadeIn(tx("1. many learning steps per robot step", 38, at=(0, 2.7))))
            self.cue("a layer normalisation", FadeIn(tx("2. layer normalisation in the critic", 38, YELLOW, (0, 1.9))))
            p = Plot((0, 10), (-1.2, 4), 9.5, 3.6, (0, -.9), "actions", "$Q$ (sketch)")
            f = lambda x: 1.1 * np.sin(.9 * x - 1.6)
            self.show(p, *[p.dot(x, f(x) + rng.normal(0, .12), BLUE, .08) for x in np.linspace(.6, 5.4, 14)], t=.4)
            self.cue("limits how large", Create(p.fn(lambda x: f(x) if x < 5.5 else f(5.5) + .35 * (x - 5.5) ** 1.6, RED, 5, 0, 9)), Create(p.fn(lambda x: f(x) if x < 5.5 else f(5.5) + .3 * (1 - np.exp(-(x - 5.5))), GREEN, 6)), t=1.4)
            self.cue("That stops the fantasies", FadeIn(tx("without", 30, RED).move_to(p.p(9.3, 3.3)), tx("with", 30, GREEN).move_to(p.p(9.4, .75))))


class S03(F):
    section, heading = 3, "Who says that it worked?"

    def construct(self):
        with self.beat(0):
            self.show(board((-4.4, 1.2), .8), pin((-4.4, 1.75), .8), tx("is it in?", 40, YELLOW, (-4.4, -.1)))
        with self.beat(1):
            c = box("classifier", (0, 1.2), 2.6, 1.1, PURPLE, 36)
            self.cue("So train a classifier", FadeIn(c), GrowArrow(arrow((-2.3, 1.2), c)))
            self.cue("Show it a few", FadeIn(tx("a few successes, a few failures", 28, DIM, (0, 2.3))))
            self.cue("The reward is its", FadeIn(eq(r"r=\log p(\text{success}\mid s)", size=48, color=YELLOW, at=(4.1, 1.2))), GrowArrow(arrow(c, (1.95, 1.2))))
        x = lambda p: -5 + 10 * p
        v = ValueTracker(1)
        with self.beat(2):
            self.show(Line([x(0), -1.6, 0], [x(1), -1.6, 0], color=DIM, stroke_width=6), tx("0", 30, DIM, (x(0), -2.1)), tx("1", 30, DIM, (x(1), -2.1)), t=.3)
            nd = always_redraw(lambda: Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=1).scale(.2).rotate(PI).move_to([x(v.get_value()), -1.3, 0]))
            r = always_redraw(lambda: tx(f"$r={np.log(v.get_value()):.1f}$".replace("-0.0", "0"), 44, YELLOW, (0, -2.8)))
            self.cue("If it's certain", FadeIn(nd, r))
            self.cue("fifty percent sure", v.animate.set_value(.5))
            self.cue("one percent sure", v.animate.set_value(.01), t=1)
        with self.beat(3):
            self.cue("poses that look", v.animate.set_value(.95), FadeIn(tx("a wrong pose that looks right", 34, RED, (-3.6, -3.4))), t=1)
            self.cue("label it as failure", v.animate.set_value(.05), FadeIn(tx('add it to the ``no\'\' pile, retrain', 34, GREEN, (3.4, -3.4))), t=1)


class S04(F):
    section, heading = 4, "Who tidies up?"

    def construct(self):
        bn = lambda x: VGroup(Line([x - 1.3, .6, 0], [x - 1.3, -1, 0]), Line([x - 1.3, -1, 0], [x + 1.3, -1, 0]), Line([x + 1.3, -1, 0], [x + 1.3, .6, 0])).set_color(DIM).set_stroke(width=6)
        ob = Square(.7, stroke_width=0, fill_color=YELLOW, fill_opacity=.95).move_to([-3.4, -.6, 0])
        with self.beat(0):
            self.show(bn(-3.4), bn(3.4), ob)
        path = lambda a, b: VMobject().set_points_smoothly([[a, -.6, 0], [a * .75, 1.4, 0], [0, 2, 0], [b * .75, 1.4, 0], [b, -.6, 0]])
        with self.beat(1):
            self.cue("the object is in", MoveAlongPath(ob, path(-3.4, 3.4)), t=1.3)
        with self.beat(2):
            self.cue("One brings the object", MoveAlongPath(ob, path(3.4, -3.4)), FadeIn(tx("policy 1: there", 36, GREEN, (-3.4, -1.7))), t=1)
            self.play(MoveAlongPath(ob, path(-3.4, 3.4)), run_time=1)
            self.cue("The other brings it", MoveAlongPath(ob, path(3.4, -3.4)), FadeIn(tx("policy 2: back", 36, BLUE, (3.4, -1.7))), t=1)
            for _ in range(2):
                self.play(MoveAlongPath(ob, path(-3.4, 3.4)), run_time=.8)
                self.play(MoveAlongPath(ob, path(3.4, -3.4)), run_time=.8)
        with self.beat(3):
            self.cue("an hour and three", FadeIn(tx("both policies: 105 minutes", 42, YELLOW, (0, -2.8))))


class S05(F):
    section, heading = 5, "The controller underneath"

    def spring(self, a, b, c=YELLOW, n=7):
        """Zigzag from height a down to height b at x = -2.6."""
        ys = np.linspace(a, b, 2 * n + 1)
        w = .22 * min(1, abs(a - b) / .8)
        return poly([[-2.6 + (w if i % 2 else -w) * (0 < i < 2 * n), y, 0] for i, y in enumerate(ys)], c, 5)

    def construct(self):
        with self.beat(0):
            pass
        T = Rectangle(width=6, height=2.6, stroke_width=0, fill_color=DIM, fill_opacity=.45).move_to([-2.6, -2.1, 0])
        top = -.8
        h, g = ValueTracker(1.3), ValueTracker(2)
        hd = always_redraw(lambda: VGroup(Circle(.28, color=INK, fill_color=INK, fill_opacity=.9)).move_to([-2.6, h.get_value(), 0]))
        tg = always_redraw(lambda: Circle(.17, color=RED, stroke_width=6).move_to([-2.6, g.get_value(), 0]))
        sp = always_redraw(lambda: self.spring(h.get_value(), g.get_value() + .001))
        lb = tx("hand", 28)
        with self.beat(1):
            self.show(T, tx("target: 10 Hz", 34, RED, (3.4, 2.4)), tx("controller: 1 kHz", 34, YELLOW, (3.4, 1.7)))
            self.cue("a spring and a damper", FadeIn(hd, tg, sp, always_redraw(lambda: lb.move_to([-3.5, h.get_value(), 0]))))
            self.play(g.animate.set_value(.2), run_time=.6)
            self.play(h.animate.set_value(.2), run_time=.8)
        with self.beat(2):
            self.cue("The force is stiffness", FadeIn(eq(r"F=k_p\,e", size=52, at=(3.4, .6))))
            self.play(h.animate.set_value(top + .28), run_time=.4)
            self.cue("ten centimetres inside", g.animate.set_value(-3), t=.8)
            a = eq(r"1000\cdot0.10=100\ \text{N}", size=48, color=RED, at=(3.4, -.4))
            self.cue("a hundred newtons", FadeIn(a), T.animate.set_fill(RED, .5))
        with self.beat(3):
            self.cue("limit the distance", FadeIn(eq(r"|e|\le\Delta", size=52, color=GREEN, at=(3.4, -1.4))), g.animate.set_value(-.95), T.animate.set_fill(DIM, .45))
            self.cue("more than ten newtons", FadeIn(eq(r"1000\cdot0.01=10\ \text{N}", size=48, color=GREEN, at=(3.4, -2.4))))
            self.show(tx("stiffness and $\\Delta$: our example values", 28, DIM, (3.4, -3.2)), t=.3)


class S06(F):
    section, heading = 6, "Only what's relative"

    def construct(self):
        fr = lambda at, s=.8, th=0: VGroup(Arrow([*at, 0], [at[0] + s * np.cos(th), at[1] + s * np.sin(th), 0], buff=0, color=RED, stroke_width=5), Arrow([*at, 0], [at[0] - s * np.sin(th), at[1] + s * np.cos(th), 0], buff=0, color=GREEN, stroke_width=5))
        with self.beat(0):
            pass
        B = VGroup(board((1, -1), .9), pin((.2, .9), .9), tx("hand", 28, at=(-.7, 1.2)))
        with self.beat(1):
            ln = always_redraw(lambda: DashedLine([-5.6, -1.9, 0], [B[0].get_x(), -1.9, 0], color=DIM))
            d = tx("43 cm", 34, RED, (-2.4, -2.4))
            self.show(fr((-5.6, -1.9)), tx("base", 28, DIM, (-5.6, -2.4)), B, ln, d)
            d2 = tx("48 cm", 34, RED, (-1.8, -2.4))
            self.cue("If you move the board", B[0].animate.shift(RIGHT * 1.4), FadeOut(d), FadeIn(d2))
        with self.beat(2):
            self.cue("start each attempt from", FadeIn(tx("relative to the start of the attempt", 34, YELLOW, (0, 2.9))))
            self.cue("coordinate system of the hand", FadeIn(eq(r"\tilde T_t=T_{b_0}^{-1}\,T_{b_t}", size=50, color=YELLOW, at=(4.4, 1.9))))
        with self.beat(3):
            self.cue("the relationship between hand", B[1].animate.shift(RIGHT * 1.4), B[2].animate.shift(RIGHT * 1.4), FadeIn(tx("hand to hole: identical", 34, GREEN, (4.7, .8))))
            self.play(B.animate.shift(LEFT * 1.8), run_time=.8)
            self.play(B.animate.shift(RIGHT * 1.8), run_time=.8)
        with self.beat(4):
            self.cue("the choice of coordinates", FadeIn(tx("before collecting more data, check the coordinates", 36, YELLOW, (0, -3.3))))


class S07(F):
    section, heading = 7, "The policy"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["wrist cameras", "small image\\\\network", "2 layers", "Gaussian,\\\\6 numbers"], 1.6, 2.6, 1.2, .85, [BLUE, PURPLE, YELLOW, GREEN], 34)
            for i, ph in enumerate(("One or two wrist", "through a small", "Then two layers", "a Gaussian over")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])), t=.45)
        with self.beat(1):
            self.cue("Sample an action", FadeIn(tx("sample, ask the critic, go uphill, stay random enough", 36, at=(0, -.1))))
        with self.beat(2):
            self.cue("separate processes", FadeIn(tx("learning and acting: separate processes", 36, GREEN, (0, -1))))
        with self.beat(3):
            self.wipe()
            N = [("learner", "drowned demos"), ("reward", "fooled reward"), ("reset", "student needed"), ("controller", "100 N"), ("coordinates", "board moved")]
            P = [(3.6 * np.sin(TAU * i / 5), .1 + 2.3 * np.cos(TAU * i / 5)) for i in range(5)]
            B = [box(n, p, 2.7, .85, YELLOW, 34) for (n, _), p in zip(N, P)]
            self.show(arm((2, -1.2, -1.2), (0, -.9), scale=1.1), t=.3)
            for b, ph in zip(B, ("learner", "reward", "reset", "controller", "coordinates")):
                self.cue(ph, FadeIn(b), t=.25, lead=.1)
            self.cue("But leave one out", *[FadeIn(tx(w, 28, RED, (p[0], p[1] - .68))) for (_, w), p in zip(N, P)])


class S08(F):
    section, heading = 8, "The evidence"

    def construct(self):
        with self.beat(0):
            h = HBars([("connector", 20, YELLOW, "20 min"), ("cable clip", 31, BLUE, "31 min"), ("bins, there and back", 105, GREEN, "105 min")], (.9, 1), 6, .7, 1.2, 105, 36)
            for i, ph in enumerate(("Insert the connector", "Press a cable", "Move an object")):
                self.cue(ph, *h.grow(i))
            self.cue("a hundred out", FadeIn(tx("each: 100 / 100", 46, GREEN, (0, -1.6))))
        with self.beat(1):
            self.cue("ninety-five percent confidence", FadeIn(eq(r"p^{100}=0.05\ \Rightarrow\ p\approx0.970", size=50, color=YELLOW, at=(0, -2.7))))
        with self.beat(2):
            self.wipe()
            self.cue("about a tenth", FadeIn(tx("cloning, 5 times the demonstrations:\\\\about a tenth of the success", 40, RED, (0, 1.6))))
            self.cue("up to three times", FadeIn(tx("and up to 3 times faster than the person who showed it", 40, GREEN, (0, .1))))
        with self.beat(3):
            self.cue("Set-up under three", FadeIn(box("another university, its own part\\\\set-up under 3 h, training 19 min, 100 / 100", (0, -1.9), 10, 1.6, YELLOW, 38)))


class S09(F):
    section, heading = 9, "Where it stops"

    def construct(self):
        C = VGroup(*[Circle(.38, color=DIM, stroke_width=5).move_to([-5.4 + 1.2 * i, .6, 0]) for i in range(10)])
        L = VGroup(*[Line(C[i].get_right(), C[i + 1].get_left(), color=DIM) for i in range(9)])
        with self.beat(0):
            self.show(tx("short tasks, one arm, a clear end", 38, at=(0, 2.6)))
            self.cue("has ten steps", FadeIn(C, L), FadeIn(tx("reward only here", 30, YELLOW, (5, -.2))), C[9].animate.set_fill(YELLOW, .8))
        with self.beat(1):
            self.cue("stuck in the same", *[c.animate.set_fill(GREEN, .8) for c in C[:3]], C[3].animate.set_fill(RED, .9))
            for _ in range(3):
                self.play(Indicate(C[3], color=RED), run_time=.6)
        with self.beat(2):
            self.cue("to take over for", FadeIn(Arrow([-1.8, -2.4, 0], [-1.8, .1, 0], buff=0, color=PURPLE, stroke_width=10), tx("a person takes over for a moment", 36, PURPLE, (1.9, -1.6))))
            self.play(C[3].animate.set_fill(GREEN, .8), run_time=.5)
            self.cue("That's the next paper", FadeIn(tx("next: HIL-SERL", 38, YELLOW, (0, -3.1))))
