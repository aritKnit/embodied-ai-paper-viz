"""Pi Zero: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/pi0.md
Build:   python tools/build_film.py pi0 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "pi0"
    domain = "embodied-ai"


def velocity(x, t):
    """Best single prediction for goals -1 and +1 with unit noise: (E[A|x] - x) / (1 - t)."""
    return (np.tanh(t * x / (1 - t) ** 2) - x) / (1 - t)


def euler(x, n=10):
    out = [x]
    for k in range(n):
        x = x + velocity(x, k / n) / n
        out.append(x)
    return out


class S01(F):
    section, heading = 1, "Folding laundry"

    def construct(self):
        with self.beat(0):
            sh = Polygon([-.6, -1, 0], [-.6, .3, 0], [-1.1, 0, 0], [-1.4, .5, 0], [-.5, 1, 0], [.5, 1, 0], [1.4, .5, 0], [1.1, 0, 0], [.6, .3, 0], [.6, -1, 0], color=BLUE, fill_color=BLUE, fill_opacity=.4, stroke_width=4).move_to([0, 1.2, 0])
            crumple = sh.copy().apply_function(lambda p: p + np.array([.22 * np.sin(5 * p[1]), .2 * np.sin(6 * p[0]), 0]))
            self.show(crumple)
            self.cue("smooths it", Transform(crumple, sh), t=1)
            self.cue("folds it", crumple.animate.stretch(.45, 0).stretch(.6, 1), t=.8)
            self.cue("puts it on the pile", crumple.animate.shift(RIGHT * 3 + DOWN * .5), *[FadeIn(RoundedRectangle(width=1.4, height=.28, corner_radius=.1, stroke_width=0, fill_color=c, fill_opacity=.7).move_to([3, -.2 - .32 * i, 0])) for i, c in enumerate((GREEN, YELLOW, PURPLE))])
        with self.beat(1):
            self.wipe()
            self.cue("OpenVLA understands", FadeIn(box("OpenVLA", (-4, 1.8), 3.4, 1, PURPLE, 38), tx("understands sentences", 30, GREEN, (-4, .9))))
            self.cue("six decisions per second", FadeIn(tx("6 decisions a second", 30, RED, (-4, .3))))
        with self.beat(2):
            self.cue("ACT and Diffusion Policy", FadeIn(box("ACT, Diffusion Policy", (4, 1.8), 4.4, 1, BLUE, 38), tx("50 Hz, smooth", 30, GREEN, (4, .9))))
            self.cue("don't understand any", FadeIn(tx("no sentences, each task from zero", 30, RED, (4, .3))))
        with self.beat(3):
            self.cue("Pi zero sews", *[Create(Line([-1.6 + .5 * i, 1.65, 0], [-1.35 + .5 * i, 1.95, 0], color=YELLOW, stroke_width=6)) for i in range(6)], FadeIn(tx("$\\pi_0$", 56, YELLOW, (.1, 2.6))))
            self.cue("where exactly", FadeIn(tx("where exactly do you put the seam?", 38, YELLOW, (0, -1.2))))


class S02(F):
    section, heading = 2, "From noise to action, in a straight line"

    def construct(self):
        rng = np.random.default_rng(6)
        N = np.c_[-3.8 + rng.normal(0, .55, 26), .6 + rng.normal(0, .75, 26)]
        ang = rng.uniform(-.9, .9, 26)
        A = np.c_[2.4 + 1.6 * np.cos(ang), .6 + 1.7 * np.sin(ang)]
        with self.beat(0):
            c = curve([(-5, -1.9), (-3, -2.6), (-1, -1.7), (1, -2.7), (3, -2), (5, -2.4)], DIM, 5)
            cap = tx("diffusion (sketch)", 28, DIM, (0, -3.1))
            self.cue("The path was crooked", Create(c), FadeIn(cap), t=1)
        with self.beat(1):
            self.play(FadeOut(c), FadeOut(cap), run_time=.3)
            nd, ad = VGroup(*[Dot([*p, 0], .06, color=DIM) for p in N]), VGroup(*[Dot([*p, 0], .07, color=GREEN) for p in A])
            self.cue("Take a real action", FadeIn(ad, tx("actions", 30, GREEN, (4.8, 2.4))))
            self.cue("a random point of noise", FadeIn(nd, tx("noise", 30, DIM, (-4, 2.7))))
            self.cue("Draw a straight line", *[Create(Line([*p, 0], [*q, 0], color=FAINT, stroke_width=2)) for p, q in zip(N, A)], t=1)
            d = Dot([*N[3], 0], .13, color=YELLOW)
            self.cue("At time zero", FadeIn(d, tx("$\\tau=0$", 30, YELLOW, (-4, -1.3))))
            self.cue("At time one", FadeIn(tx("$\\tau=1$", 30, YELLOW, (3.4, -1.3))), d.animate.move_to([*A[3], 0]), t=1.2)
            self.play(d.animate.move_to([*(.55 * N[3] + .45 * A[3]), 0]), run_time=.5)
        with self.beat(2):
            u = (A[3] - N[3]) / np.linalg.norm(A[3] - N[3])
            p = d.get_center()
            self.cue("Action minus noise", GrowArrow(Arrow(p, p + 1.6 * np.array([*u, 0]), buff=0, color=YELLOW, stroke_width=8)), FadeIn(tx("$A-\\varepsilon$", 34, YELLOW, (.1, 2.6))))
            g = Arrow(p, p + 1.6 * np.array([np.cos(-1.1), np.sin(-1.1), 0]), buff=0, color=BLUE, stroke_width=8)
            self.cue("that's exactly what the network", GrowArrow(g))
            self.cue("In which direction", g.animate.rotate(np.arctan2(u[1], u[0]) + 1.05, about_point=p), t=1)
        with self.beat(3):
            self.cue("Predicted velocity minus", FadeIn(eq(r"\mathcal L=\mathbb E_{\tau,\varepsilon}\big\|v_\theta(A^\tau,o)-(A-\varepsilon)\big\|^2,\qquad A^\tau=\tau A+(1-\tau)\varepsilon", size=42, at=(0, -2.3))))


class S03(F):
    section, heading = 3, "Many threads through one point"

    def construct(self):
        pl = Plot((0, 1), (-1.3, 1.3), 8, 4.2, (-1.6, .35), xt=(1,), yt=(-1, 0, 1), y="", x="")
        with self.beat(0):
            c = np.array([-1.5, .3, 0])
            self.show(Dot(c, .14, color=YELLOW))
            th = VGroup(*[Line(c + np.array([-3, dy, 0]), c + np.array([3, 1.5 * s, 0]), color=FAINT, stroke_width=3) for dy, s in ((-1, 1), (.9, -1))])
            self.cue("One leads to the left", FadeIn(th))
            self.cue("it names the average", GrowArrow(Arrow(c, c + RIGHT * 1.8, buff=0, color=RED, stroke_width=8)), FadeIn(tx("the average", 32, RED, (.6, .75))))
        P = euler(.3)
        with self.beat(1):
            self.wipe()
            self.cue("minus one and plus one", FadeIn(pl, tx("$\\tau$", 32, DIM, pl.p(1, 0)[:2] + np.array([.5, 0]))), FadeIn(pl.dot(1, 1, GREEN, .14), pl.dot(1, -1, GREEN, .14)))
            Ar = VGroup()
            for t in np.linspace(.05, .9, 9):
                for x in np.linspace(-1.1, 1.1, 9):
                    v = velocity(x, t)
                    d = np.array([.42, .42 * v * (4.2 / 2.6) / 8, 0])
                    d = d / np.linalg.norm(d) * .34
                    q = pl.p(t, x)
                    Ar.add(Arrow(q - d / 2, q + d / 2, buff=0, color=DIM, stroke_width=3, max_tip_length_to_length_ratio=.35))
            self.cue("zero point three", FadeIn(pl.dot(0, .3, YELLOW, .13), tx("0.3", 30, YELLOW, pl.p(0, .3)[:2] + np.array([-.55, 0]))), FadeIn(Ar))
        path = pl.line(np.linspace(0, 1, 11), P, YELLOW, 6)
        with self.beat(2):
            self.cue("The arrow turns", FadeIn(tx("the best guess:", 30, at=(5, 2.4)), eq(r"v^*=\frac{\tanh\frac{\tau x}{(1-\tau)^2}-x}{1-\tau}", size=38, at=(5, 1.4))))
            self.cue("Watch the numbers", Create(path), t=2.6)
            self.show(*[tx(f"{P[k]:.2f}", 26, YELLOW, pl.p(k / 10, P[k])[:2] + np.array([-.1, .32])) for k in (4, 7, 8)], t=.4)
        with self.beat(3):
            self.cue("one single large step", Create(DashedLine(pl.p(0, .3), pl.p(1, 0), color=RED, stroke_width=5)), FadeIn(tx("one step: 0", 28, RED, pl.p(1, 0)[:2] + np.array([1.2, -.4]))))
            self.cue("Pi zero takes ten", FadeIn(tx("$\\pi_0$: ten steps", 34, GREEN, (5, -2))))
            self.add(tx("(our example)", 24, DIM, (5, -2.6)))


class S04(F):
    section, heading = 4, "Two experts, one conversation"

    def construct(self):
        with self.beat(0):
            L = VGroup(*[Rectangle(width=3.4, height=.5, color=PURPLE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-3.4, 2 - .75 * i, 0]) for i in range(5)])
            self.cue("PaliGemma", FadeIn(L, tx("PaliGemma: 3 billion", 32, PURPLE, (-3.4, 2.75))))
            self.cue("ten times for each", FadeIn(tx("ten passes for each movement: too slow", 30, RED, (0, -2))))
            no = self.mobjects[-1]
        with self.beat(1):
            R = VGroup(*[Rectangle(width=1.5, height=.5, color=GREEN, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([2.6, 2 - .75 * i, 0]) for i in range(5)])
            self.cue("a small one, three hundred", FadeOut(no), FadeIn(R, tx("action expert: 300 million", 32, GREEN, (3, 2.75))))
            self.show(tx("image, sentence", 28, PURPLE, (-3.4, -1.6)), tx("actions", 28, GREEN, (2.6, -1.6)), t=.4)
        with self.beat(2):
            Ar = [Arrow(a.get_right(), b.get_left(), buff=.1, color=YELLOW, stroke_width=6) for a, b in zip(L, R)]
            self.cue("At every layer", LaggedStart(*[GrowArrow(a) for a in Ar], lag_ratio=.2), t=1.2)
            self.cue("it's forbidden", Create(DashedLine([1.6, -2.2, 0], [-1.5, -2.2, 0], color=RED)), Create(cross((0, -2.2), RED, 1.5)))
        with self.beat(3):
            self.cue("one vector at the end", FadeIn(tx("Octo: one vector at the end", 30, DIM, (-3.4, -2.95))))
            self.cue("reads along", FadeIn(tx("$\\pi_0$: reads along at every layer", 32, YELLOW, (3.2, -2.95))))


class S05(F):
    section, heading = 5, "The mask that saves time"

    def construct(self):
        N = [("image, sentence", PURPLE), ("robot state", BLUE), ("50 actions", GREEN)]
        c0, s = np.array([-3.3, 1.9, 0]), .85
        C = {(r, c): Square(s - .06, stroke_width=1, stroke_color=FAINT, fill_color=N[r][1], fill_opacity=.85 if c <= r else .04).move_to(c0 + [c * s, -r * s, 0]) for r in range(3) for c in range(3)}
        with self.beat(0):
            for r, ph in enumerate(("First, image and sentence", "Then the state", "the fifty noisy actions")):
                self.cue(ph, *[FadeIn(C[r, c]) for c in range(3)], FadeIn(tx(N[r][0], 30, N[r][1], (-5.4, 1.9 - r * s))))
        with self.beat(1):
            self.cue("compute them once", Create(Rectangle(width=2 * s, height=2 * s, color=YELLOW, stroke_width=5).move_to(c0 + [s / 2, -s / 2, 0])), FadeIn(tx("computed once: the cache", 32, YELLOW, (2.9, 1.5))))
            self.until("The ten steps", .25)
            self.play(FadeIn(tx("ten flow steps: only the small expert", 32, GREEN, (3.2, .4))), run_time=.4)
            for k in range(4):
                self.play(*[C[2, c].animate.set_fill(YELLOW if k % 2 == 0 else GREEN) for c in range(3)], run_time=.3)
        with self.beat(2):
            x = -5.5
            for w, col, ph in ((14, BLUE, "fourteen milliseconds"), (32, PURPLE, "Thirty-two"), (27, GREEN, "twenty-seven")):
                b = Rectangle(width=w * .15, height=.6, stroke_width=0, fill_color=col, fill_opacity=.9).move_to([x, -1.3, 0], aligned_edge=LEFT)
                x += w * .15
                self.cue(ph, GrowFromEdge(b, LEFT), FadeIn(tx(str(w), 28, BG).move_to(b)))
            self.cue("seventy-three milliseconds", FadeIn(tx("73 ms", 38, YELLOW).next_to([x, -1.3, 0], RIGHT, buff=.3)))
            ch = VGroup(*[Rectangle(width=.2, height=.45, stroke_width=0, fill_color=GREEN, fill_opacity=.9) for _ in range(50)]).arrange(RIGHT, buff=.03).move_to([-.1, -2.3, 0])
            self.cue("a chunk of fifty steps", FadeIn(ch))
        with self.beat(3):
            self.cue("carries out half", *[q.animate.set_fill(opacity=.25) for q in ch[25:]], FadeIn(tx("carry out 25 of 50, then think again: 50 Hz with two big passes a second", 28, at=(0, -3))))


class S06(F):
    section, heading = 6, "The policy, and its probability"

    def construct(self):
        with self.beat(0):
            fl, ar = flow(["noise", "$\\pi_0$", "chunk"], 2.4, 2.2, .9, 1, [DIM, YELLOW, GREEN], 34)
            self.cue("You give it noise", FadeIn(fl, ar))
            self.cue("seven hundred dimensions", FadeIn(tx("$50\\times14=700$ dimensions", 32, at=(0, 1.4))))
        with self.beat(1):
            t = table([("", "sample", "loss", "$\\log\\pi$"), ("Gaussian, bins", "yes", "yes", ("yes", GREEN)), ("diffusion, flow", "yes", "yes", ("no", RED))], (-2.4, -.2), (3, 1.6, 1.5, 1.6), .65, 32)
            self.cue("run the flow backwards", FadeIn(t[0], t[1]))
            self.cue("there's an X again", FadeIn(t[2]), Create(Circle(.4, color=RED, stroke_width=5).move_to(t[2][3])))
        with self.beat(2):
            self.cue("this X is in the way", FadeIn(lines("to learn from success and failure:", "$\\pi^*_{0.6}$ adds a word, not a gradient", size=30, color=YELLOW, at=(-2.4, -2.3), left=False)))
        with self.beat(3):
            pl = Plot((0, 1), (0, 1.7), 3.6, 2, (4.6, -.9), xt=(0, .4, 1), x="$\\tau$")
            f = lambda t: 1.5 * np.sqrt(max(0, 1 - t / .999)) / .999
            xs = np.linspace(0, .999, 200)
            self.cue("Early ones", FadeIn(pl, pl.area(xs, [f(x) for x in xs], BLUE, .3)), Create(pl.line(xs, [f(x) for x in xs], BLUE, 5)))
            self.cue("which movement", FadeIn(pl.vline(.4, YELLOW), tx("mean 0.40", 28, YELLOW, (4.6, .55))))


class S07(F):
    section, heading = 7, "Ten thousand hours"

    def construct(self):
        with self.beat(0):
            self.cue("more than ten thousand", FadeIn(big("10,000+ hours", "7 kinds of robot, 68 tasks", GREEN, (0, 2), 72)))
        with self.beat(1):
            self.cue("Fill up with zeros", FadeIn(tokens(7, (-1.65, .3), BLUE, .42, .08), tokens(11, (2.9 - .35, .3), DIM, .42, .08, opacity=.3), tx("7 joints + zeros = 18", 30, at=(0, -.25))))
        with self.beat(2):
            self.wipe()
            h = HBars([("laundry", 1000, DIM, "1000"), ("box", 1, DIM, "1")], (0, 2.1), 7, .45, .7, 1000, 32)
            self.cue("a thousand times as much", *h.grow(0), *h.grow(1))
            self.cue("to the power of", FadeIn(eq(r"w_i\propto n_i^{0.43}", size=46, color=YELLOW, at=(0, .8))))
            k = HBars([("laundry", 19.5, GREEN, "19.5"), ("box", 1, GREEN, "1")], (0, -.4), 7, .45, .7, 19.5, 32)
            self.cue("twenty times as much", *k.grow(0), *k.grow(1))
        with self.beat(3):
            self.cue("First broadly", FadeIn(box("broad: everything, ability", (-3.4, -2.1), 5.8, 1.3, BLUE, 34)))
            b = box("narrow: clean data, style", (3.5, -2.1), 5, .8, GREEN, 34)
            self.cue("Then for the hard tasks", FadeIn(b), GrowArrow(Arrow([-.45, -2.1, 0], [.95, -2.1, 0], buff=0, color=DIM)))


class S08(F):
    section, heading = 8, "What it does"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("folding laundry", "Folding laundry"), ("clearing tables", "clearing tables"), ("building boxes", "building boxes"), ("packing eggs", "packing eggs"))):
                self.cue(ph, FadeIn(box(s, (-4.8 + 3.2 * i, 2.3), 2.9, .85, BLUE, 30)), t=.4)
            m = Rectangle(width=8, height=.4, color=DIM, stroke_width=3).move_to([0, 1.2, 0])
            self.cue("more than half", FadeIn(m), GrowFromEdge(Rectangle(width=4, height=.36, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([-4, 1.2, 0], aligned_edge=LEFT), LEFT), FadeIn(tx("more than 50\\% of the points on all of them", 30, GREEN, (0, .7))))
        with self.beat(1):
            pl = Plot((0, 11), (0, 1.05), 4.6, 2.2, (-3.8, -1.3), xt=(1, 5, 10), x="hours of data (sketch)")
            xs = np.linspace(.3, 11, 80)
            self.cue("One hour, five hours", FadeIn(pl))
            self.cue("pi zero is clearly ahead", Create(pl.line(xs, .92 - .55 * np.exp(-xs / 1.6), YELLOW, 5)), FadeIn(tx("$\\pi_0$", 32, YELLOW, pl.p(3.6, .98)[:2])))
            self.cue("others catch up", Create(pl.line(xs, .85 - .85 * np.exp(-xs / 3), DIM, 5)), FadeIn(tx("others", 28, DIM, pl.p(4.4, .38)[:2])))
        with self.beat(2):
            self.cue("a small version without it", FadeIn(box("with the language model: follows sentences", (3.4, -.6), 6.2, .85, GREEN, 28), box("without it: the same hands, no head", (3.4, -1.7), 6.2, .85, RED, 28)))
        with self.beat(3):
            self.cue("clear the table", FadeIn(tx("``clear the table'' $\\to$ ``pick up the napkin'': by another model", 26, at=(3.1, -2.75))))


class S09(F):
    section, heading = 9, "Open ends"

    def construct(self):
        with self.beat(0):
            self.cue("the best mixture of data", FadeIn(tx("the best mixture of data: unknown", 34, DIM, (0, 2.7))))
            self.cue("In a strange kitchen", FadeIn(tx("a strange kitchen: that's $\\pi_{0.5}$", 34, YELLOW, (0, 2.1))))
        with self.beat(1):
            self.cue("a small expert that flows", FadeIn(tx("understand big, flow small: GR00T, SmolVLA, many more", 34, GREEN, (0, 1.4))))
        with self.beat(2):
            pl = Plot((0, 1), (-1.2, 1.2), 9, 3.2, (0, -1.1), yt=(-1, 0, 1))
            self.cue("take the point", FadeIn(pl, pl.dot(0, .3, YELLOW, .13)))
            t = np.linspace(0, 1, 11)
            self.cue("It follows an average", Create(pl.line(t, euler(.3), YELLOW, 6)), Create(pl.line(t, euler(-.3), BLUE, 6)), t=2)
            self.cue("made a decision", FadeIn(pl.dot(1, 1, GREEN, .15), pl.dot(1, -1, GREEN, .15)))
