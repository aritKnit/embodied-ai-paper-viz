"""MCUNetV2: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/mcunetv2.md
Build:   python tools/build_film.py mcunetv2 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mcunetv2"
    domain = "tinyml"


MEM = [1372, 700, 1000, 520, 460, 230, 210, 190, 200, 170, 150, 160, 130, 140, 110, 100, 90, 80]


def profile(vals, at, w, h, vmax, color=BLUE, hot=RED, k=5):
    bw = w / len(vals)
    return VGroup(*[Rectangle(width=bw * .82, height=max(.03, h * v / vmax), stroke_width=0, fill_color=hot if i < k else color, fill_opacity=.88).move_to([at[0] - w / 2 + bw * (i + .5), at[1], 0], aligned_edge=DOWN) for i, v in enumerate(vals)])


class S01(F):
    section, heading = 1, "A mountain with a very thin peak"

    def construct(self):
        ax = Line([-5.4, -1.8, 0], [5.4, -1.8, 0], color=DIM, stroke_width=3)
        P = profile(MEM, (0, -1.8), 10.6, 4.1, 1372)
        with self.beat(0):
            self.show(ax, tx("memory, block by block (heights after the peak: sketch)", 26, DIM, (0, -2.2)))
            self.cue("a steep mountain", LaggedStart(*[GrowFromEdge(b, DOWN) for b in P[:5]], lag_ratio=.1), t=.8)
            self.cue("Behind it, a plain", LaggedStart(*[GrowFromEdge(b, DOWN) for b in P[5:]], lag_ratio=.05), t=.8)
        with self.beat(1):
            y = -1.8 + 4.1 * 256 / 1372
            self.cue("two hundred and fifty-six", Create(DashedLine([-5.4, y, 0], [5.4, y, 0], color=GREEN, stroke_width=3)), FadeIn(tx("256 KB", 28, GREEN, (5.9, y + .3))))
        with self.beat(2):
            self.cue("as the highest peak", Create(DashedLine([-5.4, 2.3, 0], [5.4, 2.3, 0], color=YELLOW, stroke_width=4)), FadeIn(tx("the chip: 1372 KB", 30, YELLOW, (4, 2.65))))
            hatch = VGroup(*[Line([a, -.5, 0], [a + .9, 2.2, 0], color=YELLOW, stroke_width=2, stroke_opacity=.35) for a in np.arange(-2.2, 4.4, .32)])
            self.cue("lie idle", FadeIn(hatch, tx("paid for, unused", 40, YELLOW, (1.6, .9)).add_background_rectangle(BG, .9, buff=.12)))
        with self.beat(3):
            self.cue("Does the entire picture", FadeIn(tx("does the whole picture have to be there at the same time?", 36, INK, (0, -3))))


class S02(F):
    section, heading = 2, "The keyhole"

    def construct(self):
        S, at = 3.2, (-4.4, .7)
        def cell(i, j, s, c):
            return [c[0] - 1.5 * s + j * s, c[1] + 1.5 * s - i * s, 0]
        pic = photo(at, S, S, [Triangle(color=INK, stroke_width=3).scale(.5).move_to([.6, .15, 0]), Circle(radius=.22, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-.9, .9, 0]), poly([(-.4, .8), (-.2, .65), (0, .8)], INK, 3)])
        sheet = Square(S, stroke_width=0, fill_color="#20262e", fill_opacity=.93).move_to([*at, 0])
        def cover(i, j):
            h = Square(S / 4).move_to(cell(i, j, S / 4, at))
            return Difference(sheet, h, stroke_width=0, fill_color="#20262e", fill_opacity=.93)
        ho = Square(S / 4, color=YELLOW, stroke_width=4).move_to(cell(0, 0, S / 4, at))
        co = cover(0, 0)
        notes = [Square(.42, stroke_width=0, fill_color=TEAL, fill_opacity=.45 + .5 * ((7 * i + 3 * j) % 5) / 5).move_to(cell(i, j, .47, (0, .7))) for i in range(4) for j in range(4)]
        with self.beat(0):
            self.show(pic)
            self.cue("a sheet of paper with a hole", FadeIn(co, ho), t=.4)
            self.cue("You make a small note", FadeIn(notes[0]), t=.3)
            self.until("After sixteen positions")
            for k in range(1, 16):
                i, j = divmod(k, 4)
                self.play(co.animate.become(cover(i, j)), ho.animate.move_to(cell(i, j, S / 4, at)), FadeIn(notes[k]), run_time=.17)
            self.cue("You can throw the painting away", FadeOut(pic, co, ho))
        with self.beat(1):
            pic2 = photo(at, S, S, [])
            self.cue("a sixteenth of the picture", FadeIn(Square(S / 4, color=YELLOW, stroke_width=3, fill_color=BLUE, fill_opacity=.6).move_to(cell(1, 1, S / 4, at)), Square(S, color=DIM, stroke_width=2).move_to([*at, 0])))
            self.cue("all the way through", Create(poly([(at[0] - S / 8, at[1] + S / 4), (0 - .235, .7 + .47)], YELLOW, 3)), Create(poly([(at[0] - S / 8, at[1]), (0 - .235, .7)], YELLOW, 3)))
        with self.beat(2):
            bs, ar = flow(["layer", "layer", "layer"], .7, 1.1, .8, .4, [BLUE] * 3, 26, 3.9)
            self.cue("layer by layer", FadeIn(bs, ar, arrow((1.05, .7), (1.8, .7))))
        with self.beat(3):
            h = HBars([("before", 1372, RED, "1372 KB"), ("after", 172, GREEN, "172 KB")], (-1, -1.9), 5, .45, .7, 1372, 30)
            self.cue("thirteen hundred and seventy-two", *h.grow(0))
            self.cue("a hundred and seventy-two", *h.grow(1))
            self.cue("Eight times less", FadeIn(eq(r"\frac{1372}{172}\approx8", size=44, color=GREEN, at=(3.8, -2.4))))
            self.cue("Not a single weight", FadeIn(tx("not a single weight has been changed", 32, YELLOW, (0, -3.3))))


class S03(F):
    section, heading = 3, "The edge of the hole"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            g = VGroup(*[Square(.36, color=BG, stroke_width=2, fill_color=RED if k in (0, 11) else BLUE, fill_opacity=.85).move_to([-6 + .4 * k, .6, 0]) for k in range(12)])
            o = VGroup(*[Square(.36, color=BG, stroke_width=2, fill_color=GREEN, fill_opacity=.85).move_to([-5.6 + .4 * k, 2, 0]) for k in range(10)])
            self.cue("an output of ten pixels", FadeIn(o, tx("output: 10", 28, GREEN, (-3.8, 2.5))))
            self.cue("you need twelve", FadeIn(g, tx("input: 12", 28, at=(-3.8, .1))), Create(poly([(-5.8, 1.8), (-6.2, .8)], DIM, 2)), Create(poly([(-1.8, 1.8), (-1.4, .8)], DIM, 2)))
        with self.beat(2):
            self.cue("counts double", FadeIn(eq(r"s_{l-1}=(s_l-1)\cdot\text{stride}_l+k_l", size=44, color=YELLOW, at=(3.4, 2.1))))
            W = [.8, 1.3, 1.8, 3, 3.6]
            pyr = VGroup(*[Rectangle(width=w, height=.3, stroke_width=0, fill_color=TEAL, fill_opacity=.85).move_to([3.4, 1.1 - .42 * i, 0]) for i, w in enumerate(W)])
            self.cue("needs a large piece", LaggedStart(*[FadeIn(p) for p in pyr], lag_ratio=.3), FadeIn(tx("small patch at the back, wide at the front (sketch)", 24, DIM, (3.4, -1.05))), t=1.2)
        with self.beat(3):
            xs = [-4.2, -1.4, 1.4, 4.2]
            f = [Rectangle(width=3.6, height=.65, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.25).move_to([x, -2.2, 0]) for x in xs]
            ov = [Rectangle(width=.8, height=.65, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([(a + b) / 2, -2.2, 0]) for a, b in zip(xs, xs[1:])]
            self.cue("the holes overlap", LaggedStart(*[FadeIn(a) for a in f], lag_ratio=.2))
            self.cue("computed two, three", FadeIn(*ov))
            self.cue("and pay with calculations", FadeIn(tx("red: computed more than once", 30, RED, (0, -3))))


class S04(F):
    section, heading = 4, "Let's calculate it"

    def construct(self):
        u = .105
        X = [5.2, 2.6, -.6, -4.4]
        with self.beat(0):
            q = Square(4 * u, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([X[0], 1.1, 0])
            self.cue("four by four pixels", FadeIn(q, tx("4", 40, GREEN, (X[0], 1.7))))
        N, L = [4, 9, 11, 23], ["", r"(4-1)\cdot2+3", r"(9-1)+3", r"(11-1)\cdot2+3"]
        with self.beat(1):
            for k, ph in ((1, "Nine"), (2, "The second"), (3, "Twenty-three")):
                s = Square(N[k] * u, stroke_width=0, fill_color=RED, fill_opacity=.75).move_to([X[k], 1.1, 0])
                self.cue(ph, FadeIn(s, tx(str(N[k]), 40, RED, (X[k], 1.1 + N[k] * u / 2 + .35)), eq(L[k], size=30, at=(X[k], 1.1 - N[k] * u / 2 - .35)), arrow((X[k - 1] - N[k - 1] * u / 2 - .15, 1.1), (X[k] + N[k] * u / 2 + .15, 1.1))), t=.5)
        with self.beat(2):
            self.cue("sixteen would've been enough", FadeIn(Square(16 * u, color=GREEN, stroke_width=4).move_to([X[3], 1.1, 0]), tx("without an edge: 16", 28, GREEN, (-1.4, 2.7))))
            self.cue("Twice the area", FadeIn(eq(r"\Big(\frac{23}{16}\Big)^2\approx2.07", size=42, color=YELLOW, at=(-4.4, -1.6))))
        with self.beat(3):
            self.cue("forty-two percent", FadeIn(tx("patch part: $+42\\%$ work", 32, RED, (.6, -1.1))))
            b = Rectangle(width=5, height=.5, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([-1.2, -2, 0], aligned_edge=LEFT)
            e = Rectangle(width=.5, height=.5, stroke_width=0, fill_color=RED, fill_opacity=.95).next_to(b, RIGHT, 0)
            self.cue("ten percent", FadeIn(b, e, tx("whole network: $+10\\%$", 32, RED, (2.2, -1.75 - .75))))
            self.cue("I'd sign that", FadeIn(tx("8 times less memory for 10\\% more work", 36, YELLOW, (0, -3.2))))


class S05(F):
    section, heading = 5, "Move the view to the back"

    def construct(self):
        with self.beat(0):
            self.cue("Can that be reduced", FadeIn(tx("can the 10\\% be reduced?", 36, YELLOW, (0, 2.7))))
        def net(y, inc, c, n):
            r, x = VGroup(), -5
            k = VGroup()
            tot = 0
            for i, v in enumerate(inc):
                tot += v
                r.add(Rectangle(width=.7, height=.12 + .16 * tot, stroke_width=0, fill_color=RED if i < 3 else BLUE, fill_opacity=.85).move_to([x + 1.0 * i, y, 0], aligned_edge=DOWN))
            return VGroup(r, tx(n, 30, c, (-2, y - .3)))
        a, b = net(.2, [3, 3, 3, 1, 1, 1], INK, "before: looks around at the front"), net(-2.7, [1, 1, 1, 3, 3, 3], GREEN, "after: looks around at the back")
        with self.beat(1):
            self.cue("looking around at the front", FadeIn(a, tx("field of view, growing (sketch)", 24, DIM, (-4.95, 1.95))))
        with self.beat(2):
            self.cue("Use smaller filters", FadeIn(b[0][:3]))
            self.cue("from seventy-five to sixty-three", FadeIn(eq(r"\text{hole: }75\to63", size=44, color=RED, at=(4, 1.5))))
            self.cue("add more looking around", FadeIn(b[0][3:], b[1]))
        with self.beat(3):
            h = HBars([("before", 10, RED, "+10\\%"), ("after", 3, GREEN, "+3\\%")], (3.6, .2), 2, .45, .7, 10, 30)
            self.cue("falls from ten", *h.grow(0), *h.grow(1))
        with self.beat(4):
            self.cue("receptive field redistribution", FadeIn(tx("receptive field\\\\redistribution", 34, YELLOW, (4, -1.7))))
            self.cue("can I do it somewhere else", FadeIn(tx("expensive here? do it elsewhere", 30, INK, (4, -2.8))))


class S06(F):
    section, heading = 6, "And then search again"

    def construct(self):
        def slid(names, x, c):
            g = VGroup()
            for i, (n, v) in enumerate(names):
                y = 1.9 - .65 * i
                g.add(Line([x, y, 0], [x + 2.2, y, 0], color=DIM, stroke_width=5), Dot([x + 2.2 * v, y, 0], .12, color=c), tx(n, 28, at=(x - 1.1, y)))
            return g
        with self.beat(0):
            self.cue("new sliders", FadeIn(tx("schedule", 34, YELLOW, (4, 2.6)), slid([("patches", .9), ("blocks", .5)], 3.6, YELLOW)))
        with self.beat(1):
            self.cue("linked with the old ones", FadeIn(tx("network", 34, BLUE, (-4, 2.6)), slid([("picture", .8), ("width", .4), ("depth", .5)], -4.2, BLUE)))
            sp = poly([(-1.6 + .16 * k, 1.5 + (.18 if k % 2 else -.18)) for k in range(20)], GREEN, 4)
            self.cue("searched for together", Create(sp))
        rng = np.random.default_rng(4)
        pos = [(-6 + .5 * (i % 25), -.6 - .45 * (i // 25)) for i in range(100)]
        q = rng.uniform(.1, .7, 100)
        mk = lambda v: interpolate_color(ManimColor(RED), ManimColor(GREEN), float(np.clip(v, 0, 1)))
        D = [Square(.3, stroke_width=0, fill_color=mk(v), fill_opacity=.9).move_to([*p, 0]) for v, p in zip(q, pos)]
        with self.beat(2):
            self.cue("A hundred candidates", FadeIn(*D, tx("100 networks (illustration)", 24, DIM, (0, -2.4))))
            self.cue("The best twenty survive", *[D[i].animate.set_opacity(.12) for i in np.argsort(q)[:80]], t=.6)
            self.cue("fifty children through crossing", FadeIn(tx("20 parents, 50 crossed, 50 mutated, 30 rounds", 30, YELLOW, (0, -2.9))))
            self.until("Thirty rounds")
            for r in range(3):
                q = np.clip(np.sort(rng.permutation(q)) * .5 + .5 * (.55 + .2 * r) + rng.normal(0, .05, 100), 0, 1)
                self.play(*[d.animate.set_fill(mk(v), .9) for d, v in zip(D, q)], run_time=.35)
        with self.beat(3):
            self.cue("Networks with a larger picture", FadeIn(tx("now possible: a larger picture at the front", 34, GREEN, (0, -3.4))))


class S07(F):
    section, heading = 7, "What it brings"

    def construct(self):
        h = HBars([("this chip, 512 KB", 71.8, TEAL, "71.8\\%"), ("MobileNetV2, phone", 72, DIM, "72.0\\%"), ("196 KB", 64.9, BLUE, "64.9\\%")], (-2.5, 2.3), 4, .42, .65, 72, 28)
        with self.beat(0):
            self.cue("seventy-one point eight", *h.grow(0))
            self.cue("MobileNetV2 has seventy-two", *h.grow(1))
        with self.beat(1):
            self.cue("sixty-five percent", *h.grow(2))
        with self.beat(2):
            self.cue("Over ninety percent", FadeIn(tx("a person?", 30, at=(4.7, 2.3)), big("$>90\\%$", "in under 32 KB", GREEN, (4.7, 1.3), 54)))
        with self.beat(3):
            v = HBars([("before", 51.4, DIM, "51.4"), ("now", 68.3, GREEN, "68.3")], (-3, -.7), 4, .45, .7, 72, 30)
            self.cue("Sixty-eight instead", *v.grow(0), *v.grow(1), FadeIn(tx("object detection (mAP): $+16.9$", 28, YELLOW, (-2.5, .25))))
            obs = [person((-.7 + .7 * i, -.25), .28) for i in range(3)]
            sharp = photo((4.7, -1.2), 2.6, 1.8, obs)
            blur = grid(5, 7, .37, (4.7, -1.2), DIM, "#3b4654", .9)
            self.show(blur, t=.3)
            self.cue("sharp enough", FadeOut(blur), FadeIn(sharp))
            self.cue("the one that was impossible", FadeIn(tx("the biggest jump: the task that was impossible before", 34, YELLOW, (0, -3))))


class S08(F):
    section, heading = 8, "The robot's view"

    def construct(self):
        with self.beat(0):
            self.show(drone((-5, 1.6), .9))
        S, c = 3.4, (.2, .9)
        with self.beat(1):
            pic = photo(c, S, S, [person((-.4, -.5), .7), person((.45, -.45), .7)])
            cell = lambda i, j: [c[0] - 1.5 * S / 4 + j * S / 4, c[1] + 1.5 * S / 4 - i * S / 4, 0]
            gr = grid(4, 4, S / 4, c, DIM, None, 0)
            self.cue("It gets a stream", FadeIn(pic, gr))
            self.cue("Measure it", FadeIn(tx("measured overhead: 4\\%", 28, DIM, (-5, .3))))
        with self.beat(2):
            keep = [(2, 1), (2, 2), (3, 1), (3, 2)]
            self.cue("hasn't changed since", FadeIn(*[Square(S / 4, stroke_width=0, fill_color=BG, fill_opacity=.8).move_to(cell(i, j)) for i in range(4) for j in range(4) if (i, j) not in keep], tx("12 patches: unchanged", 30, DIM, (4.6, 2))))
            ho = Square(S / 4, color=YELLOW, stroke_width=6).move_to(cell(2, 1))
            self.cue("decide where the keyhole goes", FadeIn(ho), t=.4)
            for i, j in ((3, 2), (2, 2), (3, 1), (2, 1)):
                self.play(ho.animate.move_to(cell(i, j)), run_time=.35)
            self.cue("would be an action", FadeIn(eq(r"a_t=\text{next patch},\qquad\pi(\text{patch}_k\mid h_t)", size=46, color=YELLOW, at=(0, -1.8))))
            self.cue("That isn't in this paper", FadeIn(tx("(our outlook, not in the paper)", 28, DIM, (0, -2.6))))


class S09(F):
    section, heading = 9, "The order is a design tool"

    def construct(self):
        with self.beat(0):
            self.cue("the channels were cut", FadeIn(*[Rectangle(width=.28, height=1.5, stroke_width=0, fill_color=PURPLE, fill_opacity=.4 + .1 * i).move_to([-5.2 + .36 * i, 1.6, 0]) for i in range(6)], tx("channels in strips", 28, PURPLE, (-4.3, .5))))
            self.cue("Here, the picture", FadeIn(grid(4, 4, .38, (-1, 1.6), BG, TEAL, .8), tx("the picture in patches", 28, TEAL, (-1, .5))))
        P = profile(MEM, (4.2, .85), 4, 1.7, 1372)
        with self.beat(1):
            self.show(P)
            Q = profile([172, 172, 172, 172, 172] + [min(172, m) for m in MEM[5:]], (4.2, .85), 4, 1.7, 1372, k=5)
            self.cue("fits into an eighth", Transform(P, Q), FadeIn(tx("same weights, same result", 28, GREEN, (4.2, .5))))
        L = [box(n, (-4 + 4 * i, -1.2), 3, .85, c, 32) for i, (n, c) in enumerate((("layers", BLUE), ("places", TEAL), ("channels", PURPLE)))]
        with self.beat(2):
            self.show(*L)
            self.cue("loop reordering", L[0].animate.move_to(L[1]), L[1].animate.move_to(L[0]), t=.8)
        with self.beat(3):
            self.cue("do I have to know everything", FadeIn(tx("do I have to know everything at the same time?", 40, YELLOW, (0, -2.7))))
