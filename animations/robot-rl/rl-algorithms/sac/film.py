"""SAC: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/rl-algorithms/sac.md
Build:   python tools/build_film.py sac -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "sac"


class Chart(VGroup):
    """The 2 by 2 chart that opens and closes the film."""

    def __init__(self):
        super().__init__()
        self.ax = VGroup(Arrow([-4, -2.8, 0], [4.4, -2.8, 0], buff=0, color=DIM), Arrow([-4, -2.8, 0], [-4, 2.6, 0], buff=0, color=DIM),
                         tx("reuses old data", 30, DIM, (3, -3.25)), tx("stable across seeds", 30, DIM, (-4, 2.9)))
        self.ppo, self.ddpg = box("PPO", (-2.1, 1.3), 2, 1, BLUE, 36), box("DDPG", (2.4, -1.4), 2, 1, RED, 36)
        self.empty = DashedVMobject(RoundedRectangle(width=2, height=1, corner_radius=.12, color=YELLOW).move_to([2.4, 1.3, 0]), num_dashes=30)


class S01(F):
    section, heading = 1, "Same code, five seeds"

    def construct(self):
        rng = np.random.default_rng(5)
        p = Plot((0, 3), (0, 1), 8.5, 4.4, (0, -.3), "million steps", "score (illustration)", xt=(1, 2, 3))
        with self.beat(0):
            self.show(p)
            x = np.linspace(0, 3, 120)
            ends = (.92, .6, .33, .08, .05)
            self.until("Run it five")
            cs = [p.line(x, np.clip(e / (1 + np.exp(-3.2 * (x - .9 - .25 * i))) + .03 + np.cumsum(rng.normal(0, .007, 120)), .01, 1), c, 4) for i, (e, c) in enumerate(zip(ends, (GREEN, YELLOW, BLUE, RED, PURPLE)))]
            self.play(*[Create(c) for c in cs], run_time=2.5)
            for ph, y, t, c in (("One run walks", .93, "walks", GREEN), ("One hops", .33, "hops on the spot", BLUE), ("One falls", .1, "falls over", RED)):
                self.cue(ph, FadeIn(tx(t, 28, c).move_to(p.p(3.08, y), aligned_edge=LEFT)), t=.35)
        with self.beat(1):
            pass
        self.wipe()
        c = Chart()
        with self.beat(2):
            self.show(c.ax)
            self.cue("PPO is stable", FadeIn(c.ppo))
            self.cue("On the other", FadeIn(c.ddpg))
        with self.beat(3):
            self.show(c.empty, tx("?", 60, YELLOW, (2.4, 1.3)))


class S02(F):
    section, heading = 2, "The sharp point"

    def construct(self):
        b = VBars([("action 1", 1.0, BLUE, "1.0"), ("action 2", .9, BLUE, "0.9")], (-2.5, -.6), 1.5, 3.4, 2.8, 1.25)
        with self.beat(0):
            self.until("one action")
            self.show(b)
        with self.beat(1):
            d = Dot(b.rows[0][1].get_top() + UP * .75, color=YELLOW, radius=.16)
            self.cue("But the actor commits", FadeIn(d, scale=2), FadeIn(tx("the actor", 28, YELLOW).next_to(d, LEFT, buff=.2)))
            self.cue("The second is never", b.rows[1][1].animate.set_fill(DIM, .4), FadeIn(tx("never tried again", 30, RED, (3.6, .4))))
            tr = DashedVMobject(Rectangle(width=1.5, height=3.4 * 1.2 / 1.25, color=GREEN).move_to(b.rows[1][1], aligned_edge=DOWN), num_dashes=40)
            self.cue("so its estimate", Create(tr), FadeOut(b.rows[1][2]), FadeIn(tx("truth: 1.2", 32, GREEN).next_to(tr, UP, buff=.15)))
        with self.beat(2):
            self.show(tx("largest error = best-looking action", 32, RED, (3.4, 2.6)))
        with self.beat(3):
            self.wipe()
            self.show(eq(r"a=\mu(s)", r"+\ \text{noise}", size=60, at=(0, 1.3)))
            self.cue("What if the randomness", FadeIn(eq(r"a\sim\pi(\cdot\mid s)", size=68, color=YELLOW, at=(0, -.3))))
            self.cue("don't commit further", FadeIn(tx("commit only as far as the evidence goes", 36, at=(0, -1.8))))


class S03(F):
    section, heading = 3, "Pay for keeping options open"

    def construct(self):
        with self.beat(0):
            e = eq(r"J=\sum_t\mathbb E\big[\,r(s_t,a_t)", r"+\,\alpha", r"\,\mathcal H(\pi(\cdot\mid s_t))", r"\big]", size=52, at=(0, 2.2))
            e[1].set_color(YELLOW), e[2].set_color(PURPLE)
            self.play(Write(e[0]), run_time=1)
            self.cue("add the entropy", Write(e[1:]), t=1.4)
        with self.beat(1):
            s = eq(r"\pi^*(a\mid s)\ \propto\ e^{\,Q(s,a)/\alpha}", size=52, color=GREEN, at=(0, .7))
            self.cue("e to the Q", Write(s), t=1.2)
        q2 = ValueTracker(.9)
        sm = lambda: 1 / (1 + np.exp(1 - q2.get_value()))   # share of action 2
        y0 = -3
        with self.beat(2):
            base = Line([-3.4, y0, 0], [3.4, y0, 0], color=DIM)
            r1 = always_redraw(lambda: Rectangle(width=1.6, height=max(.01, 2.4 * (1 - sm())), stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-1.7, y0, 0], aligned_edge=DOWN))
            r2 = always_redraw(lambda: Rectangle(width=1.6, height=max(.01, 2.4 * sm()), stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([1.7, y0, 0], aligned_edge=DOWN))
            l1 = always_redraw(lambda: tx(rf"{100 * (1 - sm()):.0f}\%", 36).next_to([-1.7, y0 + .1, 0], UP))
            l2 = always_redraw(lambda: tx(rf"{100 * sm():.0f}\%", 36).next_to([1.7, y0 + .1, 0], UP))
            t = always_redraw(lambda: eq(rf"Q=1.0\ \text{{and}}\ {q2.get_value():.1f}", size=38, color=DIM).move_to([5, -2, 0]))
            self.cue("With alpha one", FadeIn(base, r1, r2, l1, l2, t))
            self.until("clearly terrible")
            self.play(q2.animate.set_value(-3), run_time=2)
        with self.beat(3):
            self.play(q2.animate.set_value(.9), run_time=1.5)


class S04(F):
    section, heading = 4, "The dial hidden in the reward"

    def construct(self):
        k = ValueTracker(1)
        sh = lambda: 1 / (1 + np.exp(-.1 * k.get_value()))
        with self.beat(0):
            nl = NumberLine([0, 20, 5], length=7, color=DIM, include_ticks=True).move_to([0, 2, 0])
            kn = always_redraw(lambda: Dot(nl.n2p(k.get_value()), color=YELLOW, radius=.17))
            lab = always_redraw(lambda: tx(f"reward scale {k.get_value():.0f}", 36, YELLOW).move_to([0, 2.65, 0]))
            self.show(nl, kn, lab, *[tx(str(v), 26, DIM).next_to(nl.n2p(v), DOWN, buff=.2) for v in (1, 5, 20)])
        y0 = -2.7
        with self.beat(1):
            base = Line([-6, y0, 0], [0, y0, 0], color=DIM)
            rs = [always_redraw(lambda x=x, f=f: VGroup(Rectangle(width=1.7, height=3.6 * f(), stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([x, y0, 0], aligned_edge=DOWN),
                                                        tx(rf"{100 * f():.0f}\%", 36).move_to([x, y0 + 3.6 * f() + .3, 0]))) for x, f in ((-4.4, sh), (-1.6, lambda: 1 - sh()))]
            self.show(base, *rs)
            self.until("Multiply the values")
            self.play(k.animate.set_value(5), run_time=1)
            self.until("By twenty")
            self.play(k.animate.set_value(20), run_time=1.4)
        with self.beat(2):
            self.until("Too small")
            q1 = quad((3.4, -.9), .5, 1)
            t1 = tx("aimless", 34, RED, (3.4, -2.4))
            self.play(k.animate.set_value(1), FadeIn(q1, t1), run_time=.8)
            self.play(q1.animate.shift(RIGHT * .7), run_time=.5)
            self.play(q1.animate.shift(LEFT * 1), run_time=.5)
            self.until("Too large")
            t2 = tx("stuck early", 34, RED, (3.4, -2.4))
            self.play(k.animate.set_value(20), FadeOut(t1), FadeIn(t2), run_time=.8)
        with self.beat(3):
            self.hide(t2)
            self.cue("Five for most", k.animate.set_value(5), FadeIn(tx("5: most robots", 34, GREEN, (3.6, -2.4))))
            self.cue("and twenty for", FadeIn(tx("20: rllab humanoid", 34, GREEN, (3.6, -3.0))))
            self.cue("A later paper", FadeIn(tx(r"later: $\alpha$ tunes itself (1812.05905)", 32, YELLOW, (3.5, .9))))


class S05(F):
    section, heading = 5, "Values that include the future's freedom"

    def construct(self):
        with self.beat(0):
            e = eq(r"V(s)=\mathbb E_{a\sim\pi}\big[", r"Q(s,a)", r"-\log\pi(a\mid s)", r"\big]", size=52, at=(0, 2.3))
            e[1].set_color(BLUE), e[2].set_color(PURPLE)
            self.until("It's the average Q")
            self.play(Write(e), run_time=2)
        with self.beat(1):
            f = eq(r"V^*(s)=\log\sum_a e^{Q(s,a)}", size=46, color=GREEN, at=(-3.6, .6))
            self.cue("the logarithm of", Write(f), t=1)
            u = 2.3
            b = Line([1.2, -3, 0], [5.4, -3, 0], color=DIM)
            r1 = Rectangle(width=1.6, height=.952 * u, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([3.2, -3, 0], aligned_edge=DOWN)
            r2 = Rectangle(width=1.6, height=.692 * u, stroke_width=0, fill_color=PURPLE, fill_opacity=.9).next_to(r1, UP, buff=0)
            self.cue("The average value is", FadeIn(b), GrowFromEdge(r1, DOWN), FadeIn(tx("0.952", 34, BLUE).next_to(r1, LEFT, buff=.2)))
            self.cue("The entropy is", GrowFromEdge(r2, DOWN), FadeIn(tx("0.692", 34, PURPLE).next_to(r2, LEFT, buff=.2)))
            ln = DashedLine([1.2, -3 + 1.644 * u, 0], [5.4, -3 + 1.644 * u, 0], color=GREEN, stroke_width=4)
            self.cue("And the log of", Create(ln), FadeIn(tx("1.644", 36, GREEN).next_to(ln, RIGHT, buff=.15)))
        with self.beat(2):
            self.wipe(keep=(e,))
            d1 = VGroup(poly([[-6, 0], [-3.4, 0], [-3.4, 1], [-2.2, 1]], DIM, 5), poly([[-6, -.8], [-3.4, -.8], [-3.4, -1.8], [-2.2, -1.8]], DIM, 5), poly([[-2.2, .2], [-2.6, .2], [-2.6, -1], [-2.2, -1]], DIM, 5))
            d2 = VGroup(poly([[1, 0], [3.6, 0], [3.6, 1], [4.8, 1]], DIM, 5), poly([[1, -.8], [4.4, -.8], [4.4, .2], [4.8, .2]], DIM, 5))
            self.cue("A state with two", FadeIn(d1, d2, tx("two good exits", 32, GREEN, (-4, -2.6)), tx("one", 32, DIM, (3, -2.6)), Dot([-5.4, -.4, 0], color=YELLOW, radius=.14), Dot([1.6, -.4, 0], color=YELLOW, radius=.14)))
            self.cue("is worth more", FadeIn(eq(">", size=70, at=(-.7, -.4))))
        with self.beat(3):
            self.wipe(keep=(e,))
            self.play(Write(eq(r"Q(s,a)=r+\gamma\,\mathbb E_{s'}\big[\,V(s')\,\big]", size=54, at=(0, 0))), run_time=1.5)
            self.cue("Only now", FadeIn(tx("the soft value", 34, GREEN, (1.9, -1))))


class S06(F):
    section, heading = 6, "The policy we can sample"

    def construct(self):
        p = Plot((-3, 3), (0, 1.15), 7.5, 3.4, (-2.8, .6), "action")
        tar = lambda x: .75 * np.exp(-(x + 1.5) ** 2 / .5) + 1.0 * np.exp(-(x - 1.2) ** 2 / .5)
        with self.beat(0):
            self.play(FadeIn(p), Create(p.fn(tar, BLUE, 5)), run_time=1.2)
            self.show(tx(r"ideal: $e^{Q}$", 32, BLUE, (3.2, 1.9)), t=.4)
            self.cue("we can't sample", FadeIn(tx("can't sample from it", 32, RED, (3.2, 1.3))))
        with self.beat(1):
            m, s = ValueTracker(0), ValueTracker(1.2)
            g = always_redraw(lambda: p.fn(lambda x: min(1.15, 1 / max(s.get_value(), .9) * .95 * np.exp(-(x - m.get_value()) ** 2 / (2 * s.get_value() ** 2))), YELLOW, 5))
            self.cue("Pick a family", FadeIn(g))
            self.until("as close to the")
            self.play(m.animate.set_value(1.2), s.animate.set_value(.5), run_time=1.6)
            self.cue("the unknown constant", FadeIn(tx("the constant drops out", 32, GREEN, (3.6, .5))))
        with self.beat(2):
            e = eq(r"\min\ \mathbb E\big[", r"\log\pi", "-", "Q", r"\big]", size=52, at=(0, -2.6))
            e[1].set_color(PURPLE), e[3].set_color(BLUE)
            self.play(Write(e), run_time=1.2)
        with self.beat(3):
            self.wipe()
            f = eq("a=", r"\mu", "+", r"\sigma", r"\,\varepsilon", size=64, at=(0, 2.3))
            f[1:4].set_color(YELLOW), f[4].set_color(PURPLE)
            self.until("Draw standard noise")
            self.play(Write(f), run_time=1.3)
            q = Plot((-3, 3), (0, 1.2), 9, 3.2, (0, -1.4), "action")
            h = lambda x: 1.05 * np.exp(-(x - 1.3) ** 2 / 2.2)
            rng = np.random.default_rng(3)
            xs = np.clip(-.9 + .5 * rng.normal(size=9), -2.6, .3)
            ds = VGroup(*[q.dot(x, h(x), YELLOW, .1) for x in xs])
            self.play(FadeIn(q), Create(q.fn(h, BLUE, 5)), FadeIn(ds), run_time=1)
            ar = VGroup(*[Arrow(q.p(x, h(x)), q.p(x + .4, h(x + .4)), buff=0, color=GREEN, stroke_width=4) for x in xs])
            self.cue("the gradient flows", *[GrowArrow(a) for a in ar])
            nx = xs + .9
            self.play(*[d.animate.move_to(q.p(x, h(x))) for d, x in zip(ds, nx)], FadeOut(ar), run_time=1.4)
            self.cue("a cloud of points", FadeIn(tx("DDPG's gradient, for a cloud instead of a point", 34, at=(0, .95))))


class S07(F):
    section, heading = 7, "A detail that breaks implementations"

    def construct(self):
        p = Plot((-3, 3), (-1.15, 1.15), 7, 4.6, (-2.9, -.3), "raw sample $u$", "", yt=((-1, "-1"), (1, "1")))
        with self.beat(0):
            self.show(p)
            self.cue("So squash", Create(p.fn(np.tanh, YELLOW, 6)), FadeIn(eq(r"a=\tanh(u)", size=50, color=YELLOW, at=(3.7, 2.4))), t=1.2)
        with self.beat(1):
            self.until("a wide range")
            us = np.linspace(-3, 3, 13)
            v = VGroup(*[Line(p.p(u, 0), p.p(u, np.tanh(u)), color=FAINT, stroke_width=2) for u in us],
                       *[Line(p.p(0, np.tanh(u)), p.p(u, np.tanh(u)), color=BLUE, stroke_width=2, stroke_opacity=.7) for u in us])
            self.play(LaggedStart(*[Create(m) for m in v], lag_ratio=.04), run_time=1.6)
            self.cue("the density there is", FadeIn(tx("packed near the limits", 32, BLUE, (3.7, 1.5))))
        with self.beat(2):
            u, a = .5, np.tanh(.5)
            self.cue("The raw sample", FadeIn(p.dot(u, 0, GREEN, .11)))
            rows = [eq(r"u=0.5:\ \log\mathcal N=-1.04", size=38, at=(3.8, .5)), eq(r"a=\tanh(0.5)=0.46", size=38, color=YELLOW, at=(3.8, -.3)),
                    eq(r"-\log(1-a^2)=+0.24", size=38, color=BLUE, at=(3.8, -1.1)), eq(r"\log\pi(a\mid s)=-0.80", size=44, color=GREEN, at=(3.8, -2.1))]
            for ph, r in zip(("Its log density", "The action is the", "Subtract the log", "So the log prob"), rows):
                self.cue(ph, FadeIn(r))
                if ph == "The action is the":
                    self.play(FadeIn(p.dot(u, a, YELLOW, .12)), run_time=.3)
        with self.beat(3):
            self.cue("the entropy is wrong", rows[2].animate.set_color(RED), Circumscribe(rows[2], color=RED), t=1)
            self.cue("live at the limits", FadeIn(tx("joints slamming into their stops? look here", 32, RED, (3.4, -3.1))))


class S08(F):
    section, heading = 8, "Two critics, and one step"

    def construct(self):
        p = Plot((-3, 3), (0, 1.7), 9.5, 4.4, (0, -.6), "action")
        tr = lambda x: .95 * np.exp(-(x + .2) ** 2 / 2)
        q1 = lambda x: tr(x) + .9 * np.exp(-(x - 1.9) ** 2 / .04)
        q2 = lambda x: tr(x) * 1.05 + .8 * np.exp(-(x + 1.8) ** 2 / .05)
        with self.beat(0):
            self.play(FadeIn(p), Create(p.fn(q1, RED, 4, n=400)), run_time=1.2)
        with self.beat(1):
            self.play(Create(p.fn(q2, BLUE, 4, n=400)), run_time=1)
            self.cue("take the lower", Create(p.fn(lambda x: min(q1(x), q2(x)), YELLOW, 8, n=400)), t=1.4)
            self.cue("slightly pessimistic", FadeIn(eq(r"\min(Q_1,\,Q_2)", size=46, color=YELLOW, at=(0, 2.4))))
            self.cue("from work published", FadeIn(tx("Fujimoto et al., 2018", 26, DIM, (4.8, 2.4))))
        with self.beat(2):
            self.wipe()
            n = ["1 step in the world", "store it", "draw 256", "update critics", "update policy", "target: 0.5\\%"]
            bs, ar = ring(n, (0, -.3), 4.3, 2.3, 3, .9, [GREEN, BLUE, BLUE, BLUE, YELLOW, DIM], 30)
            for i, ph in enumerate(("Take one step", "and store", "Draw two hundred", "One gradient step for", "one for the policy", "and move the slow")):
                self.cue(ph, FadeIn(bs[i], ar[i]), t=.35, lead=.1)
            self.cue("One step of world", FadeIn(lines("world: 1", "learning: 1", size=36, color=YELLOW, at=(0, -.3))))
        with self.beat(3):
            self.wipe()
            h = HBars([("SAC", 1_000_000, YELLOW, "1,000,000 updates of 256"), ("PPO", 156_160, BLUE, "156,160 updates of 64")], (0, .3), 5.5, .7, 1.4, 1_000_000, 34)
            self.show(tx("per million environment steps", 34, DIM, (0, 2.3)), t=.4)
            self.play(*h.grow(0), run_time=.8)
            self.cue("PPO makes", *h.grow(1))
            self.cue("The data is", FadeIn(tx("data is precious, compute isn't", 38, GREEN, (0, -2.2))))


class S09(F):
    section, heading = 9, "The evidence"

    def construct(self):
        with self.beat(0):
            t = table([("", "DDPG", "SAC"), ("easier robots", "learns", "learns"), ("Ant", "", ""), ("Humanoid (Gym)", "", ""), ("Humanoid (rllab)", "", "")], (0, 0), (4.4, 2.6, 2.6), .95, 38)
            self.show(t)
            self.until("DDPG makes no")
            self.play(*[Create(cross((t[0][1].get_x(), t[i][0].get_y()))) for i in (2, 3, 4)], run_time=.8)
            self.until("SAC learns them")
            self.play(*[Create(tick((t[0][2].get_x(), t[i][0].get_y()))) for i in (2, 3, 4)], run_time=.6)
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(1)
            x = np.linspace(0, 1, 60)
            A, B = Plot((0, 1), (0, 1), 5.2, 3.8, (-3.5, -.4), "training", ""), Plot((0, 1), (0, 1), 5.2, 3.8, (3.5, -.4), "training", "")
            for P, n, es, c, ph in ((A, "deterministic (sketch)", (.95, .8, .45, .1, .05), RED, "deterministic variant"), (B, "stochastic (sketch)", (.93, .9, .87, .85, .82), GREEN, "With the stochastic")):
                self.until(ph)
                self.show(P, tx(n, 34, c, (P.get_center()[0], 2.6)), t=.4)
                self.play(*[Create(P.line(x, np.clip(e / (1 + np.exp(-9 * (x - .45))) + np.cumsum(rng.normal(0, .006, 60)), 0, 1), c, 3)) for e in es], run_time=1.6)
        with self.beat(2):
            self.wipe()
            rng = np.random.default_rng(2)
            pts = VGroup(*[Dot([*(rng.normal(0, .8, 2) * [1.6, 1]), 0], radius=.06, color=BLUE) for _ in range(120)])
            self.show(pts, tx("training: the whole cloud", 36, BLUE, (0, 2.8)))
            self.cue("Taking the mean", FadeIn(Dot(color=YELLOW, radius=.2), scale=3), pts.animate.set_opacity(.25), FadeIn(tx("testing: the mean", 36, YELLOW, (0, -2.9))))


class S10(F):
    section, heading = 10, "Where it leaves us"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["fresh data", "replay buffer", "critic"], 1.2, 2.8, 1.1, 1, [GREEN, BLUE, YELLOW], 36)
            self.until("The critic is still")
            self.show(bs, ar)
            self.until("Take away the fresh")
            self.play(Create(cross(ar[0].get_center()[:2], RED, 1.6)), bs[0].animate.set_opacity(.2), run_time=.6)
            p = Plot((0, 1), (0, 1), 6, 2.2, (0, -1.9), "", "critic's estimate")
            self.show(p, t=.3)
            self.play(Create(p.fn(lambda x: .1 * np.exp(2.3 * x), RED, 5)), run_time=1.4)
        with self.beat(1):
            self.wipe()
            self.until("A follow-up")
            g = Line([-6, -1.2, 0], [6, -1.2, 0], color=DIM)
            v = ValueTracker(0)
            q = always_redraw(lambda: quad((-4 + 1.1 * v.get_value(), -.24), 5 * v.get_value(), 1.2))
            self.show(g, q, tx("real robot, about 2 hours", 44, YELLOW, (0, 1.8)))
            self.play(v.animate.set_value(5.5), run_time=4.5, rate_func=linear)
        with self.beat(2):
            self.wipe()
            c = Chart()
            self.show(c.ax, c.ppo, c.ddpg)
            self.cue("Put it in the", FadeIn(box("SAC", (2.4, 1.3), 2, 1, YELLOW, 40), scale=1.3))
