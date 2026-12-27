"""Gemini Robotics 1.5: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/gemini-robotics-1-5.md
Build:   python tools/build_film.py gemini-robotics-1-5 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "gemini-robotics-1-5"
    domain = "embodied-ai"


def sock(at, c, s=1.0):
    return VGroup(Polygon([-.18, .4, 0], [.18, .4, 0], [.18, -.1, 0], [.5, -.25, 0], [.45, -.45, 0], [-.18, -.4, 0], color=c, fill_color=c, fill_opacity=.9, stroke_width=2)).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Sort the laundry"

    def construct(self):
        with self.beat(0):
            self.show(tx("``Sort the laundry by colour''", 38, YELLOW, (0, 2.7)), arm(at=(-4.6, -.6), scale=1), *[sock((-1.6 + .45 * i, -.3 + .1 * (i % 2)), c) for i, c in enumerate((RED, INK, RED, INK))])
            for i, (s, ph) in enumerate((("white goes on the left", "White goes"), ("a red sock: to the right", "it's red"), ("take it at the edge", "Take hold"), ("slipped, again", "it's slipped"))):
                self.cue(ph, FadeIn(box(s, (4, 1.75 - .78 * i), 4, .64, (INK, RED, BLUE, YELLOW)[i], 28)), t=.4)
        with self.beat(1):
            fl, ar = flow(["image + sentence", "motor commands"], -1.7, 3.6, .8, 1.4, [BLUE, GREEN], 30)
            self.cue("into a single step", FadeIn(fl, ar))
        with self.beat(2):
            self.cue("it gets lost", FadeIn(tx("long tasks: it doesn't know where it is, and can't tell you", 32, RED, (0, -2.5))))
        with self.beat(3):
            self.cue("write down its thoughts", FadeIn(tx("language models write down their thoughts. Why not for movements?", 32, YELLOW, (0, -3.15))))


class S02(F):
    section, heading = 2, "A sentence between two movements"

    def construct(self):
        o, z, a = box("$o,\\ell$", (-5, 1.7), 2, 1, BLUE, 40), bubble("gripper left, above the red sock", (0, 1.7), YELLOW, 28), box("$a$", (5, 1.7), 2, 1, GREEN, 40)
        with self.beat(0):
            self.show(o, a, tx("embodied thinking", 34, YELLOW, (0, 2.75)))
            self.cue("it first outputs a sentence", FadeIn(z), GrowArrow(Arrow([-3.95, 1.7, 0], [-2.7, 1.7, 0], buff=0, color=DIM)))
            self.cue("the actions that go", GrowArrow(Arrow([2.7, 1.7, 0], [3.95, 1.7, 0], buff=0, color=DIM)))
        with self.beat(1):
            e = eq(r"\pi(a,z\mid o,\ell)=", r"\pi(z\mid o,\ell)", r"\;", r"\pi(a\mid o,\ell,z)", size=54, at=(0, .2))
            self.cue("two easy ones", FadeIn(e))
            self.cue("what should happen", e[1].animate.set_color(YELLOW), FadeIn(tx("the next second, in words", 28, YELLOW, (.4, -.55))))
            self.cue("how do I carry out", e[3].animate.set_color(GREEN), FadeIn(tx("one little sentence", 28, GREEN, (4.4, -.55))))
        with self.beat(2):
            self.cue("a hidden variable", FadeIn(tx("a hidden variable, but one that you can read", 34, at=(0, -1.6))))
            self.cue("the style variable in ACT", FadeIn(tx("ACT's style variable: unreadable", 28, DIM, (0, -2.15))))
        with self.beat(3):
            self.cue("The price is time", FadeIn(tx("the price is time: short thoughts, not before each movement", 32, RED, (0, -3))))


class S03(F):
    section, heading = 3, "Does thinking pay off?"

    def construct(self):
        with self.beat(0):
            D = [("ALOHA", .26, .55), ("two Frankas", .46, .58), ("Apollo", .48, .62)]
            self.show(Line([-6.2, -.3, 0], [.6, -.3, 0], color=DIM), tx("progress on long tasks (heights: sketch)", 26, DIM, (-2.8, 2.8)), t=.3)
            G, H = [], []
            for i, (n, a, b) in enumerate(D):
                x = -5 + 2.2 * i
                G.append(Rectangle(width=.7, height=3.6 * a, stroke_width=0, fill_color=DIM, fill_opacity=.9).move_to([x - .4, -.3, 0], aligned_edge=DOWN))
                H.append(Rectangle(width=.7, height=3.6 * b, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([x + .4, -.3, 0], aligned_edge=DOWN))
                self.add(tx(n, 28, at=(x, -.65)))
            self.play(*[GrowFromEdge(g, DOWN) for g in G], run_time=.6)
            self.cue("rises", *[GrowFromEdge(h, DOWN) for h in H])
            self.cue("Most clearly for ALOHA", Indicate(H[0], color=YELLOW), FadeIn(tx("with thinking", 28, YELLOW, (-1.1, -1.1)), tx("without", 28, DIM, (-4, -1.1))))
        with self.beat(1):
            g, b = gripper((2.7, 1.9), 1), bottle((2.7, 1.1), 1)
            self.show(g, b, Line([2, -.3, 0], [6.4, -.3, 0], color="#a16207", stroke_width=8))
            self.cue("A bottle slips", b.animate.move_to([2.7, .12, 0]), t=.5)
            self.cue("pick up the bottle", FadeIn(bubble("pick up the bottle", (5.1, 2.4), YELLOW, 26)))
            self.play(g.animate.shift(DOWN * 1), run_time=.5)
            self.play(VGroup(g, b).animate.shift(UP * .9), run_time=.6)
        with self.beat(2):
            self.cue("has to look at it", FadeIn(tx("whoever has to describe the situation has to look at it", 34, GREEN, (0, -2))))
        with self.beat(3):
            self.cue("a second output", FadeIn(tx("but the sentence is a second output, not a window into the network", 32, RED, (0, -2.9))))


class S04(F):
    section, heading = 4, "One model, three bodies"

    def construct(self):
        core = box("one model, same weights", (0, 2.3), 5.4, 1, PURPLE, 34)
        X = (-4.4, 0, 4.4)
        with self.beat(0):
            for x, ph, m, n in ((X[0], "ALOHA with its", VGroup(arm(at=(X[0] - .8, -.6), scale=.5), arm(at=(X[0] + .4, -.6), scale=.5)), "ALOHA"), (X[1], "Two large Franka", VGroup(arm(at=(X[1] - 1, -.6), scale=.75), arm(at=(X[1] + .5, -.6), scale=.75)), "Franka"), (X[2], "a humanoid", person((X[2], .15), .9), "Apollo")):
                self.cue(ph, FadeIn(m, tx(n, 30, at=(x, -1.05))))
            self.cue("the same model with", FadeIn(core), *[GrowArrow(Arrow([x * .3, 1.8, 0], [x, 1.4, 0], buff=0, color=DIM)) for x in X])
        with self.beat(1):
            self.cue("only ever demonstrated on ALOHA", Create(CurvedArrow([-3.6, -1.35, 0], [-.4, -1.35, 0], angle=.8, color=GREEN)), FadeIn(tx("shown here, done there: no demonstration", 32, GREEN, (2.8, -1.75))))
        with self.beat(2):
            self.cue("motion transfer", FadeIn(box("motion transfer", (0, -2.6), 4, .8, YELLOW, 32)))
        with self.beat(3):
            self.cue("a new architecture", FadeIn(tx("``a new architecture and a new training recipe'': not described further", 30, RED, (0, -3.35))))


class S05(F):
    section, heading = 5, "How would you prove it?"

    def construct(self):
        with self.beat(0):
            self.show(tx("you can't open the box, so what would you compare?", 38, YELLOW, (0, 2.7)))
        N = [("one robot", 1, DIM), ("all robots", 1.9, BLUE), ("all + motion transfer", 2.7, GREEN)]
        B = [(Rectangle(width=2, height=h, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-4 + 4 * i, -1, 0], aligned_edge=DOWN), tx(n, 30, at=(-4 + 4 * i, -1.35))) for i, (n, h, c) in enumerate(N)]
        with self.beat(1):
            self.show(Line([-6, -1, 0], [6, -1, 0], color=DIM), t=.3)
            self.cue("only on data of one robot", GrowFromEdge(B[0][0], DOWN), FadeIn(B[0][1]))
        with self.beat(2):
            self.cue("Second", GrowFromEdge(B[1][0], DOWN), FadeIn(B[1][1]))
            self.play(FadeIn(tx("the data", 32, BLUE, (-2, .9))), run_time=.4)
            self.cue("Third", GrowFromEdge(B[2][0], DOWN), FadeIn(B[2][1]))
            self.cue("the contribution of the mechanism", FadeIn(tx("the mechanism", 32, GREEN, (1.6, 1.4)), tx("(sketch)", 24, DIM, (4, -1.75))))
        with self.beat(3):
            self.cue("a medium amount of data", FadeIn(tx("helps the most with a medium amount of own data", 32, at=(0, -2.1))))
        with self.beat(4):
            self.cue("Alone, together", FadeIn(tx("alone, together, together plus trick", 38, YELLOW, (0, -2.9))))


class S06(F):
    section, heading = 6, "Two models, one agent"

    def construct(self):
        with self.beat(0):
            self.cue("Pack my suitcase", FadeIn(bubble("pack my suitcase for London", (-3.6, 2.5), YELLOW, 32)))
            self.cue("a matter for a search", FadeIn(tx("the weather? search the web", 30, DIM, (2.6, 2.5))))
        A, B = box("orchestrator: plans, searches, watches", (0, 1.1), 7.4, 1, PURPLE, 32), box("acting model: one short instruction", (0, -1), 7.4, 1, GREEN, 32)
        with self.beat(1):
            self.cue("The orchestrator", FadeIn(A))
            self.cue("the acting model", FadeIn(B), GrowArrow(Arrow([-2, .6, 0], [-2, -.5, 0], buff=0, color=DIM)), FadeIn(tx("next step", 28, DIM, (-3.1, .05))))
        with self.beat(2):
            self.cue("the planner was blind", FadeIn(tx("SayCan: blind", 30, RED, (5.4, 1.1))))
            self.cue("Has the step succeeded", GrowArrow(Arrow([2, -.5, 0], [2, .6, 0], buff=0, color=YELLOW)), FadeIn(tx("done?", 36, YELLOW, (3, .05))))
        with self.beat(3):
            c = Arc(.42, .6, 5, color=GREEN, stroke_width=5).move_to([5.2, -1, 0]).add_tip(tip_length=.15)
            self.cue("a closed loop", FadeIn(c, tx("50 Hz", 26, GREEN, (5.2, -1.75)), tx("seconds", 26, YELLOW, (4.2, .05))))
            self.cue("the sensor is a question", FadeIn(tx("the sensor of the outer loop is a question to a model", 34, YELLOW, (0, -2.7))))


class S07(F):
    section, heading = 7, "Where do agents fail?"

    def construct(self):
        u = 9 / 44.5
        def row(y, vals, name):
            g, x = [], -4
            for v, c in zip(vals, (RED, YELLOW, BLUE)):
                r = Rectangle(width=v * u, height=.9, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, y, 0], aligned_edge=LEFT)
                g.append(VGroup(r, tx(f"{v:g}", 28, BG).move_to(r)))
                x += v * u
            return g, lines(*name, size=26, at=(-5.6, y), left=False), tx(f"{sum(vals):g}\\%", 36, at=(x + .8, y))
        with self.beat(0):
            for i, (s, c) in enumerate((("plan wrong", RED), ("``done'' misjudged", YELLOW), ("movement wrong", BLUE))):
                self.show(Square(.3, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-4.6 + 3.5 * i, 2.7, 0]), tx(s, 30).move_to([-4.3 + 3.5 * i, 2.7, 0], aligned_edge=LEFT), t=.3)
        a, an, at_ = row(1.3, (25.5, 6, 13), ("ordinary", "model"))
        b, bn, bt = row(-.2, (9, 4, 9), ("specialised", "ER 1.5"))
        with self.beat(1):
            self.cue("twenty-five and a half", FadeIn(an, a[0]))
            self.cue("In six", FadeIn(a[1]))
            self.cue("In thirteen", FadeIn(a[2]))
            self.cue("forty-four and a half", FadeIn(at_))
        with self.beat(2):
            self.cue("nine, four, and nine", FadeIn(bn, *b))
            self.cue("Twenty-two", FadeIn(bt))
        with self.beat(3):
            self.cue("From twenty-five to nine", Indicate(a[0], color=RED, scale_factor=1.05), Indicate(b[0], color=RED, scale_factor=1.05))
            self.cue("A better plan", FadeIn(tx("same acting model, fewer movement errors: a better plan is easier to carry out", 28, GREEN, (0, -1.6))))
        with self.beat(4):
            self.cue("count by cause", FadeIn(tx("count failures by cause", 42, YELLOW, (0, -2.6))))


class S08(F):
    section, heading = 8, "Ninety percent in simulation"

    def construct(self):
        with self.beat(0):
            self.cue("more than ninety percent", FadeIn(tx("more than 90\\% of the test runs: in simulation", 38, YELLOW, (0, 2.7))))
        with self.beat(1):
            self.cue("twenty variants on two hundred", FadeIn(tx("20 variants $\\times$ 200 tasks = 4,000 runs: impossible on the robot", 32, at=(0, 2))))
        a, b = Line([-3, 1.1, 0], [-3, -1.9, 0], color=DIM, stroke_width=4), Line([3, 1.1, 0], [3, -1.9, 0], color=DIM, stroke_width=4)
        L, R = (.9, .4, -.2, -.9, -1.6), (.5, .1, -.6, -.9, -1.75)
        C = (GREEN, BLUE, YELLOW, PURPLE, RED)
        with self.beat(2):
            self.show(a, b, tx("simulation", 30, at=(-3, 1.4)), tx("reality", 30, at=(3, 1.4)))
            self.cue("whether the order agrees", *[FadeIn(Dot([-3, p, 0], .11, color=c), Dot([3, q, 0], .11, color=c), tx(n, 28, c, (-3.5, p))) for p, q, c, n in zip(L, R, C, "ABCDE")], *[Create(Line([-3, p, 0], [3, q, 0], color=c, stroke_width=4)) for p, q, c in zip(L, R, C)])
            self.cue("a much weaker requirement", FadeIn(tx("the values differ, the lines don't cross (sketch)", 28, DIM, (0, -2.3))))
        with self.beat(3):
            self.cue("check the ranking", FadeIn(tx("the Rubik's cube was a counterexample: check the ranking, again and again", 32, RED, (0, -3))))


class S09(F):
    section, heading = 9, "What remains open"

    def construct(self):
        with self.beat(0):
            self.cue("Being nimble", FadeIn(tx("nimbleness: no better than the last version", 34, RED, (0, 2.6))))
            self.cue("on the side of thinking", FadeIn(tx("new: thinking, and transfer", 34, GREEN, (0, 1.95))))
        with self.beat(1):
            l = Line([-3.4, .7, 0], [3.4, .7, 0], color=DIM, stroke_width=6)
            d = Dot([-3.4, .7, 0], .16, color=YELLOW)
            self.cue("a problem with time", FadeIn(l, d, tx("fast", 32, at=(-4.2, .7)), tx("reliable", 32, at=(4.4, .7)), tx("``is it done?''", 32, YELLOW, (0, 1.15))))
            self.cue("a trade-off", d.animate.move_to([1.2, .7, 0]), t=1)
        with self.beat(2):
            self.cue("A thought between image", FadeIn(tx("a thought between image and movement makes errors visible", 34, GREEN, (0, -.7))))
            self.cue("an agent is a control loop", FadeIn(tx("an agent is a control loop", 42, YELLOW, (0, -1.7))))
            self.cue("is it done", FadeIn(tx("only as good as its answer to ``is it done?''", 34, YELLOW, (0, -2.5))))
