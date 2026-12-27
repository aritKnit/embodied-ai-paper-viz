"""Gemini Robotics: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/gemini-robotics.md
Build:   python tools/build_film.py gemini-robotics -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "gemini-robotics"
    domain = "embodied-ai"


def cloud(at, s=1.0, c=PURPLE):
    g = VGroup(*[Circle(r, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, y, 0]) for x, y, r in ((-.7, 0, .45), (0, .25, .65), (.75, 0, .5), (0, -.1, .5))])
    return g.scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Where would you grasp it?"

    def construct(self):
        m = cup((-3.4, .8), 3.2)
        with self.beat(0):
            self.show(m)
            self.cue("A mug", FadeIn(bubble("a mug", (1, 2.4), BLUE, 34)))
            self.cue("For drinking", FadeIn(bubble("for drinking", (4.2, 2.4), BLUE, 34)))
        with self.beat(1):
            p = np.array([-2.08, .95, 0])
            self.cue("show me the pixel", FadeIn(tx("where? from which angle?", 36, YELLOW, (2.4, 1.2))))
            self.cue("from which angle", FadeIn(Dot(p, .13, color=RED)), GrowArrow(Arrow(p + np.array([1.5, .8, 0]), p, buff=.12, color=RED, stroke_width=7)))
        with self.beat(2):
            for i, (s, ph) in enumerate((("pointing", "Pointing at things"), ("boxes in 3D", "Estimating boxes"), ("predicting a path", "Predicting a path"), ("same point, two cameras", "Recognising the same"))):
                self.cue(ph, FadeIn(box(s, (.7 + 3.7 * (i % 2), .1 - 1.1 * (i // 2)), 3.5, .85, GREEN, 28)))
            self.show(tx("embodied reasoning: places in the world, not words about it", 32, GREEN, (0, -2.1)), t=.4)
        with self.beat(3):
            self.cue("first teach the big model", FadeIn(tx("the bet: teach this first, then the way to acting is short", 34, YELLOW, (0, -3))))


class S02(F):
    section, heading = 2, "Testing understanding without a robot"

    def construct(self):
        with self.beat(0):
            self.show(Rectangle(width=4, height=2.4, color=INK, stroke_width=3).move_to([-4, 1.4, 0]), bottle((-4.9, 1), 1.2), VGroup(Ellipse(width=.6, height=.2, color=RED, fill_color=RED, fill_opacity=1)).move_to([-3, .6, 0]))
            self.cue("Which of the marked paths", *[Create(CurvedArrow([-3, .75, 0], e, angle=a, color=c, tip_length=.15)) for e, a, c in (([-4.9, 2, 0], .9, GREEN), ([-5.7, .8, 0], -.5, YELLOW), ([-2.3, 2.3, 0], .4, BLUE), ([-3.9, .4, 0], -.4, PURPLE))])
            self.cue("Four options", FadeIn(tx("400 questions, four options", 30, DIM, (-4, -.15))))
        h = HBars([("guessing", 25, DIM, "25\\%"), ("quick answer", 48.3, BLUE, "48.3\\%"), ("step by step", 54.8, GREEN, "54.8\\%")], (2.7, 1.4), 3.6, .5, .85, 54.8, 30)
        with self.beat(1):
            self.cue("Guessing gives a quarter", *h.grow(0))
        with self.beat(2):
            self.cue("from forty-eight", *h.grow(1))
            self.cue("fifty-five percent", *h.grow(2))
            self.cue("a quick answer", FadeIn(tx("something in the model doesn't come out in a quick answer", 32, YELLOW, (0, -1))))
        with self.beat(3):
            self.cue("Gemini Robotics E R", FadeIn(tx("Gemini Robotics-ER: trained further for pointing and 3D boxes", 32, PURPLE, (0, -1.9))))
            for i, (ph, c, s) in enumerate((("well ahead on two", GREEN, "ahead"), ("of three tests", GREEN, "ahead"), ("On the third", RED, "an open model wins"))):
                self.cue(ph, FadeIn(box(s, (-3.8 + 3.8 * i, -2.8), 3.5, .8, c, 28)), t=.4)


class S03(F):
    section, heading = 3, "The model writes the program"

    def construct(self):
        with self.beat(0):
            p, c = code("box = detect_object('banana')", "move_gripper_to(box.center)", "close_gripper()", "move_gripper_to(bowl)", size=22, at=(-3.5, 1.6))
            self.show(p)
            for l, ph in zip(c, ("Detect object", "Move gripper to", "Close gripper", "write a program")):
                self.cue(ph, FadeIn(l), t=.4)
            self.add(tx("(illustration)", 24, DIM, (-3.5, -.12)))
        h = HBars([("Gemini", 27, DIM, "27\\%"), ("the ER version", 53, PURPLE, "53\\%"), ("+ 10 examples", 65, GREEN, "65\\%"), ("real, zero-shot", 25, YELLOW, "25\\%")], (3.5, 1.5), 2.7, .46, .78, 65, 28)
        with self.beat(1):
            self.cue("twenty-seven percent", *h.grow(0))
            self.cue("in fifty-three", *h.grow(1))
        with self.beat(2):
            self.cue("No gradient, no training", FadeIn(tx("ten demonstrations, as text in the prompt: no gradient", 32, GREEN, (0, -.6))))
            self.cue("to sixty-five", *h.grow(2))
        with self.beat(3):
            self.cue("only twenty-five percent", *h.grow(3))
            d = Polygon([-.4, .9, 0], [.4, .9, 0], [.3, .2, 0], [1, -1, 0], [-1, -1, 0], [-.3, .2, 0], color=PURPLE, fill_color=PURPLE, fill_opacity=.4, stroke_width=4).scale(.75).move_to([-4.2, -2.1, 0])
            self.cue("folding a dress: zero", FadeIn(d, tx("0\\%", 56, RED, (-2.4, -2.1))))
            self.cue("a model that itself", FadeIn(tx("you need a model that outputs movements", 34, YELLOW, (2.4, -2.1))))


class S04(F):
    section, heading = 4, "Too large for the robot, too slow for the hand"

    def construct(self):
        with self.beat(0):
            cl, r = cloud((-4.6, 1.9), 1.1), arm(at=(4.2, 1), scale=.75)
            self.show(cl, tx("large model", 26, BG, (-4.6, 2)), r)
            d = Dot([-3.3, 1.9, 0], .13, color=YELLOW)
            self.cue("One request there and back", FadeIn(d, tx("there and back: under 160 ms", 32, YELLOW, (0, 2.6))), Create(DashedLine([-3.3, 1.9, 0], [3.4, 1.9, 0], color=FAINT)))
            self.play(d.animate.move_to([3.4, 1.9, 0]), run_time=.8)
            self.play(d.animate.move_to([-3.3, 1.9, 0]), run_time=.8)
        with self.beat(1):
            self.cue("every twenty milliseconds", FadeIn(tx("the hand: a new command every 20 ms", 32, GREEN, (-1.2, .6))))
            self.cue("eight times too slow", FadeIn(tx("8 times too slow", 32, RED, (-1.2, 0))))
        with self.beat(2):
            self.cue("a compressed thought", Indicate(d, scale_factor=2), FadeIn(tx("a compressed thought", 30, YELLOW, (0, 1.45))))
            self.cue("the action decoder", FadeIn(box("action decoder, 50 Hz", (4.6, .2), 3.6, .8, GREEN, 28)))
        with self.beat(3):
            u = 10 / 25
            S = VGroup(*[Rectangle(width=u * .9, height=.5, stroke_width=0, fill_color=GREEN, fill_opacity=.85).move_to([-5 + u * (i + .5), -1.9, 0]) for i in range(25)])
            w = Rectangle(width=12.5 * u, height=.35, stroke_width=0, fill_color=RED, fill_opacity=.8).move_to([-5, -1.2, 0], aligned_edge=LEFT)
            self.cue("a quarter of a second", FadeIn(w, tx("250 ms from seeing to acting", 26, BG).move_to(w)))
            self.cue("the actions come in chunks", FadeIn(S))
            self.cue("about thirteen steps", *[q.animate.set_fill(YELLOW) for q in S[:13]], FadeIn(eq(r"\lceil 0.25/0.02\rceil=13\ \text{steps to bridge}", size=42, color=YELLOW, at=(0, -2.8))))


class S05(F):
    section, heading = 5, "What we aren't told"

    def construct(self):
        L = [("loss", 0), ("parameters", 0), ("learning rate", 0), ("the small decoder", 0), ("data: thousands of hours, 12 months", 1), ("two-armed robots", 1), ("mixed with web, code, image questions", 1), ("actions in chunks", 1)]
        g = VGroup(*[VGroup(tx(s, 30).move_to([-6, 2.6 - .55 * i, 0], aligned_edge=LEFT)) for i, (s, _) in enumerate(L)])
        def val(i):
            return tx("known" if L[i][1] else "not disclosed", 30, GREEN if L[i][1] else RED, (3.4, 2.6 - .55 * i))
        with self.beat(0):
            self.cue("the formula of the loss", FadeIn(g[0], val(0)))
            self.cue("How many parameters", FadeIn(g[1], val(1)))
            self.cue("which learning rate", FadeIn(g[2], val(2)))
            self.cue("the small decoder", FadeIn(g[3], val(3)))
        with self.beat(1):
            for i, ph in ((4, "thousands of hours"), (5, "two-armed robots"), (6, "Mixed with web"), (7, "actions in chunks")):
                self.cue(ph, FadeIn(g[i], val(i)))
        with self.beat(2):
            self.cue("trained by imitation", FadeIn(tx("imitation, conditioned on image and sentence; $\\log\\pi$: unknown", 32, YELLOW, (0, -2.1))))
        with self.beat(3):
            self.cue("is a report", FadeIn(tx("a paper you can't rebuild is a report", 38, at=(0, -2.8))))
            self.cue("our own choice", FadeIn(tx("in our code sheet: the head from $\\pi_0$, marked as our choice", 28, DIM, (0, -3.35))))


class S06(F):
    section, heading = 6, "Three kinds of new"

    def construct(self):
        with self.beat(0):
            self.show(tx("new in what way?", 40, YELLOW, (0, 2.7)))
        X, C = (-4.4, 0, 4.4), (BLUE, GREEN, PURPLE)
        with self.beat(1):
            f = photo((-4.4, .9), 2.8, 1.9, [cup((0, -.15), .9), Circle(.18, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([.8, -.4, 0]), Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=1).scale(.18).move_to([-.8, -.4, 0])], BLUE)
            f[0].set_fill("#3b2f4a")
            self.cue("New to look at", FadeIn(f, tx("looks", 34, BLUE, (-4.4, -.45))))
            self.cue("New in the wording", FadeIn(bubble("dobla el vestido", (0, 1.5), GREEN, 30), bubble("fodl the dress", (0, .4), GREEN, 30), tx("words", 34, GREEN, (0, -.45))))
            self.cue("New in the movement", FadeIn(photo((4.4, .9), 2.8, 1.9, [cup((-.8, -.3), .8).set_opacity(.25), cup((.7, -.1), .8), Arrow([-.5, -.2, 0], [.4, -.1, 0], buff=0, color=YELLOW)], PURPLE), tx("movement", 34, PURPLE, (4.4, -.45))))
        with self.beat(2):
            self.cue("Spanish is an abyss", FadeIn(tx("Spanish: an abyss for a robot model, nothing at all for a language model", 32, GREEN, (0, -1.4))))
        with self.beat(3):
            self.cue("ahead of the comparison", FadeIn(tx("85 tasks: ahead on all three", 34, at=(0, -2.2))))
            self.cue("Zero is a different", FadeIn(tx("zero is a different quality from ``a bit worse''", 36, YELLOW, (0, -2.95))))


class S07(F):
    section, heading = 7, "Origami"

    def construct(self):
        with self.beat(0):
            P = [Polygon([-1, 0, 0], [0, 1, 0], [1, 0, 0], [0, -1, 0], color=YELLOW, fill_color=YELLOW, fill_opacity=.6, stroke_width=4), Polygon([-1, .5, 0], [1, .5, 0], [0, -.6, 0], color=YELLOW, fill_color=YELLOW, fill_opacity=.6, stroke_width=4),
                 VGroup(Polygon([-.8, .4, 0], [.8, .4, 0], [0, -.7, 0], color=YELLOW, fill_color=YELLOW, fill_opacity=.6, stroke_width=4), Polygon([-.8, .4, 0], [-.7, 1.1, 0], [-.15, .4, 0], color=YELLOW, fill_color=YELLOW, fill_opacity=.9, stroke_width=4), Polygon([.8, .4, 0], [.7, 1.1, 0], [.15, .4, 0], color=YELLOW, fill_color=YELLOW, fill_opacity=.9, stroke_width=4), Dot([-.25, .1, 0], .05, color=BG), Dot([.25, .1, 0], .05, color=BG))]
            self.until("Fold a fox")
            for i, p in enumerate(P):
                self.play(FadeIn(p.move_to([-5 + 2.4 * i, 1.8, 0])), run_time=.5)
            self.cue("Pack a lunch box", FadeIn(box("lunch box: over 2 minutes", (4, 1.8), 4.4, 1, BLUE, 30)))
        t = table([("", "2,000 to 5,000 demos each", "pretraining"), ("both", "yes", "yes"), ("demos alone", "yes", ("no", RED))], (-2, -.7), (2.6, 4.2, 2.4), .7, 30)
        with self.beat(1):
            self.cue("between two and five", FadeIn(t[0], t[1]))
            self.cue("seventy-nine percent", FadeIn(tx("79\\% (lunch box: 100)", 36, GREEN, (4.7, -.7))))
        with self.beat(2):
            self.cue("without the pretraining", FadeIn(t[2]))
            self.cue("Zero percent", FadeIn(tx("0\\%, on all six", 36, RED, (4.7, -1.4))))
        with self.beat(3):
            self.cue("It needs both", FadeIn(tx("broad ability and special practice: it needs both", 36, YELLOW, (0, -2.7))))


class S08(F):
    section, heading = 8, "Quickly something new"

    def construct(self):
        with self.beat(0):
            self.show(tx("100 demonstrations: 15 to 60 minutes of work", 34, at=(0, 2.7)))
            v = [.95, .9, .85, .8, .78, .75, .73, .5]
            self.show(Line([-5, -.4, 0], [5, -.4, 0], color=DIM), t=.3)
            B = [Rectangle(width=.8, height=2.4 * x, stroke_width=0, fill_color=GREEN if x > .7 else RED, fill_opacity=.85).move_to([-4.2 + 1.2 * i, -.4, 0], aligned_edge=DOWN) for i, x in enumerate(v)]
            self.cue("On seven of eight", *[GrowFromEdge(b, DOWN) for b in B])
            self.cue("over seventy percent", Create(DashedLine([-5, 1.28, 0], [5, 1.28, 0], color=YELLOW)), FadeIn(tx("70\\%", 28, YELLOW, (5.5, 1.28)), tx("(bar heights: sketch)", 24, DIM, (0, -.75))))
        with self.beat(1):
            self.cue("pour the lettuce", FadeIn(tx("easy tasks: small models do just as well", 30, DIM, (0, -1.35))))
        with self.beat(2):
            self.cue("sixty-three percent", FadeIn(tx("two Franka arms, after adaptation: 63\\%", 32, BLUE, (0, -2))))
        with self.beat(3):
            self.cue("you don't put a hot pan", FadeIn(tx("safety: would you put a hot pan next to a child?", 34, YELLOW, (0, -2.7))))
            self.cue("It's about judgement", FadeIn(tx("judgement, not force limits", 30, DIM, (0, -3.25))))


class S09(F):
    section, heading = 9, "What you can take from it"

    def construct(self):
        a, b = box("understanding: large, may be slow", (-3.9, 1.8), 5.4, 1.4, PURPLE, 32), box("movement: small, fast", (4.1, 1.8), 4.4, 1, GREEN, 32)
        with self.beat(0):
            self.cue("Understanding needs size", FadeIn(a))
            self.cue("Movement needs speed", FadeIn(b))
            self.cue("a compressed thought", GrowArrow(Arrow([-1.15, 1.8, 0], [1.85, 1.8, 0], buff=0, color=YELLOW)), FadeIn(tx("a thought", 28, YELLOW, (.3, 2.2))))
        with self.beat(1):
            for i, (s, ph) in enumerate((("the network drops out?", "What if the network"), ("how old may the thought be?", "How old may"), ("nothing comes: what does the reflex do?", "What does the reflex"))):
                self.cue(ph, FadeIn(tx(s, 34, RED, (0, .3 - .65 * i))))
        with self.beat(2):
            self.cue("to think before acting", FadeIn(tx("next: think before acting, and transfer between bodies", 36, GREEN, (0, -2.5))))
