"""SayCan: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/saycan.md
Build:   python tools/build_film.py saycan -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "saycan"
    domain = "embodied-ai"


SK = ["pick up the sponge", "put down the sponge", "find a sponge", "go to the table"]


class S01(F):
    section, heading = 1, "``I spilled my drink, can you help?''"

    def construct(self):
        with self.beat(0):
            p = person((-5.8, -.6), 1.1)
            self.show(p, cup((-4.7, -1.2), .8).rotate(-PI / 2), Ellipse(width=1.3, height=.25, stroke_width=0, fill_color=BLUE, fill_opacity=.6).move_to([-3.8, -1.45, 0]))
            for i, (s, ph) in enumerate((("you could use a vacuum cleaner", "you could use"), ("do you want me to find you a cleaner?", "do you want me"), ("I'm sorry, I didn't mean to spill it", "I'm sorry"))):
                self.cue(ph, FadeIn(bubble(s, (1.2, 2.4 - 1.15 * i), PURPLE, 32, RIGHT)))
        with self.beat(1):
            a = arm((2, -1.1, -.9), (-1.9, -3.1), scale=1)
            self.cue("there's a robot", FadeIn(a))
            for i, (s, ph) in enumerate((("pick up a sponge", "pick up a sponge"), ("go to a table", "drive to a table"), ("put things down", "put things down"))):
                self.cue(ph, FadeIn(box(s, (2.6, -1.3 - .75 * i), 3.8, .6, GREEN, 28)), t=.4)
        with self.beat(2):
            self.wipe()
            l = box("language model", (-3.6, 1.3), 4.2, 1.3, PURPLE, 40)
            self.show(l)
            self.cue("a million household tips", FadeIn(tx("knows a million household tips", 32, at=(-3.6, .2))))
            self.cue("never been in this kitchen", FadeIn(tx("never been in this kitchen", 32, RED, (-3.6, -.5))))
        with self.beat(3):
            r = box("robot", (3.6, 1.3), 4.2, 1.3, GREEN, 40)
            self.cue("knows exactly", FadeIn(r, tx("knows what it can do", 32, at=(3.6, .2))))
            self.cue("doesn't understand", FadeIn(tx("doesn't understand the sentence", 32, RED, (3.6, -.5))))
            self.cue("two halves", FadeIn(tx("two halves of an intelligence", 42, YELLOW, (0, -2.2))))


class S02(F):
    section, heading = 2, "Don't ask, let it choose"

    def construct(self):
        with self.beat(0):
            b = box("``wipe up with a cloth''", (0, 1.6), 6, 1.2, PURPLE, 40)
            self.cue("wipe up with a cloth", FadeIn(b))
            self.cue("there isn't a skill", Create(cross((0, 1.6), s=3)), FadeIn(tx("no such skill", 36, RED, (0, .4))))
        with self.beat(1):
            self.wipe()
            self.cue("Let it grade", FadeIn(tx("don't let it write, let it grade", 48, YELLOW, (0, .5))), t=.5)
        R = [("pick up the sponge", .9), ("go to the table", .4), ("find a sponge", .55), ("pick up the apple", .06), ("put down the apple", .03)]
        h = HBars([(n, v, YELLOW, " ") for n, v in R], (-.3, .3), 5.5, .5, .85, 1, 34)
        with self.beat(2):
            self.wipe()
            self.show(*[r[0] for r in h.rows], *[r[1] for r in h.rows])
            self.cue("Five hundred and fifty-one", FadeIn(tx("551 skills, each with a name", 34, GREEN, (0, 2.9))))
            self.cue("how probable would", FadeIn(eq(r"p(\ell\mid i)=\prod_k p_{LM}(w_k\mid i,\text{history},w_{<k})", size=44, at=(0, -2.5))))
        with self.beat(3):
            self.cue("assign a probability", *[GrowFromEdge(r[2], LEFT) for r in h.rows], FadeIn(tx("lengths: illustration", 24, DIM, (5.2, -1.6))), t=1)
            self.cue("It can only distribute", FadeIn(tx("votes, only among the possible", 36, YELLOW, (0, -3.4))))


class S03(F):
    section, heading = 3, "The value function knows the room"

    def construct(self):
        im = photo((-3.6, .6), 5, 3.6, [Circle(.32, stroke_width=0, fill_color=RED, fill_opacity=.95).move_to([-.4, -.35, 0])])
        with self.beat(0):
            self.show(im)
            self.cue("the sponge is in the other", FadeIn(tx("an apple. The sponge: in the other room", 32, YELLOW, (-3.6, -1.7))))
            g = gripper((-2.6, 1.6), .9, .6)
            self.cue("it grabs thin air", FadeIn(g), t=.3)
            self.play(g.animate.shift(DOWN * 1.2), run_time=.5)
        with self.beat(1):
            self.cue("The value function", FadeIn(tx("the value function", 44, GREEN, (3.6, 2.5))))
        with self.beat(2):
            self.cue("One point, if", FadeIn(eq(r"r\in\{0,1\},\quad\gamma=1", size=44, at=(3.6, 1.6))))
            self.cue("The expected number", FadeIn(eq(r"V(s,\ell)=\mathbb E\Big[\sum_t r_t\Big]", size=44, at=(3.6, .5))))
            self.cue("the probability of success", FadeIn(eq(r"=P(\text{success}\mid s,\ell)", size=44, color=YELLOW, at=(3.6, -.6))))
        with self.beat(3):
            h = HBars([("pick up apple", .9, GREEN, "0.9"), ("pick up sponge", .1, RED, "0.1")], (3.4, -2.2), 2.6, .4, .75, 1, 30)
            self.cue("could I do this", *h.grow(0), *h.grow(1))
            self.cue("an affordance", FadeIn(tx("an affordance", 38, YELLOW, (-3.6, -2.7))))


class S04(F):
    section, heading = 4, "Say times can"

    def construct(self):
        say, can = [.45, .30, .15, .10], [.1, .1, .9, .8]
        Y = [1.3, .3, -.7, -1.7]
        N = VGroup(*[tx(s, 32).move_to([-6.6, y, 0], aligned_edge=LEFT) for s, y in zip(SK, Y)])

        def bar(x, v, w, c, s, y):
            b = Rectangle(width=max(.02, w), height=.45, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, y, 0], aligned_edge=LEFT)
            return VGroup(b, tx(s, 30, c).next_to(b, RIGHT, buff=.12))
        S = [bar(-2.4, v, 2 * v / .9, PURPLE, f"{v:.2f}", y) for v, y in zip(say, Y)]
        C = [bar(.7, v, 2 * v / .9, GREEN, f"{v:.1f}", y) for v, y in zip(can, Y)]
        P = [bar(4, a * b, 2 * a * b / .14, YELLOW, f"{a * b:.3f}", y) for a, b, y in zip(say, can, Y)]
        with self.beat(0):
            self.cue("How useful", FadeIn(tx("say", 40, PURPLE, (-1.6, 2.3))))
            self.cue("how likely is it", FadeIn(tx("$\\times$", 40, at=(.1, 2.3)), tx("can", 40, GREEN, (1.6, 2.3))))
        with self.beat(1):
            self.show(N, tx("our example numbers", 26, DIM, (-5.2, 2.3)), t=.4)
            for i, ph in enumerate(("forty-five percent", "Put down the sponge", "Look for the sponge", "Go to the table")):
                self.cue(ph, FadeIn(S[i]), t=.4)
        with self.beat(2):
            for i, ph in enumerate(("there isn't a sponge", "you aren't holding", "Looking for it", "Driving works")):
                self.cue(ph, FadeIn(C[i]), t=.4)
        with self.beat(3):
            self.show(tx("product", 40, YELLOW, (4.9, 2.3)), t=.3)
            for i, ph in enumerate(("zero point zero four five", "Zero point zero three", "Zero point one three", "Zero point zero eight")):
                self.cue(ph, FadeIn(P[i]), t=.4)
            self.cue("So: look for", Create(SurroundingRectangle(VGroup(N[2], P[2]), color=YELLOW, buff=.15)))
            self.cue("neither of the two", FadeIn(eq(r"\pi^*=\arg\max_\pi\ p(c_\pi|s,\ell_\pi)\;p(\ell_\pi|i)", size=44, at=(0, -3))))


class S05(F):
    section, heading = 5, "The loop"

    def construct(self):
        L = VGroup(*[tx(s, 38).move_to([-6.2, 2.2 - .75 * i, 0], aligned_edge=LEFT) for i, s in enumerate(("I would:", "1. find a sponge", "2. pick up the sponge", "3. go to the table", "4. done"))])
        L[4].set_color(GREEN)
        sp, g = sponge((5, .3), 1), gripper((1.4, 1.3), 1, .85)
        with self.beat(0):
            self.show(L[0], Line([.4, 0, 0], [6.4, 0, 0], color=DIM, stroke_width=5), sp, g)
            self.cue("One: find a sponge", FadeIn(L[1]))
            self.cue("in front of the sponge", g.animate.move_to([5, 1.3, 0]), t=1)
            self.cue("picking up is possible", FadeIn(L[2]), g.animate.move_to([5, .6, 0]))
            self.play(VGroup(g, sp).animate.shift(UP * 1), run_time=.5)
        with self.beat(1):
            self.show(L[3], t=.4)
            self.play(VGroup(g, sp).animate.shift(LEFT * 3.2), run_time=.7)
            self.cue("It's called", FadeIn(L[4]))
        with self.beat(2):
            self.cue("a choice from a list", FadeIn(box("choice from a list: not trained", (-3.2, -2.3), 5.8, .9, PURPLE, 34)))
            self.cue("Beneath it", FadeIn(box("skills: imitation or RL", (3.4, -2.3), 5.2, .9, GREEN, 34)))
        with self.beat(3):
            self.cue("It isn't checked", FadeIn(tx("the text says it was done. Nobody checks.", 36, RED, (0, -3.35))))


class S06(F):
    section, heading = 6, "Values aren't probabilities yet"

    def construct(self):
        def ruler(y, lo, hi, c, name):
            X = lambda v: -1.8 + 6.5 * v
            return VGroup(Line([X(0), y, 0], [X(1), y, 0], color=DIM, stroke_width=4), Rectangle(width=6.5 * (hi - lo), height=.45, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([X((lo + hi) / 2), y, 0]), tx(name, 34, at=(-4.4, y)), tx("0", 26, DIM, (X(0), y - .45)), tx("1", 26, DIM, (X(1), y - .45)))
        with self.beat(0):
            self.cue("never goes above", FadeIn(ruler(2, .02, .5, BLUE, "skill A")))
            self.cue("always above zero", FadeIn(ruler(.6, .8, .99, RED, "skill B")))
        with self.beat(1):
            self.cue("the optimistic skill", FadeIn(tx("B always wins", 38, RED, (0, -.5))))
            self.cue("For grasping, they set", FadeIn(eq(r"p=\text{clip}\Big(\frac{Q-0.2}{0.5-0.2},\,0,\,1\Big)", size=48, color=YELLOW, at=(-3, -1.9))))
            self.cue("For driving", FadeIn(tx("driving: from the distance", 32, at=(3.6, -1.5))))
            self.cue("For putting something", FadeIn(tx("putting down: 1", 32, at=(3.6, -2.2))))
        with self.beat(2):
            self.cue("in the appendix", FadeIn(tx("in the appendix, and it decides whether it works", 32, DIM, (0, -3.3))))
        with self.beat(3):
            self.wipe()
            self.show(tx("the same trap as in CQL", 36, DIM, (0, 1.4)))
            self.cue("put them on one first", FadeIn(tx("before you multiply values, put them on one scale", 42, YELLOW, (0, .2))))


class S07(F):
    section, heading = 7, "A hundred and one requests"

    def construct(self):
        with self.beat(0):
            self.cue("bring me an apple", FadeIn(bubble("bring me an apple", (-3.6, 2.4), BLUE, 32)))
            self.cue("I've just done some sport", FadeIn(bubble("I've just done some sport, bring me\\\\something to recover", (2.8, 2.2), BLUE, 30)))
            A = VBars([("plan", 84, YELLOW, "84\\%"), ("carried out", 74, GREEN, "74\\%")], (-3.6, -1), 1.3, 2.4, 2.2, 100, 32)
            self.show(tx("mock kitchen", 32, DIM, (-3.6, 1.2)), t=.3)
            self.cue("eighty-four percent", *A.grow(0), FadeIn(A.base))
            self.cue("Seventy-four percent", *A.grow(1))
        with self.beat(1):
            B = VBars([("plan", 81, YELLOW, "81\\%"), ("carried out", 60, GREEN, "60\\%")], (3.6, -1), 1.3, 2.4, 2.2, 100, 32)
            B.shift(UP * (A.base.get_y() - B.base.get_y()))
            self.show(tx("real kitchen", 32, DIM, (3.6, 1.2)), t=.3)
            self.cue("eighty-one", *B.grow(0), FadeIn(B.base))
            self.cue("The execution does", *B.grow(1))
        with self.beat(2):
            self.wipe()
            h = HBars([("without values", 67, RED, "67\\%"), ("write freely, take the nearest", 74, DIM, "74\\%"), ("with values", 84, GREEN, "84\\%")], (0, .9), 5.2, .7, 1.2, 100, 36)
            self.cue("Only sixty-seven", *h.grow(0))
            self.cue("If you let the model", *h.grow(1))
            self.cue("So the value function", *h.grow(2), FadeIn(tx("half of the bad plans are gone", 34, YELLOW, (0, -1.4))))
        with self.beat(3):
            self.cue("zero. ", FadeIn(tx("the sentence straight to the learned hand: 0\\%", 38, RED, (0, -2.5))))


class S08(F):
    section, heading = 8, "Who's to blame?"

    def construct(self):
        with self.beat(0):
            c = np.array([-4, .7, 0])
            a, b = Sector(radius=1.6, angle=TAU * .65, start_angle=PI / 2, color=PURPLE, fill_opacity=.85, arc_center=c), Sector(radius=1.6, angle=-TAU * .35, start_angle=PI / 2, color=GREEN, fill_opacity=.85, arc_center=c)
            self.cue("Sixty-five percent", FadeIn(a, tx("language model: 65\\%", 32, PURPLE, (-4, -1.4))))
            self.cue("thirty-five the", FadeIn(b, tx("values: 35\\%", 32, GREEN, (-4, -2))))
        with self.beat(1):
            self.cue("too early", FadeIn(tx("``done'' too early", 36, RED, (2.6, 2.5))))
            self.cue("something that isn't", FadeIn(bubble("bring me something that isn't an apple", (2.6, 1.4), BLUE, 32)))
            self.cue("and brings an apple", FadeIn(Circle(.35, stroke_width=0, fill_color=RED, fill_opacity=.95).move_to([2.6, .2, 0])))
            self.cue("The person wants", FadeIn(tx("first explain:\\\\``the person wants something\\\\other than an apple''", 32, GREEN, (2.6, -1.3))))
        with self.beat(2):
            self.wipe()
            rb = box("the robot: unchanged", (0, -1.6), 6, 1.2, GREEN, 38)
            o, n = box("FLAN", (-3.4, .8), 3, 1.2, DIM, 40), box("PaLM", (0, .8), 3, 1.2, PURPLE, 40)
            self.show(rb, o.move_to([0, .8, 0]))
            self.cue("exchange the language", o.animate.move_to([-4.6, .8, 0]), FadeIn(n))
            self.cue("seventy percent", FadeIn(tx("70\\%", 44, DIM, (-4.6, 2))))
            self.cue("eighty-four", FadeIn(tx("84\\%", 44, YELLOW, (0, 2))))
        with self.beat(3):
            self.cue("free of charge", FadeIn(tx("progress in language models arrives free of charge", 38, YELLOW, (0, -3))))


class S09(F):
    section, heading = 9, "The limit"

    def construct(self):
        with self.beat(0):
            self.cue("wring out the sponge", FadeIn(tx("``wring out the sponge''", 42, at=(-3, 2.4))), FadeIn(tx("not on the list", 38, RED, (3.4, 2.4))))
        with self.beat(1):
            sp, g = sponge((-4, -.35), 1), gripper((-4, .1), 1, .85)
            self.show(Line([-6, -.55, 0], [6, -.55, 0], color=DIM, stroke_width=5), g, sp, t=.4)
            self.cue("slips out of its hand", g.animate.shift(UP * .9))
            self.cue("the text still says", FadeIn(tx("2. pick up the sponge \\quad 3. done", 34, YELLOW, (0, 1.75))))
            self.cue("with an empty hand", g.animate.shift(RIGHT * 7), t=1)
            self.play(g.animate.shift(DOWN * .9), run_time=.3)
            for d in (-1, 1, -1):
                self.play(g.animate.shift(RIGHT * .8 * d), run_time=.35)
        with self.beat(2):
            self.cue("what would be good", FadeIn(tx("good", 56, PURPLE, (-2.4, -2.3))))
            self.cue("what's possible", FadeIn(tx("possible", 56, GREEN, (2.4, -2.3))))
            self.cue("if you multiply them", FadeIn(tx("$\\times$", 56, at=(0, -2.3))))
