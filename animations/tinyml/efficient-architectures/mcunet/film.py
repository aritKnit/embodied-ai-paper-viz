"""MCUNet: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/mcunet.md
Build:   python tools/build_film.py mcunet -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mcunet"
    domain = "tinyml"


PROF = [5.5, 4.6, 5.1, 2.6, 2.4, 1.8, 1.7, 1.5, 1.3, 1.2, 1.1, 1.0, .9, .8, .7, .6]


def skyline(at, s=1.0, h=.42, w=.36, limit=None, colors=None):
    """Memory of each layer as a row of towers standing on a line."""
    n = len(PROF)
    g = VGroup(*[Rectangle(width=w - .05, height=v * h * s, stroke_width=0, fill_color=(colors(i, v * s) if colors else BLUE), fill_opacity=.85).move_to([at[0] + (i - (n - 1) / 2) * w, at[1], 0], aligned_edge=DOWN) for i, v in enumerate(PROF)])
    g.base = Line([at[0] - n * w / 2, at[1], 0], [at[0] + n * w / 2, at[1], 0], color=DIM, stroke_width=3)
    return g


class S01(F):
    section, heading = 1, "The budget"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("This is an STM", FadeIn(chip((-5, 1.6), 1.5, TEAL, "F746", 30)))
            self.cue("three hundred and twenty", FadeIn(tx("320 KB SRAM", 34, YELLOW, (-2, 2))))
            self.cue("one megabyte of flash", FadeIn(tx("1 MB flash", 34, BLUE, (-2.2, 1.2))))
            p = Rectangle(width=1.5, height=2.6, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([3.2, 1.6, 0])
            self.cue("four gigabytes", FadeIn(p, tx("4 GB", 34, at=(3.2, 1.6)), tx("over 10,000 times", 30, DIM, (5.5, 1.6))))
        with self.beat(2):
            self.cue("A thousand classes", FadeIn(tx("the task: ImageNet, 1000 classes", 32, at=(0, -.2))))
            h = HBars([("MobileNetV2, int8", 1700, RED, "1.7 MB"), ("SRAM", 320, YELLOW, "320 KB")], (-.2, -1.4), 6, .5, .75, 1700, 32)
            self.cue("one point seven megabytes", *h.grow(0), *h.grow(1))
            self.cue("five point three times", FadeIn(tx("5.3 times too much", 34, RED, (4.6, -1.8))))
        with self.beat(3):
            self.cue("Small in what sense", FadeIn(tx("small in what sense, then?", 40, YELLOW, (0, -2.9))))


class S02(F):
    section, heading = 2, "Two memories, two different problems"

    def construct(self):
        f = VGroup(Rectangle(width=5, height=2.3, color=BLUE, stroke_width=4).move_to([-3.6, 1.2, 0]), tx("flash", 36, BLUE, (-3.6, 2.7)))
        r = VGroup(Rectangle(width=5, height=2.3, color=YELLOW, stroke_width=4).move_to([3.6, 1.2, 0]), tx("SRAM", 36, YELLOW, (3.6, 2.7)))
        rng = np.random.default_rng(1)
        with self.beat(0):
            self.show(f, r)
        with self.beat(1):
            self.cue("Flash is read-only", FadeIn(heat(rng.uniform(.1, 1, (6, 16)), .27, (-3.6, 1.3), BLUE), tx("weights: never change", 26, DIM, (-3.6, .25))))
            A = VGroup(*[Rectangle(width=.5, height=h, stroke_width=0, fill_color=YELLOW, fill_opacity=.8).move_to([2.1 + 1 * i, .5, 0], aligned_edge=DOWN) for i, h in enumerate((1.3, .8, 1.1, .5))])
            self.cue("Activations, the numbers", FadeIn(A, tx("activations: come and go", 26, DIM, (3.6, .25))))
        with self.beat(2):
            self.cue("how many parameters", FadeIn(tx("limits the total", 32, BLUE, (-3.6, -.3))))
            self.cue("the worst single moment", FadeIn(tx("limits the worst moment", 32, YELLOW, (3.6, -.3))))
        u = 8 / 552
        with self.beat(3):
            a = Rectangle(width=151 * u, height=.6, stroke_width=0, fill_color=TEAL, fill_opacity=.85).move_to([-6, -1.5, 0], aligned_edge=LEFT)
            b = Rectangle(width=401 * u, height=.6, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([-6 + 151 * u, -1.5, 0], aligned_edge=LEFT)
            self.cue("a hundred and fifty kilobytes", FadeIn(a, tx("in: 151 KB", 26, BG, a.get_center()[:2])))
            self.cue("four hundred kilobytes", FadeIn(b, tx("out: 401 KB", 26, BG, (b.get_center()[0] + 1.3, -1.5))))
        with self.beat(4):
            L = DashedLine([-6 + 320 * u, -1, 0], [-6 + 320 * u, -2.1, 0], color=YELLOW, stroke_width=5)
            self.cue("bigger than all the memory", Create(L), FadeIn(tx("320 KB", 26, YELLOW, (-6 + 320 * u, -2.3))))
            self.cue("we're at five hundred and fifty", FadeIn(tx("about 550 KB", 34, RED, (4, -1.5))))
        with self.beat(5):
            self.cue("Eight hundred and sixty-four", FadeIn(eq(r"3\cdot3\cdot3\cdot32=864\ \text{weights}", size=44, at=(0, -3))))


class S03(F):
    section, heading = 3, "Optimising the wrong number"

    def construct(self):
        with self.beat(0):
            t = table([["against ResNet-18", "parameters", "peak activation"], ["MobileNetV2", ("4.6 times fewer", GREEN), ("1.8 times larger", RED)]], (0, 2.3), [3.6, 3.6, 3.6], .75, 32)
            self.cue("Compare MobileNetV2", FadeIn(t[0], t[1][0]))
            self.cue("four point six times", FadeIn(t[1][1]))
            self.cue("one point eight times", FadeIn(t[1][2]))
        with self.beat(1):
            sk = skyline((0, -1.7), 1, .5, .55, colors=lambda i, v: RED if v > 3 else BLUE)
            lim = DashedLine([-5, -1.7 + 2 * .5, 0], [5, -1.7 + 2 * .5, 0], color=YELLOW, stroke_width=4)
            self.cue("Peak memory wasn't", FadeIn(sk, sk.base, tx("memory, layer by layer (sketch)", 26, DIM, (0, -2))), Create(lim), FadeIn(tx("SRAM", 28, YELLOW, (5.7, -.7))))
        with self.beat(2):
            self.cue("scale the whole network down", *[r.animate.stretch(2 / 5.5, 1, about_edge=DOWN) for r in sk], t=1.3)
            self.cue("thirty-five percent", FadeIn(tx("it fits, and accuracy falls to 35\\%", 34, RED, (2, .6))))
        with self.beat(3):
            self.cue("We're starving the whole", FadeIn(tx("starving the whole network to fix its worst moment", 36, YELLOW, (0, -3))))


class S04(F):
    section, heading = 4, "Say it as an optimisation problem"

    def construct(self):
        with self.beat(0):
            self.cue("Maximise its accuracy", FadeIn(eq(r"\max_a\ \text{Acc}\big(a,\theta^*(a)\big)", size=44, color=GREEN, at=(0, 2.6))))
            self.cue("Subject to three limits", FadeIn(eq(r"\text{Peak}(a)\le S_{\text{RAM}},\quad \text{Size}(a)\le S_{\text{flash}},\quad \text{Latency}(a)\le T", size=38, at=(0, 1.75))))
        r, w = ValueTracker(1), ValueTracker(1)
        G = (("SRAM", r"r^2w", YELLOW, lambda: r.get_value() ** 2 * w.get_value()), ("flash", r"w^2", BLUE, lambda: w.get_value() ** 2), ("time", r"r^2w^2", PURPLE, lambda: (r.get_value() * w.get_value()) ** 2))

        def gauge(i):
            n, e, c, f = G[i]
            y = .6 - .8 * i
            fr = Rectangle(width=4, height=.45, color=DIM, stroke_width=3).move_to([3.8, y, 0])
            return VGroup(fr, always_redraw(lambda: Rectangle(width=max(.02, 3.94 * f()), height=.39, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([1.83, y, 0], aligned_edge=LEFT)), tx(n, 32, c, (-.9, y)), eq(e, size=42, color=c, at=(.7, y)))

        def sl(x, n, tr):
            return VGroup(Line([x, -1.1, 0], [x, .5, 0], color=DIM, stroke_width=6), always_redraw(lambda: Dot([x, -1.1 + 1.6 * tr.get_value(), 0], .17, color=TEAL)), tx(n, 28, TEAL, (x, .95)))
        with self.beat(1):
            self.cue("Let r be the resolution", FadeIn(sl(-5.4, "resolution $r$", r), sl(-3, "width $w$", w)))
            self.cue("r squared, times w", FadeIn(gauge(0)))
            self.cue("grow with w squared", FadeIn(gauge(1)))
            self.cue("the product of both", FadeIn(gauge(2)))
        with self.beat(2):
            self.cue("Halve the resolution", r.animate.set_value(.5), t=1)
            self.cue("Halve the width instead", r.animate.set_value(1), w.animate.set_value(.5), t=1)
        with self.beat(3):
            self.cue("resolution is the lever", FadeIn(tx("resolution is the lever for SRAM, width for flash", 34, YELLOW, (0, -2))))
        with self.beat(4):
            self.cue("There's no policy here", FadeIn(tx("no policy, no reward: a memory check, a counting heuristic, evolution", 32, at=(0, -3))))


class S05(F):
    section, heading = 5, "Search the space before you search the network"

    def construct(self):
        with self.beat(0):
            self.cue("search inside what space", FadeIn(tx("search inside what space?", 36, YELLOW, (0, 2.8))))
        g = VGroup(*[Square(.4, color=FAINT, stroke_width=2, fill_color=TEAL, fill_opacity=.12).move_to([-5.7 + .44 * c, 1.9 - .4 * r, 0]) for r in range(9) for c in range(12)])
        with self.beat(1):
            self.cue("twelve resolutions", FadeIn(g, tx("12 resolutions", 26, DIM, (-3.3, -1.85)), tx("9 widths", 26, DIM, (-6.35, .3)).rotate(PI / 2)))
            self.cue("a hundred and eight", FadeIn(tx("108 spaces, each about $10^{25}$ networks", 28, at=(-3.3, -2.35))))
        rng = np.random.default_rng(4)
        p = Plot((0, 10), (0, 1.15), 5.4, 2.5, (3.6, 1), x="computation of the networks that fit (sketch)")
        with self.beat(2):
            def hist(m, c):
                h = VGroup()
                for k in range(20):
                    x = .25 + .5 * k
                    v = bell(x, m, 1.1, .95) * (.85 + .3 * rng.random())
                    a, b = p.p(x - .23, 0), p.p(x + .23, v)
                    h.add(Rectangle(width=b[0] - a[0], height=max(.01, b[1] - a[1]), stroke_width=0, fill_color=c, fill_opacity=.6).move_to((a + b) / 2))
                return h
            self.cue("Sample a thousand", LaggedStart(*[c.animate.set_fill(opacity=o) for c, o in zip(g, rng.uniform(.1, .7, 108))], lag_ratio=.01), t=1)
            self.cue("how much computation", FadeIn(p, hist(3.4, DIM)))
            self.cue("the highest average", FadeIn(hist(6.6, GREEN)), g[4 * 12 + 7].animate.set_fill(GREEN, 1).set_stroke(GREEN, 5))
        with self.beat(3):
            self.cue("That should feel backwards", FadeIn(tx("more computation is good?", 32, RED, (3.6, -1.3))))
            self.cue("Among the networks that already fit", FadeIn(tx("behind the memory wall, yes:\\\\more capacity from the same bytes", 30, GREEN, (3.6, -2.2))))
        with self.beat(4):
            pass
        with self.beat(5):
            self.cue("Train one large network", FadeIn(tx("then: one large network with shared weights, and evolution", 32, YELLOW, (0, -3.2))))


class S06(F):
    section, heading = 6, "Where else is the memory going?"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("is an interpreter", FadeIn(box("interpreter", (-4.6, 2.3), 3, .9, RED, 32)))
            self.cue("up to sixty-five percent", FadeIn(tx("up to 65\\% of the peak memory, 22\\% more latency", 30, RED, (1.8, 2.3))))
        with self.beat(2):
            self.cue("TinyEngine moves", FadeIn(box("TinyEngine", (-4.6, 1.2), 3, .9, GREEN, 32)))
            self.cue("It generates code", FadeIn(tx("decides at compile time, for exactly this network", 30, GREEN, (1.8, 1.2))))
        N = 10
        X = lambda i: -5.4 + 1.08 * i
        I = VGroup(*[VGroup(Square(.8, color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=.6).move_to([X(i), -.4, 0]), tx(str(i + 1), 26, BG, (X(i), -.4))) for i in range(N)])
        O = VGroup(*[Square(.8, color=TEAL, stroke_width=3).move_to([X(i), -1.5, 0]) for i in range(N)])
        with self.beat(3):
            self.cue("Channel seven's output", FadeIn(I), t=.5)
            self.cue("its input is dead", I[6].animate.set_opacity(.25))
        with self.beat(4):
            self.play(I[6].animate.set_opacity(1), run_time=.2)
            self.cue("all N output channels", FadeIn(O, tx("in", 28, BLUE, (6, -.4)), tx("out", 28, TEAL, (6, -1.5))))
            self.cue("one spare buffer", *[FadeOut(o) for o in O[1:]])

            def out(i):
                return VGroup(Square(.8, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.9), tx(str(i + 1), 26, BG))
            o0 = out(0).move_to([X(0), -1.5, 0])
            self.play(FadeIn(o0), I[0].animate.set_opacity(.15), run_time=.4)
            self.until("write channel two's output there")
            for i in range(1, N):
                self.play(FadeIn(out(i).move_to([X(i - 1), -.4, 0]), shift=LEFT * .5), I[i].animate.set_opacity(.15), run_time=.3)
            self.cue("copy the spare buffer back", o0.animate.move_to([X(N - 1), -.4, 0]))
            self.cue("N plus one buffers", FadeIn(eq(r"N+1\ \text{instead of}\ 2N", size=46, color=YELLOW, at=(-2.8, -2.7))))
        with self.beat(5):
            self.cue("thirty-three instead", FadeIn(tx("33 instead of 64; measured: 1.6 times less", 32, at=(3, -2.7))))


class S07(F):
    section, heading = 7, "Arithmetic without floats"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("Real equals scale", FadeIn(eq(r"r=S\,(q-Z)", size=54, color=YELLOW, at=(0, 2.5))))
        with self.beat(2):
            self.cue("Multiply a weight", FadeIn(eq(r"q_3=Z_3+M\sum_i (q_{1,i}-Z_1)(q_{2,i}-Z_2)", size=44, at=(0, 1.5))))
            self.cue("by a single constant", FadeIn(eq(r"M=\frac{S_1S_2}{S_3}", size=46, color=PURPLE, at=(-4.4, .1))))
        with self.beat(3):
            self.cue("as an integer and a shift", FadeIn(eq(r"M=2^{-n}M_0", size=44, color=PURPLE, at=(-.6, .1))))
            self.cue("M is zero point zero zero two", FadeIn(eq(r"\frac{0.02\cdot0.005}{0.05}=0.002", size=44, at=(3.9, .1))))
            a = box("12000", (-3.6, -1.5), 3.2, 1, BLUE, 40)
            b = box("$\\times M_0$, shift", (.3, -1.5), 2.8, 1, PURPLE, 34)
            c = box("24", (3.6, -1.5), 1, 1, GREEN, 40)
            self.cue("holds twelve thousand", FadeIn(a, tx("32 bits", 26, DIM, (-3.6, -2.3))))
            self.cue("the output is twenty-four", FadeIn(b, c, arrow(a, b), arrow(b, c), tx("8 bits", 26, DIM, (3.6, -2.3))))
        with self.beat(4):
            self.cue("Only one is needed", FadeIn(tx("one 32-bit pot at a time; the large arrays stay at one byte", 32, YELLOW, (0, -3.1))))


class S08(F):
    section, heading = 8, "Software that raises accuracy"

    def construct(self):
        g = VGroup(Line([-1, 2.6, 0], [-1, -1.4, 0], color=FAINT), Line([-6.6, 1.7, 0], [6, 1.7, 0], color=FAINT), Line([2.6, 2.6, 0], [2.6, -1.4, 0], color=FAINT))
        with self.beat(0):
            self.cue("Four combinations", FadeIn(g, tx("CMSIS-NN", 34, at=(.8, 2.2)), tx("TinyEngine", 34, TEAL, (4.4, 2.2)), tx("scaled MobileNetV2", 34, at=(-3.8, .9)), tx("searched network", 34, TEAL, (-3.8, -.6))))
        with self.beat(1):
            self.cue("Thirty-five point two", FadeIn(tx("35.2\\%", 56, RED, (.8, .9))))
        with self.beat(2):
            self.cue("forty-seven point four", FadeIn(tx("47.4\\%", 56, YELLOW, (4.4, .9))))
            self.cue("Because it frees memory", FadeIn(tx("the engine frees memory, so a larger network fits", 32, YELLOW, (0, -2))))
        with self.beat(3):
            self.cue("Fifty-five point five", FadeIn(tx("55.5\\%", 56, BLUE, (.8, -.6))))
        with self.beat(4):
            self.cue("Sixty-one point eight", FadeIn(tx("61.8\\%", 60, GREEN, (4.4, -.6))))
        with self.beat(5):
            self.cue("The engine decides how much", FadeIn(tx("the engine decides how much room there is, the search how to fill it", 32, at=(0, -2.9))))


class S09(F):
    section, heading = 9, "How far it goes"

    def construct(self):
        h = HBars([("F746, 10 images/s", 40.5, YELLOW, "40.5\\%"), ("F746, 5 images/s", 49.9, YELLOW, "49.9\\%"), ("F746", 61.8, TEAL, "61.8\\%"), ("H743, 4 bits", 70.7, GREEN, "70.7\\%")], (-.4, 1.2), 6, .5, .8, 70.7, 32)
        with self.beat(0):
            self.cue("the H743", FadeIn(tx("H743: 512 KB SRAM, 2 MB flash", 28, DIM, (0, 3))))
            self.cue("seventy point seven", *h.grow(3))
        with self.beat(1):
            self.cue("don't quote that number", *h.grow(2), FadeIn(tx("never without its conditions", 32, RED, (0, -.6))))
            self.cue("at ten frames per second", *h.grow(0), *h.grow(1))
        with self.beat(2):
            a = Square(.8, color=YELLOW, stroke_width=4, fill_color=YELLOW, fill_opacity=.3).move_to([-3, -1.9, 0])
            b = Rectangle(width=.5, height=1.1, color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.3).move_to([2.6, -1.9, 0])
            self.cue("Give it more SRAM", FadeIn(a, tx("more SRAM: larger images", 30, YELLOW, (-3, -3))), a.animate.scale(1.6))
            self.cue("Give it more flash", FadeIn(b, tx("more flash: wider layers", 30, BLUE, (2.6, -3))), b.animate.stretch(3, 0))


class S10(F):
    section, heading = 10, "The tower is still there"

    def construct(self):
        sk = skyline((0, -.6), .9, .6, .6, colors=lambda i, v: RED if v > 3 else BLUE)
        with self.beat(0):
            self.cue("the memory skyline", FadeIn(sk, sk.base, tx("memory, layer by layer (sketch)", 26, DIM, (0, -.95))))
        with self.beat(1):
            cuts = VGroup(*[Line(sk[i].get_left() + UP * dy, sk[i].get_right() + UP * dy, color=BG, stroke_width=7) for i in range(3) for dy in np.linspace(-1, 1, 5) if abs(dy) < sk[i].height / 2])
            self.cue("one patch at a time", FadeIn(cuts, tx("one patch at a time?", 36, YELLOW, (1.6, 2.2))))
        with self.beat(2):
            self.cue("Training has to keep", FadeIn(tx("and training, in 256 KB?", 36, GREEN, (1.6, 1.5))))
        with self.beat(3):
            self.cue("big in which memory", FadeIn(tx("big in which memory, and at which moment?", 42, YELLOW, (0, -2.4))))
