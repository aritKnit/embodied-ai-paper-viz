"""CMSIS-NN: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/runtimes-benchmarks/cmsis-nn.md
Build:   python tools/build_film.py cmsis-nn -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "cmsis-nn"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Most of the time is not multiplying"

    def construct(self):
        with self.beat(0):
            self.cue("So write a loop", FadeIn(*code("for (i = 0; i < n; i++)", "    sum += w[i] * x[i];", size=30, at=(0, 2))))
        N = ["fetch $w$", "fetch $x$", "multiply", "move $w$", "move $x$", "count", "check", "jump"]
        B = [box(n, (-5.7 + 1.63 * i, 0), 1.45, .85, GREEN if i == 2 else DIM, 26) for i, n in enumerate(N)]
        with self.beat(1):
            for ph, k in (("Fetching. Fetching", (0, 1)), ("One single multiplication", (2,)), ("move the pointer", (3,)), ("move the other pointer", (4,)), ("increase the counter", (5,)), ("check whether", (6,)), ("jump back", (7,))):
                self.cue(ph, *[FadeIn(B[i]) for i in k], t=.3)
        with self.beat(2):
            self.cue("one is the one that we want", Indicate(B[2], color=GREEN), FadeIn(tx("1 of 8 steps (schematic)", 30, GREEN, (-2.4, -.9))))
        with self.beat(3):
            self.cue("four and a half times faster", FadeIn(big("$4.6\\times$", "faster", YELLOW, (-2.6, -2.2), 60)))
            self.cue("almost five times less energy", FadeIn(big("$4.9\\times$", "less energy", GREEN, (2.6, -2.2), 60)))


class S02(F):
    section, heading = 2, "Two at once"

    def construct(self):
        def reg(y, a, b, c):
            return VGroup(*[VGroup(Rectangle(width=2.4, height=.9, color=c, stroke_width=4), tx(t, 40)).move_to([x, y, 0]) for t, x in ((a, -1.2), (b, 1.2))])
        with self.beat(0):
            self.cue("S M L A D", FadeIn(tx("SMLAD", 46, YELLOW, (-5, 2.4))))
            self.cue("two registers with thirty-two", FadeIn(tx("32 bits", 28, DIM, (-3.6, 1.7)), tx("32 bits", 28, DIM, (-3.6, .3)), reg(1.7, "16 bits", "16 bits", BLUE), reg(.3, "16 bits", "16 bits", YELLOW)))
            m = [tx("$\\times$", 44, GREEN, (x, 1)) for x in (-1.2, 1.2)]
            self.cue("It multiplies the upper two", FadeIn(*m))
            self.cue("adds both to a sum", FadeIn(box("sum", (5, 1), 1.8, .95, GREEN, 34), arrow((2.55, 1), (4, 1), GREEN)))
        with self.beat(1):
            self.cue("one instruction, several data", FadeIn(tx("SIMD: one instruction, several data", 32, YELLOW, (0, -.7))))
        with self.beat(2):
            self.cue("from eight to sixteen", FadeIn(*[box("8", (-5.4 + .75 * i, -1.8), .65, .7, BLUE, 28) for i in range(4)], arrow((-2.65, -1.8), (-1.8, -1.8)), *[box("16", (-1 + 1.35 * i, -1.8), 1.25, .7, BLUE, 28) for i in range(2)], tx("SXTB16: widen first", 28, DIM, (3.6, -1.8))))
        with self.beat(3):
            self.cue("thirty minus eight", FadeIn(eq(r"0+3\cdot10+(-2)\cdot4=22", size=50, color=GREEN, at=(0, -3))))
        with self.beat(4):
            pass


class S03(F):
    section, heading = 3, "Never fetch anything twice"

    def construct(self):
        S = [(-5.2 + .85 * (i % 8), 1.9 - .85 * (i // 8)) for i in range(16)]
        with self.beat(0):
            self.cue("has sixteen registers", FadeIn(*[Square(.78, color=DIM, stroke_width=3).move_to([*p, 0]) for p in S], tx("16 registers: the desk", 28, DIM, (-2.2, .4))))
            dr = VGroup(Rectangle(width=2.2, height=.9, color=YELLOW, stroke_width=4), Line([-.35, 0, 0], [.35, 0, 0], color=YELLOW, stroke_width=7)).move_to([4.6, 1.5, 0])
            self.cue("Everything else is in the drawer", FadeIn(dr, tx("memory: the drawer", 28, YELLOW, (4.6, .7))))
        with self.beat(1):
            self.cue("A thousand times the same drawer", dr.animate.shift(DOWN * .15), t=.2)
            for d in (UP, DOWN, UP, DOWN, UP):
                self.play(dr.animate.shift(d * .15), run_time=.14)
        U = [("w", BLUE)] * 2 + [("x", YELLOW)] * 2 + [("y", GREEN)] * 4 + [("p", PURPLE)] * 5 + [("n", RED)] + [("s", DIM)] * 2
        with self.beat(2):
            f = VGroup(*[box(t, p, .7, .7, c, 28) for (t, c), p in zip(U, S)])
            self.cue("calculate four outputs at once", FadeIn(eq(r"\begin{pmatrix}y_{11}&y_{12}\\y_{21}&y_{22}\end{pmatrix}=\begin{pmatrix}w_1^\top\\w_2^\top\end{pmatrix}\begin{pmatrix}x_1&x_2\end{pmatrix}", size=46, at=(-2.8, -1))))
            self.cue("Two by two", FadeIn(f))
            self.cue("used twice", FadeIn(tx("each number fetched is used twice", 30, GREEN, (4, -2.2))))
        with self.beat(3):
            self.cue("Why not four by four", FadeIn(*[box("y", (2 + .75 * (i % 6), -.2 - .72 * (i // 6)), .65, .62, RED, 26) for i in range(12)]))
            self.cue("The desk's full", FadeIn(tx("the desk is full (slots: sketch)", 30, RED, (-3, -2.2))))
        with self.beat(4):
            self.cue("depends on the size of your desk", FadeIn(tx("the best algorithm depends on the size of your desk", 34, YELLOW, (0, -3.1))))


class S04(F):
    section, heading = 4, "Convolution as a matrix"

    def construct(self):
        c, s = (-4.8, 1), .5
        P = lambda i, j: [c[0] + s * (j - 2.5), c[1] + s * (2.5 - i), 0]
        col = lambda i, j: interpolate_color(ManimColor(BLUE), ManimColor(YELLOW), (i * 6 + j) / 35)
        pic = VGroup(*[Square(s * .94, stroke_width=0, fill_color=col(i, j), fill_opacity=.85).move_to(P(i, j)) for i in range(6) for j in range(6)])
        W = [(a, b) for a in range(4) for b in range(4)]
        win = lambda k: Square(3 * s, color=RED, stroke_width=6).move_to([P(W[k][0] + 1, W[k][1] + 1)[0], P(W[k][0] + 1, W[k][1] + 1)[1], 0])
        def column(k, x, h=.33):
            a, b = W[k]
            return VGroup(*[Rectangle(width=.33, height=h, stroke_width=0, fill_color=col(a + r // 3, b + r % 3), fill_opacity=.9).move_to([x, 2.3 - h * 1.04 * r, 0]) for r in range(9)])
        w = win(0)
        with self.beat(0):
            self.show(pic, w)
        with self.beat(1):
            self.cue("Copy each window into a column", FadeIn(column(0, -1.6)))
            cs = [column(k, -1.6 + .38 * k) for k in range(1, 16)]
            for k in range(1, 16):
                self.play(w.animate.move_to(win(k)), FadeIn(cs[k - 1]), run_time=.1)
            self.cue("It's called im2col", FadeIn(tx("im2col", 34, YELLOW, (1.3, 2.75))))
        with self.beat(2):
            self.cue("up to nine times", FadeIn(tx("up to 9 times as large", 30, RED, (1.3, -1.05))))
        with self.beat(3):
            self.cue("Only ever prepare two windows", *[FadeOut(x) for x in cs[1:]], *[FadeOut(x) for x in (w,)], t=.5)
            for k in (2, 6, 10):
                self.play(cs[0].animate.become(column(k + 1, -1.22)), run_time=.35)
            self.play(FadeIn(tx("only 2 columns, overwritten again and again", 30, GREEN, (3, 1))), run_time=.3)
        with self.beat(4):
            h = HBars([("two columns", 133, GREEN, "133 KB"), ("everything", 332, RED, "332 KB")], (-.6, -2.4), 5, .45, .7, 332, 30)
            self.cue("a hundred and thirty-three", *h.grow(0))
            self.cue("three hundred and thirty-two", *h.grow(1))


class S05(F):
    section, heading = 5, "How the picture lies in memory"

    def construct(self):
        C = [RED, GREEN, BLUE]
        with self.beat(0):
            for k in range(3):
                self.add(grid(3, 4, .5, (-4.9 + .28 * (2 - k), 1.7 - .28 * (k - 1) + .1), BG, C[k], .9))
            self.cue("memory's only a long row", FadeIn(tx("memory: one long row", 30, DIM, (2.8, 2.6))))
        u = .3
        def row(y, order):
            return [Square(u * .92, stroke_width=0, fill_color=C[c], fill_opacity=.9).move_to([-5.3 + u * i, y, 0]) for i, c in enumerate(order)]
        A = row(-.3, [c for c in range(3) for _ in range(12)])
        B = row(-1.9, [c for _ in range(12) for c in range(3)])
        with self.beat(1):
            self.cue("First the entire red picture", LaggedStart(*[FadeIn(a) for a in A], lag_ratio=.02), FadeIn(tx("channel by channel", 28, INK, (-3.6, .15))))
            self.cue("take the other order", LaggedStart(*[FadeIn(b) for b in B], lag_ratio=.02), FadeIn(tx("pixel by pixel (HWC)", 28, INK, (-3.5, -1.45))))
        px = [0, 1, 4, 5]
        with self.beat(2):
            up = lambda i, y, c: Line([-5.3 + u * i - .13, y, 0], [-5.3 + u * i + .13, y, 0], color=c, stroke_width=7)
            self.cue("a window consists of short strips", FadeIn(*[up(12 * c + p, -.6, YELLOW) for c in range(3) for p in px], tx("crumbs: 6 pieces", 28, RED, (-3.8, -.95))))
            self.play(FadeIn(*[up(3 * p + c, -2.2, YELLOW) for c in range(3) for p in px], tx("strips: 2 pieces", 28, GREEN, (-3.8, -2.55))), run_time=.4)
        with self.beat(3):
            self.cue("ninety-five percent", FadeIn(tx("$1\\times1$ convolution: a pixel already is a finished column", 32, YELLOW, (0, -3.25))))


class S06(F):
    section, heading = 6, "A ReLU without an ``if''"

    def construct(self):
        V = [5, -3, 12, -100]
        b8 = lambda v: format(v & 255, "08b")
        X = [-4.7, -1.4, 1.9, 5.2]
        def bits(v, x, y, c0):
            return VGroup(*[VGroup(Square(.34, color=DIM, stroke_width=1.5, fill_color=(c0 if k == 0 else BG), fill_opacity=.6), tx(b, 22)).move_to([x + .36 * (k - 3.5), y, 0]) for k, b in enumerate(b8(v))])
        with self.beat(0):
            self.show(*[tx(f"${v}$", 40, INK, (x, 2.5)) for v, x in zip(V, X)])
        with self.beat(1):
            self.cue("Eight bits, and the first one", FadeIn(*[bits(v, x, 1.6, RED if v < 0 else GREEN) for v, x in zip(V, X)], tx("sign", 26, DIM, (-6.6, 1.6))))
            self.cue("make a mask", FadeIn(*[bits(0 if v < 0 else 255, x, .4, BG) for v, x in zip(V, X)], tx("mask", 26, DIM, (-6.6, .4))))
            self.cue("Then AND it", FadeIn(*[bits(max(v, 0), x, -.8, BG) for v, x in zip(V, X)], tx("AND", 26, DIM, (-6.6, -.8))))
            self.cue("Negative numbers disappear", FadeIn(*[tx(str(max(v, 0)), 40, RED if v < 0 else GREEN, (x, -1.6)) for v, x in zip(V, X)]))
        with self.beat(2):
            self.cue("four numbers at once", FadeIn(Rectangle(width=12.85, height=.6, color=YELLOW, stroke_width=4).move_to([.25, 1.6, 0]), tx("one 32-bit register", 28, YELLOW, (.25, 1.05))))
        with self.beat(3):
            self.cue("about four times faster", FadeIn(tx("about 4 times faster than the loop", 32, GREEN, (0, -2.4))))
            self.cue("Here, it's a mask", FadeIn(tx("a nonlinearity is not mystical. Here, it's a mask", 34, YELLOW, (0, -3.1))))


class S07(F):
    section, heading = 7, "The bill"

    def construct(self):
        h = HBars([("before", 456, RED, "456 ms"), ("after", 99, GREEN, "99 ms")], (-1.4, 2.1), 7, .55, .85, 456, 32)
        with self.beat(0):
            self.cue("four hundred and fifty-six", *h.grow(0))
            self.cue("ninety-nine", *h.grow(1))
            self.cue("Ten pictures a second", FadeIn(tx("10 pictures a second instead of 2", 30, GREEN, (3.2, 1.65))))
        with self.beat(1):
            b = Rectangle(width=9.7, height=.5, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-5, .3, 0], aligned_edge=LEFT)
            e = Rectangle(width=.3, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=1).next_to(b, RIGHT, 0)
            self.cue("Ninety-seven percent", FadeIn(b, e, tx("convolutions: 97\\%", 28, BG, (-.2, .3)), tx("rest", 26, YELLOW, (5.4, .3))))
        with self.beat(2):
            self.cue("A hundred and twenty-four million", FadeIn(eq(r"\frac{124\text{M multiplications/s}}{216\text{M ticks/s}}\approx0.58\ \text{per tick}", size=46, at=(-2.2, -1.1))))
            self.cue("The instruction could do two", FadeIn(fill(.58, (4.4, -1.1), 3.4, .55, 2, YELLOW), tx("0.58 of 2", 28, YELLOW, (4.4, -.55))))
        with self.beat(3):
            self.cue("In the fetching", FadeIn(tx("the rest: fetching, widening, storing, scaling", 32, DIM, (0, -2.3))))
            self.cue("It hasn't gone", FadeIn(tx("the administration is pushed back, not gone", 34, YELLOW, (0, -3))))


class S08(F):
    section, heading = 8, "What the network designer can learn"

    def construct(self):
        def ch(y, extra, c):
            g = VGroup(*[Square(.27, stroke_width=0, fill_color=TEAL, fill_opacity=.9).move_to([-6 + 1.3 * k + .3 * j, y, 0]) for k in range(5) for j in range(4)])
            return g.add(*[Square(.27, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([.5 + .3 * j, y, 0]) for j in range(extra)])
        with self.beat(0):
            self.cue("a hundred and thirty-eight", FadeIn(ch(1.5, 2, RED), tx("138: two left over, slow extra loop", 30, RED, (4, 1.5))))
            self.cue("one with a hundred and forty", FadeIn(ch(2.4, 0, GREEN), tx("140: clean groups of four", 30, GREEN, (4, 2.4))))
        with self.beat(1):
            self.cue("why depthwise convolutions", FadeIn(tx("depthwise: one channel over several pixels, crumbs again", 30, at=(0, .5))))
        with self.beat(2):
            for i, (ph, n) in enumerate((("Channel counts divisible", "channels divisible by 4"), ("A lot of one-by-one", "a lot of $1\\times1$"), ("ReLU instead", "ReLU"), ("only ever judge the speed", "measure on the chip"))):
                self.cue(ph, FadeIn(box(n, (-5.05 + 3.37 * i, -.9), 3.15, .85, (TEAL, BLUE, YELLOW, GREEN)[i], 26)), t=.4)
        with self.beat(3):
            a, b = box("network", (-2.6, -2.6), 2.6, .95, BLUE, 34), box("kernel", (2.6, -2.6), 2.6, .95, TEAL, 34)
            self.show(a, b)
            self.cue("two halves of the same thing", a.animate.shift(RIGHT * 1.28), b.animate.shift(LEFT * 1.28), t=.7)


class S09(F):
    section, heading = 9, "A quiet kind of progress"

    def construct(self):
        with self.beat(0):
            self.show(drone((4.3, 1.9), .9))
            self.cue("ten pictures a second", FadeIn(tx("2 pictures a second: falling", 30, RED, (4.3, .5)), tx("10 pictures a second: flying", 30, GREEN, (4.3, -.1))))
        N = ["policy", "network", "runtime", "kernel", "chip"]
        fl = [VGroup(Rectangle(width=4.6, height=.95, color=DIM, stroke_width=4, fill_color=YELLOW if n == "kernel" else "#161b22", fill_opacity=.3 if n == "kernel" else 1).move_to([-3.2, 2.2 - 1.0 * i, 0]), tx(n, 34, YELLOW if n == "kernel" else INK, (-3.2, 2.2 - 1.0 * i))) for i, n in enumerate(N)]
        with self.beat(1):
            self.cue("has such a layer", FadeIn(*fl))
        with self.beat(2):
            lift = Square(.6, stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to([-.3, -.8, 0])
            self.show(lift)
            self.cue("builds the storey above", lift.animate.shift(UP * 1), t=1)
            self.cue("a hundred different chips", FadeIn(*[chip((2.2 + .85 * (i % 6), -1.4 - .85 * (i // 6)), .42, TEAL) for i in range(12)]))
