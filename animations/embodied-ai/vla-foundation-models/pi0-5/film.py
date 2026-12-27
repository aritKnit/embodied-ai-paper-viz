"""Pi Zero Point Five: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/pi0-5.md
Build:   python tools/build_film.py pi0-5 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "pi0-5"
    domain = "embodied-ai"


def cupboard(at, handles="v", c=INK, s=1.0):
    g = VGroup(Rectangle(width=2.6, height=1.7, color=c, stroke_width=4, fill_color=PANEL, fill_opacity=1), Line([0, .85, 0], [0, -.85, 0], color=c, stroke_width=3))
    if handles == "v":
        g.add(*[Line([x, .25, 0], [x, -.25, 0], color=YELLOW, stroke_width=8) for x in (-.25, .25)])
    else:
        g.add(*[Circle(.12, color=YELLOW, stroke_width=5).move_to([x, .5, 0]) for x in (-1, 1)])
    return g.scale(s).move_to([*at, 0])


JOINT = .3 * np.sin(np.pi * np.arange(50) / 49) + .015 * np.sin(5 * np.pi * np.arange(50) / 49)   # our example


def dct(x):
    n = len(x)
    k = np.arange(n)[:, None]
    M = np.sqrt((2 - (k == 0)) / n) * np.cos(np.pi * (np.arange(n) + .5) * k / n)
    return M @ x, M


class S01(F):
    section, heading = 1, "The demo and the neighbour's flat"

    def construct(self):
        with self.beat(0):
            a = cupboard((-3.8, 1.6), "v")
            self.show(a, tx("the training room", 30, GREEN, (-3.8, 2.85)))
            self.show(arm(at=(-5.2, -.9), scale=.9), t=.4)
            self.cue("The same table", Create(tick((-1.9, 1.6), GREEN, 1.5)))
        with self.beat(1):
            self.cue("Carry the robot over", FadeIn(tx("the neighbour's flat", 30, YELLOW, (3.6, 2.85))))
            self.cue("different handles", FadeIn(cupboard((3.6, 1.6), "o")), FadeIn(arm(at=(2.2, -.9), scale=.9)))
            self.cue("nobody's ever seen", FadeIn(tx("?", 60, RED, (5.6, 1.6))))
        with self.beat(2):
            self.cue("a trick and a skill", FadeIn(tx("a trick, or a skill?", 40, YELLOW, (0, -1.7))))
            self.cue("Three homes", FadeIn(tx("3 homes that weren't in the training, 10 to 15 minutes at a time", 32, at=(0, -2.4))))
        with self.beat(3):
            self.cue("the menu that it's fed", FadeIn(tx("almost the network of $\\pi_0$: a new menu, a new order", 32, GREEN, (0, -3.1))))


class S02(F):
    section, heading = 2, "Two point four percent"

    def construct(self):
        c = np.array([-3.4, .3, 0])
        parts = [(.024, YELLOW), (.33, BLUE), (.24, PURPLE), (.24, GREEN), (.166, DIM)]
        S, a = [], PI / 2 + .024 * PI
        for f, col in parts:
            S.append(AnnularSector(inner_radius=1.1, outer_radius=2.2, angle=-f * TAU, start_angle=a, stroke_width=2, stroke_color=BG, fill_color=col, fill_opacity=.85).shift(c))
            a -= f * TAU
        with self.beat(0):
            self.cue("four hundred hours", FadeIn(tx("mobile, two arms: 400 h, about 100 homes", 32, YELLOW, (0, 2.85))))
            self.cue("two point four percent", FadeIn(S[0]), FadeIn(tx("2.4\\%", 48, YELLOW, c[:2])))
        with self.beat(1):
            for i, (s, ph) in enumerate((("other robots, many homes", "Other robots"), ("laboratory data", "Then the laboratory"), ("web images and questions", "Then images from the web"), ("written notes: ``pick up the plate''", "And recordings in which"))):
                self.cue(ph, FadeIn(S[i + 1]), FadeIn(Square(.3, stroke_width=0, fill_color=parts[i + 1][1], fill_opacity=.9).move_to([.6, 1.7 - .7 * i, 0]), tx(s, 30).move_to([.95, 1.7 - .7 * i, 0], aligned_edge=LEFT)))
            self.add(tx("(shares of the other four: sketch)", 24, DIM, (3.3, -1.15)))
        with self.beat(2):
            self.cue("the day in the new kitchen", FadeIn(tx("the 2.4\\% are the cook's day in the new kitchen", 34, YELLOW, (0, -2.5))))
        with self.beat(3):
            self.cue("closes a different gap", FadeIn(tx("the bet: each source closes a different gap", 32, GREEN, (0, -3.2))))


class S03(F):
    section, heading = 3, "Compressing actions"

    def construct(self):
        with self.beat(0):
            self.cue("three hundred and fifty", FadeIn(tx("7 tokens $\\times$ 50 steps = 350, most of them superfluous", 34, RED, (0, 2.75))))
        with self.beat(1):
            self.cue("J PEG and M P three", FadeIn(tx("like JPEG and MP3: store the frequencies, not the values", 34, YELLOW, (0, 2.1))))
        pl = Plot((0, 49), (0, .35), 5, 2, (-3.7, .1), x="50 steps of one joint")
        C, M = dct(JOINT)
        q = np.round(100 * C)
        with self.beat(2):
            self.cue("the fifty values", FadeIn(pl), Create(pl.line(range(50), JOINT, BLUE, 5)))
            x0, w = .8, .115
            sc = 1.1 / np.abs(q).max()
            Bs = VGroup(*[Rectangle(width=w * .8, height=max(.015, abs(v) * sc), stroke_width=0, fill_color=GREEN if v else DIM, fill_opacity=.95).move_to([x0 + w * i, .1, 0], aligned_edge=DOWN if v >= 0 else UP) for i, v in enumerate(q)])
            self.cue("Convert them into cosine", FadeIn(Bs, tx("50 cosine waves, rounded", 28, DIM, (3.6, -1.4))))
            self.cue("eleven numbers are left", FadeIn(tx(f"{int((q != 0).sum())} of 50 are left", 34, GREEN, (4.6, 1.1))))
            r = M.T @ (q / 100)
            self.play(Create(DashedVMobject(pl.line(range(50), r, YELLOW, 4), num_dashes=40)), run_time=.6)
            self.cue("four numbers", FadeIn(tx("coarser rounding: " + str(int((np.round(10 * C) != 0).sum())), 28, DIM, (4.6, .65))))
        with self.beat(3):
            self.cue("That's FAST", FadeIn(eq(r"\hat c_k=\mathrm{round}(100\,c_k)\ \rightarrow\ \text{frequent pairs become one token}", size=38, at=(0, -2.3))))
            self.cue("a short, dense sentence", FadeIn(tx("FAST: actions as a short, dense sentence", 36, YELLOW, (0, -3.05))))


class S04(F):
    section, heading = 4, "First tokens, then flow"

    def construct(self):
        with self.beat(0):
            self.show(tx("why tokens again, when the flow is so lovely?", 38, YELLOW, (0, 2.7)))
        with self.beat(1):
            m = box("language model", (-4.4, 1.2), 3, 1, PURPLE, 32)
            f = box("fresh flow head", (-.2, 1.2), 3, 1, GREEN, 32)
            self.cue("attach a fresh flow head", FadeIn(m, f))
            self.cue("wild gradients", *[GrowArrow(Arrow([-1.75, 1.2 + d, 0], [-2.85, 1.2 + d + e, 0], buff=0, color=RED, stroke_width=6)) for d, e in ((.3, .25), (0, -.2), (-.3, .1))], m[0].animate.set_stroke(RED), FadeIn(tx("wild gradients", 28, RED, (-2.3, .35))))
            self.cue("With tokens", FadeIn(tx("tokens: learn fast", 32, GREEN, (4.4, 1.5))))
        with self.beat(2):
            self.cue("The flow is fast", FadeIn(tx("flow: runs fast, smooth", 32, GREEN, (4.4, .9))))
        with self.beat(3):
            a = Rectangle(width=8.4, height=.8, stroke_width=0, fill_color=PURPLE, fill_opacity=.85).move_to([-5.4, -.8, 0], aligned_edge=LEFT)
            b = Rectangle(width=2.4, height=.8, stroke_width=0, fill_color=GREEN, fill_opacity=.85).move_to([3, -.8, 0], aligned_edge=LEFT)
            self.cue("Two hundred and eighty thousand", GrowFromEdge(a, LEFT), FadeIn(tx("everything is text: 280,000 steps", 30, BG).move_to(a)))
            self.cue("eighty thousand steps", GrowFromEdge(b, LEFT), FadeIn(tx("+ flow: 80,000", 26, BG).move_to(b)))
            self.cue("The text loss stays", FadeIn(eq(r"\mathcal L=H(x,y)+", r"\alpha", r"\,\mathbb E\big\|f_\theta(a^{\tau,\omega},o,\ell)-(\omega-a)\big\|^2,\quad\alpha=10", size=42, at=(0, -2))))
            self.show(tx("(sign: $\\omega-a$, the opposite of $\\pi_0$)", 26, DIM, (0, -2.8)), t=.4)


class S05(F):
    section, heading = 5, "First say it, then do it"

    def construct(self):
        with self.beat(0):
            self.cue("tidy up the kitchen", FadeIn(bubble("tidy up the kitchen", (-4.3, 2.3), YELLOW, 32)))
        with self.beat(1):
            a, b, c = box("same weights", (-4.3, .6), 3, 1, PURPLE, 32), bubble("pick up the plate", (0, .6), YELLOW, 32), box("50 steps", (4.3, .6), 2.6, 1, GREEN, 32)
            self.cue("it writes a sentence", FadeIn(a, b), GrowArrow(Arrow([-2.75, .6, 0], [-1.65, .6, 0], buff=0, color=DIM)))
            self.cue("lets the movement flow", FadeIn(c), GrowArrow(Arrow([1.65, .6, 0], [2.95, .6, 0], buff=0, color=DIM)))
        with self.beat(2):
            self.cue("The same weights do both", FadeIn(eq(r"\pi_\theta(a,\hat\ell\mid o,\ell)=\pi_\theta(a\mid o,\hat\ell)\;\pi_\theta(\hat\ell\mid o,\ell)", size=44, at=(0, -.7))))
        with self.beat(3):
            R = [("say it, then do it", GREEN, 5), ("trained with it, not said", YELLOW, 4), ("never trained with it", RED, 2.4), ("GPT-4 as planner", DIM, 1.5)]
            def bar(i):
                s, c, w = R[i]
                y = -1.6 - .5 * i
                return FadeIn(tx(s, 28, at=(0, 0)).move_to([-.6, y, 0], aligned_edge=RIGHT), Rectangle(width=w, height=.34, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-.3, y, 0], aligned_edge=LEFT))
            self.cue("How much does it bring", bar(0))
            self.cue("and it gets worse", bar(2))
            self.cue("even if you only do it", bar(1))
            self.cue("cleverer", bar(3), FadeIn(tx("(ranking only, sketch)", 24, DIM, (4.7, -3.1))))


class S06(F):
    section, heading = 6, "The policy in this film"

    def construct(self):
        t = table([("", "sample", "$\\log\\pi$"), (("the sentence $\\hat\\ell$", PURPLE), "yes", ("exact", GREEN)), (("the movement $a$", GREEN), "yes", ("not available", RED))], (0, 1.7), (4, 2.4, 3.4), .75, 36)
        with self.beat(0):
            self.cue("The upper stage", FadeIn(t[0], t[1]))
            self.cue("The lower one", FadeIn(t[2]))
        with self.beat(1):
            self.cue("policy gradients for the thoughts", FadeIn(tx("rewards later: policy gradients for thoughts, something else for movement", 32, YELLOW, (0, .1))))
        with self.beat(2):
            a, b, c = box("large model", (-4.4, -1.6), 3, 1, PURPLE, 32), tokens(6, (0, -1.6), YELLOW, .4, .08), box("flow expert", (4.4, -1.6), 3, 1, GREEN, 32)
            self.cue("the tokens teach", FadeIn(a, b, tx("FAST tokens", 28, YELLOW, (0, -2.15))), GrowArrow(Arrow([-1.5, -1.6, 0], [-2.85, -1.6, 0], buff=0, color=YELLOW)))
            self.cue("the flow expert reads along", FadeIn(c), Create(CurvedArrow([-4.4, -1.05, 0], [4.4, -1.05, 0], angle=-.3, color=PURPLE)))
            self.cue("It doesn't look at the tokens", Create(DashedLine([2.85, -1.6, 0], [1.5, -1.6, 0], color=RED)), Create(cross((2.2, -1.6), RED, 1.4)), FadeIn(tx("otherwise it copies the answer", 30, RED, (3.4, -2.6))))


class S07(F):
    section, heading = 7, "How many homes does it take?"

    def construct(self):
        N = [3, 12, 22, 53, 82, 104]
        pl = Plot((0, 112), (0, 1.1), 8.6, 3.4, (0, .8), xt=N, x="homes in the training (heights: sketch)")
        f = lambda n: .82 - .5 * np.exp(-n / 34)
        with self.beat(0):
            self.show(pl, tx("points in strange homes", 28, DIM, (-3, 2.85)))
            for n, ph in zip(N, ("three, twelve", "twelve", "twenty-two", "fifty-three", "eighty-two", "a hundred and four")):
                self.cue(ph, FadeIn(pl.vline(n, FAINT)), t=.25, lead=.1)
        with self.beat(1):
            self.cue("rises, with every stage", Create(pl.line(N, [f(n) for n in N], YELLOW, 6)), *[FadeIn(pl.dot(n, f(n))) for n in N], t=1.4)
            self.cue("close to a model", FadeIn(pl.hline(.86, GREEN), tx("trained in the test homes", 28, GREEN, (-1.8, 2.05 + .35))))
        with self.beat(2):
            self.cue("one that's similar", FadeIn(tx("among a hundred homes, one is always similar", 34, YELLOW, (0, -2.2))))
        with self.beat(3):
            self.cue("A model that's trained only", FadeIn(pl.hline(.3, RED), tx("only this robot, all 104 homes", 28, RED, (2.4, -.42))))


class S08(F):
    section, heading = 8, "Which source does what?"

    def construct(self):
        cols, rows = ["known tests", "unknown objects", "drawers", "dishes"], ["without the web", "without other robots"]
        v = [[.1, .9, .75, .15], [.8, .6, .35, .9]]
        X = lambda j: -1.6 + 2.35 * j
        def cell(i, j):
            return Rectangle(width=2.2, height=.95, stroke_width=1, stroke_color=FAINT, fill_color=RED, fill_opacity=v[i][j]).move_to([X(j), 1.3 - 1.1 * i, 0])
        with self.beat(0):
            self.show(*[tx(c, 28, DIM, (X(j), 2.2)) for j, c in enumerate(cols)], tx(rows[0], 28, at=(-4.7, 1.3)))
            self.cue("hardly any difference", FadeIn(cell(0, 0)))
            self.cue("it doesn't find it", FadeIn(cell(0, 1)))
            self.cue("the web supplies the words", FadeIn(tx("the web supplies the words", 34, BLUE, (-3.3, -1.1))))
        with self.beat(1):
            self.cue("Without the other robots", FadeIn(tx(rows[1], 28, at=(-4.7, .2)), cell(1, 0), cell(1, 1)))
            self.cue("They supply the movements", FadeIn(tx("other robots supply the movements", 34, GREEN, (3.3, -1.1))))
        with self.beat(2):
            self.cue("For putting things in drawers", FadeIn(cell(0, 2), cell(1, 2)))
            self.cue("For the dishes", FadeIn(cell(0, 3), cell(1, 3), tx("(red: loss, sketch)", 24, DIM, (5.4, -.6))))
        with self.beat(3):
            self.cue("look at the individual tasks", FadeIn(tx("the average hides it: look at the individual tasks", 36, YELLOW, (0, -2.4))))


class S09(F):
    section, heading = 9, "Not finished"

    def construct(self):
        with self.beat(0):
            c = Rectangle(width=3, height=1.4, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-3.6, 1.5, 0])
            d = VGroup(Rectangle(width=2.6, height=1, color=YELLOW, stroke_width=4, fill_color=PANEL, fill_opacity=1), Line([-.4, 0, 0], [.4, 0, 0], color=YELLOW, stroke_width=8)).move_to([-3.6, 1.5, 0])
            self.show(c, d)
            self.until("it opens and closes")
            for k in range(4):
                self.play(d.animate.shift((DOWN * .5 + RIGHT * .5) * (1 if k % 2 == 0 else -1)), run_time=.45)
            self.cue("it has no memory", FadeIn(tx("no memory", 38, RED, (-3.6, -.1))))
        with self.beat(1):
            self.cue("points for partial success", FadeIn(tx("points for partial success, not ``the kitchen is tidy''", 32, DIM, (0, -.95))))
        with self.beat(2):
            self.cue("It was a menu", FadeIn(tx("not a new formula: a menu", 38, GREEN, (0, -1.9))))
        with self.beat(3):
            n = VGroup(Rectangle(width=2.6, height=2, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1), tx("already done:", 28).shift(UP * .5), tx("drawer", 30, GREEN).shift(DOWN * .2)).move_to([3.4, 1.4, 0])
            self.cue("What's missing is a memory", FadeIn(n))
            self.cue("zero point seven adds", FadeIn(tx("next: $\\pi_{0.7}$, a memory and precise commands", 34, YELLOW, (0, -2.8))))
