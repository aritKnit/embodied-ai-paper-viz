"""TRPO: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/rl-algorithms/trpo.md
Build:   python tools/build_film.py trpo -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "trpo"


class S01(F):
    section, heading = 1, "The step that ruins the robot"

    def construct(self):
        with self.beat(0):
            t = tx("supervised learning", 34, GREEN, (-3.6, 2.6))
            d = box("fixed dataset", (-3.6, 1.5), 2.8, .8, GREEN)
            p = Plot((0, 10), (0, 1), 5, 2.4, (-3.6, -1.2), "steps", "loss")
            self.show(t, d, p)
            f = lambda x: .75 * np.exp(-x / 3) + .1 + .55 * np.exp(-(x - 4.6) ** 2 / .12)
            self.play(Create(p.fn(f, GREEN, 4, n=300)), run_time=4, rate_func=linear)
        with self.beat(1):
            self.show(tx("reinforcement learning", 34, YELLOW, (3.6, 2.6)))
            pi, da = box("policy", (1.9, 1.5), 2, .8, YELLOW), box("data", (5.3, 1.5), 2, .8, BLUE)
            a, b = CurvedArrow(pi.get_top() + RIGHT * .3, da.get_top() + LEFT * .3, angle=-.8, color=DIM), CurvedArrow(da.get_bottom() + LEFT * .3, pi.get_bottom() + RIGHT * .3, angle=-.8, color=DIM)
            self.play(FadeIn(pi, da), Create(a), Create(b), run_time=.8)
            w = walker((3.6, -.9), .6, 1.1)
            g = Line([.8, -2.05, 0], [6.4, -2.05, 0], color=DIM)
            self.show(w, g, t=.4)
            self.until("Take one bad step")
            self.play(Rotate(w, -PI / 2, about_point=[3.9, -2, 0]), rate_func=rate_functions.ease_in_quad, run_time=.8)
            self.until("The next batch")
            fallen = VGroup(*[walker((1.3 + 1.05 * (i % 5), -1.0 - .75 * (i // 5)), i, .5, RED, True) for i in range(10)])
            self.play(FadeOut(w, g), LaggedStart(*[FadeIn(m) for m in fallen], lag_ratio=.1), run_time=1.5)
            self.cue("nothing to pull you", FadeIn(tx("nothing here about walking", 30, RED, (3.6, -2.8))))
        with self.beat(2):
            self.wipe()
            p = Plot((-1, 4), (0, 3), 8, 4.4, (0, -.6))
            f = lambda x: 2.3 * np.exp(-(x - 1.2) ** 2 / .8) + .1
            c, d = p.fn(f, BLUE, 5), p.dot(.4, f(.4), r=.13)
            s = (f(.401) - f(.4)) / .001
            v = Arrow(p.p(.4, f(.4)), p.p(.4 + .55, f(.4) + .55 * s), buff=0, color=YELLOW, stroke_width=6)
            self.show(p, c, d)
            self.play(GrowArrow(v), run_time=.7)
            self.cue("infinitely small", FadeIn(tx("true only here", 32, YELLOW).next_to(d, LEFT, buff=.4)))
        with self.beat(3):
            far = DashedLine(p.p(.4, f(.4)), p.p(3.6, f(.4)), color=RED, stroke_width=4)
            self.play(Create(far), FadeIn(tx("How far?", 56, RED).move_to(p.p(3, 2.2))), run_time=1)


class S02(F):
    section, heading = 2, "First attempt: a small learning rate"

    def construct(self):
        with self.beat(0):
            self.show(tx("small learning rate, small steps?", 44, at=(0, .3)))
        self.wipe()
        with self.beat(1):
            self.show(eq(r"\mu\to\mu+0.1", size=56, color=YELLOW, at=(0, .3)))
        self.wipe()
        with self.beat(2):
            A = Plot((-3, 3), (0, .5), 5.6, 2.8, (-3.5, .3), r"$\sigma=1$", size=30)
            B = Plot((-.3, .4), (0, 9), 5.6, 2.8, (3.5, .3), r"$\sigma=0.05$", size=30)
            self.play(FadeIn(A), Create(A.fn(lambda x: bell(x), BLUE)), Create(A.fn(lambda x: bell(x, .1), YELLOW)), run_time=1.2)
            self.until("If the standard deviation is one twentieth")
            self.play(FadeIn(B), Create(B.fn(lambda x: bell(x, 0, .05), BLUE)), run_time=.8)
            self.play(Create(B.fn(lambda x: bell(x, .1, .05), YELLOW)), run_time=1)
        with self.beat(3):
            self.show(tx("same step in the weights", 30, YELLOW, (0, 2.7)))
            f = eq(r"KL=\frac{\Delta^2}{2\sigma^2}", size=44, at=(0, -2.6))
            self.cue("KL divergence", Write(f), t=1)
            self.cue("In the first case", FadeIn(eq("0.005", size=52, color=GREEN, at=(-3.5, -2.6))))
            self.cue("In the second", FadeIn(eq("2.0", size=52, color=RED, at=(3.5, -2.6))))
        with self.beat(4):
            self.wipe()
            p = Plot((0, 10), (0, 2.2), 8, 4, (0, -.4), r"training, $\sigma$ shrinks", "KL per step")
            self.show(p)
            self.play(Create(p.fn(lambda x: min(2.2, .005 / np.exp(-x * .31) ** 2), RED, 5)), run_time=2.2)
            self.cue("too timid", FadeIn(tx("timid", 32, GREEN).move_to(p.p(1.5, .3))), t=.4)
            self.cue("becomes reckless", FadeIn(tx("reckless", 32, RED).move_to(p.p(8.2, 1.5))), t=.4)
            self.cue("The weights are the wrong", FadeIn(tx("measure behaviour, not weights", 38, YELLOW, (0, -3.4))))


class S03(F):
    section, heading = 3, "What the old data can still tell us"

    def construct(self):
        with self.beat(0):
            self.show(tx("What goes stale?", 52, YELLOW, (0, .3)))
        self.wipe()
        with self.beat(1):
            e = eq(r"\eta(\tilde\pi)=\eta(\pi)+\sum_s", r"\rho_{\tilde\pi}(s)", r"\sum_a\tilde\pi(a\mid s)A_\pi(s,a)", size=48, at=(0, 1.6))
            self.play(Write(e), run_time=3)
            self.cue("which states the new", e[1].animate.set_color(RED), FadeIn(tx("where the new policy goes: unknown", 30, RED, (0, .5))))
        with self.beat(2):
            L = eq(r"L_\pi(\tilde\pi)=\eta(\pi)+\sum_s", r"\rho_{\pi}(s)", r"\sum_a\tilde\pi(a\mid s)A_\pi(s,a)", size=48, at=(0, -1.0))
            L[1].set_color(GREEN)
            self.play(TransformFromCopy(e, L), run_time=1.4)
            self.cue("which we already", FadeIn(tx("where the old policy went: on disk", 30, GREEN, (0, -2.1))))
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(1)
            t = np.linspace(0, 1, 30)
            road = lambda k: [[-6 + 12 * u, -.4 + k * 3 * u ** 2, 0] for u in t]
            old = curve(road(0), BLUE, 22, .25)
            pts = VGroup(*[Dot([-6 + 12 * u, -.4 + rng.normal(0, .14), 0], radius=.06, color=BLUE) for u in rng.uniform(0, 1, 60)])
            self.play(FadeIn(old, pts, tx("old data", 30, BLUE, (4.8, -1.1))), run_time=.7)
            k = ValueTracker(0)
            new = always_redraw(lambda: curve(road(k.get_value()), YELLOW, 6))
            self.add(new)
            self.until("If I turn the wheel slightly")
            self.play(k.animate.set_value(.05), run_time=1.2)
            self.until("If I turn it a lot")
            self.play(k.animate.set_value(.95), run_time=1.6)
            self.show(tx("no data here", 30, RED, (2.4, 1.9)), t=.4)
        with self.beat(4):
            self.wipe()
            p = Plot((-1, 3), (0, 2.6), 8.5, 4.6, (0, -.5), r"policy parameter $\theta$")
            eta = lambda x: 1 + .8 * x - .55 * x * x
            sur = lambda x: 1 + .8 * x - .12 * x * x
            self.play(FadeIn(p), Create(p.fn(eta, BLUE, 5, -.8, 2.2)), Create(p.fn(sur, GREEN, 5, -.8, 2.9)), run_time=1.5)
            self.play(FadeIn(p.dot(0, 1, r=.13), tx("same value, same slope", 28, YELLOW).move_to(p.p(-.62, 1.55)), tx(r"surrogate $L$", 30, GREEN).move_to(p.p(2.6, 2.6)), tx(r"true return $\eta$", 30, BLUE).move_to(p.p(2.75, .6))), run_time=.7)
            self.until("The whole paper")
            gap = VGroup(*[DashedLine(p.p(x, eta(x)), p.p(x, sur(x)), color=RED, stroke_width=4) for x in (1, 1.5, 2)])
            self.play(Create(gap), run_time=.7)


class S04(F):
    section, heading = 4, "A guarantee, and why it can't be used"

    def construct(self):
        f = eq(r"\eta(\tilde\pi)\ \ge\ ", r"L_\pi(\tilde\pi)", r"-", r"C", r"\,D_{KL}^{\max}(\pi,\tilde\pi)", size=48, at=(0, 2.5))
        f[1].set_color(GREEN), f[3].set_color(RED)
        with self.beat(0):
            self.until("The true return is")
            self.play(Write(f), run_time=2.5)
        p = Plot((-1, 4), (0, 3), 8.5, 4, (0, -1.2))
        eta = lambda x: 2.6 - .28 * (x - 2.6) ** 2
        de = lambda x: -.56 * (x - 2.6)
        floor = lambda x0, c: (lambda x: eta(x0) + de(x0) * (x - x0) - c * (x - x0) ** 2)
        with self.beat(1):
            c = p.fn(eta, BLUE, 5, -.4, 4)
            self.play(FadeIn(p), Create(c), run_time=1)
            x0, cur = 0.0, None
            d = p.dot(0, eta(0), r=.13)
            self.until("The right-hand side")
            self.show(d, tx("true return", 28, BLUE).move_to(p.p(3.6, 2.8)), t=.4)
            for k in range(4):
                g = floor(x0, .8)
                hw = np.sqrt(eta(x0) / .8) * .9
                fl = p.fn(lambda x: max(0, g(x)), GREEN, 4, max(-.9, x0 - hw), min(4, x0 + hw + .7))
                self.play(Create(fl) if cur is None else Transform(cur, fl), run_time=.8)
                cur = cur or fl
                x1 = x0 + de(x0) / 1.6
                self.play(d.animate.move_to(p.p(x1, eta(x1))), run_time=.7)
                x0 = x1
            self.cue("Guaranteed", FadeIn(tx("never goes down", 32, GREEN).move_to(p.p(2.9, .5))), t=.4)
        with self.beat(2):
            self.wipe(keep=(f,))
            C = eq(r"C=\frac{4\,\epsilon\,\gamma}{(1-\gamma)^2}", size=56, color=RED, at=(-2.6, .2))
            self.play(Write(C), run_time=1.5)
            self.cue("With gamma at", FadeIn(eq(r"\frac{4\cdot1\cdot0.99}{0.01^2}=39{,}600", size=52, color=RED, at=(3, .2))))
        with self.beat(3):
            q = Plot((-1, 1), (0, 1), 9, 1.7, (0, -2))
            needle = poly([q.p(-.012, 0), q.p(0, .95), q.p(.012, 0)], GREEN, 5)
            self.play(FadeIn(q, needle), run_time=.7)
            self.cue("twenty-five millionths", FadeIn(eq(r"\Delta\mu=0.000025", size=48, color=RED, at=(3, -1.6))))
        with self.beat(4):
            self.wipe(keep=(f,))
            self.show(tx("right shape", 44, GREEN, (0, .4)))
            self.cue("But its price", FadeIn(tx("absurd price", 44, RED, (0, -.7))), f[3].animate.scale(1.5))


class S05(F):
    section, heading = 5, "A budget, not a price"

    def construct(self):
        with self.beat(0):
            f = eq(r"\max_\theta\ \mathbb E\big[\,r\,\hat A\,\big]\quad\text{subject to}\quad", r"\overline{KL}\le\delta", size=54, at=(0, 1.2))
            f[1].set_color(YELLOW)
            self.until("Give a budget")
            self.play(Write(f), run_time=2)
            self.cue("delta is zero", FadeIn(eq(r"\delta=0.01", size=60, color=YELLOW, at=(0, -.6))))
        with self.beat(1):
            g = grid(4, 12, .5, (0, -2.4), DIM)
            self.show(g, t=.4)
            self.cue("largest KL", g[29].animate.set_fill(RED, .9), t=.5)
            self.cue("take the average", *[g[i].animate.set_fill(YELLOW, .5) for i in range(0, 48, 3)])
        with self.beat(2):
            self.wipe()
            a, b = box("theorem", (-3, .4), 3, 1.1, GREEN, 36), box("TRPO in practice", (3, .4), 3.8, 1.1, YELLOW, 36)
            ar = DashedLine(a.get_right(), b.get_left(), color=DIM, stroke_width=5)
            self.show(a, b, ar)
            self.cue("The proof no longer", FadeIn(cross((0, .4), RED, 1.4)), t=.4)
            self.cue("inspired by", FadeIn(tx("inspired by, not covered by", 34, at=(0, -1.3))))
        with self.beat(3):
            self.wipe()
            A = Plot((-3, 3), (0, .5), 5.6, 2.8, (-3.5, .4), r"$\sigma=1$", size=30)
            B = Plot((-.2, .2), (0, 9), 5.6, 2.8, (3.5, .4), r"$\sigma=0.05$", size=30)
            self.play(FadeIn(A, B), Create(A.fn(lambda x: bell(x), BLUE)), Create(B.fn(lambda x: bell(x, 0, .05), BLUE)), run_time=1)
            self.until("With sigma one,")
            self.play(Create(A.fn(lambda x: bell(x, .141), YELLOW)), FadeIn(eq(r"\Delta\mu=0.14", size=44, color=YELLOW, at=(-3.5, -2.4))), run_time=1)
            self.until("With sigma one twentieth")
            self.play(Create(B.fn(lambda x: bell(x, .00707, .05), YELLOW)), FadeIn(eq(r"\Delta\mu=0.007", size=44, color=YELLOW, at=(3.5, -2.4))), run_time=1)
            self.cue("Wide policies", FadeIn(tx("wide policies stride, narrow ones tiptoe", 34, at=(0, -3.4))))


class S06(F):
    section, heading = 6, "The policy and its gradient"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["joint angles,\\\\velocities", "small network", r"mean $\mu(s)$"], 1.2, 3, 1.3, .8, [DIM, BLUE, YELLOW], 32)
            self.show(bs, ar)
        with self.beat(1):
            self.cue("The standard deviations", FadeIn(eq(r"\sigma\ \text{: separate parameters}", size=36, color=YELLOW, at=(0, -.2))))
            need = VGroup(*[VGroup(tick((x - 1.5, -1.8)), tx(n, 32).move_to([x + .25, -1.8, 0])) for x, n in ((-4, "sample"), (0, r"exact $\log\pi$"), (4.2, "exact KL"))])
            for ph, m in zip(("We can sample", "we can compute the log", "and the KL between"), need):
                self.cue(ph, FadeIn(m), t=.5)
        with self.beat(2):
            self.wipe()
            a, b = Plot((-2, 2), (-1, 3), 4.8, 3.6, (-3.6, -.1), "step"), Plot((-2, 2), (-1, 3), 4.8, 3.6, (3.6, -.1), "step")
            self.until("The surrogate is a")
            self.play(FadeIn(a), Create(a.fn(lambda x: .7 * x + .7, GREEN, 6, -2, 2)), FadeIn(eq(r"g^\top s", size=46, color=GREEN, at=(-3.6, 2.6))), run_time=1)
            self.until("The KL has no slope")
            self.play(FadeIn(b), Create(b.fn(lambda x: .7 * x * x, RED, 6)), run_time=1.2)
            self.cue("Its curvature", FadeIn(eq(r"\tfrac12\, s^\top F s", size=46, color=RED, at=(3.6, 2.6))))
        with self.beat(3):
            self.wipe()
            th = .5
            R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
            Fm = R @ np.diag([.22, 1.6]) @ R.T
            c = np.array([-3.2, -.5])
            el = VGroup(*[Ellipse(width=2 * s / np.sqrt(.22), height=2 * s / np.sqrt(1.6), color=RED, stroke_width=3 if s < 1.1 else 5).rotate(th).move_to([*c, 0]) for s in (.4, .8, 1.2)])
            g = np.array([.15, 1.0])
            nat = np.linalg.solve(Fm, g)
            nat = nat * 1.2 / np.sqrt(nat @ Fm @ nat)
            pl = g * 1.2 / np.sqrt(g @ Fm @ g)
            self.play(FadeIn(el), run_time=.7)
            a1 = Arrow([*c, 0], [*(c + pl), 0], buff=0, color=DIM, stroke_width=7)
            self.play(GrowArrow(a1), FadeIn(eq("g", size=40, color=DIM).next_to(a1.get_end(), UP, buff=.12)), run_time=.6)
            self.until("The answer is F inverse")
            a2 = Arrow([*c, 0], [*(c + nat), 0], buff=0, color=YELLOW, stroke_width=8)
            self.play(TransformFromCopy(a1, a2), FadeIn(eq("F^{-1}g", size=44, color=YELLOW).next_to(a2.get_end(), RIGHT, buff=.15)), run_time=1.3)
            self.cue("This is the natural", FadeIn(tx("natural gradient", 38, YELLOW, (3.9, 1.6)), tx("Kakade, 2002", 28, DIM, (3.9, 1.05))))
            self.cue("Then scale it", Write(eq(r"s=\sqrt{\frac{2\delta}{g^\top F^{-1}g}}\;F^{-1}g", size=44, at=(4, -1))), t=1.5)


class S07(F):
    section, heading = 7, "Never build the matrix"

    def construct(self):
        with self.beat(0):
            m = Square(4, color=RED, fill_color=RED, fill_opacity=.25).move_to([-2.8, -.5, 0])
            g = VGroup(*[Line([-4.8 + .2 * i, 1.5, 0], [-4.8 + .2 * i, -2.5, 0], color=RED, stroke_width=1, stroke_opacity=.5) for i in range(21)],
                       *[Line([-4.8, -2.5 + .2 * i, 0], [-.8, -2.5 + .2 * i, 0], color=RED, stroke_width=1, stroke_opacity=.5) for i in range(21)])
            self.play(FadeIn(m, g, tx("8,206 $\\times$ 8,206", 34, RED, (-2.8, 2.1))), run_time=1)
            n67 = tx("67 million entries", 44, RED, (3.4, .2))
            self.cue("sixty-seven million", FadeIn(n67))
        with self.beat(1):
            q = eq("F", "x", "=", "g", size=70, at=(3.4, -1.2))
            self.cue("Only the solution", Write(q))
            self.until("what is F times")
            cols = VGroup(*[Rectangle(width=.1, height=4, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-4.6 + .4 * i, -.5, 0]) for i in range(10)])
            self.play(FadeOut(m, g, n67), LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=.1), run_time=1.6)
        with self.beat(2):
            self.wipe()
            e = eq(r"Fv=\nabla_\theta\big[\,", r"(\nabla_\theta\overline{KL})^\top v", r"\,\big]", size=58, at=(0, .7))
            self.play(Write(e), run_time=1.5)
            self.cue("to get one number", e[1].animate.set_color(YELLOW), FadeIn(tx("one number", 32, YELLOW, (.4, -.5))))
            self.cue("Two backward", FadeIn(tx("two backward passes, no matrix", 36, at=(0, -1.8))))
        with self.beat(3):
            self.wipe()
            A, b = np.array([[4., 1], [1, 3]]), np.array([1., 2])
            sol = np.linalg.solve(A, b)
            p = Plot((-.45, .75), (-.1, 1.15), 5.8, 6, (-3, -.4))
            un = lambda q: p.p(*q)
            ev, U = np.linalg.eigh(A)
            t = np.linspace(0, TAU, 80)
            for lv in (.12, .3, .55, .85):
                pts = sol[:, None] + U @ (lv / np.sqrt(ev)[:, None] * np.stack([np.cos(t), np.sin(t)]))
                self.add(poly([un(q) for q in pts.T], FAINT, 3))
            self.show(p, eq(r"\begin{pmatrix}4&1\\1&3\end{pmatrix}x=\begin{pmatrix}1\\2\end{pmatrix}", size=40, at=(3.6, 2)), t=.6)
            P = [np.zeros(2), np.array([.25, .5]), sol]
            d = Dot(un(P[0]), color=YELLOW, radius=.12)
            self.show(d, t=.3)
            for ph, i, s in (("The first step lands", 1, r"\big(\tfrac14,\ \tfrac12\big)"), ("The second lands", 2, r"\big(\tfrac1{11},\ \tfrac7{11}\big)")):
                self.until(ph)
                self.play(Create(Line(un(P[i - 1]), un(P[i]), color=YELLOW, stroke_width=5)), d.animate.move_to(un(P[i])), FadeIn(eq(s, size=44, color=YELLOW, at=(3.6, 1.5 - i))), run_time=1)
            self.cue("The authors stop", FadeIn(tx("TRPO: 10 steps, 8,206 unknowns,\\\\10\\% of the data", 34, at=(3.6, -2))))


class S08(F):
    section, heading = 8, "Then check"

    def construct(self):
        with self.beat(0):
            self.show(tx("a line and a perfect bowl", 42, DIM, (0, .5)))
            self.cue("The real curves bend", FadeIn(tx("the real curves bend: test the step", 42, YELLOW, (0, -.5))))
        self.wipe()
        with self.beat(1):
            t = np.linspace(0, TAU, 120)
            r = 1 + .16 * np.sin(2 * t + .5) + .1 * np.cos(3 * t)
            c = np.array([-3.6, -.5])
            real = poly([[c[0] + 2.4 * a * np.cos(b), c[1] + 1.7 * a * np.sin(b)] for a, b in zip(r, t)], RED, 5)
            app = DashedVMobject(Ellipse(width=6, height=4.1, color=DIM).move_to([*c, 0]), num_dashes=50)
            u = np.array([np.cos(.12), np.sin(.12)]) * 2.98
            d = Dot([*(c + u), 0], color=RED, radius=.14)
            s = VGroup(tx("approximate budget", 28, DIM, (-3.6, 2.1)), tx("true budget", 28, RED, (-3.6, .55)))
            self.play(FadeIn(app, real, s, Dot([*c, 0], color=INK)), run_time=.8)
            self.show(d, t=.3)
            chk = lines("does the surrogate improve?", "is KL within the budget?", size=34, at=(3.7, 1), buff=.4)
            self.cue("Recompute the actual", FadeIn(chk))
            self.until("shrink the step")
            for k in (.8, .64):
                self.play(d.animate.move_to([*(c + u * k), 0]), run_time=.6)
            self.play(d.animate.set_color(GREEN), run_time=.3)
            self.cue("without this line search", FadeIn(tx("without it: occasional disasters", 32, RED, (3.7, -1.2))))
        with self.beat(2):
            self.wipe()
            names = ["collect batch", "advantages", "$g$", "10 $\\times$ CG", "scale", "backtrack", "update"]
            bs, ar = ring(names, (0, -.3), 4.6, 2.4, colors=[BLUE, BLUE, YELLOW, YELLOW, YELLOW, GREEN, GREEN], size=30)
            for ph, i in (("Collect a batch", 0), ("Estimate", 1), ("Compute g", 2), ("Ten rounds", 3), ("Scale to", 4), ("Backtrack", 5), ("One policy update", 6)):
                self.cue(ph, FadeIn(bs[i], ar[i]), t=.4, lead=.1)
            gone = tx("data thrown away", 32, RED, (0, -.3))
            self.cue("Then throw", FadeIn(gone), t=.4)
        with self.beat(3):
            self.hide(gone, t=.2)
            self.show(tx("1 update per\\\\up to 1M steps", 38, YELLOW, (0, -.3)))


class S09(F):
    section, heading = 9, "Does it work?"

    def construct(self):
        with self.beat(0):
            sw = VGroup(limb((-5.6, .1), (-4.7, .4)), limb((-4.7, .4), (-3.8, .1)), limb((-3.8, .1), (-3, .5)))
            ho = VGroup(limb((0, 1.5), (0, .6)), limb((0, .6), (.35, 0)), limb((.35, 0), (-.05, -.6)), limb((-.05, -.6), (.45, -.6)))
            wa = walker((4.3, .2), .7, 1)
            for ph, m, n, x in (("a swimmer", sw, "swimmer", -4.3), ("a hopper", ho, "hopper", .1), ("a walker", wa, "walker", 4.3)):
                self.cue(ph, FadeIn(m, tx(n, 32, YELLOW, (x, -1.5))), t=.4)
            self.cue("Go forward", FadeIn(tx("reward: forward speed $-$ effort, and don't fall", 34, at=(0, -2.7))))
        with self.beat(1):
            self.wipe()
            p = Plot((0, 10), (0, 1), 8, 4, (0, -.3), "training", "walker, schematic")
            self.show(p)
            self.play(Create(p.fn(lambda x: .92 / (1 + np.exp(-1.1 * (x - 4))), YELLOW, 6)), FadeIn(tx("TRPO", 32, YELLOW).move_to(p.p(9, .98))), run_time=2)
            self.until("The natural gradient with")
            self.play(Create(p.fn(lambda x: .1 + .03 * np.sin(2 * x), BLUE, 6)), FadeIn(tx("natural gradient, fixed step size", 32, BLUE).move_to(p.p(7, .24))), run_time=1.6)
            self.cue("who sets the length", FadeIn(tx("same direction; only the length differs", 36, at=(0, -3.4))))
        with self.beat(2):
            self.wipe()
            t = table([("Atari score, single run", "TRPO", "deep Q-learning"), ("Enduro", ("534.6", GREEN), "470"), ("Breakout", ("10.8", RED), "168")], (0, .5), (4.4, 2.6, 3.4), .95, 38)
            self.show(t[0])
            self.cue("ahead of deep", FadeIn(t[1]))
            self.cue("far behind on", FadeIn(t[2]))
            self.cue("And those are single", FadeIn(tx("one run each: a sign of generality, not a win", 34, YELLOW, (0, -2))))


class S10(F):
    section, heading = 10, "What it leaves open"

    def construct(self):
        with self.beat(0):
            l = lines("fresh data for every update", "second-order machinery", "the guarantee was lost on the way", size=40, at=(0, .3), buff=.7)
            for ph, m in zip(("It needs fresh", "It needs second", "And the guarantee"), l):
                self.cue(ph, FadeIn(m, shift=RIGHT * .3))
        with self.beat(1):
            self.wipe()
            self.cue("Don't ask how", FadeIn(tx("Don't ask how far the weights moved.", 42, DIM, (0, .5))))
            self.cue("Ask how much", FadeIn(tx("Ask how much the behaviour changed.", 46, YELLOW, (0, -.5))))
        with self.beat(2):
            self.wipe()
            m = grid(9, 9, .42, (0, .2), RED, RED, .3)
            self.show(m)
            self.until("one line of code")
            fr, c = code("min(r*A, clip(r, 0.8, 1.2)*A)", size=36, at=(0, .2))
            self.play(ReplacementTransform(m, fr), run_time=.9)
            self.play(FadeIn(c), run_time=.4)
            self.cue("That's PPO", FadeIn(tx("next: PPO", 40, YELLOW, (0, -1.6))))
