"""Dactyl: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/dactyl.md
Build:   python tools/build_film.py dactyl -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "dactyl"


def grip(at=(0, 0), c=0.0, s=1.3, cube=True, letter="A", faces=(BLUE, YELLOW, RED)):
    g = VGroup(hand(at, c, s))
    if cube:
        g.add(cube3((at[0], at[1] + .85 * s), .62 * s, faces, letter=letter))
    return g


class S01(F):
    section, heading = 1, "Try to turn a cube"

    def construct(self):
        t = ValueTracker(0)
        H = always_redraw(lambda: grip((-3.6, -1.1), np.sin(3 * t.get_value()), 1.6))
        with self.beat(0):
            self.show(H)
            self.until("Watch what your")
            n = [(1.6, 1.6), (3.4, 2.1), (5.2, 1.6), (5.6, -.2)]
            c = (3.6, -.4)
            nd = VGroup(*[Dot([*p, 0], radius=.17, color=BLUE) for p in n], Dot([*c, 0], radius=.26, color=YELLOW))
            lab = tx("fingers touching the cube", 30, DIM, (3.6, -1.6))
            on = lambda k: [i for i in range(4) if (k >> i) & 1]
            ed = VGroup()
            self.play(FadeIn(nd, lab), run_time=.3)
            for k in (7, 5, 13, 11, 14, 6, 7):
                e2 = VGroup(*[Line([*n[i], 0], [*c, 0], color=GREEN, stroke_width=7) for i in on(k)])
                self.play(FadeOut(ed), FadeIn(e2), t.animate.increment_value(1), run_time=.7)
                ed = e2
        with self.beat(1):
            self.cue("Twenty-four joints", FadeIn(tx("24 joints, 20 actuators", 40, YELLOW, (3.6, -2.3))))
            self.cue("The number of combinations", t.animate.increment_value(3), t=2.5)
        with self.beat(2):
            self.cue("a real hand breaks", FadeIn(tx("the real hand breaks in hours, learning takes years", 32, RED, (0, -3.4))))
        with self.beat(3):
            self.wipe(keep=(H,))
            self.show(tx("The simulator is wrong.", 44, RED, (2.8, .7)))
            self.cue("we have no other", FadeIn(tx("And we have no other choice.", 40, at=(2.8, -.3))))


class S02(F):
    section, heading = 2, "Calibrate, and it still fails"

    def construct(self):
        with self.beat(0):
            self.show(grip((-3.8, -1), 0, 1.3), grip((3.8, -1), 0, 1.3, faces=(DIM, DIM, DIM), letter=""), tx("real", 34, INK, (-3.8, 1.9)), tx("simulated", 34, BLUE, (3.8, 1.9)))
            self.cue("two hundred and sixty-four", FadeIn(tx("264 parameters", 40, YELLOW, (0, .1)), DoubleArrow([-1.6, -.5, 0], [1.6, -.5, 0], buff=0, color=YELLOW)))
        with self.beat(1):
            self.cue("it's excellent", FadeIn(tick((3.8, -2.8), s=1.6)))
            self.cue("about one rotation", FadeIn(tx("mean 1.1, median 0", 38, RED, (-3.8, -2.9))))
        with self.beat(2):
            self.wipe()
            nl = Line([-5.5, 0, 0], [5.5, 0, 0], color=DIM, stroke_width=5)
            self.show(nl, tx("grip force", 32, DIM, (0, -2.4)))
            sm = VGroup(DashedLine([-.6, -1, 0], [-.6, 1.2, 0], color=BLUE, stroke_width=5), tx("enough in\\\\simulation", 30, BLUE, (-2, 1.4)))
            rl = VGroup(DashedLine([.5, -1, 0], [.5, 1.2, 0], color=RED, stroke_width=5), tx("enough in\\\\reality", 30, RED, (1.7, 1.4)))
            self.cue("the simulated friction is", FadeIn(sm, rl))
            d = Dot([4.5, 0, 0], color=YELLOW, radius=.2)
            self.play(FadeIn(d), run_time=.3)
            self.play(d.animate.move_to([-.45, 0, 0]), run_time=1.6)
            self.cue("on the edge", FadeIn(tx("the policy", 32, YELLOW, (-1.75, -.45))))
            self.cue("reality is on the", FadeIn(tx("on the real hand, the cube slides", 34, RED, (0, -1.5))))
        with self.beat(3):
            self.cue("a physical one", FadeIn(tx("the network uses any accident of the simulator", 34, YELLOW, (0, -3.2))))


class S03(F):
    section, heading = 3, "A new physics for every episode"

    def construct(self):
        rng = np.random.default_rng(9)
        with self.beat(0):
            N = [("cube size", r"$\pm5\%$", "five percent larger"), ("mass", r"$\pm50\%$", "Masses vary"), ("friction", r"$\pm30\%$", "Friction by"), ("damping", r"$\times3$ or $\div3$", "Joint damping"), ("gravity", "a push", "Even gravity")]
            X = [-5.2 + 2.6 * i for i in range(5)]
            die = lambda x: VGroup(RoundedRectangle(width=1.3, height=1.3, corner_radius=.2, color=INK, fill_color=PANEL, fill_opacity=1), *[Dot([dx * .33, dy * .33, 0], radius=.1, color=YELLOW) for dx, dy in [[(0, 0)], [(-1, 1), (1, -1)], [(-1, 1), (0, 0), (1, -1)], [(-1, 1), (1, 1), (-1, -1), (1, -1)], [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)]][rng.integers(5)]]).move_to([x, 1.4, 0])
            self.until("roll the dice")
            D = [die(x) for x in X]
            self.play(*[SpinInFromNothing(d) for d in D], run_time=.9)
            for x, (a, b, ph) in zip(X, N):
                self.cue(ph, FadeIn(tx(a, 30, DIM, (x, .35)), tx(b, 34, YELLOW, (x, -.2))), t=.35)
        with self.beat(1):
            U = [("gear play", "The real motors"), ("lost markers", "lose a marker"), ("late actions", "one step late"), ("random pushes", "random little forces")]
            for i, (a, ph) in enumerate(U):
                self.cue(ph, FadeIn(box(a, (-4.95 + 3.3 * i, -1.7), 3, .9, PURPLE, 32)), t=.4)
        with self.beat(2):
            self.play(*[Transform(d, die(x)) for d, x in zip(D, X)], run_time=.6)
            self.cue("live with not knowing", FadeIn(tx("live with not knowing", 42, GREEN, (0, -3))))
        with self.beat(3):
            self.wipe()
            b = VBars([("nothing\\\\randomised", 1.1, DIM, "1.1"), ("no physical\\\\variation", 3.5, RED, "3.5"), ("no unmodelled\\\\effects", 3.5, RED, "3.5"), ("no observation\\\\noise", 15.1, BLUE, "15.1"), ("everything", 18.8, GREEN, "18.8")], (0, -.4), 1.4, 4, 2.6, 21, 28)
            self.show(tx("rotations on the real hand, mean of 10 trials, large spread", 30, DIM, (0, 2.9)), b.base, t=.4)
            self.cue("three and a half rotations", *b.grow(1), *b.grow(4))
            self.cue("also three and a half", *b.grow(2))
            self.cue("Without observation noise", *b.grow(3))
            self.play(*b.grow(0), run_time=.4)


class S04(F):
    section, heading = 4, "What the policy sees, and what its teacher sees"

    def construct(self):
        a, c = box("actor", (-3.6, 2.2), 3.4, .9, YELLOW, 40), box("critic", (3.6, 2.2), 3.4, .9, BLUE, 40)
        rows = ["5 fingertip positions", "cube position", "rotation still missing"]
        ex = ["all joint angles", "all velocities", "true orientation"]
        L = lambda t, x, i, col: tx(t, 34, col, (x, 1.2 - .62 * i))
        with self.beat(0):
            self.show(a)
            for i, (t, ph) in enumerate(zip(rows, ("five fingertip", "the position of the cube", "the rotation that's"))):
                self.cue(ph, FadeIn(L(t, -3.6, i, INK)), t=.4)
        with self.beat(1):
            self.cue("we know everything", FadeIn(tx("the simulator knows everything", 34, GREEN, (0, -3.2))))
        with self.beat(2):
            self.cue("there are two networks", FadeIn(c))
            cs = VGroup(*[L(t, 3.6, i, INK) for i, t in enumerate(rows)], *[L(t, 3.6, i + 3, GREEN) for i, t in enumerate(ex)])
            self.cue("give the critic everything", LaggedStart(*[FadeIn(m) for m in cs], lag_ratio=.2), t=1.6)
            self.cue("less noisy", FadeIn(eq(r"\hat A_t\ \text{from}\ V(s^{\text{full}})", size=40, color=BLUE, at=(-3.6, -1.6))))
        with self.beat(3):
            self.cue("asymmetric actor-critic", FadeOut(c, cs), FadeIn(tx("on the robot, the critic\\\\is simply gone", 36, DIM, (3.6, .4))))


class S05(F):
    section, heading = 5, "The policy itself"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["inputs", "layer: 1,024", "LSTM: 512", "20 targets"], 1.6, 2.7, 1.1, .7, [DIM, BLUE, PURPLE, YELLOW], 36)
            for i, ph in enumerate(("The inputs go", "a thousand and twenty-four", "an LSTM", "a target angle")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])), t=.4)
        rng = np.random.default_rng(2)
        with self.beat(1):
            H = VGroup()
            for j in range(20):
                p = rng.dirichlet(np.ones(11) * .8)
                k = rng.choice(11, p=p)
                o = np.array([-5.7 + 1.2 * (j % 10), -.9 - 1.35 * (j // 10), 0])
                H.add(VGroup(*[Rectangle(width=.08, height=max(.02, 1.7 * min(p[i], .55)), stroke_width=0, fill_color=YELLOW if i == k else BLUE, fill_opacity=1).move_to(o + [.09 * i - .1, 0, 0], aligned_edge=DOWN) for i in range(11)]))
            self.cue("twenty small lotteries", LaggedStart(*[FadeIn(h) for h in H], lag_ratio=.05), t=1.5)
            self.cue("Two hundred and twenty", FadeIn(eq(r"20\times11=220", size=42, color=GREEN, at=(-3, -3.1))))
            self.cue("eleven to the twenty", FadeIn(eq(r"11^{20}\approx6.7\times10^{20}", size=42, color=RED, at=(3, -3.1))))
        with self.beat(2):
            self.wipe()
            p1, p2 = Plot((-3, 3), (0, 1.1), 5, 2.8, (-3.6, .2), "action", ""), Plot((-3, 3), (0, 1.1), 5, 2.8, (3.6, .2), "action", "")
            self.cue("A Gaussian has one", FadeIn(p1, p1.fn(lambda x: np.exp(-x * x / 2.2), BLUE, 6), tx("one peak", 34, BLUE, (-3.6, 2.4))))
            v = [.1, .5, .95, .4, .1, .03, .1, .45, .9, .5, .1]
            bb = VGroup(*[Rectangle(width=.36, height=2.55 * h, stroke_width=1, stroke_color=BLACK, fill_color=YELLOW, fill_opacity=.9).move_to(p2.p(-2.5 + .5 * i, 0), aligned_edge=DOWN) for i, h in enumerate(v)])
            self.cue("Bins can have two", FadeIn(p2, bb, tx("two peaks", 34, YELLOW, (3.6, 2.4))))
        with self.beat(3):
            self.play(Write(eq(r"\log\pi(a\mid o)=\sum_{j=1}^{20}\log p_{j,a_j}", size=54, at=(0, -2.6))), run_time=1.3)


class S06(F):
    section, heading = 6, "The reward adds up"

    def construct(self):
        with self.beat(0):
            e = eq(r"r_t=d_t-d_{t+1}", size=60, at=(0, 2.4))
            self.cue("the angle to the goal", Write(e), t=1)
            self.cue("Five points extra", FadeIn(tx("goal reached: $+5$", 38, GREEN, (-3.4, 1.3))))
            self.cue("Minus twenty", FadeIn(tx("cube dropped: $-20$", 38, RED, (3.4, 1.3))))
        p = Plot((0, 10), (0, 3), 7.4, 3, (-2, -1.4), "time", "angle to goal")
        y = [2.6, 2.1, 2.4, 1.7, 1.2, 1.6, 1.0, .6, .9, .4, .1]
        with self.beat(1):
            self.show(p, t=.4)
            segs = [Line(p.p(i, y[i]), p.p(i + 1, y[i + 1]), color=GREEN if y[i + 1] < y[i] else RED, stroke_width=7) for i in range(10)]
            self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=.6), run_time=2.4)
            self.cue("Everything in the middle", Create(DashedLine(p.p(0, 2.6), p.p(10, 2.6), color=DIM)), GrowArrow(Arrow(p.p(10, 2.6), p.p(10, .1), buff=0, color=YELLOW)))
            self.cue("the angle at the start", FadeIn(eq(r"\sum_t r_t=d_0-d_T", size=48, color=YELLOW, at=(4.7, -1.2))))
        with self.beat(2):
            self.cue("up to fifty times", FadeIn(tx("up to 50 goals in a row", 34, GREEN, (4.7, -2.2))))
            self.cue("forty seconds ahead", FadeIn(eq(r"\tfrac{0.08\,\text{s}}{1-0.998}=40\,\text{s}", size=44, at=(4.7, -3.1))))


class S07(F):
    section, heading = 7, "Why it needs memory"

    def construct(self):
        with self.beat(0):
            b = VBars([("with memory", 18.8, GREEN, "18.8"), ("without", 4.7, RED, "4.7")], (0, -.4), 1.8, 4, 4, 21, 34)
            self.show(tx("rotations on the real hand", 32, DIM, (0, 2.8)), b.base, t=.4)
            self.play(*b.grow(0), run_time=.6)
            self.cue("to fewer than five", *b.grow(1))
        with self.beat(1):
            self.wipe()
            t = ValueTracker(0)
            H = always_redraw(lambda: grip((-3.4, -1.4), np.sin(4 * t.get_value()), 1.5, letter="?"))
            self.show(H)
            self.cue("Is this cube heavy", FadeIn(tx("heavy or light?", 40, BLUE, (2.8, 1.4))))
            self.cue("Is it slippery", FadeIn(tx("slippery?", 40, BLUE, (2.8, .6))))
            self.cue("how the cube reacted", t.animate.set_value(3), FadeIn(tx("see how it reacted\\\\to the last push", 40, YELLOW, (2.8, -.9))), t=2)
        with self.beat(2):
            self.wipe()
            rng = np.random.default_rng(1)
            z = np.cumsum(rng.normal(0, .5, (8, 40)), axis=1)
            z = (z - z.min()) / (z.max() - z.min())
            G = VGroup(*[Rectangle(width=.26, height=.24, stroke_width=0, fill_color=interpolate_color(ManimColor(BLUE), ManimColor(YELLOW), z[r, c]), fill_opacity=.9).move_to([-5.07 + .26 * c, 2.2 - .24 * r, 0]) for c in range(40) for r in range(8)])
            self.show(tx("memory state over 5 seconds (illustration)", 28, DIM, (0, 2.85)))
            self.play(LaggedStart(*[FadeIn(G[8 * c:8 * c + 8]) for c in range(40)], lag_ratio=.06), run_time=2)
            p = Plot((0, 5), (50, 100), 10.2, 2.2, (0, -1.8), "seconds", r"probe: larger than average? (\% correct, sketch)", xt=(5,), yt=(50, 80))
            self.cue("After five seconds", FadeIn(p))
            self.cue("In eighty percent", Create(p.fn(lambda x: 50 + 30 * (1 - np.exp(-.9 * x)) / (1 - np.exp(-4.5)), GREEN, 6)), t=1.2)
        with self.beat(3):
            self.cue("adaptation emerges", FadeIn(tx("random worlds + memory = adaptation", 34, YELLOW, (3.6, -3.6))))


class S08(F):
    section, heading = 8, "A hundred years"

    def construct(self):
        with self.beat(0):
            h = HBars([("one fixed world", 3, BLUE, "3 years"), ("everything randomised", 100, YELLOW, "100 years")], (.6, 1.6), 5.2, .7, 1.3, 100, 34)
            self.cue("about three years", *h.grow(0))
            self.cue("about a hundred years", *h.grow(1))
        with self.beat(1):
            bs, ar = flow(["6,000+ cores\\\\simulate", "8 GPUs\\\\learn"], -1.2, 3.2, 1.2, 1.6, [BLUE, PURPLE], 34, x=-2)
            self.cue("More than six thousand", FadeIn(bs, ar))
            self.cue("two years of experience", FadeIn(tx("50 hours:\\\\2 years per hour", 40, GREEN, (4.6, -1.2))))
        with self.beat(2):
            self.wipe()
            cam = VGroup(*[VGroup(RoundedRectangle(width=.9, height=.6, corner_radius=.08, color=BLUE), Circle(.16, color=BLUE)).move_to([-5.4, 1.5 - 1.3 * i, 0]) for i in range(3)])
            n = box("pose network", (-1.6, .2), 3, 1.2, YELLOW, 36)
            self.cue("Three cameras", FadeIn(cam, n, *[arrow((-4.8, 1.5 - 1.3 * i), n) for i in range(3)]))
            self.cue("a million rendered", FadeIn(tx("1M rendered images", 30, DIM, (-1.6, -.9))))
            self.cue("five degrees", FadeIn(arrow(n, (1.5, .2)), tx(r"off by $\approx5^\circ$ and 9 mm", 38, at=(4.2, .2))))
            self.cue("fifteen successes on", FadeIn(tx("cameras 15, motion tracking 19", 38, GREEN, (0, -2.2))))
        with self.beat(3):
            self.cue("twelve times a second", FadeIn(tx("12 Hz on the real hand, no fine-tuning", 38, YELLOW, (0, -3))))


class S09(F):
    section, heading = 9, "What came out, and what it cost"

    def construct(self):
        with self.beat(0):
            t = ValueTracker(0)
            H = always_redraw(lambda: grip((-3.6, -1.1), np.sin(3 * t.get_value()), 1.6))
            self.show(H)
            for i, (n, ph) in enumerate((("tip pinch", "a tip pinch"), ("tripod grip", "a tripod grip"), ("finger walking", "it walks its fingers"), ("using gravity", "it lets gravity"))):
                self.cue(ph, FadeIn(tx(n, 38, YELLOW, (3.4, 1.7 - .8 * i))), t=.4)
            self.cue("No human ever", t.animate.set_value(3), FadeIn(tx("nobody demonstrated these", 34, GREEN, (3.4, -1.8))), t=2.5)
        with self.beat(1):
            self.wipe()
            p = Plot((0, 52), (0, 1), 9.5, 3.8, (0, -.3), "successes in one trial (0 to 50)", "", xt=(0, 13, 19, 50))
            self.show(p)
            self.cue("the median is fifty", GrowFromEdge(Rectangle(width=.5, height=3.2, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to(p.p(50, 0), aligned_edge=DOWN), DOWN), FadeIn(tx("simulation: median 50, the cap", 32, BLUE).move_to(p.p(38, 1.08))))
            self.cue("it's thirteen", GrowFromEdge(Rectangle(width=.14, height=2.4, stroke_width=0, fill_color=YELLOW).move_to(p.p(13, 0), aligned_edge=DOWN), DOWN), FadeIn(tx("real: median 13", 32, YELLOW).move_to(p.p(10, .8))))
            self.cue("The mean is nineteen", FadeIn(p.dot(19, .25, YELLOW, .13), DoubleArrow(p.p(1.5, .25), p.p(36, .25), buff=0, color=YELLOW, stroke_width=4, tip_length=.2), tx("mean 19, spread just as large", 30, YELLOW).move_to(p.p(25, .38))))
        with self.beat(2):
            self.cue("from zero to thirteen", FadeIn(tx(r"median, before and after randomisation: 0 $\to$ 13", 34, GREEN, (0, -3.4))))
        with self.beat(3):
            self.wipe()
            for i, (n, ph, c) in enumerate((("can't make the model right? make it uncertain", "make it uncertain", YELLOW), ("critic: everything. actor: only what's real", "Give the critic", BLUE), ("give the policy a memory", "give the policy a memory", GREEN))):
                self.cue(ph, FadeIn(tx(n, 42, c, (0, 1.2 - 1.2 * i))))
