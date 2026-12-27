"""TinyVLA: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/edge-robotics/tinyvla.md
Build:   python tools/build_film.py tinyvla -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "tinyvla"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Seven billion for one gripper"

    def construct(self):
        head = VGroup(Circle(radius=1.6, color=RED, stroke_width=6, fill_color="#161b22", fill_opacity=1).move_to([-3.6, 1.1, 0]))
        with self.beat(0):
            self.show(arm(at=(-3.9, -3), scale=.75), head, tx("OpenVLA", 38, RED, (-3.6, 1.1)))
            self.cue("Seven billion parameters", FadeIn(tx("7.2 billion parameters", 34, INK, (3.4, 2.5))))
            self.cue("Almost a million", FadeIn(tx("970{,}000 demonstrations", 34, INK, (3.4, 1.8))))
            self.cue("three hundred milliseconds", FadeIn(tx("292 ms per movement", 34, RED, (3.4, 1.1))))
        with self.beat(1):
            self.cue("Three pictures a second", FadeIn(tx("about 3 pictures a second", 34, YELLOW, (3.4, .3))))
        with self.beat(2):
            self.cue("who can afford it", FadeIn(tx("one graphics card? a battery?", 30, DIM, (3.4, -.4))))
        with self.beat(3):
            for i, (ph, n) in enumerate((("The understanding of language", "language?"), ("The many robots", "many robots?"), ("The size", "size?"), ("a strange little opening", "the opening?"))):
                self.cue(ph, FadeIn(box(n, (2 + 2.9 * (i % 2), -1.5 - 1.1 * (i // 2)), 2.7, .85, YELLOW if i == 3 else BLUE, 30)), t=.4)


class S02(F):
    section, heading = 2, "The strange little opening"

    def construct(self):
        v = [128, 91, 241, 5, 101, 127, 255]
        n = ["x", "y", "z", "roll", "pitch", "yaw", "grip"]
        b = [box(str(v[i]), (-5.4 + 1.8 * i, 2.1), 1.5, .85, BLUE, 32) for i in range(7)]
        with self.beat(0):
            self.cue("seven numbers", LaggedStart(*[FadeIn(b[i], tx(n[i], 26, DIM, (-5.4 + 1.8 * i, 1.4))) for i in range(7)], lag_ratio=.15), t=1)
            self.play(FadeIn(tx("(example values)", 24, DIM, (5.6, 2.85))), run_time=.2)
        with self.beat(1):
            self.cue("seven times through the whole", LaggedStart(*[Create(RoundedRectangle(width=1.5, height=.85, corner_radius=.12, color=RED, stroke_width=6).move_to(b[i])) for i in range(7)], lag_ratio=.6), t=2)
            self.cue("has to wait", FadeIn(eq(r"t\approx t_{\text{prefill}}+n_{\text{tokens}}\cdot t_{\text{token}}", size=46, color=YELLOW, at=(-3.2, .5))))
        with self.beat(2):
            pass
        with self.beat(3):
            self.cue("Two hundred and fifty-six", FadeIn(tx("256 steps per axis", 30, INK, (3.8, .5))))
            g = VGroup(*[Square(.34, color=BG, stroke_width=1, fill_color=RED if i else BLUE, fill_opacity=.85).move_to([-6 + .37 * j, -.35 - .37 * i, 0]) for i in range(7) for j in range(16)])
            self.cue("a hundred and twelve words", LaggedStart(*[FadeIn(s) for s in g], lag_ratio=.01), FadeIn(eq(r"7\times16=112\ \text{words}", size=42, color=RED, at=(-3.2, -3.2))), t=1.4)
        with self.beat(4):
            h = HBars([("OpenVLA, 7.2B", 292, RED, "292 ms"), ("1B, in words", 140, YELLOW, "140 ms")], (3.9, -1.2), 2.3, .5, .8, 292, 28)
            self.cue("So the mouth's the bottleneck", *h.grow(0))
            self.cue("one billion parameters", *h.grow(1))
            self.cue("still needs a hundred and forty", FadeIn(tx("smaller, but it still spells", 30, YELLOW, (3.6, -2.6))))


class S03(F):
    section, heading = 3, "A new mouth"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.show(photo((-6, 1.9), 1.6, 1.4, [cup((-.35, -.3), .4, RED)]), tx("``put the cup\\\\onto the tray''", 24, INK, (-6, .6)), arrow((-5.1, 1.5), (-4.5, 1.5)), box("small VLM\\\\once", (-3.2, 1.5), 2.4, 1.5, TEAL, 32))
            vec = VGroup(*[Square(.3, stroke_width=0, fill_color=YELLOW, fill_opacity=o).move_to([-.9, 2.25 - .34 * i, 0]) for i, o in enumerate((.9, .4, .7, 1, .3, .8))])
            self.cue("It's a vector", FadeIn(arrow((-1.95, 1.5), (-1.2, 1.5)), vec, tx("$c$", 34, YELLOW, (-.9, -.1))))
        rng = np.random.default_rng(3)
        xs = np.linspace(1.6, 6.2, 16)
        clean = 1.5 + .75 * np.sin((xs - 1.6) * 1.15)
        noise = 1.5 + rng.normal(0, .55, 16)
        dots = VGroup(*[Dot([x, y, 0], .08, color=GREEN) for x, y in zip(xs, noise)])
        with self.beat(2):
            self.cue("forms a movement out of noise", FadeIn(arrow((-.6, 1.5), (1.2, 1.5)), dots, tx("small diffusion head", 28, GREEN, (3.9, 2.95))))
            self.cue("The whole movement at once", *[d.animate.move_to([x, y, 0]) for d, x, y in zip(dots, xs, clean)], t=1.4)
        with self.beat(3):
            self.cue("runs once. The part", FadeIn(tx("expensive: once", 30, TEAL, (-3.2, .3)), tx("cheap: again and again", 30, GREEN, (3.9, .3))))
            self.play(FadeIn(eq(r"c=\text{MLP}\big(\text{pool}(\text{VLM}(o,\ell)),\,q\big),\qquad \hat\epsilon=\epsilon_\phi(a^k,k,c)", size=44, at=(0, -.8))), run_time=.4)
        with self.beat(4):
            h = HBars([("OpenVLA", 292, RED, "292 ms"), ("TinyVLA", 14, GREEN, "14 ms")], (-.6, -2.1), 6.4, .45, .72, 292, 30)
            self.cue("fourteen milliseconds", *h.grow(0), *h.grow(1))
            self.cue("Twenty times faster", FadeIn(eq(r"\tfrac{292}{14}\approx21", size=44, color=GREEN, at=(5, -2.6))))


class S04(F):
    section, heading = 4, "A small head"

    def construct(self):
        P = [(-5.2, -2.3), (-1.8, -1.4), (1.6, -.5), (5, .4)]
        N = [("language", "Pythia, 70M to 1.4B", BLUE), ("pictures + language", "question-answer pairs", TEAL), ("robots of others", "a million demonstrations", RED), ("own task", "100 demonstrations", GREEN)]
        S = [VGroup(box(n, p, 3.2, .9, c, 30), tx(s, 24, DIM, (p[0], p[1] - .7))) for p, (n, s, c) in zip(P, N)]
        with self.beat(0):
            self.cue("They start with Pythia", FadeIn(S[0]))
            self.cue("And they teach them to see", FadeIn(S[1]))
        with self.beat(1):
            v = VBars([("S", .422, DIM, "0.42B"), ("B", .74, BLUE, "0.74B"), ("H", 1.3, TEAL, "1.3B")], (-4.4, 1), .8, 1.5, 1.4, 1.3, 28)
            self.cue("S, B and H", FadeIn(v.base), *v.grow(0), *v.grow(1), *v.grow(2))
        with self.beat(2):
            self.cue("how do I move", FadeIn(S[3]))
        with self.beat(3):
            self.cue("a million demonstrations from", FadeIn(S[2]))
            self.cue("TinyVLA leaves it out", Create(Line([.1, -.95, 0], [3.1, -.05, 0], color=RED, stroke_width=8)), Create(Line([.1, -.05, 0], [3.1, -.95, 0], color=RED, stroke_width=8)))
            self.cue("the hundred demonstrations", FadeIn(tx("first the world, then the movement", 34, YELLOW, (3, 2.4))))


class S05(F):
    section, heading = 5, "Freeze and add"

    def construct(self):
        big = VGroup(Square(2.6, color=BLUE, stroke_width=5, fill_color=BLUE, fill_opacity=.25).move_to([-4.6, .9, 0]), tx("$W$ frozen\\\\2000 $\\times$ 2000", 30, INK, (-4.6, .9)))
        with self.beat(0):
            self.show(big)
        with self.beat(1):
            self.cue("a product of two narrow", FadeIn(tx("$+$", 48, INK, (-2.8, .9)), Rectangle(width=.3, height=2.6, color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=.6).move_to([-2.2, .9, 0]), Rectangle(width=2.6, height=.3, color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=.6).move_to([-.5, 2.05, 0]), tx("$B$", 32, GREEN, (-2.2, -.7)), tx("$A$", 32, GREEN, (-.5, 1.6))))
            self.play(FadeIn(eq(r"W'=W+BA", size=52, color=YELLOW, at=(4.2, 2.3))), run_time=.3)
        with self.beat(2):
            self.cue("four million numbers", FadeIn(eq(r"2000\cdot2000=4{,}000{,}000", size=40, color=BLUE, at=(4.2, 1.4))))
            self.cue("Sixty-four thousand", FadeIn(eq(r"2\cdot2000\cdot16=64{,}000", size=40, color=GREEN, at=(4.2, .7))))
            self.cue("One point six percent", FadeIn(eq(r"1.6\%", size=52, color=YELLOW, at=(4.2, 0)), tx("(our example)", 24, DIM, (4.2, -.6))))
        with self.beat(3):
            self.cue("five percent of the parameters", FadeIn(tx("head: 5\\% trained. Diffusion head: all of it", 32, INK, (0, -1.4))))
        with self.beat(4):
            self.cue("freeze the main road", FadeIn(Line([-6, -2.4, 0], [-1, -2.4, 0], color=BLUE, stroke_width=16), poly([(-5.2, -2.4), (-4.7, -3), (-2.3, -3), (-1.8, -2.4)], GREEN, 6)))
            self.cue("it was because of memory", FadeIn(tx("TinyTL: to save memory", 30, TEAL, (3, -2.4))))
            self.cue("so that the knowledge survives", FadeIn(tx("TinyVLA: so that the knowledge survives", 30, YELLOW, (3, -3))))


class S06(F):
    section, heading = 6, "Does it work?"

    def construct(self):
        with self.beat(0):
            self.show(tx("5 tasks, 100 demonstrations and 20 attempts each: success in \\%", 28, DIM, (0, 2.9)))
        v = VBars([("Diff. Policy", 35, DIM, "35"), ("S", 23, BLUE, "23"), ("B", 77, BLUE, "77"), ("H", 94, GREEN, "94"), ("OpenVLA", 68, RED, "68")], (-3.4, -.1), .9, 3.6, 1.35, 100, 26)
        with self.beat(1):
            self.show(v.base)
            self.cue("The large version: ninety-four", *v.grow(3))
            self.cue("OpenVLA: sixty-eight", *v.grow(4))
            self.cue("thirty-five", *v.grow(0))
        with self.beat(2):
            self.cue("Small: twenty-three", *v.grow(1))
            self.cue("Medium: seventy-seven", *v.grow(2))
            self.cue("So size does matter", FadeIn(tx("size matters", 28, BLUE, (-1.9, -3))))
        w = VBars([("simple", 0, RED, "0"), ("ACT-like", 13, YELLOW, "13"), ("diffusion", 94, GREEN, "94")], (4, -.1), 1.0, 3.6, 1.7, 100, 26)
        with self.beat(3):
            self.cue("They leave the head", FadeIn(w.base, tx("same head, another mouth", 30, TEAL, (4, 2.3))))
            self.cue("zero percent", *w.grow(0))
            self.cue("thirteen", *w.grow(1))
            self.cue("Diffusion: ninety-four", *w.grow(2))
        with self.beat(4):
            self.cue("A good head with a wrong", FadeIn(tx("the mouth matters as well", 28, YELLOW, (4, -3))))


class S07(F):
    section, heading = 7, "Out of the comfort zone"

    def construct(self):
        def room(x, name, a, b, m, la, lb):
            f = RoundedRectangle(width=3.2, height=3.6, corner_radius=.12, color=DIM, stroke_width=3).move_to([x, .6, 0])
            r = lambda dx, v, c, l: VGroup(Rectangle(width=.8, height=max(.03, 1.9 * v / m), stroke_width=0, fill_color=c, fill_opacity=1).move_to([x + dx, -.9, 0], aligned_edge=DOWN), tx(l, 26, c, (x + dx, -.65 + 1.9 * v / m)))
            return VGroup(f, tx(name, 30, INK, (x, 2.05))), r(-.65, a, GREEN, la), r(.65, b, RED, lb)
        X = [-5.1, -1.7, 1.7, 5.1]
        with self.beat(0):
            self.show(tx("TinyVLA", 28, GREEN, (-1.2, 2.85)), tx("OpenVLA", 28, RED, (1.2, 2.85)))
            f, a, b = room(X[0], "camera", 12, 3, 16, "12/16", "3/16")
            self.show(f)
            self.cue("twelve of sixteen", FadeIn(a))
            self.cue("OpenVLA in three", FadeIn(b))
        with self.beat(1):
            f = room(X[1], "light, clutter", 0, 0, 1, "", "")[0]
            self.cue("New background", FadeIn(f, tx("both hold up well", 26, YELLOW, (X[1], .5))))
        with self.beat(2):
            f, a, b = room(X[2], "place", 12, 13, 16, "12/16", "13/16")
            self.cue("moving the object to a place", FadeIn(f, a))
            self.cue("a touch better", FadeIn(b))
        with self.beat(3):
            f, a, b = room(X[3], "two arms", 47.8, 0, 76, "48\\%", "0\\%")
            self.cue("With two arms", FadeIn(f, a))
            self.cue("OpenVLA: zero", FadeIn(b))
            self.cue("never been trained", FadeIn(tx("never trained with two arms", 26, DIM, (4.7, -1.55))))
        with self.beat(4):
            self.cue("four different exams", FadeIn(tx("four different exams", 38, YELLOW, (0, -2.5))))


class S08(F):
    section, heading = 8, "Is that already ``tiny''?"

    def construct(self):
        X = lambda mb: -5.4 + 10.8 * (np.log10(mb) + 1) / 5
        with self.beat(0):
            self.show(Line([-6.2, 1.6, 0], [6.4, 1.6, 0], color=DIM, stroke_width=4), Dot([X(.256), 1.6, 0], .15, color=TEAL), tx("chip\\\\256 KB", 28, TEAL, (X(.256), .8)))
            self.cue("over a gigabyte", FadeIn(Dot([X(1300), 1.6, 0], .15, color=GREEN), tx("TinyVLA\\\\1.3 GB", 28, GREEN, (X(1300) - .4, .8))))
            self.play(FadeIn(Dot([X(7200), 1.6, 0], .15, color=RED), tx("OpenVLA\\\\7.2 GB", 28, RED, (X(7200) + .6, .8))), run_time=.3)
            self.play(FadeIn(tx("weights at one byte each (our numbers), logarithmic", 26, DIM, (0, 2.6))), run_time=.2)
            self.cue("measured on a large workstation", FadeIn(tx("14 ms: on a large workstation card (A6000)", 30, YELLOW, (0, -.5))))
        with self.beat(1):
            self.cue("it isn't tiny", FadeIn(eq(r"1.3\ \text{GB}\approx5{,}000\times256\ \text{KB}", size=46, at=(0, -1.4))))
        with self.beat(2):
            self.cue("A hundred demonstrations for each", FadeIn(tx("100 demonstrations for each new task", 30, DIM, (0, -2.2))))
        with self.beat(3):
            self.cue("But the direction counts", FadeIn(arrow((X(7200), 2.05), (X(1300), 2.05), YELLOW), DashedLine([X(1300) - .2, 2.05, 0], [X(30), 2.05, 0], color=YELLOW, stroke_width=4)))
            self.cue("what of it was necessary", FadeIn(tx("first: does it work? Then: what of it was necessary?", 34, YELLOW, (0, -3.1))))


class S09(F):
    section, heading = 9, "The lesson"

    def construct(self):
        with self.beat(0):
            loop = VGroup(Arc(radius=.55, start_angle=.6, angle=5.2, color=BLUE, stroke_width=7), Triangle(color=BLUE, fill_color=BLUE, fill_opacity=1).scale(.16).move_to([.46, -.3, 0]))
            self.cue("Look at how often it runs", FadeIn(loop.move_to([-5.3, 2, 0]), tx("not only how large: how often?", 36, BLUE, (.6, 2))))
        with self.beat(1):
            ice = VGroup(Square(.8, color=TEAL, stroke_width=6, fill_color=TEAL, fill_opacity=.3).move_to([-5.7, .3, 0]), Circle(radius=.35, color=YELLOW, stroke_width=6).move_to([-4.7, .3, 0]))
            self.cue("separate what you know", FadeIn(ice, tx("knowing may be frozen, doing is learned anew", 36, TEAL, (1.2, .3))))
        with self.beat(2):
            self.cue("the output format isn't", FadeIn(curve([(-6, -1.6), (-5.6, -1), (-5.1, -1.8), (-4.6, -1.1)], GREEN, 7), tx("words for sentences, trajectories for hands", 36, GREEN, (1.1, -1.4))))
        with self.beat(3):
            self.cue("There's one last paper", FadeIn(tx("next: smaller still, data from hobbyists,", 32, DIM, (0, -2.6))))
            self.cue("that you can print yourself", FadeIn(tx("on a robot from the printer", 32, YELLOW, (0, -3.2))))
