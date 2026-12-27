"""SqueezeNet: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/squeezenet.md
Build:   python tools/build_film.py squeezenet -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "squeezenet"
    domain = "tinyml"


def fire(at, s=1.0):
    """The Fire module as an hourglass."""
    x, y = at
    return VGroup(Polygon([x - .5 * s, y + .8 * s, 0], [x, y + .2 * s, 0], [x, y - .2 * s, 0], [x - .5 * s, y - .8 * s, 0], color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=.35),
                  Polygon([x, y + .2 * s, 0], [x + .5 * s, y + .8 * s, 0], [x + .5 * s, y, 0], [x, y, 0], color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.35),
                  Polygon([x, y, 0], [x + .5 * s, y, 0], [x + .5 * s, y - .8 * s, 0], [x, y - .2 * s, 0], color=YELLOW, stroke_width=3, fill_color=YELLOW, fill_opacity=.35))


class S01(F):
    section, heading = 1, "Two hundred and forty megabytes"

    def construct(self):
        big_ = Square(3.4, color=RED, stroke_width=4, fill_color=RED, fill_opacity=.25).move_to([-4.2, .6, 0])
        with self.beat(0):
            self.cue("A network called AlexNet", FadeIn(big_, tx("AlexNet", 40, RED, (-4.2, 2.7))))
            self.cue("sixty-one million", FadeIn(tx("61 million numbers", 32, at=(-4.2, 1))))
            self.cue("two hundred and forty megabytes", FadeIn(tx("240 MB", 48, RED, (-4.2, .3))))
        with self.beat(1):
            self.cue("in a drone", FadeIn(drone((1, 2.2), scale=1.1)))
            ic = chip((4.4, 2.2))
            self.cue("half a megabyte", FadeIn(ic, tx("0.5 MB", 30, TEAL, (4.4, 1.35))))
        with self.beat(2):
            self.cue("what's the smallest network", FadeIn(tx("satisfied with AlexNet's marks:\\\\what's the smallest network?", 36, YELLOW, (2.6, .2))))
        with self.beat(3):
            sm = Square(3.4 / np.sqrt(50), color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=.6).move_to([1.4, -1.7, 0])
            self.cue("Four point eight megabytes", FadeIn(sm, tx("4.8 MB", 44, TEAL, (2.7, -1.7)), tx("(areas to scale)", 24, DIM, (5.2, -1.7))))
            self.cue("just as good", FadeIn(tx("57.2\\%", 36, RED, (-4.2, -1.6)), tx("57.5\\% of the pictures right", 32, TEAL, (2.8, -2.4))))
            self.cue("The question is", FadeIn(tx("nearly all of the numbers were unnecessary: which ones?", 34, YELLOW, (0, -3.2))))


class S02(F):
    section, heading = 2, "Where do the numbers live?"

    def construct(self):
        im = VGroup(*[Square(2.2, color=BLUE, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([-4.6 + .13 * i, .9 + .1 * i, 0]) for i in range(6)][::-1])
        with self.beat(0):
            self.cue("slides a little window", FadeIn(im))
            w = Square(.6, color=YELLOW, stroke_width=5).move_to([-5.3, 1.6, 0])
            self.play(FadeIn(w), run_time=.3)
            self.play(w.animate.shift(RIGHT * 1.4), run_time=.8)
            self.play(w.animate.shift(DOWN * 1.4), run_time=.6)
            self.cue("three times three times ninety-six", FadeIn(filt((-1, 1.2)), tx("$3\\times3\\times96$", 30, TEAL, (-1, .2))))
            self.cue("a hundred and twenty-eight of these", FadeIn(*[filt((1.6 + .9 * (i % 6), 2.1 - .8 * (i // 6)), s=.1, depth=.6) for i in range(18)], tx("128 filters", 30, TEAL, (3.9, -.2))))
        with self.beat(1):
            self.cue("Nine, times ninety-six", FadeIn(eq(r"3^2\cdot96\cdot128+128=110{,}720", size=48, color=YELLOW, at=(0, -1.3))))
        with self.beat(2):
            f = eq(r"P=", r"k^2", r"\cdot", r"C_{in}", r"\cdot", r"C_{out}", size=52, at=(0, -2.3))
            self.cue("three knobs", FadeIn(f))
            for i, (k, ph, c) in enumerate(((1, "The size of the window", YELLOW), (3, "channels that go in", BLUE), (5, "number that come out", TEAL))):
                self.cue(ph, f[k].animate.set_color(c), t=.4)
        with self.beat(3):
            self.cue("the size of the image", im.animate.scale(1.25), FadeIn(tx("the image size isn't in it", 34, RED, (0, -3.1))))
            self.play(im.animate.scale(.6), run_time=.8)
            self.play(im.animate.scale(1 / .75), run_time=.8)


class S03(F):
    section, heading = 3, "Three rules"

    def construct(self):
        f = eq(r"P=", r"k^2", r"\cdot", r"C_{in}", r"\cdot", r"C_{out}", size=60, at=(0, 2.4))
        self.add(f)
        with self.beat(0):
            pass
        with self.beat(1):
            a, b = filt((-5, 1), 3, 1.2), filt((-2.6, 1), 1, 1.2)
            self.cue("replace three-by-three", FadeIn(tx("1", 44, YELLOW, (-6.6, 1)), a), f[1].animate.set_color(YELLOW))
            self.cue("nine times fewer", GrowArrow(Arrow([-4.1, 1, 0], [-3.3, 1, 0], buff=0, color=DIM)), FadeIn(b, tx("$k^2$: 9 to 1", 34, YELLOW, (0, 1))))
            self.cue("only mixes the channels", FadeIn(tx("sees no neighbours, only mixes channels", 28, DIM, (4.2, 1))))
        with self.beat(2):
            c, d = filt((-5, -.6), 3, 2), filt((-2.6, -.6), 3, .5)
            self.cue("don't let it look", FadeIn(tx("2", 44, BLUE, (-6.6, -.6)), c), f[3].animate.set_color(BLUE))
            self.cue("from ninety-six to sixteen", GrowArrow(Arrow([-4, -.6, 0], [-3.2, -.6, 0], buff=0, color=DIM)), FadeIn(d, tx("$C_{in}$: 96 to 16", 34, BLUE, (0, -.6)), tx("squeeze first, then the expensive window", 28, DIM, (4.2, -.6))))
        with self.beat(3):
            self.cue("shrink the image late", FadeIn(tx("3", 44, GREEN, (-6.6, -2)), *[Square(s, color=GREEN, stroke_width=3).move_to([x, -2, 0]) for s, x in ((1.2, -5.2), (1.2, -3.9), (1.1, -2.6))], tx("shrink late", 34, GREEN, (-.6, -2))))
            self.cue("not a single additional number", FadeIn(tx("buys accuracy, costs no parameters", 28, DIM, (4.2, -2))))
        with self.beat(4):
            self.cue("a currency that nobody", FadeIn(tx("paid in a currency that nobody's counting", 36, RED, (0, -3.1))))


class S04(F):
    section, heading = 4, "The Fire module"

    def construct(self):
        def st(x, n, c, y=1.2, u=.022):
            return VGroup(Rectangle(width=.7, height=n * u, color=c, stroke_width=3, fill_color=c, fill_opacity=.4).move_to([x, y, 0]), tx(str(n), 32, c, (x, y - n * u / 2 - .3)))
        a = st(-5.2, 96, BLUE)
        with self.beat(0):
            self.cue("The authors call it Fire", FadeIn(tx("the Fire module", 40, YELLOW, (0, 2.9))))
        with self.beat(1):
            self.show(a, t=.4)
            s = st(-2, 16, PURPLE)
            self.cue("Sixteen filters", FadeIn(s, tx("squeeze, $1\\times1$", 28, PURPLE, (-2, 1.8))), GrowArrow(Arrow([-4.7, 1.2, 0], [-2.5, 1.2, 0], buff=0, color=DIM)))
            e1 = Rectangle(width=.7, height=64 * .022, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.4).move_to([1.8, 1.2 + .704, 0])
            e2 = Rectangle(width=.7, height=64 * .022, color=YELLOW, stroke_width=3, fill_color=YELLOW, fill_opacity=.4).move_to([1.8, 1.2 - .704, 0])
            self.cue("Then expand", FadeIn(e1, tx("64 of $1\\times1$", 28, TEAL, (3.5, 1.9))), GrowArrow(Arrow([-1.5, 1.25, 0], [1.3, 1.9, 0], buff=0, color=DIM)))
            self.cue("sixty-four of three by three", FadeIn(e2, tx("64 of $3\\times3$", 28, YELLOW, (3.5, .5))), GrowArrow(Arrow([-1.5, 1.15, 0], [1.3, .5, 0], buff=0, color=DIM)))
            self.cue("a hundred and twenty-eight channels", FadeIn(tx("128 out, just as before", 30, at=(1.8, -.6))))
        with self.beat(2):
            for x, s_, c, ph in ((-2, "1,552", PURPLE, "The squeezing"), (3.6, "1,088", TEAL, "The small expanding"), (5.4, "9,280", YELLOW, "The large ones")):
                self.cue(ph, FadeIn(tx(s_, 32, c, (x, -1.4))), t=.4)
            h = HBars([("Fire", 11920, TEAL, "11,920"), ("ordinary layer", 110720, RED, "110,720")], (-.4, -2.5), 7, .42, .65, 110720, 30)
            self.cue("eleven thousand", *h.grow(0))
            self.cue("Against a hundred", *h.grow(1))
        with self.beat(3):
            self.cue("only sixteen numbers", FadeIn(tx("the bet: 16 numbers per point are enough", 34, RED, (0, -3.35))), Indicate(s, color=RED))


class S05(F):
    section, heading = 5, "No large layers at the end"

    def construct(self):
        ch = VGroup(box("conv", (-6, 2), 1, 1, BLUE, 26), *[fire((-4.6 + 1.25 * i, 2), .8) for i in range(8)], box("conv", (5.6, 2), 1, 1, BLUE, 26))
        with self.beat(0):
            self.cue("Eight of these modules", LaggedStart(*[FadeIn(c) for c in ch], lag_ratio=.12), t=1.4)
            self.cue("One million two hundred", FadeIn(tx("1,248,424 numbers", 36, TEAL, (0, .9))))
        with self.beat(1):
            rows = VGroup(*[VGroup(*[Dot([x, -.2 - .28 * j, 0], .07, color=RED) for j in range(8)]) for x in (-5.8, -4.6, -3.4, -2.2)])
            li = VGroup(*[Line(p.get_center(), q.get_center(), color=RED, stroke_width=1, stroke_opacity=.5) for A, B in zip(rows[:-1], rows[1:]) for p in A for q in B])
            self.cue("three large, fully connected", FadeIn(li, rows, tx("AlexNet's end: most of its numbers", 28, RED, (-4, -2.75))))
        with self.beat(2):
            self.cue("SqueezeNet has none", Create(cross((-4, -1.2), RED, 4)))
            rng = np.random.default_rng(1)
            maps = VGroup()
            for i, n in enumerate(("dog", "cat", "car")):
                m = rng.uniform(0, .25, (5, 5))
                if i == 0:
                    m[1:4, 2:4] = .95
                maps.add(VGroup(heat(m, .3, (0, 0), YELLOW, vmax=1), tx(n, 28, at=(0, -1.05))).shift([1.2 + 2 * i, -.6, 0]))
            self.cue("Each paints a map", FadeIn(maps, tx("1000 maps", 28, DIM, (6.2, .45))))
            self.cue("take the average", *[FadeIn(tx(v, 36, c, (1.2 + 2 * i, -2.4))) for i, (v, c) in enumerate((("0.38", GREEN), ("0.12", DIM), ("0.13", DIM)))], FadeIn(tx("(illustration)", 22, DIM, (6.4, -2.4))))
        with self.beat(3):
            self.cue("always look at the end first", FadeIn(tx("always look at the end of a network first", 36, YELLOW, (0, -3.3))))


class S06(F):
    section, heading = 6, "And then squeeze again"

    def construct(self):
        S = ((240, "240 MB", RED, "AlexNet"), (4.8, "4.8 MB", BLUE, "the shape"), (.66, "0.66 MB", YELLOW, "8 bits"), (.47, "0.47 MB", TEAL, "6 bits"))
        X = (-4.6, -1, 1.9, 4.8)

        def sq(i):
            s, lab, c, n = S[i]
            return FadeIn(Square(3.2 * np.sqrt(s / 240), color=c, stroke_width=3, fill_color=c, fill_opacity=.5).move_to([X[i], .8, 0]), tx(lab, 36, c, (X[i], -1.25)), tx(n, 28, DIM, (X[i], -1.8)))
        with self.beat(0):
            self.show(*[a.mobject for a in (sq(0), sq(1))])
        with self.beat(1):
            self.cue("Throw away small weights", FadeIn(tx("Deep Compression: throw away, round off", 34, YELLOW, (1.8, 2.8))))
            self.cue("Two thirds of them", FadeIn(tx("2 of 3 weights: gone", 30, at=(1.8, 2.2))))
            self.cue("With six bits each", sq(2), t=.5)
        with self.beat(2):
            self.cue("zero point four seven", sq(3))
            self.cue("Five hundred and ten", FadeIn(eq(r"\frac{240}{0.47}\approx510", size=46, color=TEAL, at=(-2.8, -2.8))))
        with self.beat(3):
            self.cue("So they multiply", FadeIn(tx("wiring $\\times$ precision: the savings multiply", 34, GREEN, (2.6, -2.8))))


class S07(F):
    section, heading = 7, "Turning the knobs"

    def construct(self):
        p = Plot((.1, 1), (76, 90), 4.6, 2.5, (-4, 1.2), xt=((.125, "1/8"), (.75, "3/4"), 1), yt=(80, 86), x="how much gets through", y="top 5, \\%")
        q = Plot((0, 100), (74, 88), 4.6, 2.5, (2.8, 1.2), xt=(0, 50, 100), x="share of $3\\times3$ filters, \\%")
        with self.beat(0):
            self.show(p.ax, t=.3)
        with self.beat(1):
            self.cue("At one eighth", FadeIn(p[1:], p.dot(.125, 80.3, YELLOW)))
            self.cue("goes up to eighty-six", Create(p.line([.125, .25, .5, .75], [80.3, 83, 85.2, 86], YELLOW, 6)), FadeIn(p.dot(.75, 86, YELLOW), tx("19 MB", 26, DIM, (p.p(.75, 87.8)[0], p.p(.75, 87.8)[1]))))
            self.cue("it stays flat", Create(p.line([.75, 1], [86, 86], YELLOW, 6)))
        with self.beat(2):
            self.cue("Half", FadeIn(q), Create(q.line([1, 12, 25, 50, 75, 99], [76.3, 80, 83.5, 85.6, 85.6, 85.6], TEAL, 6)), FadeIn(q.vline(50, DIM), tx("(curves between the points: sketch)", 24, DIM, (-.6, 2.95))))
        with self.beat(3):
            F_ = [fire((-5.6 + 1.2 * i, -2.2), .7) for i in range(6)]
            self.cue("a shortcut around", FadeIn(*F_), *[Create(CurvedArrow([-5.6 + 1.2 * i - .55, -1.75, 0], [-5.6 + 1.2 * i + .55, -1.75, 0], angle=-1.6, color=GREEN, stroke_width=4, tip_length=.15)) for i in (1, 3, 5)])
            h = HBars([("without", 57.5, DIM, "57.5\\%"), ("shortcut", 60.4, GREEN, "60.4\\%")], (4.2, -2.2), 2.4, .4, .65, 60.4, 28)
            self.cue("two point nine points", *h.grow(0), *h.grow(1))
            self.cue("a second road", FadeIn(tx("a second road, on which nothing gets squeezed", 32, YELLOW, (0, -3.3))))


class S08(F):
    section, heading = 8, "The bill that nobody presented"

    def construct(self):
        with self.beat(0):
            self.cue("How fast is it", FadeIn(tx("how fast is it?", 42, YELLOW, (3.4, 2.9))))
        with self.beat(1):
            a = grid(4, 4, .3, (-5, 1.4), BLUE, BLUE, .4)
            b = grid(8, 8, .3, (-2, 1.4), BLUE, BLUE, .4)
            self.cue("twice the width", FadeIn(a, b, tx("4 times the work, same parameters", 30, BLUE, (-3.4, -.15))))
        with self.beat(2):
            h = HBars([("AlexNet", 720, DIM, "720 million"), ("SqueezeNet", 1700, RED, "1.7 billion")], (3.4, 1.5), 2.6, .5, .85, 1700, 30)
            self.cue("seven hundred and twenty million", *h.grow(0))
            self.cue("one point seven billion", *h.grow(1))
        with self.beat(3):
            pass
        with self.beat(4):
            for i, (n, q_, e, v, c, ph) in enumerate((("flash", "does it fit?", r"k^2C_{in}C_{out}", .12, GREEN, "Parameters: does"), ("RAM", "does it fit?", r"(C_{in}+C_{out})\,HW", .85, RED, "Activations: does"), ("time", "how long?", r"k^2C_{in}C_{out}\,HW", 1, RED, "Operations: how"))):
                x = -4.5 + 4.5 * i
                fr = Rectangle(width=3, height=.4, color=DIM, stroke_width=3).move_to([x, -2.1, 0])
                self.cue(ph, FadeIn(tx(n, 36, c, (x, -.95)), eq(e, size=34, at=(x, -1.5)), fr, Rectangle(width=3 * v, height=.36, stroke_width=0, fill_color=c, fill_opacity=.85).move_to(fr, aligned_edge=LEFT)), t=.5)
            self.cue("optimised one of them", FadeIn(tx("three bills, and it has optimised one (bars: sketch)", 32, YELLOW, (0, -3))))


class S09(F):
    section, heading = 9, "What it changed"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("$1\\times1$ filters", "One-by-one filters"), ("bottlenecks", "Bottlenecks"), ("no large layers at the end", "No large layers"))):
                self.cue(ph, FadeIn(box(n, (-4.5 + 4.5 * i, 2.3), 4, .9, TEAL, 30)), t=.4)
        with self.beat(1):
            self.cue("Hold the accuracy", FadeIn(eq(r"\min\ \text{cost}\quad\text{subject to}\quad\text{accuracy}\ge a", size=50, color=YELLOW, at=(0, .7))))
        with self.beat(2):
            self.cue("which cost", *[FadeIn(tx(n, 36, c, (-3 + 3 * i, -.5))) for i, (n, c) in enumerate((("flash?", BLUE), ("RAM?", GREEN), ("time?", RED)))])
        with self.beat(3):
            b = filt((-2.6, -2.3), 3, 1.8)
            self.cue("takes the convolution itself", FadeIn(b))
            self.cue("eight ninths", FadeIn(filt((.6, -2.3), 3, .2, color=BLUE), tx("+", 44, at=(1.6, -2.3)), filt((2.9, -2.3), 1, 1.8, color=YELLOW)), GrowArrow(Arrow([-1.1, -2.3, 0], [0, -2.3, 0], buff=0, color=DIM)), FadeIn(tx("next: $8/9$ of the work can go", 32, at=(0, -3.3))))
