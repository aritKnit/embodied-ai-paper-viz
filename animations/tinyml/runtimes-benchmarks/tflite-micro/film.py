"""TensorFlow Lite Micro: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/runtimes-benchmarks/tflite-micro.md
Build:   python tools/build_film.py tflite-micro -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "tflite-micro"
    domain = "tinyml"


def tent(x, y, s=1.0, c=TEAL):
    return VGroup(Polygon([-.7, 0, 0], [0, 1.1, 0], [.7, 0, 0], color=c, stroke_width=4, fill_color=c, fill_opacity=.2), Polygon([-.18, 0, 0], [0, .5, 0], [.18, 0, 0], color=c, stroke_width=3)).scale(s).move_to([x, y, 0])


class S01(F):
    section, heading = 1, "No floor under your feet"

    def construct(self):
        with self.beat(0):
            fl = [box(n, (-4.8, .3 + .8 * i), 3, .72, BLUE, 28) for i, n in enumerate(("memory", "files", "libraries"))]
            self.show(tx("laptop", 30, BLUE, (-4.8, -.4)), Polygon([-6.5, 2.35, 0], [-4.8, 3.1, 0], [-3.1, 2.35, 0], color=BLUE, stroke_width=4))
            for ph, f in zip(("it asks for it", "it opens it", "it loads a library"), fl):
                self.cue(ph, FadeIn(f), t=.35)
        with self.beat(1):
            self.cue("there's nothing", FadeIn(tent(0, .9, 1.4), Line([-1.6, .1, 0], [1.6, .1, 0], color=YELLOW, stroke_width=4), tx("chip", 30, TEAL, (0, -.4))))
            p = Plot((0, 10), (-1, 2), 4.4, 1.6, (0, -2))
            b = [(0, 0), (1, 0), (1.2, .5), (1.4, 0), (1.9, 1.7), (2.1, -.6), (2.4, 0), (4, 0), (4.2, .5), (4.4, 0), (4.9, 1.7), (5.1, -.6), (5.4, 0), (10, 0)]
            self.cue("simply stops", Create(p.line([a for a, _ in b], [c for _, c in b], RED, 5)), t=1)
        with self.beat(2):
            rng = np.random.default_rng(3)
            C = [TEAL, BLUE, YELLOW, PURPLE, GREEN, RED]
            self.cue("There are thousands of types", LaggedStart(*[FadeIn(tent(3.2 + .72 * (i % 5), 2.4 - .75 * (i // 5), rng.uniform(.36, .52), C[rng.integers(6)])) for i in range(25)], lag_ratio=.03), t=.9)
        with self.beat(3):
            self.cue("write a programme by hand", FadeIn(tx("one programme by hand for each?", 30, YELLOW, (4.4, -1.2))))


class S02(F):
    section, heading = 2, "Reading or translating?"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["model", "C programme", "compile", "chip"], 2.3, 2.3, .8, .7, [YELLOW, BLUE, BLUE, TEAL], 28, .8)
            self.cue("You can translate the model", FadeIn(bs, ar, tx("translate", 32, BLUE, (-6, 2.3))))
            self.cue("if you change the model", FadeIn(tx("new model: do all of it again", 28, RED, (.8, 1.55))))
        with self.beat(1):
            self.cue("have the model read", FadeIn(tx("read", 32, GREEN, (-6, .4)), box("model file", (-3.4, .4), 2.3, .8, YELLOW, 28), arrow((-2.2, .4), (-1.0, .4)), box("interpreter on the chip", (1.3, .4), 4.4, .8, GREEN, 28)))
            self.cue("you only swap the file", FadeIn(tx("new model: only swap the file", 28, GREEN, (.8, -.35))))
        with self.beat(2):
            pass
        with self.beat(3):
            b = VGroup()
            x = -5.6
            for i in range(4):
                b.add(Rectangle(width=.05, height=.6, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([x, -1.5, 0], aligned_edge=LEFT), Rectangle(width=[3, 2.2, 3.6, 2][i], height=.6, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([x + .07, -1.5, 0], aligned_edge=LEFT))
                x += [3, 2.2, 3.6, 2][i] + .1
            self.cue("a million multiplications", FadeIn(b, tx("calculate", 28, BLUE, (-1, -2.1)), tx("look up", 28, RED, (-5.2, -2.1))))
        with self.beat(4):
            self.cue("they choose the interpreter", FadeIn(eq(r"\text{overhead}=\frac{n\cdot t_{\text{lookup}}}{\sum_it_i+n\cdot t_{\text{lookup}}}", size=44, color=YELLOW, at=(0, -2.95))))


class S03(F):
    section, heading = 3, "What does the reader cost?"

    def construct(self):
        def pie(at, r, f, c):
            return VGroup(Circle(radius=r, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([*at, 0]), Sector(radius=r, angle=TAU * f, start_angle=PI / 2 - TAU * f, stroke_width=0, fill_color=RED, fill_opacity=1).shift([*at, 0]))
        with self.beat(0):
            self.cue("nineteen million clock ticks", FadeIn(pie((-3.4, .9), 1.75, .001, BLUE), tx("person: 19 million ticks", 30, BLUE, (-3.4, -1.3))))
            self.cue("less than zero point one", FadeIn(tx("reader: under 0.1\\%", 30, RED, (-3.4, -1.9))))
        with self.beat(1):
            self.cue("Only forty-five thousand", FadeIn(pie((3.4, .9), 1.0, .033, TEAL), tx("keyword: 45 thousand ticks", 30, TEAL, (3.4, -1.3)), tx("(circles not to scale)", 24, DIM, (3.4, 2.7))))
            self.cue("three to four percent", FadeIn(tx("reader: 3 to 4\\%", 30, RED, (3.4, -1.9))))
        with self.beat(2):
            self.cue("a fixed amount per step", FadeIn(tx("the overhead is a fixed amount per step: make the steps large", 34, YELLOW, (0, -3))))


class S04(F):
    section, heading = 4, "Only take what you need"

    def construct(self):
        T = [(-6.3 + .42 * (i % 13), 2.5 - .36 * (i // 13)) for i in range(130)]
        D = [Square(.28, stroke_width=0, fill_color=DIM, fill_opacity=.8).move_to([*p, 0]) for p in T]
        with self.beat(0):
            self.show(tx("TensorFlow: over 1400 kinds of operation", 28, DIM, (3.6, 2.5)))
            self.cue("around a hundred and thirty", FadeIn(*D, tx("version for phones: about 130", 28, INK, (3.6, 1.9))))
            pk = [16, 41, 63, 88, 101]
            self.cue("needs five", *[D[i].animate.set_fill(TEAL, 1) for i in pk], FadeIn(tx("a single model: perhaps 5", 28, TEAL, (3.6, 1.3))))
        N = ["convolution", "depthwise", "average", "softmax"]
        with self.beat(1):
            pass
        with self.beat(2):
            bd = RoundedRectangle(width=11.6, height=1.5, corner_radius=.15, color=TEAL, stroke_width=4).move_to([0, -2.1, 0])
            B = [box(n, (-4.2 + 2.8 * i, -2.1), 2.5, .85, BLUE, 28) for i, n in enumerate(N)]
            self.show(bd, tx("my device can do (operator resolver)", 28, TEAL, (0, -1.05)))
            for ph, b in zip(("my device can do convolution", "depthwise, average", "average, softmax", "softmax. Only"), B):
                self.cue(ph, FadeIn(b), t=.25)
            self.cue("there's an error right at the start", FadeIn(tx("not on the list: an error at the start, not in the middle", 28, RED, (0, -3.2))))
        with self.beat(3):
            g = box("CMSIS-NN", (-4.2, -2.1), 2.5, .85, YELLOW, 28)
            self.cue("enter the fast one", FadeOut(B[0], shift=UP), FadeIn(g, shift=UP), t=.7)
            self.cue("The model doesn't notice", FadeIn(tx("the model doesn't notice", 32, YELLOW, (3.6, .3))))


class S05(F):
    section, heading = 5, "One single block of memory"

    def construct(self):
        with self.beat(0):
            self.cue("nobody asks for memory", FadeIn(tx("after the start, nobody asks for memory any more", 34, YELLOW, (0, 2.6))))
        fr = lambda y: Rectangle(width=11.6, height=.85, color=INK, stroke_width=4).move_to([0, y, 0])
        with self.beat(1):
            self.cue("An arena", FadeIn(fr(1), tx("arena: 100 KB, for example", 28, DIM, (0, 1.75))))
        def piles(y, L, R):
            a, b, xl, xr = VGroup(), VGroup(), -5.77, 5.77
            for w in L:
                a.add(Rectangle(width=w - .05, height=.76, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([xl, y, 0], aligned_edge=LEFT))
                xl += w
            for w in R:
                b.add(Rectangle(width=w - .05, height=.76, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([xr, y, 0], aligned_edge=RIGHT))
                xr -= w
            return a, b
        with self.beat(2):
            self.cue("Some have to live as long", FadeIn(tx("long-lived: tables, settings", 28, YELLOW, (3.8, .2))))
            self.cue("Others only live for a short", FadeIn(tx("short-lived: layer results", 28, BLUE, (-3.8, .2))))
        with self.beat(3):
            a, b = piles(1, (2, 1.4, 2.2), (1.2, .9, 1))
            self.cue("let two piles grow", LaggedStart(*[FadeIn(k) for p in zip(a, b) for k in p], lag_ratio=.25), t=1.4)
            a2, b2 = piles(-1.3, (2, 1.8, 2.2, 1.6), (1.2, 1.4, 1.38))
            self.cue("If they collide", FadeIn(fr(-1.3), a2, b2), t=.7)
            self.play(FadeIn(Rectangle(width=1.0, height=1.1, color=RED, stroke_width=7).move_to([1.8, -1.3, 0]), tx("too small, and you know it at second zero", 32, RED, (0, -2.2))), run_time=.4)
        with self.beat(4):
            self.cue("can't run out of it either", FadeIn(tx("a programme that never asks for memory can't run out of it", 32, GREEN, (0, -3.1))))


class S06(F):
    section, heading = 6, "Tetris with lifetimes"

    def construct(self):
        X, Y, ux, uy = -.8, -2.1, 1.2, .034
        S, L, C = [50, 40, 30, 20], [(0, 1), (1, 2), (2, 3), (3, 4)], [BLUE, TEAL, YELLOW, PURPLE]
        def r(i, o, dx=0):
            a, b = L[i]
            w = (b - a + 1) * ux
            q = [X + dx + a * ux + w / 2, Y + (o + S[i] / 2) * uy, 0]
            return VGroup(Rectangle(width=w - .05, height=S[i] * uy - .04, stroke_width=0, fill_color=C[i], fill_opacity=.88).move_to(q), tx(str(S[i]), 30, BG, q[:2]))
        with self.beat(0):
            self.cue("a size and a lifetime", FadeIn(tx("each result: a size and a lifetime", 32, INK, (0, 2.7))))
        with self.beat(1):
            self.cue("The width is the lifetime", FadeIn(tx("width: lifetime\\\\height: size (KB)", 28, DIM, (-5.2, 1.6))))
        with self.beat(2):
            self.cue("The largest first", FadeIn(tx("largest first,\\\\into the lowest gap", 30, YELLOW, (-5.0, -.2))))
        dx = -1.2
        with self.beat(3):
            ax = VGroup(Line([X + dx, Y, 0], [X + dx + 6.2, Y, 0], color=DIM, stroke_width=3), tx("time (layer by layer)", 26, DIM, (X + dx + 3, Y - .35)))
            st = [r(i, o, dx) for i, o in enumerate((0, 50, 90, 120))]
            self.show(ax)
            self.cue("One after the other", *[FadeIn(b) for b in st], FadeIn(tx("stacked: 140", 32, RED, (5.7, 2))), t=.7)
            self.cue("So the thirty can go", st[2].animate.shift(DOWN * 90 * uy), t=.8)
            self.cue("And the twenty finds", st[3].animate.shift(DOWN * (120 - 30) * uy), t=.8)
            y = Y + 90 * uy
            self.cue("In the end: ninety", Create(DashedLine([X + dx, y, 0], [X + dx + 6.4, y, 0], color=GREEN, stroke_width=4)), FadeIn(tx("packed: 90", 34, GREEN, (5.7, y))))
            self.play(FadeIn(tx("(our example)", 24, DIM, (5.7, -2.1))), run_time=.2)


class S07(F):
    section, heading = 7, "How small, how fast?"

    def construct(self):
        with self.beat(0):
            h = HBars([("person model", 82, BLUE, "82 KB"), ("keyword", 12.8, TEAL, "13 KB")], (-1.2, 2), 6.4, .5, .8, 82, 30)
            iv = Rectangle(width=6.4 * 2 / 82, height=.5, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-3.93, 2.4, 0], aligned_edge=LEFT)
            self.until("under two kilobytes")
            self.play(FadeIn(tx("interpreter: under 2 KB", 28, RED, (4.4, 1.6))), run_time=.3)
            self.cue("eighty-two in total", *h.grow(0))
            self.add(iv)
            self.cue("The word model", *h.grow(1))
        with self.beat(1):
            a = HBars([("simple", 19, DIM, "19.0M ticks"), ("optimised", 4.86, GREEN, "4.9M")], (-3.6, -.9), 3, .45, .7, 19, 28)
            b = HBars([("simple", 387, DIM, "387M ticks"), ("optimised", 50, GREEN, "50M")], (3.4, -.9), 3, .45, .7, 387, 28)
            self.cue("On an Arm chip", *a.grow(0), *a.grow(1), FadeIn(tx("Arm chip: $3.9\\times$", 32, YELLOW, (-3.8, .1))))
            self.cue("On a signal processor", *b.grow(0), *b.grow(1), FadeIn(tx("signal processor: $7.8\\times$", 32, YELLOW, (3.2, .1))))
        with self.beat(2):
            self.cue("a single operation", FadeIn(tx("one better operation, and every model benefits", 36, YELLOW, (0, -2.7))))


class S08(F):
    section, heading = 8, "What it doesn't do"

    def construct(self):
        with self.beat(0):
            self.cue("The shapes have to be fixed", FadeIn(tx("shapes are fixed in advance: no sentences of variable length", 30, at=(0, 2.7))))
        def track(y, n):
            return VGroup(Line([-5.8, y, 0], [5.8, y, 0], color=DIM, stroke_width=3), tx(n, 26, DIM, (-6.3, y + .1)))
        tick_ = lambda x, y, c: Line([x, y - .22, 0], [x, y + .22, 0], color=c, stroke_width=3)
        with self.beat(1):
            nb = Rectangle(width=7, height=.6, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([0, 1.5, 0])
            T1 = [tick_(x, 1.5, GREEN) for x in np.arange(-5.4, 5.6, .22) if abs(x) > 3.55]
            self.cue("A call blocks", FadeIn(track(1.5, ""), nb, *T1, tx("network: 200 ms", 28, BG, (0, 1.5))))
            self.cue("every millisecond", FadeIn(tx("same loop: 200 motor ticks are missing", 28, RED, (0, .85))))
            T2 = [tick_(x, -.4, GREEN) for x in np.arange(-5.4, 5.6, .22)]
            self.cue("put it into an interrupt", FadeIn(track(-.4, ""), nb.copy().shift(DOWN * 1.9).set_fill(opacity=.45), *T2, tx("interrupt: the ticks cut through", 28, GREEN, (0, -1.05))))
        with self.beat(2):
            self.cue("Tricks such as patches", FadeIn(tx("patches (MCUNetV2) don't fit in without further work", 30, at=(0, -2))))
            self.cue("isn't over", FadeIn(tx("reading or translating: the argument isn't over", 34, YELLOW, (0, -2.9))))


class S09(F):
    section, heading = 9, "Planning before running"

    def construct(self):
        with self.beat(0):
            pass
        for i, (ph, n, s, c) in enumerate((("Separate what changes", "separate", "what changes\\\\from what stays", BLUE), ("Make the overhead countable", "count", "a fixed overhead,\\\\large steps", YELLOW), ("And settle at the start", "settle early", "at the start,\\\\not on the stairs", TEAL))):
            with self.beat(i + 1):
                x = -4.5 + 4.5 * i
                self.cue(ph, FadeIn(RoundedRectangle(width=4, height=2.3, corner_radius=.2, color=c, stroke_width=4).move_to([x, 1.5, 0]), tx(n, 34, c, (x, 2.2)), tx(s, 28, INK, (x, 1.1))))
                if i == 2:
                    st = poly([(-5.5, -2.8), (-2.6, -2.8), (-2.6, -2.35), (-1.9, -2.35), (-1.9, -1.9), (-1.2, -1.9), (-1.2, -1.45), (-.2, -1.45)], DIM, 5)
                    self.cue("is a good robot", FadeIn(st, quad((-4.2, -2.3), .8), bubble("arena: OK", (-4, -1), GREEN, 28)))
        with self.beat(4):
            po = VGroup(*[Rectangle(width=1.1, height=h, color=YELLOW, stroke_width=4).move_to([x, -2.8, 0], aligned_edge=DOWN) for x, h in ((3, .8), (4.1, 1.2), (5.2, .6))])
            self.cue("claims to be the fastest", FadeIn(po, *[person((3 + .37 * i, -1.1 + .08 * (i % 3)), .42, C) for i, C in enumerate((BLUE, RED, GREEN, INK, PURPLE, TEAL, YELLOW))]))
            self.cue("who's right", FadeIn(tx("who's right?", 34, YELLOW, (4.1, -3.2))))
