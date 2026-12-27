"""The lottery ticket hypothesis: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/compression-quantization/lottery-ticket.md
Build:   python tools/build_film.py lottery-ticket -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "lottery-ticket"
    domain = "tinyml"


N = [6, 9, 9, 4]


def wires(at, w, h, seed=1, keep=.14):
    rng = np.random.default_rng(seed)
    L = [[np.array([at[0] + w * (i / 3 - .5), at[1] + h * ((j + .5) / k - .5), 0]) for j in range(k)] for i, k in enumerate(N)]
    E = [(p, q) for a, b in zip(L, L[1:]) for p in a for q in b]
    m = rng.random(len(E)) < keep
    return L, E, m


def draw(L, E, on, color, width=2.6, dots=INK, r=.07, op=.9):
    return VGroup(*[Line(*E[i], color=color, stroke_width=width, stroke_opacity=op) for i in range(len(E)) if on[i]], *[Dot(p, r, color=dots) for l in L for p in l])


def die(at, s=.7, color=INK, pips=5):
    P = {1: [(0, 0)], 3: [(-1, 1), (0, 0), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)]}[pips]
    return VGroup(RoundedRectangle(width=s, height=s, corner_radius=.12 * s, color=color, stroke_width=4), *[Dot([.27 * s * a, .27 * s * b, 0], .08 * s, color=color) for a, b in P]).move_to([*at, 0])


lc = lambda a, k: (lambda x: a * (1 - np.exp(-x / k)))


class S01(F):
    section, heading = 1, "A riddle"

    def construct(self):
        L, E, m = wires((-4.7, .9), 3, 3)
        a = [True] * len(E)
        with self.beat(0):
            full = draw(L, E, a, BLUE, 1.2, op=.5)
            self.show(full)
            thin = draw(L, E, m, BLUE)
            self.cue("Throw away ninety percent", FadeOut(full), FadeIn(thin), t=.7)
            self.cue("just as well", FadeIn(tick((-4.7, -1.2), GREEN, 1)))
        with self.beat(1):
            L2, E2, m2 = wires((0, .9), 3, 3)
            self.cue("Build the small one", FadeIn(draw(L2, E2, m2, YELLOW)))
        with self.beat(2):
            self.cue("It learns more slowly", FadeIn(cross((0, -1.2), RED, 1)))
            self.cue("you need the big one", FadeIn(tx("received wisdom: you need the big one for learning", 30, DIM, (0, -2.2))))
        with self.beat(3):
            d = die((4.7, .9), 1.3, YELLOW)
            self.cue("they rolled the dice", FadeIn(d), t=.3)
            self.play(Rotate(d, TAU), run_time=.7)
            self.play(Create(Circle(radius=1.35, color=YELLOW, stroke_width=5).move_to([4.7, .9, 0])), FadeIn(tx("new starting values", 32, YELLOW, (4.7, -1.2))), run_time=.4)


class S02(F):
    section, heading = 2, "The change"

    def construct(self):
        X = [-5.3, -1.8, 1.7, 5.2]
        T = ["starting values $\\theta_0$", "train", "cut", "wind back"]
        W = [wires((x, 1.5), 2.2, 2, 1) for x in X]
        al = [True] * len(W[0][1])
        lab = lambda i, c: tx(T[i], 30, c, (X[i], .1))
        with self.beat(0):
            self.cue("write them down", FadeIn(draw(W[0][0], W[0][1], al, DIM, 1.3, r=.055), lab(0, DIM)))
            self.cue("Train the large network", FadeIn(draw(W[1][0], W[1][1], al, BLUE, 1.3, r=.055, op=.5), draw(W[1][0], W[1][1], W[1][2], BLUE, r=.055), lab(1, BLUE), arrow((-3.95, 1.5), (-3.15, 1.5))))
            self.cue("The others are cut", FadeIn(draw(W[2][0], W[2][1], W[2][2], BLUE, r=.055), lab(2, BLUE), arrow((-.45, 1.5), (.35, 1.5))))
        with self.beat(1):
            self.cue("wind back", FadeIn(draw(W[3][0], W[3][1], W[3][2], YELLOW, r=.055), lab(3, YELLOW)), Create(CurvedArrow([5.2, 2.65, 0], [-5.3, 2.65, 0], angle=.28, color=YELLOW, stroke_width=4)), t=.9)
        with self.beat(2):
            pass
        p = Plot((0, 10), (0, 1), 5, 2, (-3.6, -1.9), x="training (sketch)", y="accuracy")
        with self.beat(3):
            self.show(p)
            self.cue("Just as well", Create(p.fn(lc(.85, 2.6), BLUE, 5)), Create(p.fn(lc(.9, 1.6), YELLOW, 5)), FadeIn(tx("large", 26, BLUE, (-2.4, -2.1)), tx("small, own values", 26, YELLOW, (-2.2, -2.5))), t=1)
        with self.beat(4):
            self.cue("winning ticket", FadeIn(tx("winning ticket", 46, YELLOW, (3.4, -1.3)), eq(r"f(x;\ m\odot\theta_0)", size=48, at=(3.4, -2.3))))


class S03(F):
    section, heading = 3, "Why a lottery?"

    def construct(self):
        with self.beat(0):
            t = lambda x, y, c: Rectangle(width=.5, height=.28, color=c, stroke_width=3, fill_color=c, fill_opacity=.25).move_to([x, y, 0])
            self.cue("One ticket", FadeIn(t(-5, 1.6, DIM), tx("1 ticket", 28, DIM, (-5, .9))))
            g = [t(3.1 + .6 * (i % 7), 2.6 - .38 * (i // 7), GREEN if i == 23 else DIM) for i in range(35)]
            self.cue("A million tickets", FadeIn(*g, tx("a million tickets", 28, DIM, (4.9, .55))))
        L, E, m = wires((-1, 1.4), 4.4, 3)
        with self.beat(1):
            self.cue("A large network is a huge pile", FadeIn(draw(L, E, [True] * len(E), DIM, 1, op=.35)))
            for k in (3, 4, 5, 6):
                g = draw(L, E, wires((-1, 1.4), 4.4, 3, k)[2], INK, 2, op=.7)
                self.play(FadeIn(g), run_time=.2)
                self.play(FadeOut(g), run_time=.2)
            self.cue("whose values happen to be favourable", FadeIn(draw(L, E, m, YELLOW, 4)))
        with self.beat(2):
            self.cue("It finds the one", FadeIn(tx("training finds the lucky one and makes it strong", 32, YELLOW, (0, -.9))))
        with self.beat(3):
            self.cue("they've got more tickets", FadeIn(tx("large networks: more tickets", 32, at=(0, -1.6))))
        with self.beat(4):
            self.cue("that such tickets exist", FadeIn(tx("tickets exist: hypothesis, tested", 30, GREEN, (-3.4, -2.7))))
            self.cue("a conjecture", FadeIn(tx("training picks them: conjecture, not shown", 30, RED, (3.4, -2.7))))


class S04(F):
    section, heading = 4, "The decisive control"

    def construct(self):
        L, E, m = wires((-5, 1.4), 2.8, 2.6)
        M, G, _ = wires((-1.4, 1.4), 2.8, 2.6)
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("Take the winning ticket", FadeIn(draw(L, E, m, YELLOW), tx("own values", 30, YELLOW, (-5, -.4))))
            self.cue("roll new dice", FadeIn(draw(M, G, m, BLUE), tx("same wiring, new dice", 30, BLUE, (-1.4, -.4)), die((.35, 2.6), .55, BLUE)))
        with self.beat(2):
            p = Plot((0, 10), (0, 1), 4.6, 2.8, (4.2, 1.3), x="fewer connections $\\rightarrow$ (sketch)", y="accuracy")
            self.show(p)
            self.cue("It loses", Create(p.line([0, 3, 6, 8, 10], [.8, .84, .86, .8, .5], YELLOW, 5)), Create(p.line([0, 3, 6, 8, 10], [.8, .75, .62, .45, .2], BLUE, 5)))
            self.cue("two and a half times as fast", FadeIn(tx("at 21\\% of the connections: 2.5 times as fast, half a point better", 32, GREEN, (0, -1.6))))
        with self.beat(3):
            self.cue("one variable changed", FadeIn(tx("one variable changed, everything else kept", 38, YELLOW, (0, -2.7))))


class S05(F):
    section, heading = 5, "In small bites"

    def construct(self):
        with self.beat(0):
            pass
        X = lambda k: -6 + .8 * k
        bs = [Rectangle(width=.6, height=3.6 * .8 ** k, stroke_width=0, fill_color=YELLOW if k in (5, 10, 15) else TEAL, fill_opacity=.88).move_to([X(k), -.9, 0], aligned_edge=DOWN) for k in range(16)]
        with self.beat(1):
            self.show(bs[0], tx("100", 26, INK, (X(0), 2.95)))
            for i, ph in ((1, "Cut twenty percent"), (2, "Cut twenty percent of the rest")):
                self.cue(ph, FadeIn(bs[i], tx(["", "80", "64"][i], 26, INK, (X(i), -.9 + 3.6 * .8 ** i + .25))))
        with self.beat(2):
            self.show(eq(r"P_m=0.8^{\,k}", size=50, at=(3, 2)))
            self.cue("After five rounds", FadeIn(*bs[3:6], tx("33\\%", 28, YELLOW, (X(5), .55))))
            self.cue("After ten", FadeIn(*bs[6:11], tx("11\\%", 28, YELLOW, (X(10), -.2))))
            self.cue("After fifteen", FadeIn(*bs[11:], tx("3.5\\%", 28, YELLOW, (X(15), -.45))))
        with self.beat(3):
            self.cue("shows anew who's important", FadeIn(tx("each round shows anew who's important", 32, at=(0, -1.6))))
        with self.beat(4):
            ck = VGroup(*[Circle(radius=.24, color=RED, stroke_width=4).move_to([X(k), -2.4, 0]) for k in range(1, 16)], *[Line([X(k), -2.4, 0], [X(k), -2.22, 0], color=RED, stroke_width=4) for k in range(1, 16)])
            self.cue("fifteen complete trainings", LaggedStart(*[FadeIn(c) for c in ck], lag_ratio=.03), t=.8)
            self.cue("to understand something", FadeIn(tx("not for saving: an experiment to understand something", 32, YELLOW, (0, -3.2))))


class S06(F):
    section, heading = 6, "A hill"

    def construct(self):
        p = Plot((0, 10), (0, 1), 8, 3.4, (-1.6, .8), x="size: from 100\\% on the left to a few \\% (sketch)", y="accuracy")
        c = curve([p.p(x, y) for x, y in ((0, .55), (2, .62), (4, .74), (6, .87), (7, .86), (8, .7), (9.4, .12))], TEAL, 6)
        with self.beat(0):
            self.show(p, DashedLine(p.p(0, .55), p.p(10, .1), color=DIM, stroke_width=3))
        with self.beat(1):
            self.cue("At first, it goes up", Create(c), t=1.5)
            self.cue("With thirteen percent", FadeIn(tx("digits: best around 13\\%", 28, GREEN, (5, 2))))
            self.cue("over three points better", FadeIn(tx("small image networks:\\\\more than 3 points better", 28, GREEN, (5.1, 1))))
        with self.beat(2):
            top = p.p(6.4, .88)
            self.cue("Occam's hill", FadeIn(person((top[0], top[1] + .62), .55, YELLOW), Line([top[0] + .25, top[1] + .6, 0], [top[0] + .7, top[1] + .95, 0], color=INK, stroke_width=6), tx("Occam's hill", 34, YELLOW, (-3.4, 2.7))))
            self.cue("learns by heart", FadeIn(tx("too large:\\\\learns by heart", 26, DIM, (-4.1, 1.95))))
            self.cue("too small", FadeIn(tx("too small", 26, DIM, (.4, -.55))))
        with self.beat(3):
            self.cue("smaller even means better", FadeIn(tx("for a while, smaller even means better", 38, YELLOW, (0, -2.6))))


class S07(F):
    section, heading = 7, "Where it stops working"

    def construct(self):
        g = lambda x: .55 * np.cos(1.9 * x) + .05 * x * x
        def land(cx):
            xs = np.linspace(-3, 3, 80)
            return poly([(cx + .95 * x, 1 + g(x)) for x in xs], DIM, 5)
        with self.beat(0):
            self.cue("no longer works", FadeIn(tx("VGG-19, ResNet-18, usual learning rate: no tickets", 32, RED, (0, 2.8))))
        q = lambda cx, x: [cx + .95 * x, 1.13 + g(x), 0]
        with self.beat(1):
            a = Dot(q(-3.6, -1.2), .13, color=GREEN)
            self.cue("With a smaller learning rate", FadeIn(land(-3.6), a, tx("small steps, warmup: stays in its valley", 26, GREEN, (-3.6, -.2))))
            for x in (-1.45, -1.55, -1.6):
                self.play(a.animate.move_to(q(-3.6, x)), run_time=.25)
        with self.beat(2):
            b = Dot(q(3.6, -2.4), .13, color=RED)
            self.show(land(3.6), b)
            self.cue("such large leaps", b.animate.move_to(q(3.6, -.4)), t=.3)
            self.play(b.animate.move_to(q(3.6, 1.5)), FadeIn(tx("large steps: the start is forgotten", 26, RED, (3.6, -.2))), run_time=.4)
        with self.beat(3):
            self.show(Line([-5.6, -1.7, 0], [5.6, -1.7, 0], color=DIM, stroke_width=4), Dot([-5.6, -1.7, 0], .1, color=INK), tx("start", 28, INK, (-5.6, -2.2)), tx("end of training", 28, INK, (5, -2.2)))
            self.cue("a point shortly after", Create(CurvedArrow([5.5, -1.55, 0], [-4.6, -1.55, 0], angle=.22, color=YELLOW, stroke_width=4)), FadeIn(Dot([-4.6, -1.7, 0], .12, color=YELLOW), tx("wind back to here", 28, YELLOW, (-3.5, -2.2))))
            self.cue("a modification of the hypothesis", FadeIn(tx("follow-up work: Frankle et al., 2019", 28, DIM, (0, -3.1))))


class S08(F):
    section, heading = 8, "Useful or only beautiful?"

    def construct(self):
        bm = Line([-3, 1.6, 0], [3, 1.6, 0], color=INK, stroke_width=8)
        base = VGroup(Line([0, 1.6, 0], [0, -.2, 0], color=INK, stroke_width=8), Line([-.8, -.2, 0], [.8, -.2, 0], color=INK, stroke_width=8))
        with self.beat(0):
            self.show(base, bm)
            self.cue("The tickets are sparse", FadeIn(tx("scattered holes,\\\\fifteen trainings", 28, RED, (-5.4, .2))))
        with self.beat(1):
            a = box("tool", (-3, 2.0), 1.4, .6, DIM, 30)
            self.cue("So as a tool", FadeIn(a), t=.3)
        with self.beat(2):
            b = box("insight", (3, 2.15), 1.9, .95, YELLOW, 36)
            self.cue("But as knowledge", FadeIn(b), t=.3)
            self.play(Rotate(VGroup(bm, a, b), -.24, about_point=[0, 1.6, 0]), run_time=.8)
            self.cue("small networks can learn", FadeIn(tx("small networks can learn", 34, GREEN, (4.4, -.1))))
            self.cue("train on a device", FadeIn(chip((0, -1.9), 1.5, TEAL), tx("next films: training on the chip", 30, TEAL, (3.6, -1.9))))
        with self.beat(3):
            self.cue("take many dice", FadeIn(*[die((-6 + .75 * i, -1.9), .55, YELLOW, (1, 3, 5)[i % 3]) for i in range(6)], tx("policies: many seeds", 30, YELLOW, (-4.1, -2.7))))


class S09(F):
    section, heading = 9, "What a good question achieves"

    def construct(self):
        with self.beat(0):
            self.cue("A single line of code", FadeIn(*code("net.load(theta_0)", "net.apply(mask)", size=34, at=(0, 2))))
        with self.beat(1):
            self.cue("what else did we change", FadeIn(tx("what else did we change?", 42, YELLOW, (0, .5))))
        with self.beat(2):
            for i, (n, ph) in enumerate((("hypothesis", "With a hypothesis"), ("control", "With a control"), ("limits", "with a chapter"))):
                x = -4.4 + 4.4 * i
                self.cue(ph, FadeIn(box(n, (x, -1.2), 3.4, .95, (BLUE, TEAL, PURPLE)[i], 34), tick((x, -2.3), GREEN, .9)))
