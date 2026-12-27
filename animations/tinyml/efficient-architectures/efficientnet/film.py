"""EfficientNet: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/efficientnet.md
Build:   python tools/build_film.py efficientnet -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "efficientnet"
    domain = "tinyml"


C3 = (BLUE, PURPLE, YELLOW)
LG = lambda ops: np.log10(ops / .3)   # log axis that starts at 0.3 billion operations


def slider(x, name, c, y0=-.2, y1=2.0, v=0.0):
    ln = Line([x, y0, 0], [x, y1, 0], color=DIM, stroke_width=6)
    k = Dot([x, y0 + v * (y1 - y0), 0], .17, color=c)
    g = VGroup(ln, k, tx(name, 30, c, (x, y1 + .4)))
    g.knob = k
    return g


class S01(F):
    section, heading = 1, "A present"

    def construct(self):
        with self.beat(0):
            self.cue("twice as much computing", FadeIn(box("your network", (-1.8, 2.6), 3, .9, TEAL, 32), tx("+ twice the computing power", 32, GREEN, (2.6, 2.6))))
        S = [slider(-5.4 + 1.9 * i, n, c, -.6, 1.2) for i, (n, c) in enumerate(zip(("depth", "width", "resolution"), C3))]
        with self.beat(1):
            for s, ph in zip(S, ("Put more layers", "make each layer wider", "larger pictures")):
                self.cue(ph, FadeIn(s), t=.3)
                self.play(s.knob.animate.shift(UP * 1.4), run_time=.5)
        with self.beat(2):
            p = Plot((0, 5), (0, 1.1), 5, 2.4, (3.8, .4), x="computing (sketch)", y="accuracy")
            self.cue("at first it helps", FadeIn(p), *[Create(p.fn(lambda x, a=a: a * (1 - np.exp(-1.3 * x)), c, 6)) for a, c in zip((.95, .85, .9), C3)], t=1.2)
        with self.beat(3):
            self.cue("Is there a rule", FadeIn(tx("is there a rule for how to divide it up?", 40, YELLOW, (0, -2.3))))


class S02(F):
    section, heading = 2, "Each one alone gets tired"

    def construct(self):
        with self.beat(0):
            h = HBars([("small network", 77.3 - 74, DIM, "77.3\\%"), ("4 times as deep", 5, BLUE, "79.0\\%"), ("2 times as wide", 4.9, PURPLE, "78.9\\%"), ("2 times the resolution", 5.1, YELLOW, "79.1\\%")], (-2, 1.8), 4, .4, .62, 5.5, 28)
            self.cue("seventy-seven percent", *h.grow(0), FadeIn(tx("(bars start at 74\\%)", 22, DIM, (3.6, 2.7))))
        with self.beat(1):
            for i, ph in enumerate(("Four times as deep", "Twice as wide", "Twice the resolution")):
                self.cue(ph, *h.grow(i + 1), t=.5)
            self.cue("four and a half times", FadeIn(tx("each time: about 4.5 times the computing", 28, DIM, (0, .3))))
        with self.beat(2):
            def dog(x, fov):
                return VGroup(Rectangle(width=2.6, height=2.1, color=INK, stroke_width=3, fill_color="#0b0f14", fill_opacity=1), Polygon([-.9, -.7, 0], [-.75, .75, 0], [-.35, .85, 0], [.1, -.1, 0], color="#a16207", fill_color="#a16207", fill_opacity=.9),
                              Circle(radius=.62, color="#a16207", fill_color="#7c4a03", fill_opacity=1).move_to([.4, -.35, 0]), Dot([.55, -.2, 0], .07, color=INK), Dot([.95, -.45, 0], .1, color=BG), Square(fov, color=RED if fov < 1 else GREEN, stroke_width=5).move_to([-.5, .1, 0])).shift([x, -1.3, 0])
            a = dog(-4, .55)
            self.cue("across the same ear", FadeIn(a))
            self.cue("standing too close", FadeIn(tx("more pixels, same depth:\\\\sees only fur", 28, RED, (-1, -1.3))))
        with self.beat(3):
            pass
        with self.beat(4):
            self.cue("More pixels need more layers", FadeIn(dog(2.6, 1.75), tx("deeper too:\\\\the whole ear", 28, GREEN, (5.4, -1.3))))
            self.cue("And more channels", FadeIn(tx("the three sliders aren't independent", 34, YELLOW, (0, -3.1))))


class S03(F):
    section, heading = 3, "What does each slider cost?"

    def construct(self):
        with self.beat(0):
            pass
        S = (("depth", "d", "Twice as many layers", 2), ("width", "w^2", "Twice as many channels", 4), ("resolution", "r^2", "Twice the edge length", 4))
        for i, (n, e, ph, k) in enumerate(S):
            x = -4.6 + 4.6 * i
            with self.beat(i + 1):
                self.cue(ph, FadeIn(tx(n + " $\\times2$", 34, C3[i], (x, 2.6)), VGroup(*[Square(.5, color=BG, stroke_width=2, fill_color=C3[i], fill_opacity=.8) for _ in range(k)]).arrange_in_grid(cols=2 if k == 4 else 1, buff=.04).move_to([x, 1.5, 0])))
                self.cue("The price is" if i < 2 else "Price:", FadeIn(eq(e, size=60, color=C3[i], at=(x, .2))))
        with self.beat(4):
            self.cue("the total bill", FadeIn(eq(r"\text{FLOPs}\propto d\cdot w^2\cdot r^2", size=50, at=(0, -.9))))
            self.cue("equals two", FadeIn(eq(r"\alpha\,\beta^2\gamma^2=2", size=50, color=YELLOW, at=(0, -1.8))))
        with self.beat(5):
            self.cue("Maximise the accuracy", FadeIn(eq(r"\max_{\alpha,\beta,\gamma}\ \text{accuracy}\quad\text{on this surface},\quad\alpha,\beta,\gamma\ge1", size=42, color=GREEN, at=(0, -2.9))))


class S04(F):
    section, heading = 4, "The rule"

    def construct(self):
        with self.beat(0):
            self.cue("small grid search", FadeIn(grid(5, 5, .22, (5.4, 2.2), DIM, DIM, .3), tx("small grid search", 26, DIM, (5.4, 1.3))))
        with self.beat(1):
            for i, (e, ph) in enumerate(((r"\alpha=1.2", "depth times one"), (r"\beta=1.1", "Width times one"), (r"\gamma=1.15", "Resolution times one"))):
                self.cue(ph, FadeIn(eq(e, size=50, color=C3[i], at=(-5 + 3.1 * i, 2.5))), t=.4)
            self.cue("Check it", FadeIn(eq(r"1.2\cdot1.1^2\cdot1.15^2\approx1.92", size=44, at=(-1.9, 1.5))))
        ph_ = ValueTracker(0)
        with self.beat(2):
            f = lambda k: always_redraw(lambda: Line([-4.6 + 2 * k, -2, 0], [-4.6 + 2 * k, -2 + .7 * (1.2, 1.1, 1.15)[k] ** ph_.get_value(), 0], color=C3[k], stroke_width=40))
            self.cue("a single number, phi", FadeIn(f(0), f(1), f(2), *[tx(n, 28, C3[k], (-4.6 + 2 * k, -2.35)) for k, n in enumerate(("depth", "width", "resolution"))]))
            ln = Line([2.6, -1.2, 0], [6, -1.2, 0], color=DIM, stroke_width=6)
            kn = always_redraw(lambda: Dot([2.6 + 3.4 * ph_.get_value() / 7, -1.2, 0], .17, color=YELLOW))
            nu = always_redraw(lambda: eq(r"\varphi=%.0f" % ph_.get_value(), size=40, color=YELLOW, at=(4.3, -1.75)))
            self.play(FadeIn(ln, kn, nu), run_time=.3)
            self.cue("Phi equals three", ph_.animate.set_value(3), t=1)
        with self.beat(3):
            self.cue("A single slider", ph_.animate.set_value(7), t=1.6)
            self.cue("compound scaling", FadeIn(tx("compound scaling", 36, YELLOW, (4.3, .6))))
        with self.beat(4):
            self.cue("a rule of thumb", FadeIn(tx("not proven: a rule of thumb that works", 34, RED, (0, -3.2))))


class S05(F):
    section, heading = 5, "Does it bring anything?"

    def construct(self):
        b = VBars([("depth", 5, BLUE, "79.0"), ("width", 4.9, PURPLE, "78.9"), ("resolution", 5.1, YELLOW, "79.1"), ("all three", 7.1, GREEN, "81.1")], (-3.4, 1.1), .9, 2.3, 1.55, 7.1, 28)
        with self.beat(0):
            self.show(b.base, tx("same budget, 1.8 billion operations (bars start at 74\\%)", 24, DIM, (-2.6, 2.95)), t=.4)
        with self.beat(1):
            self.cue("Only one slider", *b.grow(0), *b.grow(1), *b.grow(2))
            self.cue("eighty-one point one", *b.grow(3))
        with self.beat(2):
            def look(x, y, spots, n):
                g = VGroup(photo((x, y), 2.3, 1.5, [cup((-.3, 0), 1), bottle((.6, .05), .8)]))
                g.add(*[Circle(radius=r, stroke_width=0, fill_color=RED, fill_opacity=.35).move_to([x + a, y + c, 0]) for a, c, r in spots])
                return g.add(tx(n, 26, at=(x, y - 1.05)))
            self.cue("miss object details", FadeIn(look(2.6, 1.6, ((.95, .5, .3), (-.9, -.4, .25)), "one slider")))
            self.cue("covers the relevant", FadeIn(look(5.5, 1.6, ((-.3, 0, .45), (.6, .05, .45)), "all three"), tx("(illustration)", 22, DIM, (4.1, .1))))
        with self.beat(3):
            R = [["", "one slider", "balanced"], ["MobileNet", "74.2\\%", ("75.6\\%", GREEN)], ["ResNet", "78.1\\%", ("78.8\\%", GREEN)]]
            t = table(R, (0, -1.8), [2.6, 2.8, 2.6], .65, 34)
            self.cue("MobileNet, wider", FadeIn(t[0], t[1]))
            self.cue("ResNet, deeper", FadeIn(t[2]))
            self.cue("always there", FadeIn(tx("the gain isn't the same everywhere, but it's always there", 32, YELLOW, (0, -3.2))))


class S06(F):
    section, heading = 6, "A good beginning"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("builds many small networks", FadeIn(*[VGroup(*[Square(.32, color=BG, stroke_width=2, fill_color=(TEAL, BLUE, PURPLE)[(i + j) % 3], fill_opacity=.85).move_to([-5.6 + .36 * j, 2.75 - .5 * i, 0]) for j in range(3 + i % 3)]) for i in range(3)]))
            self.cue("The score has two parts", FadeIn(eq(r"R(m)=\text{ACC}(m)\cdot\Big[\frac{\text{FLOPS}(m)}{T}\Big]^{-0.07}", size=44, color=YELLOW, at=(3, 2.1))))
            self.cue("twice the desired operations", FadeIn(eq(r"2^{-0.07}\approx0.953", size=44, at=(3, .9)), tx("$T=400$ million", 26, DIM, (-4.6, .9))))
        with self.beat(2):
            bs, ar = flow(["policy", "network", "score"], -.4, 2.1, .9, .9, [PURPLE, TEAL, YELLOW], 30, -2.4)
            self.cue("reinforcement learning", FadeIn(bs, ar))
            self.cue("Log probability", FadeIn(eq(r"\nabla\log\pi\cdot A", size=44, color=PURPLE, at=(4.4, -.4))))
        with self.beat(3):
            p = Plot((0, 2.4), (74, 86), 6.4, 1.9, (0, -2.3), yt=(77.1, 84.3))
            B = ((.39, 77.1), (.7, 79.1), (1, 80.1), (1.8, 81.6), (4.2, 82.9), (9.9, 83.6), (19, 84), (37, 84.3))
            self.cue("B zero", FadeIn(p, p.dot(LG(.39), 77.1, TEAL), tx("B0", 26, TEAL, p.p(LG(.39) + .05, 75.4)[:2])))
            self.cue("up with phi", LaggedStart(*[FadeIn(p.dot(LG(x), y, TEAL)) for x, y in B[1:]], lag_ratio=.2), FadeIn(tx("B7", 26, TEAL, p.p(2.25, 84.6)[:2])), t=1.3)


class S07(F):
    section, heading = 7, "The price at the top"

    def construct(self):
        h = HBars([("B7", 66, GREEN, "66 million"), ("best before", 557, DIM, "557 million")], (-2, 2.4), 5, .42, .65, 557, 30)
        with self.beat(0):
            self.cue("sixty-six million", *h.grow(0))
            self.cue("five hundred and fifty-seven", *h.grow(1))
            self.cue("Eight point four", FadeIn(tx("8.4 times smaller, 84.3\\%", 28, GREEN, (4.6, 2.7))))
        with self.beat(1):
            p = Plot((0, 2.2), (76, 85.5), 6.6, 2.7, (-2.7, -.7), xt=[(LG(v), s) for v, s in ((.39, "0.39"), (1.8, "1.8"), (9.9, "9.9"), (37, "37"))], yt=(77.1, 84.3), x="billion operations (log)")
            B = ((.39, 77.1), (.7, 79.1), (1, 80.1), (1.8, 81.6), (4.2, 82.9), (9.9, 83.6), (19, 84), (37, 84.3))
            self.cue("look at the ladder", FadeIn(p), *[FadeIn(p.dot(LG(x), y, TEAL)) for x, y in B], Create(p.line([LG(b[0]) for b in B], [b[1] for b in B], TEAL, 4)), t=1.2)
            self.cue("six and a half doublings", FadeIn(eq(r"\log_2\tfrac{37}{0.39}\approx6.6", size=42, at=(4.2, .6)), tx("7.2 points: about 1 per doubling", 28, YELLOW, (4.2, -.2))))
            self.cue("zero point three", FadeIn(tx("at the top: 0.3", 28, RED, (4.2, -.8))))
        with self.beat(2):
            self.cue("Only later", FadeIn(tx("it gets tired too, only later", 28, DIM, (4.2, -1.4))))
        with self.beat(3):
            self.cue("isn't the time", FadeIn(tx("the number of calculations isn't the time", 38, YELLOW, (0, -3.2))))


class S08(F):
    section, heading = 8, "The ladder downwards"

    def construct(self):
        with self.beat(0):
            self.cue("We want down", GrowArrow(Arrow([-6.4, 2.7, 0], [-6.4, .5, 0], buff=0, color=YELLOW, stroke_width=8)), FadeIn(tx("$\\varphi=-1,-2$?", 34, YELLOW, (-4.8, 2.4))))
        with self.beat(1):
            pass
        with self.beat(2):
            a = VGroup(box("", (-2, .9), 3.4, 2, BLUE), tx("data centre", 30, BLUE, (-2, 1.55)), eq(r"d\,w^2r^2", size=46, at=(-2, .6)))
            self.cue("the price list changes", FadeIn(a))
            b = VGroup(box("", (3.6, .9), 5.2, 3, TEAL), tx("microcontroller", 30, TEAL, (3.6, 2.05)))
            self.cue("On a microcontroller", FadeIn(b))
            for i, (n, e, c, ph) in enumerate((("RAM", "w\\,r^2", RED, "but the RAM"), ("flash", "d\\,w^2", INK, "On the width once"), ("time", "d\\,w^2r^2", INK, "On the width once"))):
                self.cue(ph, FadeIn(tx(n, 32, c, (2.3, 1.35 - .65 * i)), eq(e, size=42, color=c, at=(4.6, 1.35 - .65 * i))), t=.4)
            self.cue("So depth is free", FadeIn(tx("no $d$ in the RAM: depth is free there", 34, GREEN, (0, -1.2))))
            self.cue("more layers, smaller pictures", FadeIn(tx("more layers, smaller pictures", 34, YELLOW, (0, -1.8))))
        with self.beat(3):
            self.cue("one point three repeats", FadeIn(tx("1.3 repeats of a layer don't exist", 28, DIM, (0, -2.4))))
        with self.beat(4):
            self.cue("take the method with you", FadeIn(tx("take the method with you, not the numbers", 38, INK, (0, -3.2))))


class S09(F):
    section, heading = 9, "The thought behind it"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            for i, (n, ph) in enumerate((("write down the price of each slider", "Write down the price"), ("find the best point on the surface", "Look for the best point"), ("check whether the ratio still holds", "check whether the ratio"))):
                self.cue(ph, FadeIn(tx(str(i + 1), 40, YELLOW, (-5.6, 2.3 - .8 * i)), tx(n, 34).move_to([-5.1, 2.3 - .8 * i, 0], aligned_edge=LEFT)), t=.4)
        with self.beat(2):
            p = Plot((0, 4), (0, 4), 3.2, 2.6, (4.2, 1), x="parameters", y="text")
            self.cue("with language models", FadeIn(p), Create(p.fn(lambda x: 1.6 / x, DIM, 4, .42, 3.9)))
            d = p.dot(3.5, 1.6 / 3.5, RED, .13)
            self.cue("mostly pulled one slider", FadeIn(d))
            self.cue("both, together", MoveAlongPath(d, p.fn(lambda x: 1.6 / x, DIM, 4, 3.5, 1.26, 40)), FadeIn(tx("same cost along the curve (sketch)", 24, DIM, (4.2, -1.25))), t=1)
        with self.beat(3):
            self.cue("When something gets tired", FadeIn(tx("when something gets tired, don't pull harder:", 36, at=(0, -2.2))))
            self.cue("which other slider", FadeIn(tx("look at which other slider is standing still", 36, YELLOW, (0, -2.9))))
