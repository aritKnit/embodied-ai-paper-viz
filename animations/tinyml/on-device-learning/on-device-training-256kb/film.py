"""Training under 256 KB: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/on-device-learning/on-device-training-256kb.md
Build:   python tools/build_film.py on-device-training-256kb -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "on-device-training-256kb"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Three hundred megabytes too much"

    def construct(self):
        Y = lambda kb: -2.6 + 5.0 * (np.log10(kb) - 2) / 3.6
        with self.beat(0):
            self.show(Line([-5.4, -2.7, 0], [-5.4, 2.6, 0], color=DIM, stroke_width=4))
            self.cue("Three hundred and three megabytes", FadeIn(Dot([-5.4, Y(303e3), 0], .16, color=RED), tx("303 MB", 40, RED, (-4.1, Y(303e3)))))
        with self.beat(1):
            self.cue("a quarter of one megabyte", FadeIn(Dot([-5.4, Y(256), 0], .16, color=GREEN), tx("256 KB", 40, GREEN, (-4.1, Y(256)))))
        with self.beat(2):
            self.cue("a factor of ten", FadeIn(Dot([-5.4, Y(303e2), 0], .13, color=YELLOW), tx("TinyTL: a factor of ten", 30, YELLOW, (-3.3, Y(303e2)))))
        with self.beat(3):
            for i, (n, q, ph, c) in enumerate((("numbers", "learn with whole numbers?", "One from numerics", BLUE), ("selection", "what's worth learning?", "One from optimisation", YELLOW), ("compiler", "who's wasting memory?", "one from compiler", TEAL))):
                x, y = 1.0 + 1.8 * i, 1.6 - 1.7 * i
                self.cue(ph, FadeIn(box(n, (x, y), 2.7, .9, c, 34), tx(q, 26, DIM, (x, y - .75))))


class S02(F):
    section, heading = 2, "Eight bits don't want to learn"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            h = HBars([("decimals", 73.3, GREEN, "73.3\\%"), ("whole numbers", 64.9, RED, "64.9\\%")], (-2.2, 2.2), 4, .45, .7, 73.3, 30)
            self.cue("With decimals", *h.grow(0))
            self.cue("With whole numbers", *h.grow(1), FadeIn(tx("8 points gone", 32, RED, (4, 2.2))))
        rng = np.random.default_rng(7)
        p = Plot((0, 40), (0, 10), 9.4, 3.2, (0, -.6), x="layer (sketch)", y="size of weight / size of gradient (log)")
        a = [2 + rng.normal(0, .25) for _ in range(40)]
        b = [7.2 + rng.normal(0, .9) for _ in range(40)]
        with self.beat(2):
            self.show(p)
            self.cue("With decimals, there's a certain ratio", Create(p.line(range(40), a, GREEN, 4)), FadeIn(tx("decimals", 28, GREEN, (5.5, -1.5))))
            self.cue("completely different", Create(p.line(range(40), b, RED, 4)), FadeIn(tx("whole numbers", 28, RED, (5.7, .2))))
        with self.beat(3):
            self.cue("some don't move at all", FadeIn(tx("some don't move at all, others jump", 34, YELLOW, (0, -3.15))))


class S03(F):
    section, heading = 3, "The scale is to blame"

    def construct(self):
        with self.beat(0):
            self.cue("The real weight equals", FadeIn(eq(r"W=s\,\bar W", size=52, at=(0, 2.4))))
            self.cue("Real weight: zero point five", FadeIn(tx("weight", 30, DIM, (-5.4, 1)), box("0.5", (-2.6, 1), 2, .9, BLUE, 38)))
            self.cue("whole number is fifty", FadeIn(box("50", (3.4, 1), 2, .9, YELLOW, 38), arrow((-1.5, 1), (2.3, 1)), tx("$\\times100$", 32, YELLOW, (.4, 1.35))))
        with self.beat(1):
            self.cue("Now the gradient", FadeIn(tx("gradient", 30, DIM, (-5.4, -.4)), box("0.02", (-2.6, -.4), 2, .9, BLUE, 38)))
            self.cue("a hundred times smaller", FadeIn(box("0.0002", (3.4, -.4), 2, .9, YELLOW, 38), arrow((-1.5, -.4), (2.3, -.4)), tx("$\\div100$", 32, YELLOW, (.4, -.05))))
        with self.beat(2):
            self.cue("the ratio's off by ten thousand", FadeIn(tx("10{,}000", 46, RED, (5.7, .3))))
            self.cue("One over scale, squared", FadeIn(eq(r"\frac{\|\bar W\|}{\|G_{\bar W}\|}=\frac{\|W\|/s}{s\,\|G_W\|}=s^{-2}\,\frac{\|W\|}{\|G_W\|}", size=46, color=RED, at=(0, -1.9))))
        with self.beat(3):
            self.cue("every layer has its own scale", FadeIn(tx("every layer has its own $s$: no single learning rate suits them all", 32, YELLOW, (0, -3.2))))


class S04(F):
    section, heading = 4, "One multiplication"

    def construct(self):
        with self.beat(0):
            self.cue("Multiply the gradient", FadeIn(eq(r"\tilde G_{\bar W}=G_{\bar W}\cdot s_W^{-2}", size=58, color=YELLOW, at=(0, 2.4))))
        with self.beat(1):
            rng = np.random.default_rng(7)
            p = Plot((0, 40), (0, 10), 5, 2.4, (-4, .1), x="layer (sketch)")
            a = [2 + rng.normal(0, .25) for _ in range(40)]
            b = [7.2 + rng.normal(0, .9) for _ in range(40)]
            l = p.line(range(40), b, RED, 4)
            self.show(p, p.line(range(40), a, GREEN, 4), l)
            self.cue("it's already in the network", Transform(l, p.line(range(40), [v + .25 for v in a], YELLOW, 4)), t=1)
        h = HBars([("whole numbers", 64.9, RED, "64.9\\%"), ("Adam", 71.8, BLUE, "71.8\\%"), ("scaled", 73.5, GREEN, "73.5\\%")], (3.7, .3), 2.6, .45, .75, 73.5, 28)
        with self.beat(2):
            self.play(*h.grow(0), run_time=.3)
            self.cue("seventy-three and a half", *h.grow(2))
        with self.beat(3):
            self.cue("An optimiser like Adam", *h.grow(1))
            self.cue("Three times the memory", FadeIn(tx("Adam: 3 times the memory", 28, BLUE, (3.9, -1.2))))
        with self.beat(4):
            self.cue("a problem of units", FadeIn(tx("not too few bits: a problem of units", 38, YELLOW, (0, -2.4))))
            self.cue("metres and centimetres", FadeIn(tx("as if somebody had mixed up metres and centimetres", 28, DIM, (0, -3.1))))


class S05(F):
    section, heading = 5, "What's worth learning?"

    def construct(self):
        IT = [(5, 20), (2, 45), (7, 30), (1, 60), (6, 25), (3, 15), (4, 50)]
        C = [BLUE, TEAL, GREEN, PURPLE, YELLOW, BLUE, RED]
        bx = [VGroup(RoundedRectangle(width=1.5, height=.35 + .013 * k, corner_radius=.08, color=c, stroke_width=3, fill_color=c, fill_opacity=.25), tx(f"+{g}", 28, INK)).move_to([-5.7 + 1.9 * i, 1.6, 0]) for i, ((g, k), c) in enumerate(zip(IT, C))]
        kb = [tx(f"{k} KB", 26, DIM, (-5.7 + 1.9 * i, .85)) for i, (g, k) in enumerate(IT)]
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("For each layer, they measure", FadeIn(*bx))
            self.cue("what does it cost in memory", FadeIn(*kb, tx("points gained and memory needed, per layer (numbers: illustration)", 26, DIM, (0, 2.6))))
        with self.beat(2):
            self.cue("a quarter of the channels", FadeIn(*[Rectangle(width=1.0, height=.5, color=DIM, stroke_width=3).move_to([-5.9 + 1.4 * i, -.2, 0]) for i in range(4)], *[Rectangle(width=1.0 * f, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-6.4 + 1.4 * i, -.2, 0], aligned_edge=LEFT) for i, f in enumerate((.125, .25, .5, 1))], tx("1/8, 1/4, 1/2, all", 28, YELLOW, (-3.8, -.8))))
        with self.beat(3):
            sack = poly([(2.6, .1), (2.4, -1.7), (6, -1.7), (5.8, .1)], INK, 6)
            self.cue("That's the knapsack problem", FadeIn(sack, tx("100 KB", 30, INK, (4.2, -2.1))))
            S = [2, 0, 4, 5]
            self.cue("An evolutionary search finds", *[bx[i].animate.move_to([3.35 + 1.7 * (j % 2), -1.25 + .75 * (j // 2), 0]) for j, i in enumerate((2, 1, 5))], t=.7)
            self.play(bx[1].animate.move_to([-5.7 + 1.9, 1.6, 0]), run_time=.4)
            self.play(*[bx[i].animate.move_to([3.35 + 1.7 * (j % 2), -1.25 + .75 * (j // 2), 0]) for j, i in enumerate(S)], run_time=.7)
            self.play(FadeIn(eq(r"\max\ \sum\Delta acc\quad\text{s.t.}\ \text{memory}\le\text{budget}", size=42, color=YELLOW, at=(-3, -2))), run_time=.3)
            self.cue("The chip only gets", FadeIn(tx("the chip only gets the packing list", 32, GREEN, (0, -3.2))))


class S06(F):
    section, heading = 6, "The compiler tidies up"

    def construct(self):
        n = 6
        X = [-5.6 + 1.25 * i for i in range(n)]
        fw = [box(f"$F_{i + 1}$", (x, 2.2), .9, .65, BLUE, 28) for i, x in enumerate(X)]
        bw = [box(f"$G_{i + 1}$", (x, 1), .9, .65, YELLOW if i in (3, 5) else DIM, 28) for i, x in enumerate(X)]
        ar = [arrow((a + .47, 2.2), (b - .47, 2.2)) for a, b in zip(X, X[1:])]
        ba = [arrow((b - .47, 1), (a + .47, 1)) for a, b in zip(X, X[1:])]
        with self.beat(0):
            self.cue("planned while it's running", FadeIn(tx("PyTorch: plans\\\\while running", 28, RED, (4.6, 1.6))))
        with self.beat(1):
            self.cue("a complete list of operations", FadeIn(*fw, *bw, *ar, *ba))
        with self.beat(2):
            self.cue("First, throw away", *[FadeOut(bw[i], shift=.5 * DOWN) for i in (0, 1, 2)], *[FadeOut(ba[i]) for i in (0, 1, 2)], t=.7)
            old = ["$G_6$", "$G_5$", "$G_4$", "$W_6$", "$W_4$"]
            new = ["$G_6$", "$W_6$", "$G_5$", "$G_4$", "$W_4$"]
            col = lambda t: YELLOW if "G" in t else GREEN
            self.cue("Then rearrange", FadeIn(tx("before", 28, DIM, (-5.9, -.3)), *[box(t, (-4.4 + 1.1 * i, -.3), .95, .65, col(t), 28) for i, t in enumerate(old)]))
            self.cue("use it immediately", FadeIn(tx("after", 28, DIM, (-5.9, -1.3)), *[box(t, (-4.4 + 1.1 * i, -1.3), .95, .65, col(t), 28) for i, t in enumerate(new)], tx("gradient, update, away", 28, GREEN, (-2.2, -2))))
        with self.beat(3):
            p = Plot((0, 10), (0, 21), 4, 2.2, (4.4, -1), x="time (sketch)", y="memory")
            self.show(p)
            self.cue("by a factor of twenty", Create(p.line([0, 3, 5, 8, 9, 10], [1, 10, 15, 20, 20, 1], RED, 5)), Create(p.line([0, 3, 5, 7, 10], [.5, .9, 1, .8, .4], GREEN, 5)), FadeIn(tx("$20\\times$", 36, GREEN, (4.9, -1.2))))
            self.cue("the same thing", FadeIn(tx("and it still calculates the same thing", 34, YELLOW, (0, -3.1))))


class S07(F):
    section, heading = 7, "And it learns"

    def construct(self):
        with self.beat(0):
            self.show(chip((-5.2, 1.5), 1.6, TEAL), tx("320 KB, 1 MB flash", 26, DIM, (-5.2, .1)))
        with self.beat(1):
            pr = [photo((-2.2, 1.6), 1.8, 1.4, [person((0, -.05), .5)]), photo((-2.2, 1.6), 1.8, 1.4, []), photo((-2.2, 1.6), 1.8, 1.4, [person((.35, -.05), .5)])]
            bt = [tx(t, 32, c, (-2.2, .5)) for t, c in (("person", GREEN), ("no person", RED), ("person", GREEN))]
            self.cue("show it a person", FadeIn(pr[0]), t=.3)
            self.cue("press a button", FadeIn(bt[0]), t=.2)
            self.cue("An empty room", FadeOut(pr[0], bt[0]), FadeIn(pr[1], bt[1]), t=.4)
            self.cue("A step of learning", FadeOut(pr[1], bt[1]), FadeIn(pr[2], bt[2]), t=.4)
        with self.beat(2):
            h = HBars([("on the chip", 89.1, GREEN, "89.1\\%"), ("from the cloud", 88.7, DIM, "88.7\\%")], (3.6, 1.6), 2.6, .5, .8, 89.1, 28)
            self.cue("eighty-nine percent", *h.grow(0))
            self.cue("eighty-eight point seven", *h.grow(1))
        with self.beat(3):
            b = VBars([("PyTorch", 5.48, RED, "303 MB"), ("chip", 2.15, GREEN, "141 KB")], (-3.4, -2.35), 1, 1.9, 2, 5.48, 28)
            self.show(b.base)
            self.cue("three hundred and three", *b.grow(0))
            self.cue("a hundred and fifty kilobytes", *b.grow(1), FadeIn(tx("(log scale)", 24, DIM, (-5.9, -1.2))))
            self.cue("Two thousand times less", FadeIn(big("$2000\\times$", "less memory", YELLOW, (1.4, -1.2), 60)))
            self.cue("over twenty times faster", FadeIn(big("$>20\\times$", "faster", GREEN, (5, -1.2), 60)))
        with self.beat(4):
            self.cue("three decent ones", FadeIn(tx("three decent ideas that don't get in each other's way", 30, INK, (2.6, -2.8))))


class S08(F):
    section, heading = 8, "A policy that goes on learning"

    def construct(self):
        with self.beat(0):
            self.show(quad((-5.4, 1.4), 1.0))
        with self.beat(1):
            pass
        with self.beat(2):
            self.cue("there was a label with each", FadeIn(box("label from a person", (.2, 2.2), 4.6, .85, DIM, 30), tx("not in the field", 28, RED, (4.9, 2.2))))
            self.cue("It has a reward", FadeIn(box("reward, delayed", (.2, 1.1), 4.6, .85, DIM, 30), tx("noisy, can go wrong", 28, RED, (4.9, 1.1))))
        with self.beat(3):
            self.cue("Predict the next sensor value", FadeIn(box("next sensor value", (.2, 0), 4.6, .85, GREEN, 30), tx("free, every step", 28, GREEN, (4.9, 0))))
            p = Plot((0, 10), (-1.3, 1.3), 6, 1.5, (-3.2, -1.9), x="time")
            f = lambda x: np.sin(1.2 * x) + .25 * np.sin(3 * x)
            self.show(p)
            self.cue("The truth comes one moment later", Create(p.fn(f, INK, 4, 0, 8)), *[FadeIn(p.dot(x, f(x) + e, GREEN, .08)) for x, e in zip(np.arange(1, 9.1, .8), (.5, -.45, .4, -.3, .25, -.2, .12, -.1, .05, -.03, .02))], FadeIn(eq(r"\big\|\hat o_{t+1}(o_t,a_t;\theta)-o_{t+1}\big\|^2", size=44, color=GREEN, at=(3.8, -1.8)), tx("(our outlook)", 26, DIM, (3.8, -2.7))), t=1)


class S09(F):
    section, heading = 9, "The recipe"

    def construct(self):
        with self.beat(0):
            pass
        for i, (ph, n, s, c) in enumerate((("check your units", "check the units", "step against weight,\\\\layer by layer", BLUE), ("not everything's equally", "pack the rucksack", "what does it bring,\\\\what does it cost?", YELLOW), ("plan before you run", "plan before running", "work out in advance\\\\what you can", TEAL))):
            with self.beat(i + 1):
                x = -4.5 + 4.5 * i
                self.cue(ph, FadeIn(RoundedRectangle(width=4, height=2.6, corner_radius=.2, color=c, stroke_width=4).move_to([x, 1.1, 0]), tx(n, 34, c, (x, 1.9)), tx(s, 28, INK, (x, .7))))
        with self.beat(4):
            self.show(chip((0, -2.1), 1.4, TEAL))
            self.cue("Who actually multiplies", FadeIn(tx("who actually multiplies the numbers?", 32, YELLOW, (3.9, -1.8))))
            self.cue("how do you measure honestly", FadeIn(tx("and who measures it honestly?", 32, YELLOW, (3.9, -2.6))))
