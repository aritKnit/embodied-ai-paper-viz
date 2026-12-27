"""Integer quantization: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/compression-quantization/integer-quantization.md
Build:   python tools/build_film.py integer-quantization -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "integer-quantization"
    domain = "tinyml"


def gear(at, s, c, n=9):
    return VGroup(Circle(radius=s, color=c, stroke_width=5), Circle(radius=s * .3, color=c, stroke_width=4), *[Line([s * np.cos(a), s * np.sin(a), 0], [1.25 * s * np.cos(a), 1.25 * s * np.sin(a), 0], color=c, stroke_width=9) for a in np.linspace(0, TAU, n, endpoint=False)]).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Zero point seven three"

    def construct(self):
        with self.beat(0):
            g = gear((-4.6, .4), .7, RED)
            self.show(eq(r"0.73\times1.2", size=60, at=(-4.6, 2.2)), g)
            self.cue("a whole subroutine", *[Rotate(g, a) for a in (.12,)], t=.2)
            for a in (-.1, .13, -.08):
                self.play(Rotate(g, a), run_time=.15)
            self.play(FadeIn(tx("dozens of steps", 30, RED, (-4.6, -1))), run_time=.3)
        with self.beat(1):
            g = gear((0, .4), .7, GREEN)
            self.cue("multiply whole numbers", FadeIn(eq(r"73\times120", size=60, at=(0, 2.2)), g))
            self.play(Rotate(g, TAU), FadeIn(tx("one step", 30, GREEN, (0, -1))), run_time=1.2)
        with self.beat(2):
            self.cue("replaced by group numbers", FadeIn(tx("last film: group numbers", 30, at=(4.6, 2.2)), tx("small file, but look up\\\\the decimal every time", 28, DIM, (4.6, 1.2))))
        with self.beat(3):
            bs, ar = flow(["pixel", "layer", "layer", "answer"], -2.3, 2, .8, .7, [INK, TEAL, TEAL, INK], 30)
            self.cue("from the pixel to the answer", FadeIn(bs, ar, tx("only whole numbers", 32, GREEN, (0, -3.1))))


X0 = lambda r: -5 + 10 * (r + 1) / 4


class S02(F):
    section, heading = 2, "A ruler with 256 marks"

    def construct(self):
        with self.beat(0):
            ln = VGroup(Line([-5.6, 1.8, 0], [5.6, 1.8, 0], color=INK, stroke_width=4), *[VGroup(Line([X0(k), 1.7, 0], [X0(k), 1.95, 0], color=INK, stroke_width=4), tx(f"${k}$", 32, INK, (X0(k), 2.3))) for k in (-1, 0, 1, 2, 3)])
            self.show(ln)
        with self.beat(1):
            ru = VGroup(Rectangle(width=10.3, height=.75, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.12).move_to([0, 1.15, 0]), *[Line([-5 + 10 * k / 255, 1.52, 0], [-5 + 10 * k / 255, 1.52 - (.3 if k % 16 == 0 else .14), 0], color=TEAL, stroke_width=1.5) for k in range(256)])
            self.cue("put a ruler along it", FadeIn(ru, tx("0", 28, TEAL, (-5, .5)), tx("255", 28, TEAL, (5, .5))))
            self.cue("zero point zero one five seven", FadeIn(eq(r"S=\frac{4}{255}\approx0.0157", size=44, color=YELLOW, at=(-4, -.7))))
        with self.beat(2):
            self.cue("At mark sixty-four", FadeIn(DashedLine([X0(0), 1.8, 0], [X0(0), .75, 0], color=RED, stroke_width=4), tx("64", 30, RED, (X0(0), .5)), eq(r"Z=64", size=44, color=RED, at=(0, -.7))))
        with self.beat(3):
            self.cue("real value equals scale", FadeIn(eq(r"r=S\,(q-Z)", size=54, at=(4, -.7))))
            self.cue("Take one point zero", FadeIn(Dot([X0(1), 1.8, 0], .13, color=GREEN)))
            self.cue("a hundred and twenty-seven", FadeIn(eq(r"\frac{1.0}{S}+64=127.75", size=42, at=(-4, -2.1))))
            self.cue("a hundred and twenty-eight", FadeIn(eq(r"\to\ 128", size=42, color=GREEN, at=(-1, -2.1)), tx("128", 30, GREEN, (X0(1), .5))))
            self.cue("one point zero zero four", FadeIn(eq(r"\to\ S\,(128-64)=1.004", size=42, color=GREEN, at=(2.8, -2.1))))
            self.cue("Never more than half a mark", FadeIn(tx("inside the ruler: never more than half a mark off", 30, YELLOW, (0, -3.1))))


class S03(F):
    section, heading = 3, "Why the zero has to be exact"

    def construct(self):
        with self.beat(0):
            self.cue("sixty-three point seven five", FadeIn(eq(r"\frac{0-(-1)}{4/255}=63.75\ \to\ 64", size=48, color=YELLOW, at=(0, 2.3))))
        with self.beat(1):
            c = VGroup(*[VGroup(Square(.5, color=BG, stroke_width=2, fill_color=DIM if i in (0, 6) or j in (0, 6) else BLUE, fill_opacity=.6), tx("0", 24, INK) if i in (0, 6) or j in (0, 6) else VGroup()).move_to([-5.2 + .52 * j, .9 - .52 * i, 0]) for i in range(7) for j in range(7)])
            self.cue("it's filled up with zeros", FadeIn(c, tx("edge of an image", 26, DIM, (-3.65, -2.75))))
            self.cue("Always in the same direction", LaggedStart(*[GrowArrow(Arrow([-1 + .3 * k, .6, 0], [-.7 + .3 * k, .6, 0], buff=0, color=RED, stroke_width=5, max_tip_length_to_length_ratio=.45)) for k in range(24)], lag_ratio=.05), FadeIn(tx("same direction: a long way", 28, RED, (2.6, .1))), t=1)
        with self.beat(2):
            rng = np.random.default_rng(3)
            x, sg = 2.6, VGroup()
            for k, s in enumerate(rng.permutation([1, -1] * 11 + [1, 1])):
                sg.add(Line([x, -.6 - .035 * k, 0], [x + .3 * s, -.6 - .035 * k, 0], color=GREEN, stroke_width=4))
                x += .3 * s
            self.cue("largely cancel each other out", LaggedStart(*[Create(l) for l in sg], lag_ratio=.05), FadeIn(tx("random: back and forth", 28, GREEN, (2.6, -1.75))), t=1)
            self.cue("Systematic ones add up", FadeIn(eq(r"\text{random}\sim\sqrt n,\qquad\text{systematic}\sim n", size=42, at=(2.6, -2.4))))
            self.cue("exactly on a mark", FadeIn(tx("put the most frequent value exactly on a mark", 32, YELLOW, (0, -3.35))))


class S04(F):
    section, heading = 4, "The multiplication"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["weights: $S_1$", "inputs: $S_2$", "result: $S_3$"], 2.4, 3, .85, .8, [BLUE, YELLOW, PURPLE], 32)
            self.show(*bs)
        with self.beat(1):
            a = eq(r"{{S_3(q_3-Z_3)}}=\sum_j{{S_1}}(q_1^{(j)}-Z_1)\,{{S_2}}(q_2^{(j)}-Z_2)", size=46, at=(0, .9))
            self.cue("Insert it", FadeIn(a))
            self.cue("pull them out", FadeIn(VGroup(eq(r"S_3(q_3-Z_3)=", size=46), eq(r"S_1S_2", size=46, color=RED), eq(r"\sum_j(q_1^{(j)}-Z_1)(q_2^{(j)}-Z_2)", size=46)).arrange(RIGHT, buff=.12).move_to([0, -.4, 0])))
        with self.beat(2):
            f = VGroup(eq(r"q_3=Z_3+", size=50), eq(r"M", size=50, color=RED), eq(r"\sum_j(q_1^{(j)}-Z_1)(q_2^{(j)}-Z_2)", size=50, color=GREEN)).arrange(RIGHT, buff=.14).move_to([-1.4, -1.8, 0])
            self.cue("there are only whole numbers", FadeIn(f), t=.6)
            self.cue("divided by S three", FadeIn(eq(r"M=\frac{S_1S_2}{S_3}", size=50, color=RED, at=(5, -1.8))))
        with self.beat(3):
            self.cue("One single awkward number", FadeIn(tx("one awkward number per layer", 36, YELLOW, (0, -3.1))))


class S05(F):
    section, heading = 5, "The last decimal number"

    def construct(self):
        with self.beat(0):
            self.cue("zero point zero zero two", FadeIn(eq(r"M=0.002", size=52, color=RED, at=(-5, 2.3))))
        with self.beat(1):
            self.cue("zero point five one two, divided", FadeIn(eq(r"=0.512\cdot2^{-8}", size=52, at=(-1.7, 2.3))))
            B = "0110010100000000"
            b = VGroup(*[VGroup(Square(.42, color=DIM, stroke_width=2, fill_color=YELLOW if c == "1" else BG, fill_opacity=.8), tx(c, 24, BG if c == "1" else DIM)).move_to([-3.4 + .45 * i, 1.1, 0]) for i, c in enumerate(B)])
            self.cue("shift the bits to the right", FadeIn(b), t=.3)
            self.play(b[:8].animate.shift(RIGHT * 3.6), FadeOut(b[8:]), run_time=1)
            self.play(FadeIn(tx("8 places", 28, YELLOW, (4.7, 1.1))), run_time=.2)
        with self.beat(2):
            self.cue("One billion", FadeIn(eq(r"\text{round}(0.512\cdot2^{31})=1{,}099{,}511{,}628", size=46, color=GREEN, at=(0, .1))))
        with self.beat(3):
            self.cue("twelve thousand", FadeIn(eq(r"12{,}345\cdot0.002=24.69", size=46, at=(0, -1.1))))
            self.cue("With shifting", FadeIn(eq(r"(12{,}345\cdot1{,}099{,}511{,}628)\,/\,2^{31+8}=24.69", size=46, color=GREEN, at=(0, -2.1))))
            self.cue("no longer a decimal point", FadeIn(tx("whole-number multiplication and a shift", 34, YELLOW, (0, -3.1))))


class S06(F):
    section, heading = 6, "Three sorts of numbers"

    def construct(self):
        with self.beat(0):
            self.show(box("8 bits", (-5.4, 2.2), 1.6, .8, BLUE, 30), tx("$\\times$", 40, INK, (-4.2, 2.2)), box("8 bits", (-3, 2.2), 1.6, .8, YELLOW, 30))
            self.cue("that doesn't fit into sixteen", FadeIn(box("16 bits", (-4.2, .9), 1.9, .7, DIM, 28), arrow((-4.2, 1.75), (-4.2, 1.3))))
            pot = poly([(-5.8, 0), (-5.6, -1.4), (-2.8, -1.4), (-2.6, 0)], GREEN, 6)
            fl = Polygon([-5.67, -.9, 0], [-5.6, -1.4, 0], [-2.8, -1.4, 0], [-2.73, -.9, 0], stroke_width=0, fill_color=GREEN, fill_opacity=.35)
            self.cue("the big pot", FadeIn(pot, fl, tx("32 bits", 32, INK, (-4.2, -.5)), arrow((-4.2, .5), (-4.2, -.15))))
            self.cue("scaled down with M", FadeIn(box("$\\times M$, shift", (-.9, -.9), 2.2, .8, RED, 30), arrow((-2.6, -.9), (-2.05, -.9)), box("8 bits", (1.6, -.9), 1.6, .8, PURPLE, 30), arrow((.25, -.9), (.75, -.9))))
        with self.beat(1):
            self.cue("And the bias", FadeIn(box("bias: 32 bits", (0, 1.4), 2.6, .8, TEAL, 30)))
        with self.beat(2):
            self.cue("throw it straight in", FadeIn(arrow((-1.35, 1.2), (-2.9, .05), TEAL), eq(r"S_{bias}=S_1S_2,\quad Z_{bias}=0", size=38, color=TEAL, at=(4, 1.4))))
        with self.beat(3):
            p = Plot((-2, 2), (0, 2), 2.8, 1.5, (5, -1.6))
            self.cue("It practically disappears", FadeIn(p), Create(p.line([-2, 0, 2], [0, 0, 2], RED, 5)))
            self.cue("everything negative's", FadeIn(tx("ruler starts at 0: ReLU for free", 32, YELLOW, (0, -3))))


class S07(F):
    section, heading = 7, "Practise under real conditions"

    def construct(self):
        with self.beat(0):
            ln = VGroup(Line([-6.4, 2.2, 0], [-.6, 2.2, 0], color=DIM, stroke_width=3), *[Line([-6.4 + 5.8 * k / 12, 2.1, 0], [-6.4 + 5.8 * k / 12, 2.3, 0], color=DIM, stroke_width=3) for k in range(13)])
            big_ = [Dot([x, 2.55, 0], .08, color=BLUE) for x in (-6.2, -5.3, -4.6, -2.9, -1.6, -.8)]
            sm = [Dot([x, 1.85, 0], .08, color=RED) for x in (-3.56, -3.53, -3.5, -3.47, -3.44)]
            self.show(ln)
            self.cue("a hundred times larger", FadeIn(*big_, *sm, tx("large channel", 26, BLUE, (-5.2, 2.95)), tx("small channel: all on one mark", 26, RED, (-3.5, 1.4))))
        p = Plot((-3, 3), (-3, 3), 4.6, 3.6, (3.6, 1), x="weight", y="rounded")
        xs = np.linspace(-3, 3, 400)
        with self.beat(1):
            bs, ar = flow(["round", "back to decimals", "calculate"], 0, 2, .8, .45, [RED, BLUE, INK], 26, -3.3)
            self.cue("round as you will later", FadeIn(bs, ar))
            self.cue("fake quantisation", FadeIn(tx("fake quantisation", 34, YELLOW, (-3.5, -.95)), eq(r"\hat w=S\,\text{round}(w/S)", size=42, at=(-3.5, -1.7))))
        with self.beat(2):
            st = p.line(xs, np.round(xs), RED, 4)
            self.cue("Rounding's a staircase", FadeIn(p), Create(st))
            self.cue("pretend that the rounding", Create(p.line([-3, 3], [-3, 3], GREEN, 5)), FadeIn(eq(r"\frac{\partial\hat w}{\partial w}:=1", size=46, color=GREEN, at=(3.6, -2))))
            self.cue("straight-through estimator", FadeIn(tx("straight-through estimator", 32, GREEN, (-3.5, -2.5))))
        with self.beat(3):
            self.cue("little harm", FadeIn(tx("the weights move to where rounding does little harm", 32, YELLOW, (0, -3.35))))


class S08(F):
    section, heading = 8, "What comes out"

    def construct(self):
        h = HBars([("decimals", 76.4, DIM, "76.4\\%"), ("integers", 74.9, GREEN, "74.9\\%, 4 times smaller")], (-2.6, 2.1), 3.6, .45, .7, 76.4, 30)
        with self.beat(0):
            self.cue("from seventy-six point four", *h.grow(0), FadeIn(tx("ResNet-50", 28, DIM, (3.6, 2.4))))
            self.cue("seventy-four point nine", *h.grow(1))
        def pl(at, d, t):
            p = Plot((0, 100), (30, 75), 4.2, 2.1, at, x="ms per image (sketch)", y="accuracy")
            f = lambda x: 72 - 38 * np.exp(-x / 26)
            xs = np.linspace(6, 98, 60)
            return p, p.line(xs, f(xs * d) if d > 1 else f(xs), GREEN, 5), p.line(xs, f(xs), DIM, 5), tx(t, 26, INK, (at[0] + .8, at[1] - .55))
        with self.beat(1):
            p, a, b, t = pl((-3.8, -.7), 2.0, "small cores")
            self.cue("what do I get in the same time", FadeIn(p, t), Create(b), Create(a))
            self.cue("thirty-three milliseconds", FadeIn(p.vline(33, YELLOW), tx("33 ms", 26, YELLOW, (-4.5, .6))))
            self.cue("ten points better", FadeIn(tx("whole numbers: about 10 points better", 28, GREEN, (-3.8, -2.75))))
        with self.beat(2):
            self.cue("the time's cut by up to half", FadeIn(tx("object detection: up to half the time", 28, BLUE, (3.8, .85))))
        with self.beat(3):
            p, a, b, t = pl((3.8, -.9), 1.25, "other phone")
            self.cue("Its decimal unit is better", FadeIn(p, t, a, b))
            self.cue("it depends on the chip", FadeIn(tx("it depends on the chip", 38, YELLOW, (0, -3.4))))


class S09(F):
    section, heading = 9, "For your robot"

    def construct(self):
        with self.beat(0):
            d = VGroup(Circle(radius=1, color=INK, stroke_width=5), *[Line([.88 * np.cos(a), .88 * np.sin(a), 0], [np.cos(a), np.sin(a), 0], color=TEAL, stroke_width=1.5) for a in np.linspace(0, TAU, 256, endpoint=False)], Line(ORIGIN, [.6, .5, 0], color=YELLOW, stroke_width=6)).move_to([-5, 1.6, 0])
            self.show(d)
            self.cue("a third of a newton metre", FadeIn(eq(r"\frac{80\ \text{Nm}}{255}\approx0.31\ \text{Nm per step}", size=44, color=YELLOW, at=(-.4, 1.6))))
        with self.beat(1):
            self.cue("leave the last layer", FadeIn(*[box("8", (3.6 + .8 * i, 2.1), .65, .8, TEAL, 30) for i in range(3)], box("16", (6.1, 2.1), .75, .8, GREEN, 30), tx("last layer: more bits", 28, GREEN, (4.8, 1.2))))
        with self.beat(2):
            ground = Line([-6.4, -1.9, 0], [6.4, -1.9, 0], color=DIM, stroke_width=3)
            r = VGroup(Circle(radius=.3, color=INK, stroke_width=5).move_to([-4.6, -1.6, 0]), Line([-4.6, -1.6, 0], [-4.5, -.1, 0], color=BLUE, stroke_width=10))
            self.cue("check the closed loop", FadeIn(ground, r))
            self.cue("can turn into a drift", r.animate.shift(RIGHT * 7), Create(DashedLine([-4.6, -2.2, 0], [2.4, -2.2, 0], color=RED, stroke_width=4)), FadeIn(tx("drift", 30, RED, (3.2, -2.25))), t=1.8)
        with self.beat(3):
            self.cue("no decimal point was left", FadeIn(eq(r"q_3=Z_3+\big(M_0\cdot\textstyle\sum_j(q_1^{(j)}-Z_1)(q_2^{(j)}-Z_2)\big)\gg(31+n)", size=42, color=GREEN, at=(0, -3))))
