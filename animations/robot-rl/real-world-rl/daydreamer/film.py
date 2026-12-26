"""DayDreamer: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/real-world-rl/daydreamer.md
Build:   python tools/build_film.py daydreamer -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "daydreamer"


def dice(at, seed=0, rows=4, cols=8, s=.2, c=YELLOW):
    """The latent state: 32 little dice, shaded by the face they show."""
    r = np.random.default_rng(seed)
    g = VGroup(*[Square(s * .9, stroke_width=1, stroke_color=c, fill_color=c, fill_opacity=.1 + .85 * r.random()).move_to([s * (j - (cols - 1) / 2), s * ((rows - 1) / 2 - i), 0]) for i in range(rows) for j in range(cols)])
    return g.move_to([*at, 0])


class S01(F):
    section, heading = 1, "On its back"

    def construct(self):
        g = Line([-6.5, -1.6, 0], [6.5, -1.6, 0], color=DIM, stroke_width=5)
        t = ValueTracker(0)
        with self.beat(0):
            up = always_redraw(lambda: quad((-2.6, -1.1), 0, 1.4).rotate(PI + .07 * np.sin(9 * t.get_value()), about_point=np.array([-2.6, -1.1, 0])))
            self.show(g, up)
            self.play(t.animate.set_value(3), run_time=4, rate_func=linear)
        with self.beat(1):
            v = ValueTracker(0)
            w = always_redraw(lambda: quad((-2.6 + v.get_value(), -.5), 5 * v.get_value(), 1.4))
            self.play(FadeOut(up), FadeIn(w), FadeIn(tx("one hour later", 38, YELLOW, (0, 2))), run_time=.5)
            self.play(v.animate.set_value(3.4), run_time=2, rate_func=linear)
        with self.beat(2):
            self.wipe()
            x = lambda n: -4.6 + 1.25 * (np.log10(n) - 1)
            mk = lambda y, n, c, s, name: VGroup(Rectangle(width=x(n) + 4.6, height=.7, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-4.6, y, 0], aligned_edge=LEFT), tx(s, 38, c).next_to([x(n), y, 0], RIGHT, buff=.25), tx(name, 32, DIM).move_to([-4.6, y + .65, 0], aligned_edge=LEFT))
            self.cue("a hundred and forty-seven", FadeIn(mk(1, 147e6, BLUE, "147,000,000", "walking in simulation, steps")))
            self.cue("seventy-two thousand", FadeIn(mk(-1, 72e3, YELLOW, "72,000", "this robot, 1 hour at 20 Hz")))
            self.show(tx("log scale; the simulated task is harder", 28, DIM, (0, -2.4)), t=.3)
        with self.beat(3):
            self.cue("practising somewhere", FadeIn(tx("or it practises where we can't see", 42, GREEN, (0, -3.2))))


class S02(F):
    section, heading = 2, "Two ways to use a second"

    def construct(self):
        s = box("1 second\\\\of data", (-5, 0), 2.6, 1.5, BLUE, 38)
        A = [box("PPO: use once, throw away", (2.2, 2), 7, 1, DIM, 36), box("SAC: keep it, ask the same question again", (2.2, 0), 7, 1, PURPLE, 34), box("model: a small copy of the world", (2.2, -2), 7, 1, GREEN, 36)]
        ar = [arrow(s, a.get_left()) for a in A]
        with self.beat(0):
            self.show(s)
            self.cue("PPO takes a", FadeIn(A[0], ar[0]))
            self.cue("Soft actor-critic keeps", FadeIn(A[1], ar[1]))
        with self.beat(1):
            self.cue("how the world works", s[0].animate.set_stroke(YELLOW, 6), FadeIn(tx("push down,\\\\the body rises", 30, YELLOW, (-5, -1.5))))
        with self.beat(2):
            self.cue("learn a model", FadeIn(A[2], ar[2]))
            self.cue("Try a thousand", LaggedStart(*[FadeIn(quad((-.6 + .8 * i, -3.1), i, .38, GREEN)) for i in range(9)], lag_ratio=.1), t=1.2)
        with self.beat(3):
            self.wipe()
            self.cue("A model is never", FadeIn(tx("A model is never quite right.", 44, at=(0, .7))))
            self.cue("exactly the places", FadeIn(tx("The policy will find the places where it's wrong.", 42, RED, (0, -.4))))


class S03(F):
    section, heading = 3, "A model that doesn't draw"

    def construct(self):
        with self.beat(0):
            im = VGroup(Rectangle(width=2.6, height=2, color=DIM, stroke_width=4), *[Line([-1.3 + .26 * i, -1, 0], [-1.3 + .26 * i, 1, 0], color=FAINT) for i in range(1, 10)], quad((0, -.3), .8, .7)).move_to([0, .6, 0])
            self.show(im)
            self.cue("The pattern on the", FadeIn(tx("wallpaper: irrelevant", 34, RED, (0, -1.1))))
            self.cue("the errors pile up", FadeIn(tx("predicted images fed back: errors pile up", 34, RED, (0, -1.9))))
        X = [-4.5, 0, 4.5]
        with self.beat(1):
            self.wipe()
            x, e = box("sensors", (-5.6, 1.8), 2, 1, BLUE, 34), box("encoder", (-2.8, 1.8), 2, 1, BLUE, 34)
            z = dice((.2, 1.8), 1)
            self.cue("An encoder turns", FadeIn(x, e, arrow(x, e)))
            self.cue("thirty-two little dice", FadeIn(z, arrow(e, (-.7, 1.8)), tx("memory + 32 dice, 32 faces", 30, YELLOW, (.2, .95))))
            self.cue("Only the code", FadeIn(tx("predict the code, not the picture", 34, GREEN, (0, 2.9))))
        with self.beat(2):
            d = box("decoder", (3, 1.8), 2, 1, DIM, 34)
            o = box("sensors", (5.8, 1.8), 2, 1, DIM, 34)
            ad = VGroup(arrow((1.1, 1.8), d), arrow(d, o))
            self.cue("A decoder is there", FadeIn(d, o, ad))
            self.cue("When the robot imagines", *[m.animate.set_opacity(.12) for m in (d, o, ad)])
        with self.beat(3):
            C = VGroup(*[dice((-5 + 3.3 * i, -1.6), i + 1) for i in range(4)])
            self.cue("Now you can run", FadeIn(C[0]))
            for i in range(3):
                self.play(FadeIn(C[i + 1], arrow((-4.1 + 3.3 * i, -1.6), (-2.6 + 3.3 * i, -1.6)), tx(f"$a_{i + 1}$", 32, GREEN, (-3.35 + 3.3 * i, -1.25)), tx(f"$r_{i + 1}$", 34, YELLOW, (-1.7 + 3.3 * i, -.8))), run_time=.45)
            self.cue("thousands of sequences", FadeIn(tx("thousands of these at once", 32, DIM, (0, -2.7))))


class S04(F):
    section, heading = 4, "Practising in the head"

    def construct(self):
        T = lambda x: -1.3 + .5 * np.sin(.8 * x)
        rng = np.random.default_rng(4)
        real = curve([[x, T(x), 0] for x in np.linspace(-6, 6, 60)], BLUE, 6)
        S = VGroup()
        ends = VGroup()
        for x in np.linspace(-5.4, 4.2, 9):
            for _ in range(4):
                a, b = rng.uniform(.3, 1.3), rng.uniform(-.25, .3)
                pts = [[x + 1.5 * t, T(x) + a * 1.7 * t + b * np.sin(5 * t) * t, 0] for t in np.linspace(0, 1, 15)]
                S.add(curve(pts, YELLOW, 2.5, .75))
                ends.add(Dot(pts[-1], color=GREEN, radius=.06))
        with self.beat(0):
            self.show(real, tx("real recording", 32, BLUE, (-4.6, -2.6)))
            self.cue("let the policy act", LaggedStart(*[Create(c) for c in S], lag_ratio=.03), t=2)
            self.cue("two hundred and forty thousand", FadeIn(eq(r"16{,}000\times15=240{,}000\ \text{imagined steps}", size=44, color=YELLOW, at=(0, 2.7))))
            self.cue("three hours of robot", FadeIn(tx("one update = 3 h 20 min of robot time", 32, DIM, (0, 2))))
        with self.beat(1):
            self.cue("less exact", FadeIn(tx("15 steps = 0.75 s: the model drifts further out", 34, RED, (0, -3.3))))
        with self.beat(2):
            self.cue("With a critic", FadeIn(ends), FadeIn(tx("critic: everything after", 32, GREEN, (4, -2.6))))
        with self.beat(3):
            self.wipe()
            C = VGroup(*[dice((-4.6 + 3 * i, .4), i + 3) for i in range(4)])
            f = VGroup(*[arrow((-3.7 + 3 * i, .4), (-2.5 + 3 * i, .4)) for i in range(3)])
            self.show(C, f)
            self.cue("We can differentiate", LaggedStart(*[Create(CurvedArrow([4.4 - 3 * i, -.2, 0], [1.6 - 3 * i, -.2, 0], angle=-.8, color=RED, stroke_width=6)) for i in range(3)], lag_ratio=.4), t=1.6)
            self.cue("through an imagined floor", FadeIn(tx("the gradient flows through the imagined floor", 38, RED, (0, -1.9))))


class S05(F):
    section, heading = 5, "The target, by hand"

    def construct(self):
        with self.beat(0):
            e = eq(r"V^\lambda_t=r_t+\gamma\big(", r"(1-\lambda)\,v(s_{t+1})", "+", r"\lambda V^\lambda_{t+1}", r"\big)", size=48, at=(0, 2.4))
            e[1].set_color(BLUE), e[3].set_color(YELLOW)
            self.cue("we mix the two", Write(e), t=1.4)
        X = [-3.4, 0, 3.4]
        with self.beat(1):
            self.show(tx("reward", 32, DIM, (-6, 1)), tx("critic, next", 32, BLUE, (-5.9, .1)), tx("target", 32, YELLOW, (-6, -1.4)), t=.4)
            self.cue("Reward zero, zero", *[FadeIn(tx(r, 44, at=(x, 1))) for r, x in zip("001", X)])
            self.cue("zero point five, zero", *[FadeIn(tx(v, 44, BLUE, (x, .1))) for v, x in zip(("0.5", "0.6", "0.8"), X)])
            self.cue("Both dials", FadeIn(eq(r"\gamma=\lambda=0.95", size=40, color=DIM, at=(5.7, -.6))))
        with self.beat(2):
            for x, v, w, ph in ((X[2], "1.76", r"1+0.95\cdot0.8", "The last step"), (X[1], "1.617", r"0.95(0.05\cdot0.6+0.95\cdot1.76)", "The middle one"), (X[0], "1.483", r"0.95(0.05\cdot0.5+0.95\cdot1.617)", "The first: one")):
                self.cue(ph, FadeIn(tx(v, 54, YELLOW, (x, -1.4)), eq(w, size=26, color=DIM, at=(x, -2.1))))
        with self.beat(3):
            self.cue("although nothing happens", FadeIn(tx("reward 0 here, and still worth 1.5", 36, GREEN, (0, -3.1))))


class S06(F):
    section, heading = 6, "Two threads"

    def construct(self):
        with self.beat(0):
            self.cue("the robot falls over", FadeIn(tx("the world doesn't wait", 44, RED, (0, 2.5))))
        with self.beat(1):
            a = VGroup(Line([-6, 1, 0], [6, 1, 0], color=DIM), *[Line([x, .8, 0], [x, 1.2, 0], color=YELLOW, stroke_width=5) for x in np.linspace(-6, 6, 25)])
            rng = np.random.default_rng(1)
            b = VGroup(Line([-6, -1.2, 0], [6, -1.2, 0], color=DIM), *[Line([x, -1.4, 0], [x, -1, 0], color=PURPLE, stroke_width=3) for x in np.sort(rng.uniform(-6, 6, 95))])
            self.cue("Twenty times a second", FadeIn(a, tx("on the robot: act, 20 Hz, always on time", 32, YELLOW, (-2.3, 1.65))))
            self.cue("The other thread lives", FadeIn(b, tx("on the graphics card: learn, without a break", 32, PURPLE, (-2.1, -1.9))))
            self.cue("the first one gets", *[GrowArrow(Arrow([x, -.9, 0], [x + .5, .75, 0], buff=0, color=GREEN, stroke_width=5)) for x in (-3, 1, 5)], FadeIn(tx("new weights", 30, GREEN, (2.6, 0))))
        with self.beat(2):
            self.cue("as many as it can", FadeIn(tx("learning steps per robot step: as many as it can", 34, at=(0, -2.7))))
        with self.beat(3):
            self.cue("you can copy", FadeIn(tx("SERL and HIL-SERL do the same", 34, DIM, (0, -3.4))))


class S07(F):
    section, heading = 7, "One hour"

    def construct(self):
        with self.beat(0):
            L = [("back up", "is your back up"), ("hips", "do the hips"), ("shoulders", "then the shoulders"), ("knees", "then the knees"), ("speed", "the speed")]
            C = [VGroup(Circle(.42, color=DIM, stroke_width=4), tx(n, 30, DIM, (0, -.75))).move_to([-4.8 + 2.4 * i, 2, 0]) for i, (n, _) in enumerate(L)]
            self.show(*C)
            for c, (_, ph) in zip(C, L):
                self.cue(ph, c[0].animate.set_fill(YELLOW, .9).set_stroke(YELLOW), c[1].animate.set_color(INK), t=.4)
        X = lambda m: -5 + 10 * m / 60
        with self.beat(1):
            self.show(Line([X(0), -1.6, 0], [X(60), -1.6, 0], color=DIM, stroke_width=5), *[tx(f"{m} min", 28, DIM, (X(m) + (.15 if m == 5 else 0), -2)) for m in (0, 5, 20, 60) if m != 0], t=.4)
            self.add(quad((X(0) - .6, -.8), 0, .7).rotate(PI))
            self.cue("it rolls over", FadeIn(quad((X(5) + .55, -.95), 0, .7, leg=(.25, .25))))
            self.cue("it stands", FadeIn(quad((X(20) + .4, -.65), 0, .7)))
            v = ValueTracker(0)
            q = always_redraw(lambda: quad((X(45) + 2 * v.get_value(), -.65 + .08 * abs(np.sin(6 * v.get_value()))), 8 * v.get_value(), .7))
            self.cue("it walks at the", FadeIn(q))
            self.play(v.animate.set_value(1.2), run_time=2, rate_func=linear)
        with self.beat(2):
            self.cue("push it with a pole", GrowArrow(Arrow([6.4, .8, 0], [5.2, -.3, 0], buff=0, color=RED, stroke_width=8)), FadeIn(tx("pushed", 30, RED, (6, 1.1))))
            self.cue("Within ten minutes", FadeIn(tx("10 more minutes: it holds its ground, or gets up", 34, GREEN, (0, -2.7))))
        with self.beat(3):
            self.cue("it learns to roll over", FadeIn(tx("SAC, same hour: rolls over, never stands", 34, RED, (0, -3.4))))


class S08(F):
    section, heading = 8, "Other bodies, same settings"

    def construct(self):
        with self.beat(0):
            self.show(arm((2, -1.2, -1.2), (-5.2, -.6), scale=1.2), *[Circle(.17, color=c, fill_color=c, fill_opacity=.8).move_to([x, -.45, 0]) for x, c in ((-4, RED), (-3.6, GREEN), (-3.2, BLUE))])
            self.cue("two and a half", FadeIn(tx("sorting balls\\\\2.5 per minute after 8 h", 32, YELLOW, (-4.3, -1.6))))
        with self.beat(1):
            self.cue("Another arm moves", FadeIn(arm((2, -1.2, -1.2), (-.8, -.6), scale=1.2, color=BLUE), tx("soft toy\\\\3.1 per minute, like a person", 32, BLUE, (0, -1.6))))
            self.cue("a small ball-shaped", FadeIn(Circle(.5, color=GREEN, fill_color=GREEN, fill_opacity=.4).move_to([4.4, -.1, 0]), Dot([4.55, 0, 0], color=INK), tx("ball robot finds a point\\\\model-free: just as good", 32, GREEN, (4.4, -1.6))))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 13), (0, 1.1), 9.5, 4, (0, -.1), "hours (sketch)", "performance")
            f = lambda x: .72 * (1 - np.exp(-x / 2.2)) if x < 7 else .15 + .75 * (1 - np.exp(-(x - 7) / 2.1))
            self.show(p)
            self.play(Create(p.fn(f, YELLOW, 6, 0, 6.99)), run_time=1)
            self.cue("the sun came up", FadeIn(p.vline(7, RED), tx("sunrise", 34, RED).move_to(p.p(7, 1.15))))
            self.cue("After five hours", Create(p.fn(f, GREEN, 6, 7.01, 13)), t=1.4)


class S09(F):
    section, heading = 9, "What it costs"

    def construct(self):
        with self.beat(0):
            self.show(tx("a new model for each robot and each task", 38, at=(0, 2)))
            self.cue("if it's wrong", FadeIn(tx("a wrong model: the policy practises nonsense", 38, RED, (0, 1.1))))
        with self.beat(1):
            self.cue("The robot throws", FadeIn(tx("the first hour isn't gentle: wear, interventions", 38, RED, (0, .2))))
        with self.beat(2):
            self.cue("leave out the model", FadeIn(box("a better model\\\\Dreamer", (-3.2, -1.8), 4.6, 1.4, YELLOW, 36), box("a helping hand\\\\SERL", (3.2, -1.8), 4.6, 1.4, GREEN, 36)))
        with self.beat(3):
            self.wipe()
            self.cue("experience is expensive", FadeIn(tx("Experience is expensive, imagination is cheap.", 44, YELLOW, (0, .6))))
            self.cue("As long as you check", FadeIn(tx("Check it against reality, again and again.", 42, at=(0, -.5))))
