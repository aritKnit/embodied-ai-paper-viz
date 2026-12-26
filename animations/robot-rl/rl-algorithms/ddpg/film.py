"""DDPG: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/rl-algorithms/ddpg.md
Build:   python tools/build_film.py ddpg -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "ddpg"


class S01(F):
    section, heading = 1, "Throwing away good data"

    def construct(self):
        with self.beat(0):
            pi = box("on-policy learner", (0, .8), 3.6, 1.1, YELLOW, 32)
            cs = VGroup(*[card(at=(-4.6 + 2.3 * i, -1.6)) for i in range(5)])
            self.show(pi)
            self.play(LaggedStart(*[FadeIn(c) for c in cs], lag_ratio=.1), run_time=.9)
            self.until("discards it")
            self.play(cs.animate.set_color(DIM).set_opacity(.15).shift(DOWN * 1), run_time=1)
        self.wipe()
        with self.beat(1):
            c = card(at=(0, 1.2), w=4, h=1.2, size=54)
            self.show(c)
            for ph, x, n in (("In this state", -3.9, "state"), ("I applied", -1.3, "torque"), ("I got this", 1.3, "reward"), ("and I landed", 3.9, "next state")):
                self.cue(ph, FadeIn(tx(n, 34, BLUE, (x, -.3))), t=.35)
            self.cue("That's a fact", FadeIn(tx("a fact about the world", 40, YELLOW, (0, -1.7))))
        with self.beat(2):
            self.wipe()
            sh = VGroup(*[Line([-5.5, y, 0], [5.5, y, 0], color=DIM, stroke_width=4) for y in (-.05, -1.25, -2.45)])
            bk = VGroup(*[card("", (-5.2 + .4 * i, y + .5), interpolate_color(ManimColor(BLUE), ManimColor(PURPLE), (i * 7 % 10) / 10), .32, .85) for y in (-.05, -1.25, -2.45) for i in range(27)])
            self.show(sh, tx("a library of facts", 38, BLUE, (0, 2)))
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .3) for b in bk], lag_ratio=.02), run_time=3)
            self.cue("Q-learning", FadeIn(tx("Q-learning", 44, YELLOW, (0, -3.2))))


class S02(F):
    section, heading = 2, "Q-learning in one minute"

    def construct(self):
        with self.beat(0):
            q = box("$Q$", (0, 1), 1.8, 1.4, BLUE, 56)
            i1, i2, o = tx("state $s$", 34, at=(-4, 1.4)), tx("action $a$", 34, at=(-4, .6)), tx("total future reward", 34, GREEN, (4.4, 1))
            self.show(q)
            self.cue("You give it", FadeIn(i1, i2), GrowArrow(arrow((-3, 1.4), (-.95, 1.2))), GrowArrow(arrow((-3, .6), (-.95, .8))))
            self.cue("and it returns", FadeIn(o), GrowArrow(arrow((.95, 1), (2.6, 1))))
            b = VBars([(f"$a_{i + 1}$", v, GREEN if i == 2 else DIM, "") for i, v in enumerate((.4, .55, .9, .3))], (0, -2.1), .7, 1.8, 1.2)
            self.cue("Try each", *[a for i in range(4) for a in b.grow(i)[:2]], t=.9)
        with self.beat(1):
            self.wipe()
            e = eq("Q(s,a)", r"\ \leftarrow\ ", "r", "+", r"\gamma", r"\max_{a'}", r"Q(s',a')", size=58, at=(0, 1))
            self.until("The value of what")
            self.play(FadeIn(e[0]), run_time=.5)
            self.cue("must equal the reward", FadeIn(e[1:3]))
            self.cue("plus the discounted", FadeIn(e[3:]))
            self.until("If the two sides")
            nl = NumberLine([0, 1, 1], length=8, color=DIM, include_ticks=False).move_to([0, -1.3, 0])
            l, r = Dot(nl.n2p(.2), color=YELLOW, radius=.13), Dot(nl.n2p(.8), color=GREEN, radius=.13)
            self.show(nl, l, r, tx("left side", 28, YELLOW).next_to(l, DOWN), tx("right side", 28, GREEN).next_to(r, DOWN), t=.4)
            self.play(l.animate.move_to(nl.n2p(.65)), run_time=1)
        with self.beat(2):
            c = card(at=(-4.5, 2.6))
            self.show(c)
            self.cue("it doesn't matter", FadeIn(tx("collected by anyone", 32, BLUE).next_to(c, RIGHT, buff=.3)))
            self.cue("off-policy", FadeIn(tx("off-policy learning", 42, YELLOW, (0, -2.8))))
        with self.beat(3):
            self.play(e[5].animate.set_color(RED), run_time=.4)
            self.cue("There's a maximum", Circumscribe(e[5], color=RED))
            self.wipe(keep=(e,))
            b = VGroup(*[Circle(radius=.24, color=DIM, stroke_width=3).move_to([-5.1 + .6 * i, -1.4, 0]) for i in range(18)])
            self.cue("up to eighteen", FadeIn(b, tx("18 buttons", 32, DIM, (0, -2.4))), t=.4)
            self.play(LaggedStart(*[Indicate(x, color=YELLOW) for x in b], lag_ratio=.15), run_time=2)


class S03(F):
    section, heading = 3, "The maximum we can't take"

    def construct(self):
        with self.beat(0):
            a = arm((2.2, -.7, -.5, -.5, -.4, -.3, -.3), (-3.6, -2.2), (.8, .7, .7, .6, .5, .4, .35), scale=1.15)
            self.show(a)
            n = [3 ** k for k in range(1, 8)]
            lab = eq("3", size=80, color=YELLOW, at=(3, .6))
            self.cue("Three choices per joint", FadeIn(tx("push, pull, nothing", 34, DIM, (3, 2)), lab))
            self.until("Three to the power")
            for k, v in enumerate(n[1:], 2):
                new = eq(f"3^{k}={v:,}".replace(",", "{,}"), size=80, color=YELLOW, at=(3, .6))
                self.play(FadeOut(lab), FadeIn(new), run_time=.25)
                lab = new
        with self.beat(1):
            self.show(tx("for every state, at every step", 34, at=(3, -.6)))
            self.cue("Finer bins", FadeIn(eq(r"10^7,\ 100^7,\ \ldots", size=48, color=RED, at=(3, -1.7))))
        with self.beat(2):
            self.wipe()
            p = Plot((-3, 3), (0, 1.2), 9, 3.8, (0, -.3), "action")
            ph = ValueTracker(0)
            f = lambda x: .55 + .4 * np.sin(x + ph.get_value()) * np.exp(-x * x / 12) + .12 * np.cos(2.3 * x - ph.get_value())
            c = always_redraw(lambda: p.fn(f, BLUE, 5))
            self.show(p, c)
            for k in range(3):
                x = ValueTracker(-2.2)
                d = always_redraw(lambda x=x: Dot(p.p(x.get_value(), f(x.get_value())), color=YELLOW, radius=.13))
                self.add(d)
                xs = np.linspace(-2.2, 2.5, 300)
                self.play(x.animate.set_value(xs[np.argmax([f(v) for v in xs])]), run_time=1.5)
                if k < 2:
                    self.remove(d)
                    self.play(ph.animate.increment_value(.9), run_time=.4)
            self.cue("too slow", FadeIn(tx("too slow: an optimisation at every time step", 34, RED, (0, 2.5))))
        with self.beat(3):
            self.show(tx("the states look nearly the same. Why start again?", 36, YELLOW, (0, -3)))


class S04(F):
    section, heading = 4, "Learn the maximiser"

    def construct(self):
        with self.beat(0):
            m, q = box(r"actor $\mu$", (-2.2, 1.6), 2.4, 1.1, YELLOW, 36), box("critic $Q$", (2.6, 1.6), 2.4, 1.1, BLUE, 36)
            s = tx("state", 34, at=(-5.4, 1.6))
            a1, a2 = arrow(s, m), arrow(m, q, YELLOW)
            al = tx("one action", 28, YELLOW).next_to(a2, UP, buff=.1)
            self.show(m, s, a1)
            self.cue("whose job is", FadeIn(a2, al, q))
        p = Plot((-3, 3), (0, 1.2), 7, 3, (-2.6, -1.9), "action")
        f = lambda x: 1.05 * np.exp(-(x - 1.1) ** 2 / 2.4)
        with self.beat(1):
            c = p.fn(f, BLUE, 5)
            self.cue("Q is a neural", FadeIn(p), Create(c), t=.9)
            d = p.dot(-.8, f(-.8), r=.14)
            sl = (f(-.79) - f(-.8)) / .01
            v = Arrow(p.p(-.8, f(-.8)), p.p(.1, f(-.8) + .9 * sl), buff=0, color=GREEN, stroke_width=7)
            self.cue("if I had pushed", FadeIn(d), GrowArrow(v))
        with self.beat(2):
            self.show(eq(r"\nabla_a Q", size=42, color=GREEN).next_to(v.get_end(), UP, buff=.12), t=.4)
            self.until("Then the chain rule")
            back = CurvedArrow(q.get_bottom() + LEFT * .3, m.get_bottom() + RIGHT * .3, angle=-.9, color=GREEN, stroke_width=6)
            self.play(Create(back), run_time=.8)
            e = eq(r"\nabla_\theta J=", r"\nabla_aQ(s,a)", r"\cdot", r"\nabla_\theta\mu(s)", size=40, at=(4.1, -1.2))
            e[1].set_color(GREEN), e[3].set_color(YELLOW)
            self.cue("How Q changes", FadeIn(e[:2]))
            self.cue("times how the action", FadeIn(e[2:]))
        with self.beat(3):
            self.wipe()
            l, r = tx("policy gradient", 36, BLUE, (-3.6, 2.4)), tx("DDPG", 36, YELLOW, (3.6, 2.4))
            rng = np.random.default_rng(3)
            pts = VGroup(*[VGroup(Dot([x, y, 0], radius=.07, color=GREEN if x + y > -3.4 else RED), tx("$+$" if x + y > -3.4 else "$-$", 26, GREEN if x + y > -3.4 else RED).move_to([x + .2, y + .16, 0]))
                          for x, y in zip(rng.uniform(-5.4, -1.8, 16), rng.uniform(-1.2, 1.6, 16))])
            self.show(l, pts)
            self.cue("Here the critic", FadeIn(r), GrowArrow(Arrow([2.6, -.8, 0], [4.8, 1.2, 0], buff=0, color=GREEN, stroke_width=9)), t=.8)
            self.cue("One vector", FadeIn(tx("one number per joint", 32, GREEN, (3.6, -1.5))))
            self.cue("There's no log", FadeIn(eq(r"\log\pi", size=56, at=(3.6, -2.7))), t=.4)
            self.play(Create(cross((3.6, -2.7), RED, 2)), run_time=.4)


class S05(F):
    section, heading = 5, "By hand, once"

    def construct(self):
        p = Plot((-.2, 3.4), (-4.2, .4), 7, 4.6, (-3, -.7), "action $a$, in state $s=1$", xt=(1, (2, "2"), 3))
        f = lambda a: -(a - 2) ** 2
        with self.beat(0):
            self.show(eq(r"Q=-(a-2s)^2", size=44, color=BLUE, at=(-3, 2.5)), p)
            self.play(Create(p.fn(f, BLUE, 5, 0, 3.4)), run_time=1)
            self.cue("The actor is", FadeIn(eq(r"\mu(s)=\theta\, s", size=44, color=YELLOW, at=(3.8, 2.5))))
            self.cue("It starts at", FadeIn(eq(r"\theta=0.5", size=44, color=YELLOW, at=(3.8, 1.6))))
        th = ValueTracker(.5)
        with self.beat(1):
            d = always_redraw(lambda: Dot(p.p(th.get_value(), f(th.get_value())), color=YELLOW, radius=.13))
            self.cue("The actor says", FadeIn(d))
            v = Arrow(p.p(.5, f(.5)), p.p(1.05, f(.5) + .55 * 3), buff=0, color=GREEN, stroke_width=7)
            e = eq(r"\frac{\partial Q}{\partial a}=-2(0.5-2)=3", size=40, color=GREEN, at=(3.8, .4))
            self.cue("The slope of", GrowArrow(v), Write(e), t=1)
            self.until("With a learning")
            rows = [eq(rf"\theta\leftarrow{s}", size=44, color=YELLOW, at=(3.8, -.8 - .7 * i)) for i, s in enumerate(("0.5+0.1\\cdot3=0.80", "1.04", "1.23"))]
            self.play(FadeOut(v), run_time=.2)
            for ph, val, r in zip(("theta becomes", "Then one point zero", "Then one point two"), (.8, 1.04, 1.232), rows):
                self.until(ph)
                self.play(th.animate.set_value(val), FadeIn(r), run_time=.9)
            self.until("It climbs")
            self.play(th.animate.set_value(1.95), run_time=1.5)
        with self.beat(2):
            self.wipe()
            bs, ar = flow(["system", r"gain $\theta$"], .8, 2.6, 1.1, 2, [BLUE, YELLOW], 36)
            bk = CurvedArrow(bs[1].get_bottom(), bs[0].get_bottom(), angle=-1.2, color=DIM, stroke_width=5)
            self.show(bs, ar)
            self.play(Create(bk), FadeIn(tx("state", 28, DIM).next_to(ar[0], UP, buff=.1), tx("torque", 28, DIM, (0, -1.4))), run_time=.7)
            self.cue("the answer would", FadeIn(tx("linear system, quadratic cost: the LQR gain", 38, YELLOW, (0, -2.6))))


class S06(F):
    section, heading = 6, "Two reasons it explodes"

    def construct(self):
        with self.beat(0):
            a, b = box("1. the data", (-3, 0), 3.6, 1.2, BLUE, 40), box("2. the target", (3, 0), 3.6, 1.2, RED, 40)
            self.cue("For two separate", FadeIn(a, b))
        self.wipe()
        with self.beat(1):
            p = Plot((0, 10), (-1, 1), 9, 1.8, (-1.4, 1.7), "", "robot data")
            f = lambda x: .7 * np.sin(.7 * x) + .15 * np.sin(2 * x)
            pts = VGroup(*[p.dot(x, f(x), BLUE, .05) for x in np.linspace(0, 10, 90)])
            self.show(p, pts)
            self.cue("almost copies", FadeIn(SurroundingRectangle(pts[30:42], color=RED), tx("nearly identical", 28, RED).next_to(pts[30:42], DOWN, buff=.45)))
            self.until("Store a million")
            buf = box("", (-1.4, -1.9), 9, 1.7, BLUE)
            rng = np.random.default_rng(2)
            q = VGroup(*[Dot([-5.6 + 8.4 * rng.random(), -2.55 + 1.3 * rng.random(), 0], radius=.05, color=BLUE) for _ in range(90)])
            self.show(buf, t=.3)
            self.play(TransformFromCopy(pts, q), run_time=1.2)
            self.cue("random draws", *[q[i].animate.set_color(YELLOW).scale(2) for i in rng.choice(90, 14, False)], t=.5)
            self.cue("replay buffer", FadeIn(tx("replay buffer", 34, YELLOW, (5, -1.9))))
        with self.beat(2):
            self.wipe()
            e = eq("Q", r"\ \leftarrow\ ", r"r+\gamma\,", "Q", size=80, at=(0, .8))
            e[0].set_color(YELLOW), e[3].set_color(YELLOW)
            self.play(Write(e), run_time=1)
            self.until("The thing we chase")
            self.play(Create(CurvedArrow(e[0].get_bottom() + DOWN * .1, e[3].get_bottom() + DOWN * .1, angle=1.1, color=RED, stroke_width=6)), run_time=.8)
            self.show(tx("change one, and the other moves too", 34, RED, (0, -1.6)))
        with self.beat(3):
            self.wipe()
            w = [1.0]
            for _ in range(100):
                w.append(w[-1] + .1 * (.99 * 2 * w[-1] - w[-1]))
            t = ValueTracker(0)
            val = lambda: float(np.interp(t.get_value(), range(101), w))
            base = Line([-6, -2.4, 0], [1, -2.4, 0], color=DIM)
            hh = lambda v: min(4.7, .9 * v)
            b1 = always_redraw(lambda: Rectangle(width=1.4, height=hh(val()), stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-4.2, -2.4, 0], aligned_edge=DOWN))
            b2 = always_redraw(lambda: Rectangle(width=1.4, height=hh(2 * val()), stroke_width=0, fill_color=PURPLE, fill_opacity=.9).move_to([-1, -2.4, 0], aligned_edge=DOWN))
            self.cue("Two states", FadeIn(base, b1, b2, eq("w", size=44, color=BLUE, at=(-4.2, -2.9)), eq("2w", size=44, color=PURPLE, at=(-1, -2.9))))
            self.cue("All rewards", FadeIn(tx("rewards 0, so the answer is $w=0$", 32, GREEN, (3.9, 2.3))))
            u = eq(r"w\leftarrow w+0.1(0.99\cdot2w-w)", size=36, at=(3.9, 1.4))
            self.cue("The first state looks", FadeIn(u))
            num = always_redraw(lambda: eq(rf"w={val():,.1f}".replace(",", "{,}"), size=64, color=RED).move_to([3.9, -.4, 0]))
            cnt = always_redraw(lambda: tx(f"{int(t.get_value())} updates", 32, DIM).move_to([3.9, -1.5, 0]))
            self.show(num, cnt, t=.3)
            self.until("So w goes up")
            self.play(t.animate.set_value(8), run_time=3, rate_func=linear)
            self.until("After a hundred")
            self.play(t.animate.set_value(100), run_time=2.6, rate_func=linear)


class S07(F):
    section, heading = 7, "Chase a slow copy"

    def construct(self):
        with self.beat(0):
            n = VGroup(box("actor", (-4.4, 1.3), 2.2, 1, YELLOW, 34), box("critic", (-1.2, 1.3), 2.2, 1, BLUE, 34))
            g = VGroup(box("actor, copy", (-4.4, -1.3), 2.2, 1, DIM, 30), box("critic, copy", (-1.2, -1.3), 2.2, 1, DIM, 30))
            self.show(n)
            self.cue("Keep a second", TransformFromCopy(n, g))
            y = eq(r"y=r+\gamma\,", r"Q'", r"(s',", r"\mu'", r"(s'))", size=42, at=(3.7, 1.3))
            y[1].set_color(YELLOW), y[3].set_color(YELLOW)
            self.cue("Compute the targets", Write(y), t=1)
            self.cue("move the copy", *[GrowArrow(arrow(a, b, YELLOW)) for a, b in zip(n, g)], FadeIn(eq(r"\theta'\leftarrow0.001\,\theta+0.999\,\theta'", size=38, color=YELLOW, at=(3.7, -1.3))))
        with self.beat(1):
            self.wipe()
            p = Plot((0, 2000), (0, 1.1), 9, 4, (0, -.4), "updates", "copy has moved", xt=(693, 2000), yt=(.5, 1))
            self.play(FadeIn(p), Create(p.fn(lambda x: 1 - .999 ** x, YELLOW, 5)), run_time=1.6)
            self.play(Create(DashedLine(p.p(693, 0), p.p(693, .5), color=INK)), FadeIn(p.dot(693, .5, r=.12), tx("halfway after 693", 32).next_to(p.p(693, .5), RIGHT, buff=.3)), run_time=.7)
            self.cue("nearly ordinary", FadeIn(tx("nearly fixed labels: ordinary regression", 34, GREEN, (0, 2.7))))
        with self.beat(2):
            self.wipe()
            w, c, hist = 1.0, 1.0, [1.0]
            for _ in range(100):
                w += .1 * (.99 * 2 * c - w)
                c += .001 * (w - c)
                hist.append(w)
            v = [1.0]
            for _ in range(100):
                v.append(v[-1] * 1.098)
            p = Plot((0, 100), (0, 6), 8, 4.4, (-1, -.4), "updates", "$w$ (should be 0)", yt=(2, 4))
            self.show(p)
            k = 20
            self.play(Create(p.line(range(k), v[:k], RED, 5)), FadeIn(tx("chasing itself: 11,488", 30, RED).move_to(p.p(45, 5.4))), run_time=1)
            self.play(Create(p.line(range(101), hist, GREEN, 5)), run_time=1.5)
            self.show(tx(f"slow copy: {hist[-1]:.2f}", 32, GREEN).move_to(p.p(82, 2.9)), t=.4)
            self.cue("still rising", FadeIn(tx("slower,\\\\not solved", 34, YELLOW, (5.4, 0))))
            self.cue("It doesn't prove", FadeIn(tx("no proof of convergence", 32, DIM, (0, -3.5))))
        with self.beat(3):
            self.wipe()
            self.show(tx("Ablation: remove one ingredient", 36, DIM, (0, 1.2)))
            self.cue("Without target", FadeIn(tx("no target networks: very poor in many environments", 40, RED, (0, 0))))


class S08(F):
    section, heading = 8, "A policy that never explores"

    def construct(self):
        with self.beat(0):
            p = Plot((-3, 3), (0, 1.2), 9, 3.4, (0, -.6), "action")
            f = lambda x: .5 * np.exp(-(x + 1.4) ** 2 / .5) + 1.05 * np.exp(-(x - 1.5) ** 2 / .5)
            self.play(FadeIn(p), Create(DashedVMobject(p.fn(f, DIM, 4), num_dashes=60)), FadeIn(p.dot(-1.4, f(-1.4), r=.15)), run_time=1)
            self.cue("So it never finds", FadeIn(tx("better, never tried", 32, GREEN).move_to(p.p(1.5, 1.25))))
        with self.beat(1):
            self.wipe()
            self.show(eq(r"a=\mu(s)+", r"\text{noise}", size=64, color=YELLOW, at=(0, .7)))
            self.cue("The critic doesn't", FadeIn(tx("the critic doesn't mind: a transition is a fact", 36, at=(0, -.8))))
        with self.beat(2):
            self.wipe()
            rng = np.random.default_rng(8)
            N = 300
            e = rng.normal(size=N)
            ou = np.zeros(N)
            for i in range(1, N):
                ou[i] = .85 * ou[i - 1] + .2 * e[i]
            wh = e * ou.std()

            def mass(u):
                x, v, o = 0., 0., []
                for a in u:
                    v = .92 * v + .06 * a
                    x += v
                    o.append(x)
                return np.array(o)
            xw, xo = mass(wh), mass(ou)
            m = 1.1 * np.abs(xo).max()
            for y, u, x, n, c in ((1.2, wh, xw, "independent noise", BLUE), (-1.9, ou, xo, "noise with memory", YELLOW)):
                a, b = Plot((0, N), (-1.2, 1.2), 5.6, 2, (-3.3, y), "", n), Plot((0, N), (-m, m), 5.6, 2, (3.4, y), "", "joint position")
                self.until("But independent" if c == BLUE else "So the paper uses")
                self.show(a, b, t=.4)
                self.play(Create(a.line(range(N), u, c, 2)), Create(b.line(range(N), x, c, 5)), run_time=2.2, rate_func=linear)
            self.cue("After eight steps", FadeIn(eq(r"0.85^8\approx0.27", size=36, at=(0, -3.6))))
        with self.beat(3):
            pass


class S09(F):
    section, heading = 9, "The complete loop"

    def construct(self):
        with self.beat(0):
            n = ["act, with noise", "store", "draw 64 old ones", "targets from copies", "fit critic", "move actor", "move copies"]
            bs, ar = ring(n, (0, -.3), 4.5, 2.4, 2.9, .85, [YELLOW, BLUE, BLUE, DIM, BLUE, YELLOW, DIM], 28)
            for i, ph in enumerate(("Act, with", "Store the", "Draw sixty", "Compute targets", "Fit the critic", "Move the actor", "Move the slow")):
                self.cue(ph, FadeIn(bs[i], ar[i]), t=.4, lead=.1)
            self.cue("Repeat", FadeIn(tx("every time step", 34, YELLOW, (0, -.3))), t=.4)
        with self.beat(1):
            self.show(eq(r"\text{actor }10^{-4},\quad\text{critic }10^{-3}", size=34, at=(0, -1)))
        with self.beat(2):
            self.wipe()
            t = VGroup(tx("raw inputs", 34, DIM, (-3.4, 2.2)), tx("normalised", 34, GREEN, (3.4, 2.2)))
            nm = ("angle", "velocity", "distance")
            A = VGroup(*[VGroup(tx(a, 30).move_to([-5.6, 1 - 1.2 * i, 0]), Rectangle(width=w, height=.4, stroke_width=0, fill_color=BLUE, fill_opacity=.8).move_to([-4.5, 1 - 1.2 * i, 0], aligned_edge=LEFT)) for i, (a, w) in enumerate(zip(nm, (.5, 3.4, .12)))])
            B = VGroup(*[Rectangle(width=1.6, height=.4, stroke_width=0, fill_color=GREEN, fill_opacity=.8).move_to([2.6, 1 - 1.2 * i, 0], aligned_edge=LEFT) for i in range(3)])
            self.show(t[0], A)
            self.cue("So they normalise", FadeIn(t[1]), TransformFromCopy(VGroup(*[a[1] for a in A]), B))
        with self.beat(3):
            self.wipe()
            g = VGroup(box("critic", (0, 1.5), 2.2, 1, DIM), box("copies", (3.6, 1.5), 2.2, 1, DIM), box("replay", (-3.6, 1.5), 2.2, 1, DIM))
            m = box(r"actor $\mu$", (0, -.6), 3, 1.3, YELLOW, 44)
            self.show(g, m, t=.4)
            self.play(FadeOut(g, shift=UP), run_time=1)
            self.show(tx("state", 36, at=(-4, -.6)), arrow((-3.3, -.6), (-1.6, -.6)), arrow((1.6, -.6), (3.2, -.6)), tx("torques", 36, at=(4.1, -.6)), tx("about 130,000 parameters, one pass", 32, DIM, (0, -2)))


class S10(F):
    section, heading = 10, "The evidence, and the famous failure"

    def construct(self):
        with self.beat(0):
            nl = NumberLine([0, 1.4, 1], length=9, color=DIM, include_ticks=False).move_to([0, .4, 0])
            self.show(tx("20+ simulated tasks, one set of hyperparameters", 36, at=(0, 2.3)))
            self.cue("Zero is a random", FadeIn(nl, Dot(nl.n2p(0), color=DIM), tx("0: random", 30, DIM).next_to(nl.n2p(0), DOWN)))
            self.cue("One is a planner", FadeIn(Dot(nl.n2p(1), color=BLUE), tx("1: planner with true physics", 30, BLUE).next_to(nl.n2p(1), DOWN)))
            self.cue("On several tasks", FadeIn(Dot(nl.n2p(1.2), color=YELLOW, radius=.13), tx("DDPG, several tasks", 30, YELLOW).next_to(nl.n2p(1.2), UP)))
            self.cue("two and a half million", FadeIn(tx(r"within 2.5M steps, about 20$\times$ fewer than DQN on Atari", 32, at=(0, -1.8))))
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(4)
            for x, n, s, b, c in ((-3.5, "simple task", .04, 0, GREEN), (3.5, "harder task", .15, .15, RED)):
                p = Plot((0, 1), (0, 1.2), 4.6, 3.8, (x, -.4), "actual return", "critic's estimate")
                a = rng.uniform(.05, .95, 50)
                self.show(p, p.fn(lambda v: v, DIM, 3), VGroup(*[p.dot(u, np.clip(u + b + rng.normal(0, s), 0, 1.2), c, .055) for u in a]), tx(n + " (sketch)", 32, c, (x, 2.6)), t=1)
                self.until("On harder")
        with self.beat(2):
            self.wipe()
            p = Plot((-3, 3), (0, 1.8), 10, 4.8, (0, -.5), "action")
            tr = lambda x: 1.0 * np.exp(-(x + 1) ** 2 / 1.2)
            le = lambda x: tr(x) + 1.5 * np.exp(-(x - 1.6) ** 2 / .12)
            self.show(p)
            self.play(Create(p.fn(tr, GREEN, 5)), FadeIn(tx("true $Q$", 32, GREEN).move_to(p.p(-2.3, 1.1))), run_time=.8)
            self.cue("If the critic is wrong", Create(p.fn(le, RED, 4)), FadeIn(tx("learned $Q$", 32, RED).move_to(p.p(2.4, 1.5))), t=1)
            x = ValueTracker(-1)
            d = always_redraw(lambda: Dot(p.p(x.get_value(), le(x.get_value())), color=YELLOW, radius=.15))
            self.show(d, t=.2)
            self.until("that's exactly")
            self.play(x.animate.set_value(1.6), run_time=1.8)
            self.cue("the error feeds", FadeIn(tx("target computed here too", 30, YELLOW).move_to(p.p(-.1, 1.7))))
        with self.beat(3):
            self.show(tx("overestimation", 40, RED, (0, 2.8)), t=.4)
            self.until("Take two critics")
            l2 = lambda v: tr(v) * 1.05 + .9 * np.exp(-(v + 2.6) ** 2 / .05) * .5
            self.play(Create(p.fn(l2, BLUE, 4)), run_time=.7)
            self.cue("believe the lower", Create(p.fn(lambda v: min(le(v), l2(v)), YELLOW, 8)), t=1.2)
            self.cue("That's soft", FadeIn(tx("next: SAC", 38, YELLOW).move_to(p.p(-.1, 1.35))), t=.4)
