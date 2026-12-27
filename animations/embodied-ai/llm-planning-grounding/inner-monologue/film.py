"""Inner Monologue: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/inner-monologue.md
Build:   python tools/build_film.py inner-monologue -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "inner-monologue"
    domain = "embodied-ai"


def log(rows, at=(-6.4, 2.6), dy=.55, size=32):
    """Dialogue lines, aligned left. rows = (text, colour)."""
    return VGroup(*[tx(s, size, c).move_to([at[0], at[1] - dy * i, 0], aligned_edge=LEFT) for i, (s, c) in enumerate(rows)])


def can(at, s=1.0, c=RED):
    return VGroup(Rectangle(width=.4, height=.65, stroke_width=0, fill_color=c, fill_opacity=.95), Ellipse(width=.4, height=.12, stroke_width=0, fill_color=INK, fill_opacity=.8).shift(UP * .325)).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "The robot that doesn't notice"

    def construct(self):
        L = log((("1. find the can", INK), ("2. pick up the can", INK), ("3. bring it to the person", INK), ("4. let go", INK)), (-6.4, 2.4), .65, 36)
        c, g, p = can((.2, .3)), gripper((.2, 1.4), .9, .75), person((5.6, .75), .9, arms=((-.6, .35), (.5, .1)))
        with self.beat(0):
            self.show(Line([-1.2, -.05, 0], [6.6, -.05, 0], color=DIM, stroke_width=5), c, g, p, L[0])
            self.cue("Step two", FadeIn(L[1]), g.animate.shift(DOWN * .7))
            self.cue("slips off", g.animate.shift(UP * 1), Rotate(c, -PI / 2, about_point=[.4, 0, 0]))
            self.cue("Step three", FadeIn(L[2]))
            self.cue("drives off", g.animate.shift(RIGHT * 4), t=1.2)
            self.cue("holds out an empty", FadeIn(L[3]))
        with self.beat(1):
            self.cue("It just hasn't noticed", FadeIn(tx("it just hasn't noticed", 40, RED, (0, -1))))
        with self.beat(2):
            self.wipe()
            bs, ar = flow(["plan", "action", "world"], 1.6, 2.6, 1, 1.2, [YELLOW, BLUE, GREEN], 36)
            self.show(bs, ar)
            self.cue("open loop", FadeIn(tx("open loop", 40, RED, (0, 2.7))))
            self.cue("something always does", FadeIn(tx("works as long as nothing goes wrong", 32, DIM, (0, .6))))
        with self.beat(3):
            back = VGroup(poly([[3.8, 1, 0], [3.8, -1, 0], [-3.8, -1, 0]], RED, 6), Arrow([-3.8, -1, 0], [-3.8, 1.05, 0], buff=0, color=RED, stroke_width=6))
            self.cue("Feedback", Create(back), FadeIn(tx("measure, compare, correct", 36, RED, (0, -1.4))), t=1)
            self.cue("how do you feed", FadeIn(tx("how do you feed a measurement into a language model?", 40, YELLOW, (0, -2.6))))


class S02(F):
    section, heading = 2, "The channel is language"

    def construct(self):
        with self.beat(0):
            self.cue("a number", FadeIn(eq(r"e=\text{target}-\text{actual}", size=52, at=(0, 1.4))))
            self.cue("It reads", FadeIn(tx("a language model reads", 42, PURPLE, (0, -.2))))
        L = log((("Person: bring me a cola can", BLUE), ("Robot action: find the cola can", INK), ("Success: yes", GREEN), ("Robot action: pick up the cola can", INK), ("Success: no", RED), ("Robot action: pick up the cola can", YELLOW)), (-4.6, 2.3), .78, 38)
        with self.beat(1):
            self.wipe()
            self.show(*L[:3])
            self.cue("pick up the cola can", FadeIn(L[3]))
            self.cue("Success: no", FadeIn(L[4]))
        with self.beat(2):
            self.cue("Robot action: pick", FadeIn(L[5]))
            self.cue("people do it like that", FadeIn(tx("nobody programmed that", 32, DIM, (4, -1.6))))
        with self.beat(3):
            self.cue("No new training", FadeIn(tx("no new training, no new module", 36, at=(0, -2.5))))
            self.cue("inner monologue", FadeIn(tx("inner monologue", 46, YELLOW, (0, -3.3))))


class S03(F):
    section, heading = 3, "Three voices"

    def mic(self, x, name, c):
        return VGroup(RoundedRectangle(width=.7, height=1.1, corner_radius=.34, color=c, fill_color=c, fill_opacity=.5), Arc(.55, PI, PI, color=INK, stroke_width=4).shift(DOWN * .15), Line([0, -.7, 0], [0, -1.05, 0], color=INK, stroke_width=4), tx(name, 38, c, (0, 1.05))).move_to([x, 1.6, 0])

    def construct(self):
        X = [-4.5, 0, 4.5]
        with self.beat(0):
            M = [self.mic(x, n, c) for x, n, c in zip(X, ("success", "scene", "question"), (GREEN, BLUE, YELLOW))]
            self.show(*M)
        with self.beat(1):
            self.cue("Yes or no", FadeIn(tx("yes / no", 38, GREEN, (X[0], -.3))))
            self.cue("compares the images", FadeIn(tx("images before and after", 28, DIM, (X[0], -1))))
        with self.beat(2):
            self.cue("there's a cola can", FadeIn(tx("``a cola can, an apple,\\\\a sponge''", 34, BLUE, (X[1], -.4))))
            self.cue("without being asked", FadeIn(tx("after every step", 28, DIM, (X[1], -1.2))))
        with self.beat(3):
            self.cue("is the drawer open", FadeIn(tx("``is the drawer open?''", 34, YELLOW, (X[2], -.3))))
            self.cue("A person, or an", FadeIn(tx("a person or an image model answers", 26, DIM, (X[2], -1))))
            self.cue("active perception", FadeIn(tx("active perception", 38, YELLOW, (X[2], -1.8))))
        with self.beat(4):
            self.cue("always run", FadeIn(tx("sensors that always run", 34, at=(-2.25, -2.9))))
            self.cue("point at something", FadeIn(tx("a sensor you point", 34, YELLOW, (4.5, -2.9))))


class S04(F):
    section, heading = 4, "What is a ``no'' worth?"

    def construct(self):
        with self.beat(0):
            C = [Circle(.42, color=BLUE, fill_color=PANEL, fill_opacity=1).move_to([-5.8 + 1.7 * i, 2.1, 0]) for i in range(5)]
            self.show(*C, *[Line(C[i].get_right(), C[i + 1].get_left(), color=DIM) for i in range(4)], *[tx("0.7", 28).move_to(c) for c in C])
            self.cue("zero point seven to the", FadeIn(eq(r"0.7^5\approx0.17", size=56, color=RED, at=(-2.4, 1))))
        with self.beat(1):
            a, ok, no = np.array([-3.4, -1, 0]), np.array([1.6, 0, 0]), np.array([1.6, -2.3, 0])
            self.cue("a detector that notices", FadeIn(Dot(a, radius=.14), tx("try", 32, at=(-3.4, -.55))))
            self.cue("it works immediately", GrowArrow(Arrow(a, ok, buff=.15, color=GREEN)), FadeIn(tx("works: 0.7", 34, GREEN, (3, 0))))
            lp = CurvedArrow(a + DOWN * .15 + RIGHT * .1, a + DOWN * .15 + LEFT * .25, angle=-5, color=YELLOW, stroke_width=6)
            self.cue("it's noticed", Create(lp), FadeIn(tx("noticed: 0.27, again", 34, YELLOW, (-4.6, -2.4))))
            self.play(GrowArrow(Arrow(a, no, buff=.15, color=RED)), FadeIn(tx("overlooked: 0.03", 34, RED, (3.4, -2.3))), run_time=.5)
        with self.beat(2):
            self.cue("Zero point seven divided", FadeIn(eq(r"P=\frac{0.7}{1-0.27}\approx0.96", size=52, color=GREEN, at=(4.4, 1.7))))
            self.cue("eighty-one", FadeIn(eq(r"0.959^5\approx0.81", size=52, color=GREEN, at=(4.6, -1.2))))
        with self.beat(3):
            self.wipe()
            v = VBars([("nobody looks", .17, RED, "17\\%"), ("somebody looks", .81, GREEN, "81\\%")], (0, .2), 1.8, 3.6, 3.6, .9, 38)
            self.show(v)
            self.cue("The same gripper", FadeIn(tx("the same gripper, the same mistakes (our calculation)", 32, DIM, (0, -2.9))))


class S05(F):
    section, heading = 5, "The detector lies, too"

    def construct(self):
        with self.beat(0):
            t = table([["", "says ``yes''", "says ``no''"], ["it worked", ("carry on", GREEN), ("repeat for nothing", YELLOW)], ["it failed", ("carry on, empty hand", RED), ("try again", GREEN)]], (0, 1.3), (2.8, 4.4, 4), .95, 38)
            self.show(t[0], t[1][0], t[2][0])
            self.cue("It overlooks failures", FadeIn(t[2][1]))
            self.cue("reports failures that", FadeIn(t[1][2]))
            self.play(FadeIn(t[1][1], t[2][2]), run_time=.4)
        with self.beat(1):
            self.cue("more dangerous", FadeIn(tx("dangerous", 32, RED, (-2.2, -.7))))
            self.cue("only costs time", FadeIn(tx("costs time", 32, YELLOW, (3.6, -.7))))
        with self.beat(2):
            self.cue("the can is no longer", FadeIn(bubble("the can is no longer on the table", (0, -1.7), BLUE, 34)))
            self.cue("sensor fusion", FadeIn(tx("sensor fusion, with common sense for a covariance matrix", 34, YELLOW, (0, -2.9))))
        with self.beat(3):
            self.wipe()
            v = VBars([("scene only\\\\at the start", 20, DIM, "20\\%"), ("scene", 40, BLUE, "40\\%"), ("success", 40, GREEN, "40\\%"), ("both", 100, YELLOW, "100\\%")], (0, 0), 1.4, 3.6, 2.8, 100, 32)
            self.show(tx("stacking blocks, with disturbances", 32, DIM, (0, 2.95)), v.base, t=.3)
            self.cue("Only the scene", *v.grow(1), *v.grow(0))
            self.cue("Only the success", *v.grow(2))
            self.cue("Both: a hundred", *v.grow(3))


class S06(F):
    section, heading = 6, "The policy with a memory"

    def construct(self):
        with self.beat(0):
            self.cue("With SayCan", FadeIn(eq(r"\pi(\ell_t\mid i,\ \ell_{1:t-1})", size=48, color=DIM, at=(0, 2.4))))
            self.cue("on the whole history", FadeIn(eq(r"\pi(\ell_t\mid i,\ \ell_1,f_1,\dots,\ell_{t-1},f_{t-1})", size=48, color=YELLOW, at=(0, 1.5))))
        with self.beat(1):
            self.cue("Like the LSTM", FadeIn(box("LSTM: state $h$", (-3.6, -.1), 4, 1.2, DIM, 36), heat(np.random.default_rng(1).random((3, 9)), .34, (-3.6, -1.4), BLUE)))
            self.cue("only legible", FadeIn(box("text as state", (3.6, -.1), 4, 1.2, GREEN, 36), log((("picked up: no", INK), ("scene: can, apple", INK)), (2, -1.15), .5, 30)))
        with self.beat(2):
            self.cue("Please don't use", FadeIn(tx("Person: please don't use the apple", 30, BLUE).move_to([2, -2.15, 0], aligned_edge=LEFT)))
            self.cue("Nobody has planned", FadeIn(person((.9, -2.4), .6, BLUE)))
        with self.beat(3):
            self.cue("is believed", FadeIn(tx("the text gets longer, and whatever is in it is believed", 34, RED, (0, -3.45))))


class S07(F):
    section, heading = 7, "When somebody interferes"

    def construct(self):
        with self.beat(0):
            c, g = can((-3, .3)), gripper((-3, .2), .9, .75)
            self.show(g, c)
            h = person((2.5, -.3), 1.3, YELLOW, arms=((-1, .5), (.5, .1)))
            self.show(h, t=.4)
            self.cue("They take the can", c.animate.move_to([1.2, .45, 0]), t=.8)
            self.cue("a hundred and twenty", FadeIn(tx("120 attempts in the kitchen", 34, at=(0, -2.4))))
        G = [VBars([("", a, RED, f"{a}\\%"), ("", b, GREEN, s)], (x, .3), 1.1, 3, 1.5, 100, 30) for x, a, b, s in ((-4.4, 12.5, 33.3, "33\\%"), (0, 0, 75, "75\\%"), (4.4, 0, 44.4, "44\\%"))]
        for q in G:
            q.shift(UP * (-1.2 - q.base.get_y()))
        with self.beat(1):
            self.wipe()
            self.show(tx("with disturbances: SayCan, and with feedback", 32, DIM, (0, 2.9)), *[tx(n, 34, at=(x, -1.7)) for n, x in (("grasping", -4.4), ("driving", 0), ("drawers", 4.4))], *[q.base for q in G], t=.4)
            self.cue("twelve percent", FadeIn(*G[0].rows[0][1:3]))
            self.cue("For driving and", FadeIn(*G[1].rows[0][1:3], *G[2].rows[0][1:3]))
        with self.beat(2):
            self.cue("a third for grasping", *G[0].grow(1))
            self.cue("three quarters", *G[1].grow(1))
            self.cue("almost half", *G[2].grow(1))
        with self.beat(3):
            self.cue("fifty to seventy-five", FadeIn(tx("without disturbances, grasping: 50\\% $\\to$ 75\\%", 34, YELLOW, (0, -2.6))))
        with self.beat(4):
            self.cue("If the hand really can't", FadeIn(tx("if the hand can't do it, commentary doesn't help", 34, RED, (0, -3.3))))


class S08(F):
    section, heading = 8, "Things that nobody ordered"

    def construct(self):
        with self.beat(0):
            self.cue("no, stop, bring me", FadeIn(bubble("no, stop, bring me the apple instead", (-2.6, 2.3), BLUE, 34)))
            self.cue("back to the previous", FadeIn(bubble("back to the previous task", (2.9, 1.2), BLUE, 34, RIGHT)))
        with self.beat(1):
            self.cue("too heavy", FadeIn(bubble("too heavy: take another block", (-2.9, .1), GREEN, 34)))
            self.cue("speak Chinese", FadeIn(tx("instructions in Chinese", 34, YELLOW, (3.6, .1))))
            self.cue("which blocks are in", FadeIn(bubble("which blocks are in the bowl?", (2.9, -1), BLUE, 34, RIGHT)))
        with self.beat(2):
            self.cue("The closed loop only", FadeIn(tx("already in the language model", 36, PURPLE, (-2.8, -1.8))))
        with self.beat(3):
            self.cue("individual examples", FadeIn(tx("examples, not a statistic", 40, RED, (0, -2.9))))


class S09(F):
    section, heading = 9, "What remains"

    def construct(self):
        with self.beat(0):
            self.show(tx("the scene in the kitchen: partly described by people", 38, at=(0, 2.4)))
            self.cue("Not that the eye", FadeIn(tx("shows what a good eye would allow", 34, DIM, (0, 1.6))))
        with self.beat(1):
            bs, ar = ring(["do a step", "look", "is it done?"], (0, -.7), 3.2, 1.2, 2.6, .85, [BLUE, GREEN, YELLOW], 34)
            self.cue("In Gemini", FadeIn(bs, ar), FadeIn(tx("Gemini Robotics 1.5", 32, DIM, (5, .6))))
        with self.beat(2):
            self.wipe()
            self.cue("A formula", FadeIn(eq(r"P=\frac{p}{1-(1-p)\,d}", size=72, color=YELLOW, at=(0, 1.2))))
            self.cue("And a sentence", FadeIn(tx("the cheapest improvement for a robot:\\\\notice when it's gone wrong", 44, GREEN, (0, -1.2))))
