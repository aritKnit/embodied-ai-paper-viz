"""MobileNets: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/mobilenets.md
Build:   python tools/build_film.py mobilenets -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mobilenets"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "The wrong currency"

    def construct(self):
        with self.beat(0):
            self.cue("Fifty times fewer", FadeIn(tx("SqueezeNet", 36, TEAL, (-4.4, 2.6)), tx("numbers: 50 times fewer", 30, GREEN, (-4.4, 1.9))))
            self.cue("more than twice as much", FadeIn(tx("computing: more than twice as much", 30, RED, (-3.9, 1.3))))
        with self.beat(1):
            ph = RoundedRectangle(width=1.7, height=3, corner_radius=.2, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([2.2, 1.2, 0])
            self.cue("For a phone", FadeIn(ph))
            self.cue("It has gigabytes", FadeIn(tx("storage: gigabytes", 30, GREEN, (5.2, 2.2))))
            self.cue("time and battery", FadeIn(tx("time, battery: scarce", 30, RED, (5.2, 1.6))))
            self.cue("thirty images per second", LaggedStart(*[FadeIn(photo((2.2, 1.9 - .72 * i), 1.3, .62, [cup((-.3 + .3 * i, 0), .4)])) for i in range(3)], lag_ratio=.5), FadeIn(eq(r"\tfrac1{30}\,\text s=33\ \text{ms}", size=40, color=YELLOW, at=(5.2, .7))), t=1.2)
        with self.beat(2):
            self.cue("How much is done", FadeIn(tx("not how much is written down: how much is done", 38, YELLOW, (0, -1))))
        with self.beat(3):
            self.cue("three-by-three convolution", FadeIn(filt((-2, -2.4), 3, 1.8), tx("the workhorse", 32, TEAL, (1.2, -2))))
            self.cue("two things at the same time", FadeIn(tx("does two things at once", 32, at=(1.9, -2.7))))


class S02(F):
    section, heading = 2, "Two jobs in one"

    def construct(self):
        with self.beat(0):
            self.cue("fourteen by fourteen", FadeIn(filt((-4.6, 1.3), 6, 2.6, .22, BLUE), tx("$14\\times14\\times512$", 32, BLUE, (-4.8, -.3))))
        f = filt((0, 1.3), 3, 2.6, .3)
        with self.beat(1):
            self.cue("a three-by-three window", FadeIn(f, tx("$3\\times3\\times512$", 32, TEAL, (0, -.3))))
        with self.beat(2):
            self.cue("looks around in space", Create(DoubleArrow([-1.6, .2, 0], [-.3, .2, 0], buff=0, color=YELLOW, stroke_width=6)), FadeIn(tx("look", 36, YELLOW, (3.6, 2.4)), tx("is there an edge?", 28, DIM, (5.3, 2.4))))
            self.cue("mixes the channels", Create(DoubleArrow([-.1, 1.95, 0], [1.6, 2.75, 0], buff=0, color=PURPLE, stroke_width=6)), FadeIn(tx("mix", 36, PURPLE, (3.6, 1.5)), tx("edge + red + round = apple", 28, DIM, (5.2, .95))))
        with self.beat(3):
            self.cue("nine, times five hundred", FadeIn(eq(r"D_K^2\cdot M\cdot N\cdot D_F^2=9\cdot512\cdot512\cdot14^2", size=46, at=(0, -1.4))))
            self.cue("Four hundred and sixty-two", FadeIn(tx("462 million multiplications for one layer", 36, RED, (0, -2.2))))
        with self.beat(4):
            self.cue("whether you could add", FadeIn(tx("$9\\times512$: could you add instead of multiplying?", 36, YELLOW, (0, -3.1))))


class S03(F):
    section, heading = 3, "One after the other"

    def construct(self):
        with self.beat(0):
            d = VGroup(*[filt((-5.2 + .55 * i, 1.3 + .2 * i), 3, .12, .2, c) for i, c in enumerate((TEAL, BLUE, GREEN, YELLOW, PURPLE))])
            self.cue("Each channel gets its own", LaggedStart(*[FadeIn(x) for x in d], lag_ratio=.2), t=1)
            self.cue("called depthwise", FadeIn(tx("depthwise: only look", 34, YELLOW, (-4, .1))))
        with self.beat(1):
            self.cue("Zero point nine", FadeIn(eq(r"9\cdot512\cdot14^2=0.9\text{M}", size=40, at=(-4, -.6))))
        with self.beat(2):
            p = VGroup(*[filt((2.2 + .55 * i, 1.7), 1, 2.4, .2, PURPLE) for i in range(5)])
            self.cue("A one-by-one filter", LaggedStart(*[FadeIn(x) for x in p], lag_ratio=.2), t=1)
            self.cue("called pointwise", FadeIn(tx("pointwise: only mix", 34, PURPLE, (3.4, .1))))
            self.cue("Fifty-one million", FadeIn(eq(r"512\cdot512\cdot14^2=51.4\text{M}", size=40, at=(3.4, -.6))))
        with self.beat(3):
            h = HBars([("one after the other", 52.3, GREEN, "52.3M"), ("both at once", 462, RED, "462M")], (-.6, -1.75), 6.4, .4, .62, 462, 30)
            self.cue("Together: fifty-two", *h.grow(0))
            self.cue("Instead of four hundred", *h.grow(1))
        with self.beat(4):
            e = eq(r"\frac1N", r"+\ \frac1{D_K^2}", r"=\frac1{512}+\frac19\approx0.113", size=46, at=(0, -3))
            self.cue("One over the number", FadeIn(e))
            self.cue("The first is tiny", e[0].animate.set_opacity(.3))


class S04(F):
    section, heading = 4, "What have we lost?"

    def construct(self):
        rng = np.random.default_rng(3)
        A = rng.uniform(.05, 1, (9, 8))
        c, r = rng.uniform(.2, 1, (9, 1)), rng.uniform(.2, 1, (1, 8))
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("only one single look", FadeIn(tx("one look per channel, for all outputs", 32, YELLOW, (0, 2.8))))
        with self.beat(2):
            self.cue("Nine rows for the places", FadeIn(heat(A, .3, (-4.8, .9), TEAL), tx("9 places", 24, DIM, (-6.55, .9)).rotate(PI / 2), tx("one column per output", 24, DIM, (-4.8, -.65))))
            self.cue("any matrix was allowed", FadeIn(tx("free", 32, TEAL, (-4.8, 2.4))))
            self.cue("only a column times a row", FadeIn(heat(c, .3, (-1.2, .9), YELLOW), tx("$\\times$", 36, at=(-.7, .9)), heat(r, .3, (.8, .9), PURPLE), tx("=", 36, at=(2.4, .9)), heat(c @ r, .3, (4.2, .9), BLUE), tx("(random numbers: illustration)", 22, DIM, (4.2, -.65))))
            self.cue("Rank one", FadeIn(tx("rank 1", 32, BLUE, (4.2, 2.4))))
        with self.beat(3):
            a = HBars([("ordinary", 71.7, DIM, "71.7\\%"), ("separated", 70.6, GREEN, "70.6\\%")], (-3.6, -2), 3, .4, .62, 71.7, 28)
            b = HBars([("ordinary", 4866, DIM, "4,866M"), ("separated", 569, GREEN, "569M")], (3.5, -2), 3, .4, .62, 4866, 28)
            self.cue("seventy-one point seven", *a.grow(0), *b.grow(0))
            self.cue("seventy point six", *a.grow(1), *b.grow(1))
            self.cue("one of the best deals", FadeIn(tx("1 point, for 8.5 times less work and 7 times fewer numbers", 32, YELLOW, (0, -3.1))))


class S05(F):
    section, heading = 5, "The entire network"

    def construct(self):
        with self.beat(0):
            g = VGroup(Rectangle(width=.25, height=1.7, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-6.2, 1.9, 0]))
            for i in range(13):
                hh = 1.6 - .09 * i
                g.add(Rectangle(width=.1, height=hh, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-5.7 + .85 * i, 1.9, 0]),
                      Rectangle(width=.55, height=hh, stroke_width=0, fill_color=PURPLE, fill_opacity=.8).move_to([-5.32 + .85 * i, 1.9, 0]))
            g.add(Rectangle(width=.25, height=.5, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([5.6, 1.9, 0]))
            self.cue("thirteen pairs", LaggedStart(*[FadeIn(x) for x in g], lag_ratio=.05), FadeIn(tx("13 pairs: look, mix. 28 layers", 32, at=(0, .7))), t=1.6)
        with self.beat(1):
            self.cue("No branches", FadeIn(tx("no branches, no shortcuts", 28, DIM, (0, .15))))
        with self.beat(2):
            a = Rectangle(width=.9486 * 11, height=.5, stroke_width=0, fill_color=PURPLE, fill_opacity=.9).move_to([-5.5, -.7, 0], aligned_edge=LEFT)
            b = Rectangle(width=.0306 * 11, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=1).next_to(a, RIGHT, buff=0)
            c = Rectangle(width=.0208 * 11, height=.5, stroke_width=0, fill_color=DIM, fill_opacity=1).next_to(b, RIGHT, buff=0)
            self.cue("Ninety-five percent", FadeIn(a, tx("mixing: 95\\%", 30, BG, (-.4, -.7)), c))
            self.cue("Three percent", FadeIn(b, tx("looking: 3\\%", 28, YELLOW, (5, -.15))))
        with self.beat(3):
            self.cue("nothing but a matrix multiplication", FadeIn(eq(r"\underbrace{G}_{HW\times N}=\underbrace{F}_{HW\times M}\ \underbrace{P}_{M\times N}", size=46, at=(-3, -2.1))))
            rng = np.random.default_rng(0)
            self.play(FadeIn(heat(rng.uniform(.1, 1, (7, 4)), .2, (1, -2), BLUE), tx("$\\times$", 32, at=(1.8, -2)), heat(rng.uniform(.1, 1, (4, 5)), .2, (2.8, -2), PURPLE), tx("=", 32, at=(3.7, -2)), heat(rng.uniform(.1, 1, (7, 5)), .2, (4.7, -2), GREEN)), run_time=.6)
            self.cue("the kind that the hardware", FadeIn(tx("fewer calculations, and the kind that hardware likes best", 32, YELLOW, (0, -3.3))))


class S06(F):
    section, heading = 6, "Two sliders"

    def construct(self):
        def sl(x, n, c):
            ln = Line([x, -.4, 0], [x, 2, 0], color=DIM, stroke_width=6)
            k = Dot([x, 2, 0], .17, color=c)
            self.play(FadeIn(ln, k, tx(n, 44, c, (x, 2.5))), run_time=.4)
            return k
        with self.beat(0):
            self.cue("It's a family", FadeIn(tx("not a network: a family", 32, YELLOW, (-2.6, 3.05))))
        sq = Rectangle(width=1.6, height=1.6, color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.4).move_to([-2.8, 1.1, 0])
        with self.beat(1):
            self.until("The first is called alpha")
            a = sl(-5.6, "$\\alpha$", TEAL)
            self.play(FadeIn(sq), run_time=.3)
            self.cue("half the channels", a.animate.move_to([-5.6, .8, 0]), sq.animate.stretch(.5, 0), FadeIn(tx("half the width: $\\frac14$ of the cost", 28, TEAL, (-3.9, -1))))
        with self.beat(2):
            self.until("The second is called rho")
            b = sl(-4.6, "$\\rho$", YELLOW)
            self.cue("Half the edge length", b.animate.move_to([-4.6, .8, 0]), sq.animate.stretch(.5, 1), FadeIn(tx("half the edge: $\\frac14$, same parameters", 28, YELLOW, (-3.7, -1.6))))
        p = Plot((np.log10(30), np.log10(800)), (46, 74), 5.6, 3.4, (3.4, .9), xt=[(np.log10(v), str(v)) for v in (41, 149, 569)], yt=(50.6, 60, 70.6), x="million operations (log)", y="accuracy, \\%")
        A = ((569, 70.6), (325, 68.4), (149, 63.7), (41, 50.6))
        R = ((418, 69.1), (290, 67.2), (186, 64.4))
        with self.beat(3):
            self.cue("Sixteen networks", FadeIn(p, tx("7 of the 16", 24, DIM, (5.6, -.1))), *[FadeIn(p.dot(np.log10(x), y, YELLOW)) for x, y in R])
            self.cue("The largest has", *[FadeIn(p.dot(np.log10(x), y, TEAL)) for x, y in A[:3]])
            self.cue("With a quarter of the width", FadeIn(p.dot(np.log10(41), 50.6, TEAL, .14)))
        with self.beat(4):
            self.cue("You look at your budget", FadeIn(tx("look at your budget, and pull the slider to it", 34, at=(0, -2.5))))
            self.cue("almost a straight line", Create(p.line([np.log10(41 * 1.05), np.log10(569)], [52.5, 71.3], DIM, 3)))
            self.cue("each halving", FadeIn(eq(r"\text{cost}\approx\alpha^2\rho^2", size=44, color=YELLOW, at=(0, -3.2))))


class S07(F):
    section, heading = 7, "Thinner or shorter?"

    def construct(self):
        a = VGroup(*[Rectangle(width=.28, height=1.05, color=TEAL, stroke_width=2, fill_color=TEAL, fill_opacity=.5).move_to([-6 + .38 * i, 1.7, 0]) for i in range(13)])
        b = VGroup(*[Rectangle(width=.28, height=1.5, color=RED, stroke_width=2, fill_color=RED, fill_opacity=.5).move_to([2 + .38 * i, 1.7, 0]) for i in range(8)])
        with self.beat(0):
            self.cue("a thin, deep network", FadeIn(a, tx("thin and deep", 30, TEAL, (-3.7, .7))))
            self.cue("wide, short one", FadeIn(b, tx("wide and short", 30, RED, (3.4, .7))))
        with self.beat(1):
            self.cue("sixty-eight point four", FadeIn(tx("68.4\\%", 44, TEAL, (-3.7, .05)), tx("325M", 26, DIM, (-3.7, -.45))))
            self.cue("sixty-five point three", FadeIn(tx("65.3\\%", 44, RED, (3.4, .05)), tx("307M", 26, DIM, (3.4, -.45))))
        with self.beat(2):
            def pic(x, s, c):
                return VGroup(photo((x, -1.75), 2.6, 1.6, [cup((0, 0), 1.3)]), Square(s, color=c, stroke_width=5).move_to([x, -1.75, 0]))
            self.cue("widens the field of view", FadeIn(pic(-3.7, 1.3, TEAL), pic(3.4, .6, RED), tx("field of view\\\\(sketch)", 26, DIM, (0, -1.75))))
        with self.beat(3):
            self.cue("EfficientNet asks", FadeIn(tx("EfficientNet: width, depth, resolution. Never pull only one", 32, YELLOW, (0, -3.1))))


class S08(F):
    section, heading = 8, "Compared, and used"

    def construct(self):
        p = Plot((np.log10(40), np.log10(30000)), (54, 74), 7, 3.6, (-2.6, .9), xt=[(np.log10(v), s) for v, s in ((76, "76"), (569, "569"), (1700, "1,700"), (15300, "15,300"))], yt=(57.5, 60.2, 70.6), x="million operations (log)", y="accuracy, \\%")

        def pt(x, y, n, c, d):
            m = p.dot(np.log10(x), y, c, .13)
            return FadeIn(m, tx(n, 28, c).next_to(m, d, buff=.15))
        with self.beat(0):
            self.show(p)
            self.cue("seventy-one point five", pt(15300, 71.5, "VGG-16", RED, UP))
            self.cue("MobileNet: seventy point six", pt(569, 70.6, "MobileNet", TEAL, UP))
            self.cue("twenty-seven times less", FadeIn(tx("27 times less work", 32, TEAL, (4.6, 2.2))))
        with self.beat(1):
            self.cue("Against SqueezeNet", pt(1700, 57.5, "SqueezeNet", BLUE, UP), pt(76, 60.2, "half width, small picture", YELLOW, RIGHT))
            self.cue("twenty-two times less", FadeIn(tx("22 times less work,\\\\same number of parameters", 32, YELLOW, (4.6, .8))))
        with self.beat(2):
            for i, (n, ph) in enumerate((("finds objects", "It finds objects"), ("recognises faces", "recognises faces"), ("where was this taken?", "where a photo"))):
                self.cue(ph, FadeIn(box(n, (-4.4 + 4.4 * i, -2.2), 3.8, .8, TEAL, 30)), t=.4)
            self.cue("a large network as a teacher", FadeIn(tx("often with a large network as a teacher: distillation", 32, YELLOW, (0, -3.2))))


class S09(F):
    section, heading = 9, "From the phone to the chip"

    def construct(self):
        fr = Rectangle(width=3.0, height=.7, color=TEAL, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-5, 1.3, 0], aligned_edge=LEFT)
        ba = Rectangle(width=7.84, height=.45, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([-5, 1.3, 0], aligned_edge=LEFT)
        with self.beat(0):
            self.cue("What about the RAM", FadeIn(chip((-6, 1.3), .8), tx("RAM?", 36, YELLOW, (0, 2.7))))
        with self.beat(1):
            self.cue("A hundred and twelve by", FadeIn(eq(r"112\cdot112\cdot64\ \text{bytes}\approx784\ \text{KB}\ \text{(int8)}", size=40, at=(0, .3))))
            self.cue("eight hundred kilobytes", FadeIn(ba))
            self.cue("The chip has three hundred", FadeIn(fr.set_fill(opacity=0), tx("300 KB", 28, TEAL, (-3.5, 1.95))))
        with self.beat(2):
            self.cue("A quarter of the width", FadeIn(tx("$\\alpha=\\frac14$, picture $96\\times96$", 38, YELLOW, (-2.6, -.8))))
            self.cue("Then it fits", ba.animate.stretch_to_fit_width(48 * 48 * 16 / 1e5).move_to([-5, 1.3, 0], aligned_edge=LEFT).set_fill(GREEN))
            self.cue("MLPerf benchmark", FadeIn(tx("``is there a person?'': MLPerf Tiny", 32, at=(3.2, -.8))))
        with self.beat(3):
            e = eq(r"a\times b", size=80, color=RED, at=(-2, -2.1))
            self.cue("a product of two large", FadeIn(e))
            self.cue("a sum hidden", FadeIn(eq(r"\to\ a+b\ ?", size=80, color=GREEN, at=(1.6, -2.1)), tx("two jobs that had always been done together", 30, DIM, (0, -3.2))))
