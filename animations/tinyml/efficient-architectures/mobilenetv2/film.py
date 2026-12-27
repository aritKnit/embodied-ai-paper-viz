"""MobileNetV2: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/mobilenetv2.md
Build:   python tools/build_film.py mobilenetv2 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mobilenetv2"
    domain = "tinyml"


def spiral(n=160):
    t = np.linspace(.3, 3.4 * PI, n)
    return np.stack([t * np.cos(t), t * np.sin(t)], 1) / (3.4 * PI)


def rescue(n, seed):
    """The paper's toy test: random matrix, ReLU, then the best linear way back. Returns the restored points."""
    X = spiral()
    A = np.random.default_rng(seed).normal(size=(n, 2))
    Y = np.maximum(X @ A.T, 0)
    return Y @ np.linalg.lstsq(Y, X, rcond=None)[0]


def pts(P, at, s=1.0, r=.028):
    n = len(P)
    return VGroup(*[Dot([at[0] + s * x, at[1] + s * y, 0], r, color=interpolate_color(ManimColor(TEAL), ManimColor(YELLOW), i / n)) for i, (x, y) in enumerate(np.clip(P, -1.3, 1.3))])


def ribbon(x, hs, at_y, c, step=.9):
    """Tapering ribbon through the given heights."""
    up = [[x + i * step, at_y + h / 2, 0] for i, h in enumerate(hs)]
    dn = [[x + i * step, at_y - h / 2, 0] for i, h in enumerate(hs)][::-1]
    return Polygon(*up, *dn, color=c, stroke_width=3, fill_color=c, fill_opacity=.4)


class S01(F):
    section, heading = 1, "The slider that goes wrong"

    def construct(self):
        p = Plot((.2, 1.05), (46, 74), 5.4, 3.4, (-3.5, .9), xt=((.25, "1/4"), (.5, "1/2"), (.75, "3/4"), 1), yt=(50.6, 63.7, 70.6), x="width of MobileNet", y="accuracy, \\%")
        X, Y = [1, .75, .5, .25], [70.6, 68.4, 63.7, 50.6]
        with self.beat(0):
            self.show(p)
            self.cue("For a while", Create(p.line(X[:3], Y[:3], TEAL, 6)), *[FadeIn(p.dot(x, y, TEAL)) for x, y in zip(X[:3], Y[:3])])
            self.cue("suddenly breaks away", Create(p.line(X[2:], Y[2:], RED, 6)), FadeIn(p.dot(.25, 50.6, RED, .14)))
        with self.beat(1):
            pass
        with self.beat(2):
            q = Plot((-2, 2), (-.3, 2), 3.2, 1.8, (3.6, 1.8))
            self.cue("The ReLU", FadeIn(q), Create(q.line([-2, 0, 2], [0, 0, 2], YELLOW, 7)), FadeIn(tx("the suspect: ReLU", 32, YELLOW, (3.6, 3))))
        with self.beat(3):
            rng = np.random.default_rng(2)
            w = heat(rng.choice([0, 1], (4, 16), p=(.45, .55)) * rng.uniform(.4, 1, (4, 16)), .26, (3.6, -.4), TEAL, vmax=1)
            self.cue("With five hundred channels", FadeIn(w, tx("many channels: something always survives", 28, TEAL, (3.6, -1.25))))
            v = heat([[.8, 0, 0, .6]], .5, (3.6, -2), RED, vmax=1)
            self.cue("with four channels", FadeIn(v, tx("four: a zero may be the only copy", 28, RED, (3.6, -2.7))))


class S02(F):
    section, heading = 2, "A spiral in a crowd"

    def construct(self):
        with self.beat(0):
            self.cue("Draw a spiral", FadeIn(pts(spiral(), (-5.4, 1.2), 1.2), tx("2 numbers per point", 28, at=(-5.4, -.35))))
        with self.beat(1):
            self.cue("Multiply by a random matrix", FadeIn(eq(r"y=\text{ReLU}(Tx),\quad T\in\mathbb R^{n\times2}", size=42, color=YELLOW, at=(0, 2.9))))
        N = ((2, 8, "25\\%"), (3, 5, "50\\%"), (15, 1, "99.7\\%"), (30, 1, "99.8\\%"))
        with self.beat(2):
            for i, ((n, s, q), ph) in enumerate(zip(N, ("With n equal to two", "With three", "With fifteen", "it's all still there"))):
                x = -2.4 + 2.75 * i
                self.cue(ph, FadeIn(pts(rescue(n, s), (x, 1.2), 1.1), tx(f"$n={n}$", 32, at=(x, -.35))), t=.5)
        with self.beat(3):
            self.cue("at least two channels", FadeIn(tx("at least 2 channels alive:", 28, GREEN, (-5.2, -1.1))))
            for i, ph in enumerate(("for a quarter of the points", "With three, for half", "ninety-nine point seven", "ninety-nine point seven")):
                self.cue(ph, FadeIn(tx(N[i][2], 38, RED if i < 2 else GREEN, (-2.4 + 2.75 * i, -1.1))), t=.3)
            self.play(FadeIn(eq(r"P=1-\frac{1+n}{2^n}", size=40, at=(-2.6, -2.2)), tx("(shares: our simulation; formula: independent signs)", 24, DIM, (2.8, -2.2))), run_time=.4)
        with self.beat(4):
            self.cue("dangerous where the data", FadeIn(tx("dangerous where data is squeezed, harmless where it has room", 34, YELLOW, (0, -3.2))))


class S03(F):
    section, heading = 3, "Information is thin"

    def construct(self):
        with self.beat(0):
            pass
        ax = VGroup(*[Line([-3.8, .4, 0], [-3.8 + 2.7 * np.cos(a), .4 + 2.3 * np.sin(a), 0], color=FAINT, stroke_width=2) for a in np.linspace(0, TAU, 40, endpoint=False)])
        sheet = VGroup()
        for i in range(9):
            for d in (0, 1):
                P = []
                for t in np.linspace(-1, 1, 20):
                    a, b = (t, i / 4 - 1) if d else (i / 4 - 1, t)
                    P.append((-3.8 + 1.7 * a + .5 * b, .4 + .9 * b + .35 * np.sin(3 * a)))
                sheet.add(curve(P, TEAL, 3))
        with self.beat(1):
            self.cue("five hundred channels", FadeIn(ax, tx("500 channels", 28, DIM, (-3.8, -2.3))))
            self.cue("on a thin surface", Create(sheet), t=1.2)
            self.cue("manifold", FadeIn(tx("a manifold", 34, TEAL, (-3.8, 2.95))))
        with self.beat(2):
            self.cue("into a few channels", GrowArrow(Arrow([-.8, .4, 0], [.8, .4, 0], buff=0, color=DIM)), FadeIn(ribbon(1.2, [1.8, .5, .5, .5, .5], .4, TEAL), tx("24 channels", 30, TEAL, (3.6, 1.1))))
            self.cue("no ReLU is allowed", FadeIn(tx("ReLU", 36, RED, (3.6, -.5))), Create(cross((3.6, -.5), RED, 1.6)))
        with self.beat(3):
            self.cue("called a linear bottleneck", FadeIn(tx("linear bottleneck", 40, YELLOW, (3.6, -1.5))))
        with self.beat(4):
            self.cue("A ReLU at the thin place", FadeIn(tx("tested: a ReLU at the thin place costs measurable accuracy", 32, at=(0, -3.1))))


class S04(F):
    section, heading = 4, "Pack, unpack, work, pack"

    def construct(self):
        R = lambda x0, x1, h0, h1, c: Polygon([x0, .9 + h0 / 2, 0], [x1, .9 + h1 / 2, 0], [x1, .9 - h1 / 2, 0], [x0, .9 - h0 / 2, 0], color=c, stroke_width=3, fill_color=c, fill_opacity=.4)
        thin, wide = .45, 2.7
        with self.beat(0):
            self.show(R(-6.4, -4.8, thin, thin, TEAL), tx("24", 34, TEAL, (-5.6, .35)), t=.5)
            self.cue("unpack for the work", FadeIn(tx("store thin, work wide", 36, YELLOW, (0, 2.95))))
        with self.beat(1):
            self.cue("from twenty-four channels", FadeIn(R(-4.8, -2.4, thin, wide, PURPLE), tx("$1\\times1$", 30, at=(-3.6, .9))))
            self.cue("Six times as wide", FadeIn(R(-2.4, .2, wide, wide, BLUE), tx("144", 34, BLUE, (-1.1, -.75))))
            self.cue("Then a ReLU", FadeIn(tx("ReLU", 28, YELLOW, (-2.4, -1.4))))
            self.cue("Second, the depthwise", FadeIn(filt((.75, .9), 3, .1, .25, YELLOW), R(1.35, 2.8, wide, wide, BLUE), tx("$3\\times3$ depthwise", 28, YELLOW, (.75, -.78))))
            self.cue("Another ReLU", FadeIn(tx("ReLU", 28, YELLOW, (1.4, -1.4))))
            self.cue("Third, one-by-one", FadeIn(R(2.8, 4.9, wide, thin, PURPLE), tx("$1\\times1$", 30, at=(3.8, .9)), R(4.9, 6.4, thin, thin, TEAL), tx("24", 34, TEAL, (5.7, .35))))
            self.cue("And no ReLU", FadeIn(tx("ReLU", 28, RED, (4.9, -1.4))), Create(cross((4.9, -1.4), RED, 1.3)))
        with self.beat(2):
            self.cue("depthwise costs practically", FadeIn(tx("filtering 144 channels is affordable, because depthwise is cheap", 30, at=(0, -2.2))))
        with self.beat(3):
            self.cue("a zip file", FadeIn(tx("like a zip file: stored compressed, unpacked to work on it", 34, YELLOW, (0, -3.1))))


class S05(F):
    section, heading = 5, "The shortcut, upside down"

    def construct(self):
        def blk(x, y, hs, c, n, wd):
            g = ribbon(x, hs, y, c, 1.05)
            a = ArcBetweenPoints([x + .1, y + hs[0] / 2 + .1, 0], [x + 4.1, y + hs[-1] / 2 + .1, 0], angle=-1.5, color=YELLOW, stroke_width=wd)
            return VGroup(g, a, tx(n, 32, c, (x + 2.1, y - 1.35)))
        with self.beat(0):
            self.cue("In ResNet, it links", FadeIn(blk(-6.2, .9, [1.8, 1.8, .4, 1.8, 1.8], BLUE, "ResNet: wide, narrow, wide", 26)))
        with self.beat(1):
            self.cue("The shortcut links the thin", FadeIn(blk(1.4, .9, [.4, .4, 1.8, .4, .4], TEAL, "MobileNetV2: narrow, wide, narrow", 6)))
            self.cue("inverted residual", FadeIn(tx("inverted residual", 38, YELLOW, (0, 3))))
        with self.beat(2):
            self.cue("only a workbench", FadeIn(tx("you don't carry the workbench from room to room", 32, at=(0, -1.4))))
        with self.beat(3):
            h = HBars([("carry the wide end", 6, BLUE, "6"), ("carry the thin end", 1, TEAL, "1")], (0, -2.3), 5, .38, .58, 6, 28)
            self.cue("it takes six times less", *h.grow(0), *h.grow(1))
            self.cue("the more accurate version", FadeIn(tx("6 times less memory, and more accurate", 32, GREEN, (0, -3.3))))


class S06(F):
    section, heading = 6, "What does it cost?"

    def construct(self):
        with self.beat(0):
            self.cue("Let's calculate one block", FadeIn(tx("$56\\times56$, 24 channels in and out, expansion 6", 32, DIM, (0, 2.8))))
        with self.beat(1):
            self.cue("The cost has three parts", FadeIn(eq(r"h\,w\,t\,d'\,", r"(d'+k^2+d'')", r"=56^2\cdot144\cdot(24+9+24)\approx25.7\text{M}", size=42, at=(0, 2))))
            b = VBars([("unpack", 24, PURPLE, "24"), ("look", 9, YELLOW, "9"), ("pack", 24, PURPLE, "24")], (-4.2, 0), .8, 1.7, 1.4, 24, 26)
            self.cue("twenty-four plus nine", *b.grow(0), *b.grow(1), *b.grow(2), FadeIn(b.base))
        with self.beat(2):
            self.cue("a hundred and twenty-eight channels", FadeIn(tx("first MobileNet at this size:\\\\$128+9$, times 128 channels", 30, DIM, (2.6, .2))))
        with self.beat(3):
            R = [["", "accuracy", "operations", "parameters", "phone"], ["V1", "70.6\\%", "575M", "4.2M", "113 ms"], ["V2", ("72.0\\%", GREEN), ("300M", GREEN), ("3.4M", GREEN), ("75 ms", GREEN)]]
            t = table(R, (0, -2.2), [1.4, 2.4, 2.6, 2.6, 2.2], .65, 32)
            self.cue("The entire network", FadeIn(t[0], t[2][0], t[2][2], t[2][3]))
            self.cue("The first one had", FadeIn(t[1]))
            self.cue("seventy-two instead", FadeIn(t[2][1]))
            self.cue("On a phone", FadeIn(t[2][4]))


class S07(F):
    section, heading = 7, "The memory, for once"

    def construct(self):
        u = 9 / 882
        with self.beat(0):
            self.cue("How much RAM", FadeIn(tx("how much RAM at the same time?", 36, YELLOW, (0, 2.8))))
        with self.beat(1):
            a, b = [Rectangle(width=441 * u, height=.7, color=BG, stroke_width=3, fill_color=RED, fill_opacity=.85).move_to([x, 1.7, 0], aligned_edge=LEFT) for x in (-6, -6 + 441 * u)]
            self.cue("Four hundred and forty-one", FadeIn(a, tx("wide in: 441 KB", 28, BG, a.get_center()[:2])))
            self.cue("once as the output", FadeIn(b, tx("wide out: 441 KB", 28, BG, b.get_center()[:2]), tx("882 KB", 36, RED, (4.4, 1.7))))
        with self.beat(2):
            self.cue("each channel for itself", FadeIn(tx("depthwise: each channel for itself", 32, at=(0, .8))))
            L = Rectangle(width=.4, height=1.5, stroke_width=0, fill_color=TEAL, fill_opacity=.8).move_to([-5.2, -.6, 0])
            O = Rectangle(width=.4, height=1.5, color=TEAL, stroke_width=3).move_to([1.6, -.6, 0])
            ghost = Rectangle(width=2.4, height=1.7, color=FAINT, stroke_width=3).move_to([-1.8, -.6, 0])
            self.show(L, O, ghost, tx("thin in", 26, TEAL, (-5.2, -1.6)), tx("thin out", 26, TEAL, (1.6, -1.6)), tx("workbench", 26, YELLOW, (-1.8, -1.7)), t=.4)
            self.until("Unpack only a few")
            for i in range(4):
                s = Rectangle(width=.5, height=1.5, stroke_width=0, fill_color=YELLOW, fill_opacity=.8).move_to([-2.6 + .54 * i, -.6, 0])
                f = Rectangle(width=.4, height=1.5 / 4 * (i + 1), stroke_width=0, fill_color=TEAL, fill_opacity=.8 / (i + 1)).move_to(O.get_bottom(), aligned_edge=DOWN)
                self.play(FadeIn(s, shift=RIGHT * .3), run_time=.35)
                self.play(FadeOut(s, shift=RIGHT * .5), FadeIn(f), run_time=.35)
        with self.beat(3):
            c = Rectangle(width=147 * u, height=.6, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([-6, -2.4, 0], aligned_edge=LEFT)
            d = Rectangle(width=35 * u, height=.6, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).next_to(c, RIGHT, buff=.03)
            self.cue("seventy-three kilobytes each", FadeIn(c, tx("$2\\times73.5$ KB", 24, BG, c.get_center()[:2])))
            self.cue("Plus a small workbench", FadeIn(d, tx("+ bench (size: sketch)", 26, YELLOW, (-2.2, -2.4))))
        with self.beat(4):
            self.cue("determined by the bottlenecks", FadeIn(tx("the bottlenecks decide, not the expansion, if your software plays along", 32, YELLOW, (0, -3.2))))


class S08(F):
    section, heading = 8, "The block that's everywhere"

    def construct(self):
        br = lambda x, y, s=1.0, c=TEAL: ribbon(x - .45 * s, [.2 * s, .7 * s, .7 * s, .2 * s], y, c, .3 * s)
        with self.beat(0):
            self.show(VGroup(*[br(-5.4 + 1.2 * i, 2.3, 1.1) for i in range(10)]), tx("expansion 6 in all the main experiments", 28, DIM, (0, 1.5)), t=.8)
        with self.beat(1):
            for i, (n, ph, c) in enumerate((("EfficientNet", "The next paper", BLUE), ("MCUNet", "MCUNet consists", YELLOW), ("searched networks", "automatic architecture", PURPLE))):
                x = -4.4 + 4.4 * i
                self.cue(ph, FadeIn(VGroup(*[br(x - .75 + .75 * (k % 3), .4 - .55 * (k // 3), .7, c) for k in range(6)]), tx(n, 30, c, (x, -.85))), t=.5)
        with self.beat(2):
            h = HBars([("YOLOv2", 17.5, DIM, "17.5 billion, 21.6 mAP"), ("with MobileNetV2", .8, GREEN, "0.8 billion, 22.1 mAP")], (0, -1.9), 4, .4, .62, 17.5, 28)
            self.cue("as good as YOLO", *h.grow(0))
            self.cue("twenty times fewer", *h.grow(1))
        with self.beat(3):
            self.cue("It gives the nonlinearity", FadeIn(tx("room for the nonlinearity, none for the memory", 34, YELLOW, (0, -3.1))))


class S09(F):
    section, heading = 9, "What you should remember"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("A ReLU is a sieve", FadeIn(Rectangle(width=2.6, height=1.5, stroke_width=0, fill_color=BLUE, fill_opacity=.5).move_to([-4.7, 1.9, 0]), VGroup(*[Dot([-4.7, 1.3 + .2 * i, 0], .06, color=YELLOW) for i in range(7)])))
            self.cue("In a thin one", FadeIn(Rectangle(width=1.3, height=.16, stroke_width=0, fill_color=BLUE, fill_opacity=.8).move_to([-5.35, .7, 0]), Dot([-4.6, .7, 0], .13, color=YELLOW), tx("a ReLU is a sieve", 32, at=(-4.7, -.2))))
        with self.beat(2):
            self.cue("between storing and working", FadeIn(ribbon(-1.35, [.25, .25, 1.6, .25, .25], 1.5, TEAL, .68), tx("store thin, work wide", 32, at=(0, -.2))))
        with self.beat(3):
            a = VGroup(*[Rectangle(width=.3, height=h, stroke_width=0, fill_color=RED, fill_opacity=.8).move_to([3.7 + .33 * i, .7, 0], aligned_edge=DOWN) for i, h in enumerate((.3, 1.7, 1.7, .3))])
            b = VGroup(*[Rectangle(width=.3, height=h, stroke_width=0, fill_color=GREEN, fill_opacity=.8).move_to([5.4 + .33 * i, .7, 0], aligned_edge=DOWN) for i, h in enumerate((.3, .4, .4, .3))])
            self.cue("the memory of a network", FadeIn(a))
            self.cue("the order in which you calculate", FadeIn(b, tx("memory depends on the order", 30, at=(4.9, -.2))))
            self.cue("the image itself is cut up", FadeIn(VGroup(*[Square(.75, color=TEAL, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-.9 + .95 * i, -1.6 - .85 * j, 0]) for i in range(3) for j in range(2)]), tx("MCUNetV2", 32, YELLOW, (3.6, -2))))
