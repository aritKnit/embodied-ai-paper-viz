"""Deep Compression: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/compression-quantization/deep-compression.md
Build:   python tools/build_film.py deep-compression -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "deep-compression"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "The expensive way to the memory"

    def construct(self):
        h = HBars([("add two numbers", 3, GREEN, "0.9 pJ"), ("fetch, memory nearby", 10, YELLOW, "5 pJ"), ("fetch, memory outside", 640, RED, "640 pJ")], (-1.4, 1.9), 6, .5, .8, 640, 30)
        with self.beat(0):
            self.cue("A single addition", *h.grow(0))
            self.cue("small memory right next to it", *h.grow(1))
            self.cue("six hundred and forty", *h.grow(2), t=1)
        with self.beat(1):
            self.cue("Seven hundred times", FadeIn(tx("calculating is almost free, fetching is expensive", 34, YELLOW, (0, -.2))))
        with self.beat(2):
            self.cue("Multiply: a billion", FadeIn(eq(r"10^9\cdot20\,\tfrac1{\text s}\cdot640\cdot10^{-12}\,\text J=12.8\ \text W", size=48, color=RED, at=(-1, -1.4))))
            b = RoundedRectangle(width=1.1, height=1.9, corner_radius=.15, color=INK, stroke_width=4).move_to([5, -1.4, 0])
            lv = Rectangle(width=.9, height=1.7, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([5, -2.25, 0], aligned_edge=DOWN)
            self.cue("Only for the carrying", FadeIn(b, lv))
            self.play(lv.animate.stretch_to_fit_height(.15, about_edge=DOWN).set_fill(RED), run_time=1)
        with self.beat(3):
            self.cue("in three steps", FadeIn(tx("the goal: fit into the memory on the chip. In three steps", 34, TEAL, (0, -3.1))))


def hist(p, cut=None):
    xs = np.linspace(-.1, .1, 41)
    g = VGroup()
    for x in xs:
        y = np.exp(-abs(x) / .025)
        if cut and abs(x) < cut:
            continue
        r = Rectangle(width=.1, height=max(.02, 2.4 * y), stroke_width=0, fill_color=BLUE, fill_opacity=.85)
        g.add(r.move_to(p.p(x, 0), aligned_edge=DOWN))
    return g


class S02(F):
    section, heading = 2, "Step one: throw away"

    def construct(self):
        p = Plot((-.1, .1), (0, 1), 5, 2.4, (-3.8, 1.2), x="weight (sketch)")
        H = hist(p)
        with self.beat(0):
            self.show(p, H)
            mid = VGroup(*[r for r in H if abs(r.get_x() + 3.8) < .55])
            self.cue("So set it to zero", mid.animate.set_fill(RED))
            self.play(mid.animate.stretch_to_fit_height(.02, about_edge=DOWN), run_time=.6)
        q = Plot((0, 10), (0, 1), 5, 2.4, (3.6, 1.2), y="accuracy (sketch)")
        with self.beat(1):
            self.show(q)
            self.cue("the accuracy sinks", Create(q.line([0, 2, 3], [.9, .9, .45], RED, 5)))
        with self.beat(2):
            self.cue("Train on", Create(q.line([3, 4, 5, 6, 8, 10], [.45, .7, .82, .88, .9, .9], GREEN, 5)), FadeIn(tx("train on", 28, GREEN, (4.4, .6))), t=1)
            self.cue("those thrown away stay at zero", FadeIn(eq(r"W\leftarrow m\odot\big(W-\eta\,\nabla_W\mathcal L\big)", size=44, color=YELLOW, at=(0, -.95))))
        with self.beat(3):
            self.cue("eleven percent of the weights", FadeIn(tx("AlexNet: 61M $\\to$ 6.7M (11\\%)", 30, at=(-4.4, -2.1))))
            self.cue("seven and a half percent", FadeIn(tx("VGG-16: 7.5\\% are left", 30, at=(-4.4, -2.8))))
        with self.beat(4):
            v = VBars([(n, x / 100, c, str(x)) for n, x, c in (("c1", 84, YELLOW), ("c2", 38, BLUE), ("c3", 35, BLUE), ("c4", 37, BLUE), ("c5", 37, BLUE), ("f6", 9, RED), ("f7", 9, RED), ("f8", 25, BLUE))], (3, -3.1), .5, 1.1, .72, 1, 24)
            self.show(v.base)
            self.cue("eighty-four percent stay", *[a for i in range(8) for a in v.grow(i)], FadeIn(tx("\\% kept", 24, DIM, (6.3, -2.1))))


class S03(F):
    section, heading = 3, "The address costs, too"

    def construct(self):
        X = lambda k: -6 + .75 * k
        on = {1: 3.4, 4: .9, 15: 1.7}
        with self.beat(0):
            c = VGroup(*[Square(.66, color=DIM, stroke_width=2, fill_color=BLUE if k in on else BG, fill_opacity=.85).move_to([X(k), 2, 0]) for k in range(17)])
            self.show(c, *[tx(str(v), 26, INK, (X(k), 2)) for k, v in on.items()])
        with self.beat(1):
            self.cue("The places cost", *[FadeIn(tx(str(k), 32, RED, (X(k), 1.2))) for k in on], FadeIn(tx("places", 28, RED, (X(9), 1.2))))
            self.cue("half of the space", FadeIn(Rectangle(width=2.4, height=.5, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([3.2, .3, 0]), Rectangle(width=2.4, height=.5, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([5.6, .3, 0]), tx("value, 32", 26, BG, (3.2, .3)), tx("place, 32", 26, BG, (5.6, .3))))
        with self.beat(2):
            P = [0, 1, 4, 15]
            self.cue("the distance to the previous one", *[FadeIn(CurvedArrow([X(a), .55, 0], [X(b), .55, 0], angle=1.0, color=GREEN, stroke_width=4, tip_length=.16)) for a, b in ((0, 1), (1, 4))], FadeIn(tx("1", 32, GREEN, (X(.5), -.05)), tx("3", 32, GREEN, (X(2.5), -.25))))
            self.cue("five bits are enough", FadeIn(tx("distances: 1, 3, 11. Small numbers, 5 bits each", 34, GREEN, (0, -1.1))))
        with self.beat(3):
            n = 12
            d = VGroup(*[Square(.4, color=DIM, stroke_width=2, fill_color=BLUE if k in (0, 24) else BG, fill_opacity=.85).move_to([-5.8 + .48 * k, -2.1, 0]) for k in range(25)])
            self.cue("if a gap is larger", FadeIn(d, tx("gap: 24. With 4 bits, say, at most 15 (ours)", 26, DIM, (0, -2.75))))
            self.cue("a stepping stone", FadeIn(Square(.4, color=YELLOW, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([-5.8 + .48 * 15, -2.1, 0]), tx("0", 26, YELLOW, (-5.8 + .48 * 15, -2.1)), tx("$24=15+9$: put a real zero in between", 30, YELLOW, (0, -3.3))))


W4 = np.array([[2.09, -.98, 1.48, .09], [.05, -.14, -1.08, 2.12], [-.91, 1.92, 0, -1.03], [1.87, 0, 1.53, 1.49]])
ID = np.array([[3, 0, 2, 1], [1, 1, 0, 3], [0, 3, 1, 0], [3, 1, 2, 2]])
C4 = [RED, DIM, BLUE, GREEN]
CV = ["-1.00", "0.00", "1.50", "2.00"]


def field(vals, at, s=.85, size=26, colour=True):
    g = VGroup()
    for i in range(4):
        for j in range(4):
            q = [at[0] + (j - 1.5) * s, at[1] + (1.5 - i) * s, 0]
            g.add(Square(s * .94, stroke_width=1, stroke_color=DIM, fill_color=C4[ID[i, j]] if colour else BG, fill_opacity=.55 if colour else 1).move_to(q), tx(str(vals[i][j]), size, INK, q[:2]))
    return g


class S04(F):
    section, heading = 4, "Step two: round off, together"

    def construct(self):
        with self.beat(0):
            self.cue("thirty-two bits", FadeIn(tx("32 bits: four billion possible values", 32, DIM, (0, 2.8))))
        with self.beat(1):
            f = field([[f"{v:.2f}" for v in r] for r in W4], (-4.5, .7), colour=False)
            self.show(f)
            self.cue("Everything that's close together", FadeIn(field([[f"{v:.2f}" for v in r] for r in W4], (-4.5, .7))))
            self.cue("the number of its group", FadeIn(field(ID, (.2, .7), .7, 30)))
            tb = VGroup(*[VGroup(Rectangle(width=1.7, height=.6, stroke_width=1, stroke_color=DIM, fill_color=C4[k], fill_opacity=.55).move_to([4.6, 1.75 - .7 * k, 0]), tx(CV[k], 30, INK, (4.6, 1.75 - .7 * k)), tx(str(k), 28, DIM, (3.4, 1.75 - .7 * k))) for k in range(4)])
            self.cue("a little table", FadeIn(tb))
        with self.beat(2):
            self.cue("Before: sixteen times", FadeIn(eq(r"\frac{16\cdot32}{16\cdot2+4\cdot32}=\frac{512}{160}=3.2", size=46, color=YELLOW, at=(-3, -2.2))))
            self.cue("with a large layer", FadeIn(eq(r"r=\frac{n\,b}{n\log_2k+k\,b}", size=44, at=(3.8, -2.2))))
            self.cue("the table no longer counts", FadeIn(tx("large layer: the table no longer counts", 28, DIM, (3.6, -3.2))))


class S05(F):
    section, heading = 5, "And learn on, as a group"

    def construct(self):
        G = np.array([[-.03, -.01, .03, .02], [-.01, .01, -.02, .12], [-.01, .02, .04, .01], [-.07, -.02, .01, -.02]])
        with self.beat(0):
            f = field([[f"{v:.2f}" for v in r] for r in G], (-4.9, 1.2), .72, 24)
            self.show(f, tx("gradients", 28, DIM, (-4.9, 2.9)))
        with self.beat(1):
            sm = [float(G[ID == k].sum()) for k in range(4)]
            r = VGroup(*[VGroup(Rectangle(width=1.5, height=.58, stroke_width=0, fill_color=C4[k], fill_opacity=.55).move_to([-.9, 2.2 - .68 * k, 0]), tx(f"{sm[k]:+.2f}", 28, INK, (-.9, 2.2 - .68 * k))) for k in range(4)])
            self.cue("add up their gradients", FadeIn(r, tx("sum per group", 28, DIM, (-.9, 2.9))))
            n = VGroup(*[VGroup(Rectangle(width=1.7, height=.58, stroke_width=0, fill_color=C4[k], fill_opacity=.55).move_to([2.2, 2.2 - .68 * k, 0]), tx(CV[k], 28, INK, (2.2, 2.2 - .68 * k))) for k in range(4)])
            self.cue("shift the mean value", FadeIn(n, tx("table", 28, DIM, (2.2, 2.9)), *[arrow((-.05, 2.2 - .68 * k), (1.25, 2.2 - .68 * k)) for k in range(4)]))
        with self.beat(2):
            self.cue("the chain rule", FadeIn(eq(r"\frac{\partial\mathcal L}{\partial C_k}=\sum_{I_{ij}=k}\frac{\partial\mathcal L}{\partial W_{ij}}", size=40, color=YELLOW, at=(5.2, 1.4))))
        with self.beat(3):
            rng = np.random.default_rng(5)
            w = np.clip(rng.laplace(0, .28, 120), -1.9, 1.9)
            def ln(y):
                return VGroup(Line([-6, y, 0], [2.4, y, 0], color=DIM, stroke_width=3), *[Dot([-1.8 + 2.1 * v, y, 0], .045, color=BLUE, fill_opacity=.6) for v in w])
            up = lambda x, y, c: Triangle(color=c, fill_color=c, fill_opacity=1).scale(.13).move_to([-1.8 + 2.1 * x, y - .22, 0])
            self.cue("where do the groups start", FadeIn(ln(-1.2), ln(-2.5)))
            self.cue("near the crowd", *[FadeIn(up(x, -1.2, RED)) for x in np.quantile(w, np.linspace(.08, .92, 8))], FadeIn(tx("near the crowd", 28, RED, (4.6, -1.2))))
            self.cue("distribute them evenly", *[FadeIn(up(x, -2.5, GREEN)) for x in np.linspace(w.min(), w.max(), 8)], FadeIn(tx("evenly spread: better", 28, GREEN, (4.6, -2.5))))
            self.cue("the large ones have somebody", FadeIn(tx("the few large weights matter most", 32, YELLOW, (0, -3.3))))


class S06(F):
    section, heading = 6, "Step three: abbreviate"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("the frequent ones short codes", FadeIn(tx("frequent: short code. Rare: long code", 34, YELLOW, (0, 2.7))))
        X, P, C, L = [-5.2, -3.2, -1.2, .8], [r"\tfrac12", r"\tfrac14", r"\tfrac18", r"\tfrac18"], ["0", "10", "110", "111"], ["a", "b", "c", "d"]
        with self.beat(2):
            self.cue("Four symbols", *[FadeIn(box(l, (x, -1.6), .9, .8, c, 34), eq(q, size=36, at=(x, -2.5))) for l, x, q, c in zip(L, X, P, C4)])
            cd, bc, ab = (-.2, -.4), (-1.7, .6), (-3.45, 1.6)
            seg = lambda a, b, t: VGroup(Line([*a, 0], [*b, 0], color=DIM, stroke_width=4), tx(t, 28, TEAL, ((a[0] + b[0]) / 2 + (.25 if b[0] > a[0] else -.25), (a[1] + b[1]) / 2 + .1)))
            self.until("With codes of one")
            for a, l, r in ((cd, (X[2], -1.2), (X[3], -1.2)), (bc, (X[1], -1.2), cd), (ab, (X[0], -1.2), bc)):
                self.play(FadeIn(seg(a, l, "0"), seg(a, r, "1")), run_time=.4)
            self.play(*[FadeIn(tx(c, 34, YELLOW, (x, -3.2))) for c, x in zip(C, X)], run_time=.4)
            self.cue("one point seven five on average", FadeIn(big("1.75", "bits instead of 2", GREEN, (4.7, 1.3))))
            self.cue("exactly the entropy", FadeIn(eq(r"-\sum_ip_i\log_2p_i=1.75", size=42, at=(4.6, -.6))))
        with self.beat(3):
            self.cue("another twenty to thirty percent", FadeIn(tx("saves 20 to 30\\%,\\\\nothing is rounded", 34, GREEN, (4.7, -2.2))))


class S07(F):
    section, heading = 7, "All three together"

    def construct(self):
        with self.beat(0):
            h = HBars([("AlexNet", 240, RED, "240 MB"), ("pruned", 27, BLUE, "27 MB"), ("shared", 8.9, TEAL, "8.9 MB"), ("Huffman", 6.9, GREEN, "6.9 MB")], (-3.3, 1.75), 4, .42, .62, 240, 28)
            self.cue("from two hundred and forty", *h.grow(0))
            self.cue("six point nine", *h.grow(1), *h.grow(2), *h.grow(3))
            self.cue("Thirty-five times smaller", FadeIn(tx("$35\\times$", 48, GREEN, (-1.6, .9))))
            self.cue("Forty-nine times", FadeIn(tx("VGG-16: 552 $\\to$ 11.3 MB, $49\\times$", 32, GREEN, (-3.9, -.4))))
        with self.beat(1):
            p = Plot((0, 20), (-5, .5), 4.8, 3, (3.9, 1), x="size, \\% of the original (sketch)", xt=(20,))
            self.show(p, tx("accuracy loss", 24, DIM, (5.6, 2.6)), tx("3\\%", 24, DIM, (2.22, 2.5)), tx("8\\%", 24, DIM, (3.42, 2.5)))
            f = lambda k: (lambda x: -4.6 * np.exp(-(x - k) * 1.1) if x > k else -4.6)
            xs = lambda k: np.linspace(k, 20, 60)
            self.cue("If you only prune", Create(p.line(xs(6.2), [f(6.2)(x) for x in xs(6.2)], BLUE, 4)), FadeIn(tx("only prune", 26, BLUE, (4.8, .3))))
            self.cue("If you only quantise", Create(p.line(xs(6.8), [f(6.8)(x) for x in xs(6.8)], YELLOW, 4)), FadeIn(tx("only round", 26, YELLOW, (4.8, -.1))))
            self.cue("Together, you get down to three", Create(p.line(xs(1.4), [f(1.4)(x) for x in xs(1.4)], GREEN, 5)), FadeIn(tx("both", 26, GREEN, (2.35, .4))))
        with self.beat(2):
            self.cue("Seven million instead of sixty", FadeIn(tx("fewer weights left, so 32 groups fit them better", 34, YELLOW, (0, -2))))
        with self.beat(3):
            self.cue("A good eight bits", FadeIn(eq(r"\frac{6.9\cdot8\ \text{Mbit}}{6.7\text{M weights}}\approx8.2\ \text{bits, address included}", size=42, at=(0, -2.95))))


class S08(F):
    section, heading = 8, "Smaller, but faster?"

    def construct(self):
        rng = np.random.default_rng(2)
        def mat(at, keep, c):
            return VGroup(*[Square(.27, color=DIM, stroke_width=1, fill_color=c if keep(i, j) else BG, fill_opacity=.85).move_to([at[0] + .29 * (j - 4.5), at[1] + .29 * (4.5 - i), 0]) for i in range(10) for j in range(10)])
        R = rng.random((10, 10)) < .3
        with self.beat(0):
            pass
        with self.beat(1):
            self.show(mat((-4.6, 1.2), lambda i, j: R[i, j], BLUE), tx("random holes", 30, BLUE, (-4.6, -.6)))
            self.cue("three to four times", FadeIn(tx("one image: 3 to 4 times faster", 28, GREEN, (-4.3, -1.2))))
            self.cue("sixty-four at once", FadeIn(tx("64 images on a GPU: often slower", 28, RED, (-4.3, -1.8))))
        with self.beat(2):
            self.cue("couldn't measure it", FadeIn(tx("group numbers:\\\\time not measured,\\\\own hardware proposed", 28, DIM, (0, 1.2))))
        with self.beat(3):
            K = {1, 4, 5, 8}
            m = mat((4.6, 1.2), lambda i, j: j in K, GREEN)
            self.cue("throw away entire channels", FadeIn(m, tx("whole channels", 30, GREEN, (4.6, -.6))))
            cols = [VGroup(*[m[10 * i + j] for i in range(10)]) for j in range(10)]
            tgt = {j: 4.6 + .29 * (k - 1.5) for k, j in enumerate(sorted(K))}
            self.cue("a small, dense network", *[cols[j].animate.set_x(tgt[j]) if j in K else FadeOut(cols[j]) for j in range(10)], t=.8)
            self.cue("every chip understands it", FadeIn(tx("every chip understands it (our advice)", 28, GREEN, (4.4, -1.2))))
            self.play(FadeIn(tx("small in flash is not yet fast", 38, YELLOW, (0, -2.9))), run_time=.4)


class S09(F):
    section, heading = 9, "What does that say about learning?"

    def construct(self):
        def house(at, s=1.0):
            return VGroup(poly([(-.9, 0), (-.9, 1.1), (0, 1.9), (.9, 1.1), (.9, 0), (-.9, 0)], INK, 5), Rectangle(width=.4, height=.7, color=INK, stroke_width=4).move_to([0, .35, 0])).scale(s).move_to([*at, 0])
        sc = VGroup(*[Line([x, -.55, 0], [x, 2.6, 0], color=YELLOW, stroke_width=4) for x in (-5.6, -4.9, -2.7, -2)], *[Line([-5.7, y, 0], [-1.9, y, 0], color=YELLOW, stroke_width=3) for y in (.3, 1.2, 2.1)])
        with self.beat(0):
            self.show(house((-3.8, .7), 1.25))
        with self.beat(1):
            self.cue("Like scaffolding", Create(sc))
            self.cue("you take it down", FadeOut(sc))
        with self.beat(2):
            self.cue("the small network straight away", FadeIn(house((1, .1), .6), tx("?", 60, YELLOW, (1, 1.5))))
            t = VGroup(Rectangle(width=2.4, height=1.2, color=GREEN, stroke_width=4), tx("lottery", 32, GREEN)).move_to([4.7, .7, 0]).rotate(.15)
            self.cue("the lottery tickets", FadeIn(t, shift=.6 * DOWN))
        with self.beat(3):
            self.cue("which numbers do I need", FadeIn(box("which numbers?", (-4.4, -2.4), 3.8, .95, BLUE, 32)))
            self.cue("How exactly", FadeIn(box("how exactly?", (0, -2.4), 3.8, .95, TEAL, 32)))
            self.cue("how do I write them down", FadeIn(box("how written down?", (4.4, -2.4), 3.8, .95, GREEN, 32)))
