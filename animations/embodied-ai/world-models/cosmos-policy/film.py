"""Cosmos Policy: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/cosmos-policy.md
Build:   python tools/build_film.py cosmos-policy -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "cosmos-policy"
    domain = "embodied-ai"


CS = {"s": BLUE, "a": YELLOW, "s'": GREEN, "V": RED}


def tile(at, name, w=1.3, noisy=False, seed=0, lab=True):
    """One latent frame: a striped block, or noise if it is covered."""
    rng = np.random.default_rng(seed)
    c = CS[name]
    g = VGroup(Rectangle(width=w, height=w, color=DIM if noisy else c, stroke_width=4, fill_color=PANEL, fill_opacity=1))
    n = 8
    u = (w - .12) / n
    cols = rng.uniform(.2, .9, n)
    for i in range(n):
        for j in range(n):
            q = rng.uniform(0, .6) if noisy else {"a": cols[i], "V": .75, "s": .25 + .5 * ((i // 2 + j // 3) % 2), "s'": .25 + .5 * ((i // 2 + j // 3 + 1) % 2)}[name]
            g.add(Square(u, stroke_width=0, fill_color=INK if noisy else c, fill_opacity=q).move_to([(i - 3.5) * u, (j - 3.5) * u, 0]))
    if lab:
        g.add(tx("?" if noisy else {"s": "$s$", "a": "$a$", "s'": "$s'$", "V": "$V$"}[name], 34, RED if noisy else c, (0, w / 2 + .25)))
    return g.shift([*at, 0])


class S01(F):
    section, heading = 1, "No adapter"

    def construct(self):
        d, a, s = box("video model", (-4.2, 2), 3, 1, GREEN, 32), box("adapter", (0, 2), 2.2, .8, PURPLE, 30), box("small network", (4.2, 2), 3, .8, YELLOW, 30)
        ar = VGroup(arrow(d, a), arrow(a, s))
        with self.beat(0):
            self.show(d, a, s, ar)
        with self.beat(1):
            for i, (t_, ph) in enumerate((("which layers?", "Which layers"), ("how large?", "How large"), ("gradient through?", "May the gradient"))):
                self.cue(ph, FadeIn(tx(t_, 30, RED, (-4.2 + 4.2 * i, 1))), t=.4)
        with self.beat(2):
            self.cue("change nothing at all", Create(cross((0, 2), RED, 1.6)), Create(cross((4.2, 2), RED, 1.6)))
            m = box("finished video model, 2 billion", (0, -.8), 5.4, 1.2, GREEN, 32)
            self.cue("a finished video model", FadeIn(m))
            self.cue("Input: images", FadeIn(tx("images", 32, at=(-4.6, -.8)), Arrow([-3.8, -.8, 0], [-2.8, -.8, 0], buff=0, color=DIM), tx("images", 32, at=(4.7, -.8)), Arrow([2.8, -.8, 0], [3.8, -.8, 0], buff=0, color=DIM)))
        with self.beat(3):
            self.cue("disguise the movements", FadeIn(tx("disguise the movements as images", 42, YELLOW, (0, -2.5))))


class S02(F):
    section, heading = 2, "A film with strange frames"

    def construct(self):
        rng = np.random.default_rng(2)
        with self.beat(0):
            self.cue("latent frames", FadeIn(tile((-5.4, 1.9), "s", seed=1)))
        with self.beat(1):
            v = VGroup(*[Square(.3, color=BG, stroke_width=1, fill_color=YELLOW, fill_opacity=rng.uniform(.2, .9)) for _ in range(7)]).arrange(RIGHT, buff=.03).move_to([-3.4, .3, 0])
            self.cue("a few dozen numbers", FadeIn(v, tx("action", 28, YELLOW, (-5.4, .3))))
            t = tile((-3.2, 1.9), "a", seed=2)
            self.cue("copy them, again", TransformFromCopy(v, t), t=1.2)
            self.cue("a strange, striped pattern", FadeIn(tx("copied until it fills a frame", 28, YELLOW, (1.2, .3))))
        with self.beat(2):
            self.cue("with the state of the robot", FadeIn(tile((-1, 1.9), "s'", seed=3), tx("(the future)", 24, DIM, (-1, 1))))
            self.cue("with the value", FadeIn(tile((1.2, 1.9), "V", seed=4), tx("one number, copied thousands of times", 28, RED, (4.6, 1.9)).scale(.85)))
        with self.beat(3):
            D = VGroup(*[Dot([-5 + rng.normal(0, .55), -1.6 + rng.normal(0, .35), 0], .045, color=YELLOW) for _ in range(100)])
            self.cue("the average of all copies", FadeIn(D, tx("100 copies, each a bit off", 26, DIM, (-4.8, -2.7))))
            self.cue("the errors average out", *[d.animate.move_to([-1.4 + (d.get_x() + 5) * .1, -1.6 + (d.get_y() + 1.6) * .1, 0]) for d in D], t=1)
            self.cue("ten times smaller", FadeIn(eq(r"\text{sd}(\hat a)=\frac{\text{sd}(e)}{\sqrt n}", size=46, color=GREEN, at=(2.6, -1.6)), tx("(if the errors are independent)", 26, DIM, (2.6, -2.7))))


class S03(F):
    section, heading = 3, "One loss"

    def construct(self):
        N = ("s", "a", "s'", "V")
        with self.beat(0):
            A = [tile((-3.6 + 2.4 * i, 1.9), n, noisy=True, seed=i) for i, n in enumerate(N)]
            B = [tile((-3.6 + 2.4 * i, 1.9), n, seed=i) for i, n in enumerate(N)]
            self.cue("Add noise", FadeIn(*A))
            self.cue("remove the noise", *[FadeOut(a) for a in A], *[FadeIn(b) for b in B], t=1.4)
        with self.beat(1):
            self.cue("No second loss", FadeIn(eq(r"\mathcal L=\mathbb E\,\big\|D_\theta(x_0+n;\,\sigma,c)-x_0\big\|^2,\qquad x_0=[\,s,\ a,\ s',\ V(s')\,]", size=42, at=(0, .3))))
        with self.beat(2):
            self.cue("everything pays attention", FadeIn(tx("the action knows the future image, and the image knows the action", 32, YELLOW, (0, -.6))))
        with self.beat(3):
            h = HBars([("whole strip", 67.1, GREEN, "67.1\\%"), ("only the action", 44.4, RED, "44.4\\%")], (-.4, -1.8), 5, .5, .72, 67.1, 30)
            self.cue("sixty-seven to forty-four", *h.grow(0), *h.grow(1))
            self.cue("show where this leads", FadeIn(tx("it plans better if it also has to show where this leads", 32, YELLOW, (0, -3))))


class S04(F):
    section, heading = 4, "Three roles, one mask"

    def construct(self):
        N = ("s", "a", "s'", "V")
        R = (("policy", r"p(a,s',V\mid s)", (0,), YELLOW, "That's a policy", "Leave the present clear", "half"), ("world model", r"p(s',V\mid s,a)", (0, 1), GREEN, "That's a world model", "and the action clear", "a quarter"), ("critic", r"p(V\mid s,a,s')", (0, 1, 2), RED, "That's a critic", "Leave everything clear", "a quarter"))
        with self.beat(0):
            self.show(tx("clear: given. Noisy: fill it in.", 34, YELLOW, (0, 2.85)))
        for k, (n, e, clear, c, ph, ph0, part) in enumerate(R):
            y = 1.75 - 1.45 * k
            with self.beat(k + 1):
                self.cue(ph0, FadeIn(*[tile((-5.6 + 1.45 * i, y), m, w=1.1, noisy=i not in clear, seed=10 * k + i, lab=False) for i, m in enumerate(N)]))
                self.cue(ph, FadeIn(tx(n, 38, c, (1.3, y)), eq(e, size=40, at=(4.6, y))))
        with self.beat(4):
            self.cue("The same network", FadeIn(tx("same network, same weights", 34, YELLOW, (-3.3, -2.8))))
            self.cue("half of the batch", FadeIn(tx("training: 50\\% policy, 25\\% world model, 25\\% critic", 28, at=(3.4, -2.8))))


class S05(F):
    section, heading = 5, "Where does the value come from?"

    def construct(self):
        pl = Plot((0, 20), (0, 1.05), 5.6, 2.4, (-3.4, 1.2), yt=(0, 1), x="time", y="$V$")
        with self.beat(0):
            self.show(pl)
            self.cue("gets one point", FadeIn(pl.dot(20, 1, GREEN, .12)))
            self.cue("gets zero", FadeIn(pl.dot(20, 0, RED, .12)), Create(pl.line([0, 20], [0, 0], RED, 6)))
            self.cue("discounted step by step", Create(pl.fn(lambda t: .88 ** (20 - t), GREEN, 6)), FadeIn(eq(r"V(s_t)=\gamma^{\,T-t}R_T,\quad R_T\in\{0,1\}", size=42, color=YELLOW, at=(3.6, 2))))
        with self.beat(1):
            self.cue("Monte Carlo", FadeIn(tx("Monte Carlo: how it went", 30, at=(3.6, 1.1)), tx("no Bellman equation", 30, DIM, (3.6, .5))))
        with self.beat(2):
            self.cue("everything will be fine", FadeIn(tx("only successes in the data? then the critic says: everything will be fine", 32, RED, (0, -1))))
        with self.beat(3):
            self.cue("let the first policy run", FadeIn(tx("so let the first policy run, failures included", 32, GREEN, (0, -1.7))))
            self.cue("one that proposes", FadeIn(box("proposes", (-2.6, -2.75), 3.6, .9, YELLOW, 34)))
            self.cue("one that checks", FadeIn(box("checks", (2.6, -2.75), 3.6, .9, RED, 34)))


class S06(F):
    section, heading = 6, "The best of eight"

    def construct(self):
        o = np.array([-6, 1.4, 0])
        rng = np.random.default_rng(5)
        V = [.31, .52, .18, .66, .91, .44, .27, .58]
        P = [curve([o[:2], (-5, 1.4 + .13 * (3.5 - i) + rng.normal(0, .06)), (-3.4, 1.4 + .36 * (3.5 - i))], DIM, 4) for i in range(8)]
        with self.beat(0):
            self.cue("eight suggestions", LaggedStart(*[Create(p) for p in P], lag_ratio=.1), FadeIn(Dot(o, .1, color=BLUE)), t=1)
            self.cue("how does this end", *[FadeIn(Square(.3, color=GREEN, stroke_width=2, fill_color=GREEN, fill_opacity=.3).move_to([-3.1, 1.4 + .36 * (3.5 - i), 0])) for i in range(8)])
            self.cue("how good is that", *[FadeIn(tx(f"{v:.2f}", 24, RED, (-2.5, 1.4 + .36 * (3.5 - i)))) for i, v in enumerate(V)])
            self.cue("carry out the best", P[4].animate.set_stroke(YELLOW, 9), FadeIn(tx("(our grades)", 22, DIM, (-1.5, 2.66))))
        pl = Plot((-3, 3), (0, .42), 5.6, 2, (3.4, 1.5))
        with self.beat(1):
            self.cue("a bell curve", FadeIn(pl), Create(pl.fn(lambda x: np.exp(-x * x / 2) / 2.5066, BLUE, 6)))
            self.cue("one point four", Create(pl.vline(1.42, GREEN)), FadeIn(tx("$+1.42\\,\\sigma$", 32, GREEN, pl.p(2.3, .32)[:2]), tx("best of 8, on average", 26, DIM, (3.4, .15))))
        with self.beat(2):
            self.cue("If its judgement correlates", FadeIn(eq(r"\text{gain}\approx1.42\,\rho\,\sigma", size=48, color=YELLOW, at=(0, -1.1))))
            self.cue("one point three is left", FadeIn(eq(r"\rho=0.9\ \to\ 1.28", size=42, color=GREEN, at=(-3, -2))))
            self.cue("only zero point seven", FadeIn(eq(r"\rho=0.5\ \to\ 0.71", size=42, color=RED, at=(3, -2))))
        with self.beat(3):
            self.cue("How well you judge", FadeIn(tx("not how many you try: how well you judge", 38, YELLOW, (0, -3))))


class S07(F):
    section, heading = 7, "Is it a policy with a probability?"

    def construct(self):
        with self.beat(0):
            self.cue("A real distribution", FadeIn(tx("a distribution with several modes, without an accessible probability", 32, at=(0, 2.7))))
        v, b = box("value", (-4.6, .8), 2.2, 1, RED, 36), box("better action", (4.6, .8), 2.8, 1, GREEN, 36)
        with self.beat(1):
            self.cue("improve the policy with rewards", FadeIn(v, b))
            self.cue("by selecting", Create(CurvedArrow([-3.4, .5, 0], [3.1, .5, 0], angle=.55, color=YELLOW, stroke_width=7)), FadeIn(tx("into the choice: search", 32, YELLOW, (0, -.75))))
        with self.beat(2):
            self.cue("instead of by gradient", Create(CurvedArrow([-3.4, 1.1, 0], [3.1, 1.1, 0], angle=-.45, color=DIM, stroke_width=5)), FadeIn(tx("into the weights: gradient", 30, DIM, (0, 2))))
            self.cue("AlphaGo did it", FadeIn(tx("AlphaGo: moves suggested, positions judged, a search in between", 32, BLUE, (0, -1.8))))
        with self.beat(3):
            self.cue("costs you once", FadeIn(tx("gradient: costs you once", 32, at=(-3.2, -2.8))))
            self.cue("costs you every time", FadeIn(tx("search: costs you every time", 32, at=(3.4, -2.8))))


class S08(F):
    section, heading = 8, "The numbers"

    def construct(self):
        with self.beat(0):
            h = HBars([("LIBERO", 98.5, GREEN, "98.5"), ("next best", 97, DIM, "97")], (-3.2, 2.2), 2.8, .42, .6, 100, 28)
            self.cue("ninety-eight and a half", *h.grow(0))
            self.cue("have ninety-seven", *h.grow(1))
            self.cue("saturated", FadeIn(tx("saturated", 28, RED, (-3, 1.35))))
        with self.beat(1):
            g = HBars([("kitchen, 50 demos", 67, GREEN, "67"), ("ALOHA", 94, GREEN, "94"), ("ALOHA, $\\pi_{0.5}$", 89, DIM, "89"), ("unfamiliar", 89, GREEN, "89"), ("unfamiliar, $\\pi_{0.5}$", 92, DIM, "92")], (4, 1.4), 2.6, .38, .56, 100, 26)
            for i, ph in enumerate(("sixty-seven, at the top", "ninety-four points", "gets eighty-nine")):
                self.cue(ph, *g.grow(i))
            self.cue("in unfamiliar situations", *g.grow(3), *g.grow(4))
        ax = Line([-6, -1.5, 0], [6, -1.5, 0], color=DIM, stroke_width=4)
        X = lambda s: -5.6 + 11 * s / 5
        def mark(s, lab, c, y, dx=0):
            return FadeIn(Dot([X(s), -1.5, 0], .13, color=c), tx(lab, 28, c, (X(s) + dx, y)))
        with self.beat(2):
            self.cue("six tenths of a second", FadeIn(ax, tx("seconds per plan", 26, DIM, (0, -1.95))), mark(.61, "0.61 s, no planning", YELLOW, -.95, .8))
            self.cue("almost five seconds", mark(4.9, "4.9 s, with planning, 8 GPUs, about $+12$ points", RED, -.95, -2.6))
        with self.beat(3):
            self.cue("one single denoising step", mark(.16, "0.16 s", GREEN, -2.05, 0), FadeIn(tx("one denoising step: 66 instead of 67\\% in the kitchen", 32, GREEN, (0, -2.9))))


class S09(F):
    section, heading = 9, "The thought that stays"

    def construct(self):
        with self.beat(0):
            self.show(tx("looks only one step ahead, needs hundreds of attempts", 30, DIM, (0, 2.8)))
        S = [("In", None), ("$s$", BLUE), ("do", None), ("$a$", YELLOW), ("then", None), ("$s'$", GREEN), ("happens, worth", None), ("$V$", RED)]
        g = VGroup(*[tx(t_, 44, c or INK) if c is None else VGroup(RoundedRectangle(width=1.1, height=.95, corner_radius=.1, color=c, stroke_width=4, fill_color=PANEL, fill_opacity=1), tx(t_, 44, c)) for t_, c in S]).arrange(RIGHT, buff=.28).move_to([0, 1.3, 0])
        with self.beat(1):
            self.cue("Give it a strip", FadeIn(g))
            self.cue("Cover what you want", *[g[k][0].animate.set_fill(DIM, .35) for k in (3, 5, 7)])
        with self.beat(2):
            self.cue("three gaps in the same text", FadeIn(tx("policy, model and critic: three gaps in the same text", 38, YELLOW, (0, -.4))))
        with self.beat(3):
            self.cue("seven times as large", FadeIn(tx("next: a model 7 times as large, reacting 7 times a second", 34, GREEN, (0, -2))))
