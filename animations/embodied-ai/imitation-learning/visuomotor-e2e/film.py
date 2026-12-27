"""End-to-end visuomotor policies: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/visuomotor-e2e.md
Build:   python tools/build_film.py visuomotor-e2e -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "visuomotor-e2e"
    domain = "embodied-ai"


class S01(F):
    section, heading = 1, "Two teams that don't talk"

    def construct(self):
        v, c = box("vision team", (-4, .9), 3.2, 1.3, BLUE, 36), box("control team", (4, .9), 3.2, 1.3, GREEN, 36)
        wall = Rectangle(width=.3, height=2.3, stroke_width=0, fill_color=DIM, fill_opacity=.8).move_to([0, 1.2, 0])
        with self.beat(0):
            self.cue("two teams build", FadeIn(v, c, wall))
            num = tx("$x=41.3$ cm", 34, YELLOW, (-1.4, 2.95))
            self.cue("in centimetres", FadeIn(num))
            self.cue("moves the hand", num.animate.move_to([1.6, 2.95, 0]))
        with self.beat(1):
            self.cue("just over a centimetre", FadeIn(tx("average error: 1.30 cm", 34, BLUE, (-4, -.3))))
            b = bottle((-.6, -2.3), 1.9)
            cap = Rectangle(width=.62, height=.3, stroke_width=0, fill_color=RED, fill_opacity=.95).move_to([-.2, -.9, 0])
            self.cue("off by a centimetre", FadeIn(b, cap, tx("off by 1 cm", 32, RED, (1.4, -.9))))
        with self.beat(2):
            self.cue("too far to the left", cap.animate.shift(LEFT * .85), FadeIn(tx("sideways: fails", 34, RED, (-4, -2))))
            self.cue("too high", cap.animate.move_to([-.6, -.6, 0]), FadeIn(tx("too high: push further, still works", 34, GREEN, (4, -2.6))))
            self.play(cap.animate.move_to([-.6, -1.08, 0]), run_time=.6)
        with self.beat(3):
            self.wipe()
            im = photo((-4.6, .4), 2.6, 1.9, [bottle((.2, -.2), .8)])
            net = box("one network", (0, .4), 3, 1.5, YELLOW, 38)
            ar = arm((2, -1.1, -.9), (4.6, -.6), scale=1)
            f, g = arrow(im, net), Arrow([1.6, .4, 0], [3.6, .4, 0], buff=0, color=DIM, stroke_width=4)
            self.cue("one network", FadeIn(net))
            self.cue("Camera image in", FadeIn(im), GrowArrow(f))
            self.cue("motor torques out", FadeIn(ar), GrowArrow(g))
            self.cue("Then the vision part", Create(Arrow([4.6, -1.6, 0], [-4.6, -1.6, 0], buff=0, color=RED, stroke_width=6)), FadeIn(tx("the error flows back to the pixels", 34, RED, (0, -2.2))), t=1.2)


class S02(F):
    section, heading = 2, "Why not just reinforcement learning?"

    def construct(self):
        with self.beat(0):
            self.show(big("92,000", "parameters", YELLOW, (0, .6)))
        with self.beat(1):
            self.wipe()
            net = box("the whole network", (4, .8), 3.4, 1.4, YELLOW, 34)
            a = Arrow([-4.8, .8, 0], [2.1, .8, 0], buff=0, color=BLUE, stroke_width=14)
            self.show(net, a, tx("try at random, 5 seconds per attempt", 36, at=(-1.4, 1.6)))
            self.cue("hundreds of thousands", FadeIn(tx("hundreds of thousands of attempts", 38, RED, (-1.4, -.1))))
            self.cue("The robot would be broken", Create(cross((-1.4, .8), s=3)))
        with self.beat(2):
            self.wipe()
            self.cue("the right torque for", FadeIn(eq(r"(\text{image},\ \text{right torques})", size=50, color=GREEN, at=(0, 1.2))))
            self.cue("ordinary supervised learning", FadeIn(tx("then it is ordinary supervised learning", 38, at=(0, .1))))
            self.cue("someone who knows", FadeIn(tx("who knows them?", 44, YELLOW, (0, -1.2))))
        with self.beat(3):
            self.wipe()
            P = [(-5.6 + 1.5 * (i % 3), 1.8 - 1.7 * (i // 3)) for i in range(9)]
            B = [bottle(p, .75) for p in P]
            self.cue("one single position", FadeIn(B[4], tx("one position: no camera needed", 34, at=(2.6, 2.5))))
            K = [box("$K$", (p[0] + .55, p[1]), .5, .5, BLUE, 26) for p in P]
            self.cue("there's an old method", FadeIn(K[4]))
            self.cue("separately for several", *[FadeIn(m) for i in range(9) if i != 4 for m in (B[i], K[i])])
            n = box("network", (3.6, .1), 2.8, 1.4, YELLOW, 38)
            self.cue("And let the network", FadeIn(n), *[Create(Line(k.get_right(), n.get_left(), color=BLUE, stroke_width=2, stroke_opacity=.6)) for k in K], t=1)


class S03(F):
    section, heading = 3, "The specialist: a gain matrix for each moment"

    def construct(self):
        with self.beat(0):
            e = eq(r"u_t", "=", r"K_t", r"x_t", "+", r"k_t", "+", r"\text{noise}", size=60, at=(0, 2.2))
            e[2].set_color(YELLOW)
            e[7].set_color(PURPLE)
            self.cue("torque equals", FadeIn(e))
            st = VGroup(*[Rectangle(width=.1, height=.9, stroke_width=0, fill_color=interpolate_color(ManimColor(BLUE), ManimColor(YELLOW), i / 99), fill_opacity=.9) for i in range(100)]).arrange(RIGHT, buff=.025).move_to([0, .5, 0])
            self.cue("that's a hundred moments", LaggedStart(*[FadeIn(q) for q in st], lag_ratio=.02), FadeIn(tx("20 Hz $\\times$ 5 s = 100 matrices", 34, YELLOW, (0, -.4))), t=1.5)
        with self.beat(1):
            ar = Arrow([6, -1.1, 0], [-6, -1.1, 0], buff=0, color=GREEN, stroke_width=6)
            self.cue("L Q R", FadeIn(tx("LQR: known linear dynamics, quadratic cost", 36, GREEN, (0, -1.7))))
            self.cue("From the back", GrowArrow(ar), t=1.2)
            self.cue("Then choose the torque", FadeIn(eq(r"K_t=-Q_{uu}^{-1}Q_{ux}", size=48, at=(0, -2.7))))
        with self.beat(2):
            self.wipe()
            self.cue("we don't know the", FadeIn(tx("the dynamics: unknown, so measure them", 38, RED, (0, 2.6))))
            self.cue("next state, as a function", FadeIn(eq(r"x_{t+1}\approx f_{xt}x_t+f_{ut}u_t+f_{ct}", size=50, at=(0, 1.7))))
        rng = np.random.default_rng(4)
        with self.beat(3):
            p = Plot((-2, 2), (-2, 2), 8, 3.8, (0, -1.1), "state, torque", "next state (sketch)")
            xs = np.array([-.5, -.3, -.05, .2, .4])
            ys = .5 * xs + np.array([.28, -.2, .22, -.05, -.3])
            self.show(p, *[p.dot(a, b) for a, b in zip(xs, ys)], t=.4)
            sl, ic = np.polyfit(xs, ys, 1)
            bad = p.fn(lambda x: sl * x + ic, RED, 5)
            self.cue("too few for a regression", Create(bad))
            el = Ellipse(width=6.6, height=1.1, color=BLUE, fill_color=BLUE, fill_opacity=.15).rotate(np.arctan(.5 * (3.8 / 4) / 2)).move_to(p.p(0, 0))
            self.cue("a prior", FadeIn(el, tx("prior: all moments, all attempts", 30, BLUE, (4, -2.9))))
            self.cue("only need to correct", Transform(bad, p.fn(lambda x: .46 * x, GREEN, 6)))
            self.cue("hundreds of attempts", FadeIn(tx("5 or so attempts are enough", 34, GREEN, (-4, .6))))


class S04(F):
    section, heading = 4, "Don't trust the fit too far"

    def construct(self):
        p = Plot((-1, 5), (-.6, 3), 7.4, 3.9, (-3, -.2), "torque", "cost (sketch)")
        c = lambda u: .16 * (u - 4.2) ** 2 + .1
        d = lambda u: .55 * u ** 2
        with self.beat(0):
            self.show(p, p.fn(c, BLUE, 5, -.0, 5), Dot(p.p(0, c(0)), color=INK, radius=.11), tx("cost from the fit", 28, BLUE).move_to(p.p(3.6, 1.6)))
            self.cue("an enormous torque", FadeIn(p.dot(4.2, .1, RED, .14), tx("LQR jumps here", 30, RED).move_to(p.p(4.1, .72))))
        with self.beat(1):
            self.cue("measured with the KL", FadeIn(eq(r"D_{KL}(p\,\|\,\hat p)\le\epsilon", size=50, color=YELLOW, at=(4.2, 2.2))))
            self.cue("and in TRPO", FadeIn(tx("the same limit as in TRPO", 30, DIM, (4.2, 1.4))))
        with self.beat(2):
            self.cue("logarithm of a Gaussian", FadeIn(eq(r"-\log\hat p\ \text{: quadratic}", size=42, color=PURPLE, at=(4.2, .5))), Create(p.fn(d, PURPLE, 5, -1, 2.3)))
            self.cue("And L Q R can take", FadeIn(eq(r"\tilde c=\tfrac{1}{\eta+\nu}\,c-\tfrac{\eta}{\eta+\nu}\log\hat p", size=42, at=(4.2, -.6))))
        with self.beat(3):
            k = ValueTracker(.02)
            tot = lambda u: (c(u) + k.get_value() * d(u)) / (1 + k.get_value())
            cv = always_redraw(lambda: p.fn(tot, GREEN, 6, 0, max(u for u in np.linspace(1, 5, 80) if tot(u) < 3)))
            um = lambda: .32 * 4.2 / (.32 + 1.1 * k.get_value())
            mn = always_redraw(lambda: p.dot(um(), tot(um()), YELLOW, .14))
            self.cue("A price tag decides", FadeIn(cv, mn), FadeIn(tx("price $\\eta$: raise it, solve again", 36, YELLOW, (4.2, -1.9))))
            self.cue("raise the price", k.animate.set_value(.9), t=2)
            self.cue("milliseconds", FadeIn(tx("milliseconds per round", 32, DIM, (4.2, -2.6))))


class S05(F):
    section, heading = 5, "The two have to meet"

    def construct(self):
        with self.beat(0):
            a, b = box("specialist", (-3.6, 2), 3, 1, BLUE, 36), box("network", (3.6, 2), 3, 1, YELLOW, 36)
            self.show(a, b)
            self.cue("see the true state", FadeIn(tx("sees the exact position", 32, BLUE, (-3.6, 1.1))))
            self.cue("only sees an image", FadeIn(tx("sees an image", 32, YELLOW, (3.6, 1.1))))
        p = Plot((0, 5), (-1.2, 1.2), 10, 2.7, (0, -1.6), "", "torque over time (sketch)")
        f = lambda t: .9 * np.sin(1.5 * t)
        g = lambda t: .5 * np.sin(1.5 * t - .9) - .1
        with self.beat(1):
            self.show(p, t=.4)
            A, B = p.fn(f, BLUE, 5), p.fn(g, YELLOW, 5)
            self.cue("can't be recognised", Create(A))
            self.cue("squared error makes it", Create(B))
        with self.beat(2):
            self.cue("The network should become", FadeIn(Arrow([1.8, 2.2, 0], [-1.8, 2.2, 0], buff=0, color=YELLOW, stroke_width=5)))
            self.cue("And the specialists should", FadeIn(Arrow([-1.8, 1.8, 0], [1.8, 1.8, 0], buff=0, color=BLUE, stroke_width=5)))
        with self.beat(3):
            pr = eq(r"\min\ \mathbb E[\ell(\tau)]\ \ \text{s.t.}\ \ p(u|x)=\pi_\theta(u|o)", size=40, color=GREEN, at=(0, .5))
            self.cue("The two converge", FadeIn(pr))
            for w in (.6, .3, .06):
                h = lambda t: .72 * np.sin(1.5 * t - .35)
                self.play(Transform(A, p.fn(lambda t: h(t) + w * (f(t) - h(t)), BLUE, 5)), Transform(B, p.fn(lambda t: h(t) + w * (g(t) - h(t)), YELLOW, 5)), run_time=1.3)
                self.wait(.5)
            self.cue("alternating direction", FadeIn(tx("two solvers, one constraint, a price between them: ADMM", 34, YELLOW, (0, -3.55))))


class S06(F):
    section, heading = 6, "Where is it? The spatial softmax"

    def construct(self):
        with self.beat(0):
            im = photo((-5.2, 1), 2.4, 1.8, [bottle((.3, -.1), .9)])
            cs = VGroup(*[Rectangle(width=.35, height=1.6 - .15 * i, color=BLUE, fill_color=PANEL, fill_opacity=1).move_to([-3 + .6 * i, 1, 0]) for i in range(3)])
            self.show(im, cs, tx("3 convolutions", 28, DIM, (-2.4, -.2)))
            Y, X = np.mgrid[0:11, 0:11]
            hm = lambda cx, cy, s=1.4: np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * s * s))
            H = VGroup(*[heat(hm(cx, cy), .17, (.4 + 2.25 * i, 1), YELLOW) for i, (cx, cy) in enumerate(((6, 3), (3, 7), (8, 6)))])
            self.cue("thirty-two maps", LaggedStart(*[FadeIn(h) for h in H], lag_ratio=.3), FadeIn(tx("32 maps, 109 $\\times$ 109", 30, YELLOW, (2.65, 2.4))), t=1)
            self.cue("edge of the cap", FadeIn(tx("cap", 28, at=(.4, -.25))), FadeIn(tx("fingertip", 28, at=(2.65, -.25))))
        with self.beat(1):
            self.cue("First a softmax", FadeIn(eq(r"s_{ij}=\frac{e^{a_{ij}}}{\sum e^{a}}", size=46, at=(-3, -2))))
            self.cue("Then the weighted average", FadeIn(eq(r"f_x=\sum_{ij}s_{ij}\,x_{ij}", size=46, color=GREEN, at=(2, -2))))
        with self.beat(2):
            self.wipe()
            a = np.array([0, 0, 4, 3, 0.])
            s = np.exp(a) / np.exp(a).sum()
            xs = [-1, -.5, 0, .5, 1]
            v = VBars([(f"${x:g}$", t, YELLOW, f"{w:g}") for x, t, w in zip(xs, a, a)], (-3.6, .9), .7, 2.6, 1.1, 4, 28)
            self.show(tx("activations", 32, YELLOW, (-3.6, 2.9)), v, t=.4)
            w = VBars([(f"${x:g}$", t, GREEN, f"{t:.2f}") for x, t in zip(xs, s)], (3.6, .9), .7, 2.6, 1.1, .75, 28)
            self.cue("The softmax gives", FadeIn(w, tx("softmax", 32, GREEN, (3.6, 2.9))))
            self.cue("The expected position", FadeIn(eq(rf"\sum s\,x={float((s * np.array(xs)).sum()):.2f}", size=54, color=GREEN, at=(0, -1.9))))
            self.cue("Between two pixels", FadeIn(tx("finer than the grid", 34, at=(0, -2.8))))
        with self.beat(3):
            self.wipe()
            self.show(big("32 maps $\\to$ 64 numbers", "", YELLOW, (0, .8), 72), t=.4)
            self.cue("there's no pooling", FadeIn(tx("no pooling before it: that would blur the places", 38, at=(0, -1))))


class S07(F):
    section, heading = 7, "The policy, as a distribution"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["64 numbers\\\\+ joint angles", "40", "40", "7 torques"], 2.1, 2.5, 1, .7, [YELLOW, BLUE, BLUE, GREEN], 32)
            self.show(bs, ar)
            self.cue("Twenty times", FadeIn(tx("20 Hz", 32, DIM, (5.6, 1.2))))
        with self.beat(1):
            self.cue("policy is a Gaussian", FadeIn(eq(r"\pi_\theta(u|o)=\mathcal N\big(\mu_\theta(o),\,\Sigma\big)", size=50, at=(0, .7))))
            self.cue("The spread is the same", FadeIn(tx("$\\Sigma$: the same for every image, from the specialists", 32, DIM, (0, -.05))))
        with self.beat(2):
            self.cue("squared distance, weighted", FadeIn(eq(r"\tfrac12(\mu_\theta-\mu^p)^\top C^{-1}(\mu_\theta-\mu^p)", size=48, color=YELLOW, at=(0, -.9))))
            P = [Plot((-3, 3), (0, 1.1), 4.4, 1.3, (x, -2.7)) for x in (-3.4, 3.4)]
            self.cue("this must be exact", FadeIn(P[1]), Create(P[1].fn(lambda x: bell(x, 0, .3, 1), RED, 5)), FadeIn(tx("at the thread: exact, errors expensive", 28, RED, (3.4, -3.65))))
            self.cue("doesn't matter", FadeIn(P[0]), Create(P[0].fn(lambda x: bell(x, 0, 1.2, 1), GREEN, 5)), FadeIn(tx("on the way: doesn't matter, cheap", 28, GREEN, (-3.4, -3.65))))
        with self.beat(3):
            self.wipe()
            self.cue("we asked which errors", FadeIn(tx("which errors matter?", 44, at=(0, 1.8))))
            bs, ar = flow(["value function\\\\of the specialist", "weight $C^{-1}$", "the eye"], 0, 3.2, 1.3, .8, [BLUE, YELLOW, GREEN], 36)
            self.cue("the specialist's value", FadeIn(bs[0]))
            self.cue("passes it on", FadeIn(bs[1], bs[2], ar))


class S08(F):
    section, heading = 8, "Does together beat separate?"

    def construct(self):
        names = ["hanger", "shape sorter", "toy hammer", "bottle cap"]
        with self.beat(0):
            N = [tx(n, 38, at=(-5.1 + 3.4 * i, 2.5)) for i, n in enumerate(names)]
            for n, ph in zip(N, ("Hang up", "Put a block", "Get the claw", "Screw on")):
                self.cue(ph, FadeIn(n), t=.4)
        with self.beat(1):
            self.cue("the vision part is trained", FadeIn(Square(.3, stroke_width=0, fill_color=DIM, fill_opacity=.9).move_to([-4.6, -2.9, 0]), tx("eye trained for position, then frozen", 32, DIM, (-1.7, -2.9))))
            self.cue("trained together", FadeIn(Square(.3, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([2.8, -2.9, 0]), tx("trained together", 32, GREEN, (4.5, -2.9))))
        V = [(87.5, 100), (83.3, 91.7), (75, 86.7), (58.3, 83.3)]
        G = [VBars([("", a, DIM, f"{a:g}"), ("", b, GREEN, f"{b:g}")], (-5.1 + 3.4 * i, .1), .85, 2.9, 1.15, 100, 28) for i, (a, b) in enumerate(V)]
        for g in G:
            g.shift(UP * (-1.5 - g.base.get_y()))
        with self.beat(2):
            self.show(tx("success at new positions, in \\%", 28, DIM, (0, -2.3)), t=.3)
            for i, ph in ((3, "The cap"), (1, "The shape sorter"), (0, "The hanger")):
                self.cue(ph, *G[i].grow(0)[1:], *G[i].grow(1)[1:], FadeIn(G[i].base))
            self.play(*G[2].grow(0)[1:], *G[2].grow(1)[1:], FadeIn(G[2].base), run_time=.6)
        with self.beat(3):
            self.wipe()
            self.show(tx("attempts per task", 36, at=(0, 2.4)), t=.3)
            h = HBars([(n, v, YELLOW) for n, v in zip(names, (156, 171, 240, 288))], (-.3, .5), 6, .5, .85, 288, 34)
            self.play(*[a for i in range(4) for a in h.grow(i)], run_time=1)
            self.cue("a quarter of an hour", FadeIn(tx("about 15 minutes of movement, 3 to 4 hours in total", 36, GREEN, (0, -2))))


class S09(F):
    section, heading = 9, "What stayed, and what didn't"

    def construct(self):
        with self.beat(0):
            self.show(tx("training needs the true state", 40, at=(0, 2.5)))
            A, B = arm((2.2, -1.1, -1), (-1.9, -1.6), scale=1.2), arm((.95, 1.1, 1), (2.9, -1.6), scale=1.2)
            self.cue("holds the bottle with", FadeIn(A, B, bottle((-.5, .33), .9)), FadeIn(tx("one arm holds the bottle, so its place is known", 32, DIM, (0, -2.4))))
            self.cue("In a normal kitchen", FadeIn(tx("in a kitchen: not available", 36, RED, (0, -3.1))))
        with self.beat(1):
            self.wipe()
            x1, x2 = -2.6, 2.6
            self.cue("Each map can only", FadeIn(bottle((x1, 0), 1.8)))
            self.cue("If there are two", FadeIn(bottle((x2, 0), 1.8)))
            self.cue("points in between", FadeIn(Dot([0, 0, 0], color=RED, radius=.18), tx("one map, one point: here", 36, RED, (0, -.6))))
        with self.beat(2):
            self.wipe()
            for i, (a, b, c, ph) in enumerate((("pixels to action", "RT-1 and the models after it", BLUE, "A network from pixels"), ("feature points", "Diffusion Policy", YELLOW, "The spatial softmax"), ("privileged teacher", "walking robot dogs", GREEN, "And the privileged"))):
                y = 2 - 1.5 * i
                l, r = box(a, (-3.8, y), 4, 1, c, 36), tx(b, 38, c, (3.4, y))
                self.cue(ph, FadeIn(l), GrowArrow(Arrow([-1.7, y, 0], [.6, y, 0], buff=0, color=c, stroke_width=5)), FadeIn(r))
        with self.beat(3):
            self.cue("A human being", FadeIn(person((-1.6, -2.9), .75, YELLOW), tx("next teacher: a human being", 38, YELLOW, (1.9, -2.8))))
