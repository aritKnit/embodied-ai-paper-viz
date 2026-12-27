"""OpenVLA: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/openvla.md
Build:   python tools/build_film.py openvla -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "openvla"
    domain = "embodied-ai"


def outline(at, s=1.0, c=GREEN):
    return VGroup(Polygon([-.4, .5, 0], [.4, .5, 0], [.32, -.5, 0], [-.32, -.5, 0], color=c, stroke_width=5), Arc(.25, -1.4, 2.8, color=YELLOW, stroke_width=8).move_to([.55, .05, 0])).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "A model that nobody can use"

    def construct(self):
        with self.beat(0):
            safe = VGroup(Square(2.2, color=DIM, stroke_width=8, fill_color=PANEL, fill_opacity=1), Circle(.4, color=DIM, stroke_width=6).shift(DOWN * .35), tx("55B", 44, PURPLE).shift(UP * .55)).move_to([-3.6, 1.2, 0])
            self.show(safe, tx("RT-2", 34, PURPLE, (-3.6, 2.7)))
            self.cue("The weights: secret", Indicate(safe[1], color=RED), FadeIn(tx("weights: secret", 30, RED, (-3.6, -.3))))
        with self.beat(1):
            self.cue("a nice video, and nothing", FadeIn(tx("your lab: a nice video, and nothing else", 32, DIM, (0, -1))))
        with self.beat(2):
            bx = VGroup(VMobject(color=BLUE, stroke_width=8).set_points_as_corners([[-1.1, .7, 0], [-1.1, -.9, 0], [1.1, -.9, 0], [1.1, .7, 0]]), tx("7B", 44, BLUE), Line([1.1, .7, 0], [1.9, 1.5, 0], color=BLUE, stroke_width=8)).move_to([3.8, 1.2, 0])
            self.cue("but open", FadeIn(bx, tx("OpenVLA", 34, BLUE, (3.6, 2.7))))
            self.cue("Weights, code, data", FadeIn(tx("weights, code, data", 30, GREEN, (3.6, -.3))))
        with self.beat(3):
            h = HBars([("RT-2-X, 55B", 50.6, PURPLE, "50.6\\%"), ("OpenVLA, 7B", 70.6, BLUE, "70.6\\%")], (0, -2.4), 5.5, .5, .8, 70.6, 32)
            self.cue("Seventy-one percent", *h.grow(1))
            self.cue("against fifty-one", *h.grow(0))


class S02(F):
    section, heading = 2, "Two eyes"

    def construct(self):
        with self.beat(0):
            im = photo((-5.2, .6), 2.4, 1.8, [cup((0, -.15), 1)])
            self.show(im)
            a, b = box("SigLIP", (-1.7, 1.8), 2.4, .9, BLUE, 34), box("DINOv2", (-1.7, -.6), 2.4, .9, GREEN, 34)
            self.cue("two different vision networks", FadeIn(a, b), *[GrowArrow(Arrow([-3.9, .6, 0], [-2.95, y, 0], buff=0, color=DIM)) for y in (1.8, -.6)])
        with self.beat(1):
            self.cue("what something is", FadeIn(tx("``cup''", 44, BLUE, (.9, 1.8))))
            self.cue("where something is", FadeIn(outline((.9, -.6))))
        with self.beat(2):
            self.cue("where it begins", FadeIn(tx("where does the handle begin?", 32, YELLOW, (-.6, -1.75))))
        with self.beat(3):
            g = VGroup(*[VGroup(Rectangle(width=.32, height=.6, stroke_width=0, fill_color=BLUE, fill_opacity=.9), Rectangle(width=.32, height=.6, stroke_width=0, fill_color=GREEN, fill_opacity=.9).shift(DOWN * .6)) for _ in range(5)]).arrange(RIGHT, buff=.12).move_to([3.1, .6, 0])
            self.cue("simply glued together", FadeIn(g, tx("per patch", 26, DIM, (3.1, 1.55))))
            L = box("Llama 2", (5.8, .6), 2, 1.4, PURPLE, 34)
            self.cue("language of Llama", FadeIn(L), GrowArrow(Arrow([4.25, .6, 0], [4.75, .6, 0], buff=0, color=DIM)))
            self.cue("seven tokens", FadeIn(tokens(7, (4.2, -2.6), YELLOW, .5, .1), Arrow([5.8, -.2, 0], [5.2, -2.2, 0], buff=0, color=DIM)))


class S03(F):
    section, heading = 3, "Two hundred and fifty-six words, sacrificed"

    def construct(self):
        with self.beat(0):
            self.cue("where do the bins begin", FadeIn(tx("7 numbers, 256 bins each: where do the bins begin and end?", 34, YELLOW, (0, 2.7))))
        rng = np.random.default_rng(1)
        d = np.clip(rng.normal(0, .42, 400), -1, 1)
        def hist(x0, y0, w, lo, hi, n, c):
            cnt, e = np.histogram(d, np.linspace(lo, hi, n + 1))
            u = w / n
            return VGroup(Line([x0, y0, 0], [x0 + w, y0, 0], color=DIM), *[Rectangle(width=u * .88, height=max(.01, 1.5 * k / cnt.max()), stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x0 + u * (i + .5), y0, 0], aligned_edge=DOWN) for i, k in enumerate(cnt)])
        with self.beat(1):
            A = hist(-6.4, .3, 6, -10, 10, 21, RED)
            self.cue("a single demonstration", FadeIn(A, Rectangle(width=.25, height=.12, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-.55, .3, 0], aligned_edge=DOWN), tx("one jerk", 26, RED, (-.9, .75))))
            self.cue("the same few bins", FadeIn(tx("smallest to largest: a few bins hold everything", 26, RED, (-3.4, -.15))))
        with self.beat(2):
            self.cue("a tenth of a millimetre", FadeIn(eq(r"\frac{20\ \mathrm{mm}}{256}\approx0.08\ \mathrm{mm}", size=44, color=GREEN, at=(-3.2, -1.2))))
            self.cue("almost a full millimetre", FadeIn(eq(r"\frac{200\ \mathrm{mm}}{256}\approx0.78\ \mathrm{mm}", size=44, color=RED, at=(3.2, -1.2))), FadeIn(tx("(our numbers)", 24, DIM, (0, -1.2))))
        with self.beat(3):
            B = hist(.6, .3, 6, -1, 1, 21, GREEN)
            self.cue("From the first to the ninety-ninth", FadeIn(B, tx("1st to 99th percentile: finely divided", 26, GREEN, (3.6, -.15))))
            V = VGroup(*[Square(.22, stroke_width=0, fill_color=DIM, fill_opacity=.5) for _ in range(44)]).arrange(RIGHT, buff=.05).move_to([0, -2.4, 0])
            self.cue("Llama has no room", FadeIn(V, tx("Llama's vocabulary", 26, DIM, (0, -2.05))))
            self.cue("the two hundred and fifty-six rarest", LaggedStart(*[q.animate.set_fill(YELLOW, .95) for q in V[36:]], lag_ratio=.08), FadeIn(tx("the 256 rarest words become actions", 30, YELLOW, (0, -2.95))))


class S04(F):
    section, heading = 4, "The policy, and what was unusual in training"

    def construct(self):
        with self.beat(0):
            bs, ar = flow([f"$a^{i}$" for i in range(1, 8)], 2.3, 1.1, .9, .5, [YELLOW] * 7, 36)
            self.cue("a chain of seven decisions", LaggedStart(*[FadeIn(m) for p in zip(bs, [*ar, VGroup()]) for m in p], lag_ratio=.15), t=1.2)
            self.cue("the sum of seven logarithms", FadeIn(eq(r"\log\pi_\theta(a|o,\ell)=\sum_{d=1}^{7}\log p_\theta(a^d\mid o,\ell,a^{1:d-1})", size=44, at=(0, 1))))
        with self.beat(1):
            self.cue("Nearly a million", FadeIn(tx("970,000 recordings, 64 graphics cards, 14 days", 34, at=(0, -.05))))
        S = [("224 pixels are enough", "Larger images bring nothing"), ("don't freeze the eye", "The eye has to learn"), ("27 passes over the data", "twenty-seven times")]
        with self.beat(2):
            for i in (0, 1):
                self.cue(S[i][1], FadeIn(box(S[i][0], (-4.5 + 4.5 * i, -1.5), 4.1, 1.1, GREEN, 32)))
            self.cue("not for millimetres", FadeIn(tx("trained for captions, not for millimetres", 28, DIM, (0, -2.5))))
        with self.beat(3):
            self.cue(S[2][1], FadeIn(box(S[2][0], (4.5, -1.5), 4.1, 1.1, GREEN, 32)))


class S05(F):
    section, heading = 5, "Your robot, your graphics card"

    def construct(self):
        with self.beat(0):
            self.cue("a hundred and sixty-three", FadeIn(tx("full training: 163 GB of memory", 36, RED, (0, 2.6))))
        W = Square(2.6, stroke_width=2, color=DIM, fill_color=DIM, fill_opacity=.35).move_to([-4.6, .5, 0])
        with self.beat(1):
            self.cue("Leave the large matrix", FadeIn(W, tx("$W$ (fixed)", 32, at=(-4.6, .5))))
            B_ = Rectangle(width=.16, height=2.6, stroke_width=0, fill_color=YELLOW, fill_opacity=.95).move_to([-2.2, .5, 0])
            A_ = Rectangle(width=2.6, height=.16, stroke_width=0, fill_color=GREEN, fill_opacity=.95).move_to([-.6, .5, 0])
            self.cue("two narrow ones", FadeIn(tx("+", 44, at=(-2.75, .5)), B_, A_, tx("$B$", 34, YELLOW, (-1.9, 1.5)), tx("$A$", 34, GREEN, (-.6, .85))))
        with self.beat(2):
            self.cue("Seventeen million", FadeIn(tx("4096 $\\times$ 4096: 17 million", 32, DIM, (3.9, 1.6))))
            self.cue("Two hundred and sixty thousand", FadeIn(tx("2 $\\times$ 4096 $\\times$ 32: 260,000", 32, YELLOW, (3.9, .9))))
            self.cue("one and a half percent", FadeIn(tx("1.6\\%", 60, GREEN, (3.9, -.05))))
            self.add(tx("(one matrix, our example)", 24, DIM, (3.9, -.65)))
        with self.beat(3):
            h = HBars([("full, 163 GB", 70, BLUE, "70\\%"), ("LoRA, 60 GB", 68, GREEN, "68\\%"), ("frozen eye", 47, RED, "47\\%"), ("last layer only", 30, RED, "30\\%")], (0, -2.35), 5, .36, .52, 70, 28)
            for i, ph in ((0, "Full training, seventy"), (1, "LoRA, sixty-eight"), (3, "it's thirty"), (2, "forty-seven")):
                self.cue(ph, *h.grow(i))


class S06(F):
    section, heading = 6, "Smaller numbers, and a strange dip"

    def construct(self):
        h = VBars([("16 bits, 17 GB", 71.3, BLUE), ("8 bits, 10 GB", 58.1, RED), ("4 bits, 7 GB", 71.9, GREEN)], (0, 0), 1.5, 2.2, 3, 71.9, 28)
        h.shift(UP * (.2 - h.base.get_y()) + LEFT * 2.2)
        with self.beat(0):
            for i, ph in enumerate(("Seventeen gigabytes", "eight bits: ten", "four bits: seven")):
                self.cue(ph, FadeIn(h.rows[i][0]))
            self.add(h.base)
        with self.beat(1):
            for i, ph in ((0, "seventy-one percent"), (2, "seventy-two"), (1, "fifty-eight")):
                self.cue(ph, *h.grow(i)[1:])
            self.cue("That can't be", FadeIn(tx("?", 80, RED, (-2.2, 2.75))))
        def line(y, hz, c, s):
            n = int(2 * hz) + 1
            return VGroup(Line([-3.6, y, 0], [5, y, 0], color=FAINT, stroke_width=4), *[Dot([-3.6 + 8.6 * k / (2 * hz), y, 0], .1, color=c) for k in range(n)], tx(s, 28, c, (-5.1, y)))
        with self.beat(2):
            self.cue("One point two decisions", FadeIn(line(-1.9, 1.2, RED, "8 bits: 1.2 Hz")))
            self.cue("Four bits: three", FadeIn(line(-1.3, 3, GREEN, "4 bits: 3 Hz")))
            self.cue("at five", FadeIn(line(-.7, 5, DIM, "data: 5 Hz")))
        with self.beat(3):
            self.cue("Each action was meant", FadeIn(tx("meant for 0.2 s, lasts 0.8 s", 34, RED, (0, -2.6))))
            self.cue("as good as the others", FadeIn(lines("corrected for time:", "as good as the others", size=30, color=GREEN, at=(4.7, 1.5), left=False)))
        with self.beat(4):
            self.cue("part of the model", FadeIn(tx("latency is part of the model", 40, YELLOW, (0, -3.3))))


class S07(F):
    section, heading = 7, "What it can do"

    def construct(self):
        with self.beat(0):
            h = HBars([("RT-1-X", 18.5, DIM, "19\\%"), ("Octo", 20, DIM, "20\\%"), ("RT-2-X", 50.6, PURPLE, "51\\%"), ("OpenVLA", 70.6, BLUE, "71\\%")], (0, 1.2), 6, .5, .75, 70.6, 32)
            self.cue("seventeen tasks", FadeIn(tx("WidowX: 17 tasks, 170 attempts", 30, DIM, (0, 2.85))))
            for i, ph in enumerate(("nineteen percent", "Octo: twenty", "fifty-one", "seventy-one")):
                self.cue(ph, *h.grow(i))
        with self.beat(1):
            self.cue("concepts from the web", FadeIn(tx("RT-2-X stays ahead on web concepts: OpenVLA forgets a bit", 32, PURPLE, (0, -.9))))
        with self.beat(2):
            self.cue("a single, narrow task", FadeIn(box("one narrow task: Diffusion Policy", (-3.4, -2), 6, 1, YELLOW, 32)))
            self.cue("several objects", FadeIn(box("many objects, language: OpenVLA", (3.4, -2), 6, 1, BLUE, 32)))
        with self.beat(3):
            self.cue("when language is needed", FadeIn(tx("language helps when language is needed", 38, GREEN, (0, -3.1))))


class S08(F):
    section, heading = 8, "Six times a second"

    def construct(self):
        with self.beat(0):
            h = HBars([("OpenVLA", 6, BLUE, "6 Hz"), ("ALOHA needs", 50, YELLOW, "50 Hz")], (0, 2.1), 6, .5, .8, 50, 34)
            self.cue("Six decisions per second", *h.grow(0))
            self.cue("ALOHA needs fifty", *h.grow(1))
        with self.beat(1):
            m = box("7 billion parameters", (0, .3), 4.4, 1, PURPLE, 34)
            self.show(m)
            T_ = tokens(7, (0, -.8), YELLOW, .5, .1)
            for i in range(7):
                self.play(m[0].animate.set_stroke(YELLOW if i % 2 == 0 else PURPLE), FadeIn(T_[i]), run_time=.35)
            c = Integer(7, font_size=64, color=RED).move_to([0, -1.75, 0])
            self.cue("chunks of fifty steps", FadeIn(c))
            v = ValueTracker(7)
            c.add_updater(lambda q: q.set_value(v.get_value()).move_to([-1.6, -1.75, 0]))
            self.play(v.animate.set_value(350), run_time=1.6)
            c.clear_updaters()
            self.show(tx("passes for one chunk", 32, RED, (1.4, -1.75)), t=.3)
        with self.beat(2):
            self.cue("a single image", FadeIn(tx("one image, no history, no joint angles, mostly below 90\\%", 32, DIM, (0, -2.5))))
        with self.beat(3):
            self.cue("They flow, all at once", FadeIn(tx("next: the actions flow, all at once", 36, GREEN, (0, -3.2))))


class S09(F):
    section, heading = 9, "What stays"

    def construct(self):
        with self.beat(0):
            self.cue("the workbench", FadeIn(box("the workbench of a whole community", (0, 2.2), 8, 1, BLUE, 36)))
            self.cue("parallel decoding and chunks", FadeIn(tx("successor recipe: parallel decoding and chunks", 32, DIM, (0, 1.2))))
        with self.beat(1):
            for i, (s, ph) in enumerate((("bins according to quantiles", "Bins according"), ("don't freeze the eye", "Don't freeze"), ("measure the clock rate before you blame the quantisation", "And measure"))):
                self.cue(ph, FadeIn(tx(f"{i + 1}.\\ \\ {s}", 40, GREEN).move_to([-5.6, -.1 - .95 * i, 0], aligned_edge=LEFT)))
