"""Voyager: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/voyager.md
Build:   python tools/build_film.py voyager -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "voyager"
    domain = "embodied-ai"


def book(at, c, h=1.3, w=.34, label=""):
    g = VGroup(Rectangle(width=w, height=h, stroke_width=0, fill_color=c, fill_opacity=.9), Rectangle(width=w, height=.12, stroke_width=0, fill_color=BG, fill_opacity=.6).shift(UP * (h / 2 - .25)))
    if label:
        g.add(tx(label, 24, BG).rotate(PI / 2))
    return g.move_to([at[0], at[1] + h / 2, 0])


def pick(at, s=1.0, c=INK):
    return VGroup(limb((-.3, -.4), (.2, .25), "#a16207", 8 * s), Arc(.55, .25, 1.6, color=c, stroke_width=9 * s).move_to([.2, .3, 0])).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Every morning, back to zero"

    def construct(self):
        with self.beat(0):
            sun = Circle(.4, stroke_width=0, fill_color=YELLOW, fill_opacity=.95).move_to([-5.6, 2.3, 0])
            self.show(sun, person((-4.6, -.4), 1.1))
            T_ = [(pick((-1.6, .4), 1.1), "how to build"), (VGroup(limb((0, -.5), (0, .6), INK, 9), limb((-.25, -.2), (.25, -.2), "#a16207", 8)).move_to([.6, .4, 0]), "how to fight"), (Square(.8, color=INK, fill_color="#d6b08c", fill_opacity=.9).move_to([2.8, .4, 0]), "how to find iron")]
            for (m, ph), n in zip(T_, ("pickaxe", "zombie", "iron")):
                self.cue(ph, FadeIn(m, tx(n, 28, DIM, (m.get_x(), -.5))), t=.4)
            self.cue("In the evening", sun.animate.shift(DOWN * 1.6 + RIGHT * .1).set_fill(DIM))
            self.cue("you've forgotten everything", *[FadeOut(m, shift=UP * .6) for m, _ in T_])
        with self.beat(1):
            self.wipe()
            self.cue("Its weights are fixed", FadeIn(box("weights: fixed", (-3.4, 1.4), 5, 1.2, DIM, 38)))
            self.cue("And its short-term", FadeIn(box("text window: limited", (3.4, 1.4), 5, 1.2, DIM, 38)))
        with self.beat(2):
            self.cue("Dreamer found a diamond", FadeIn(tx("Dreamer: 100 million steps, knowledge in the weights", 34, BLUE, (0, -.1))))
            self.cue("nobody can change", FadeIn(tx("GPT-4: nobody can change them", 34, RED, (0, -.8))))
        with self.beat(3):
            self.show(tx("where do you put what's been learned?", 44, YELLOW, (0, -2.2)))


class S02(F):
    section, heading = 2, "Learning means writing something down"

    def construct(self):
        sh = Line([-6, -.7, 0], [.6, -.7, 0], color="#a16207", stroke_width=10)
        with self.beat(0):
            self.cue("in a library", FadeIn(sh))
            p, c = code("async function craftWoodenPickaxe(bot) {", "  // all of the steps", "}", size=20, at=(2.9, 2.2))
            self.cue("Function craft", FadeIn(p, c))
            b1 = book((-5.4, -.65), BLUE)
            self.play(FadeIn(b1, shift=DOWN * .5), run_time=.6)
        with self.beat(1):
            b2 = book((-4.6, -.65), GREEN, 1.5)
            self.cue("a stone pickaxe", FadeIn(b2, shift=DOWN * .5), Create(CurvedArrow([-4.6, 1, 0], [-5.4, .8, 0], angle=1.2, color=YELLOW, tip_length=.15)))
        with self.beat(2):
            b3 = [book((-3.8 + .8 * i, -.65), c, h) for i, (c, h) in enumerate(((YELLOW, 1.2), (PURPLE, 1.6), (BLUE, 1.4), (GREEN, 1.3), (YELLOW, 1.5)))]
            self.cue("build on each other", LaggedStart(*[FadeIn(b, shift=DOWN * .5) for b in b3], lag_ratio=.3), t=1.4)
            self.cue("nothing's forgotten", FadeIn(tx("nothing is forgotten", 38, GREEN, (-2.7, -1.4))))
        with self.beat(3):
            self.cue("The small model lost", FadeIn(tx("PaLM-E, small: lost 87\\% by training on", 34, RED, (0, -2.4))))
            self.cue("A library loses", FadeIn(tx("a library loses nothing", 38, GREEN, (0, -3.2))))


class S03(F):
    section, heading = 3, "How do you find the right book?"

    def construct(self):
        with self.beat(0):
            B = [book((-6.2 + .42 * i, 1.4), [BLUE, GREEN, YELLOW, PURPLE][i % 4], 1.1 + .1 * (i % 3), .32) for i in range(30)]
            self.show(*B, Line([-6.5, 1.35, 0], [6.4, 1.35, 0], color="#a16207", stroke_width=10))
            self.cue("too long", FadeIn(tx("100 functions don't fit into the prompt", 34, RED, (0, .7))))
            cap = self.mobjects[-1]
        o = np.array([-2.8, -2.9, 0])
        rng = np.random.default_rng(7)
        A = np.concatenate([rng.uniform(.25, 2.9, 12), [1.05, 1.2, 1.35]])
        q = 1.2
        with self.beat(1):
            self.cue("a short description", FadeOut(cap), FadeIn(tx("``makes an iron pickaxe from three iron bars and two sticks''", 30, at=(0, .7))))
            self.cue("turned into a vector", *[GrowArrow(Arrow(o, o + 2.5 * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=DIM, stroke_width=3)) for a in A], t=1)
        with self.beat(2):
            self.cue("a new task comes", GrowArrow(Arrow(o, o + 3 * np.array([np.cos(q), np.sin(q), 0]), buff=0, color=YELLOW, stroke_width=7)), FadeIn(tx("new task", 28, YELLOW, (-.3, .1))))
            self.cue("compare the angles", FadeIn(eq(r"\cos(e_q,e_i)=\frac{e_q\cdot e_i}{\|e_q\|\|e_i\|}", size=44, at=(3.6, -1.1))))
            top = sorted(A, key=lambda a: abs(a - q))[:5]
            self.cue("The five functions", *[FadeIn(Arrow(o, o + 2.5 * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=GREEN, stroke_width=5)) for a in top], *[B[i].animate.shift(UP * .35) for i in (3, 8, 14, 19, 25)], FadeIn(tx("the top 5 go into the prompt", 32, GREEN, (3.6, -2.2))))
        with self.beat(3):
            self.cue("a system with retrieval", FadeIn(tx("retrieval, but of abilities", 38, YELLOW, (3.6, -3))))


class S04(F):
    section, heading = 4, "First draft, error, second draft"

    def construct(self):
        w, r = box("write code", (-4.6, 1.6), 3, 1, PURPLE, 34), box("run it", (-4.6, -.6), 3, 1, BLUE, 34)
        with self.beat(0):
            self.show(w)
            self.cue("something that doesn't exist", FadeIn(tx("the first draft is almost always wrong", 34, RED, (1.8, 2.7))))
        with self.beat(1):
            self.cue("So it's tried out", FadeIn(r), GrowArrow(arrow(w, r)))
            for i, (s, t_, c, ph) in enumerate((("interpreter", "line 7: unknown function", BLUE, "The interpreter says"), ("game", "I'm missing two sticks", GREEN, "The game says"), ("critic", "not fulfilled: do this instead", YELLOW, "And a third voice"))):
                self.cue(ph, FadeIn(tx(s, 32, c, (-.9, 1.6 - 1.1 * i)), bubble(t_, (3.3, 1.6 - 1.1 * i), c, 30)))
        with self.beat(2):
            self.cue("written into the prompt", Create(CurvedArrow([-6.2, -.6, 0], [-6.2, 1.6, 0], angle=-1.4, color=RED, stroke_width=6)))
            k = [Circle(.24, color=YELLOW, stroke_width=4).move_to([-5.5 + .65 * i, -1.7, 0]) for i in range(4)]
            self.cue("at most four rounds", *[FadeIn(q) for q in k], FadeIn(tx("at most 4 rounds", 30, YELLOW, (-4.5, -2.2))))
        with self.beat(3):
            self.cue("a number that's", FadeIn(tx("network: the error is a number", 34, DIM, (2.4, -2.1))))
            self.cue("It's a sentence", FadeIn(tx("here: the error is a sentence", 38, GREEN, (2.4, -2.9))))


class S05(F):
    section, heading = 5, "Only what's checked goes on the shelf"

    def construct(self):
        with self.beat(0):
            D = Rectangle(width=.3, height=2.6, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-2, .8, 0])
            self.show(Line([-1, -.5, 0], [6, -.5, 0], color="#a16207", stroke_width=10), D, tx("verified?", 32, YELLOW, (-2, 2.5)), book((-5, -.45), GREEN))
            self.cue("does the function come", FadeIn(book((-.5, -.45), GREEN)))
        P = [(.6, 1.2), (1.8, 1.4), (3, 1.3), (4.2, 1.5), (5.4, 1.2)]
        with self.beat(1):
            R = [book((x, -.45), GREEN, h) for x, h in P]
            self.play(*[FadeIn(b) for b in R], D.animate.set_fill(DIM, .3), run_time=.5)
            for i, ph in enumerate(("A faulty function", "another one uses it", "a third one uses that", "deep in the foundation")):
                self.cue(ph, R[i][0].animate.set_fill(RED), *([Create(CurvedArrow([P[i - 1][0], 1.05, 0], [P[i][0], 1.05, 0], angle=-1.2, color=RED, tip_length=.15))] if i else []))
        with self.beat(2):
            self.cue("seventy-three percent", FadeIn(tx("without the check: 73\\% fewer discoveries", 40, RED, (0, -1.6))))
        with self.beat(3):
            self.cue("generous with attempts", FadeIn(tx("generous with attempts, strict about what's kept", 38, GREEN, (0, -2.6))))


class S06(F):
    section, heading = 6, "Who sets the tasks?"

    def construct(self):
        N = [("wood", "#a16207"), ("stone", DIM), ("iron", "#d6b08c"), ("diamond", BLUE)]
        B = [box(n, (-4.8 + 3.2 * i, 1.4), 2.3, .95, c, 36) for i, (n, c) in enumerate(N)]
        with self.beat(0):
            self.show(tx("discover as many different things as possible", 38, YELLOW, (0, 2.7)))
            self.show(*B, *[arrow(a, b) for a, b in zip(B[:-1], B[1:])])
        with self.beat(1):
            for i, (s, ph) in enumerate((("in my bag?", "What do I have"), ("where am I?", "Where am I"), ("what time?", "What time"), ("done so far?", "What have I already"))):
                self.cue(ph, FadeIn(tx(s, 32, BLUE, (-4.8 + 3.2 * i, .2))), t=.4)
            m = Triangle(color=GREEN, fill_color=GREEN, fill_opacity=1).scale(.2).rotate(PI).move_to([-1.6, 2.1, 0])
            self.cue("You have a stone", FadeIn(m, bubble("you have a stone pickaxe, iron is nearby: mine iron", (0, -.85), PURPLE, 32)))
            self.play(m.animate.move_to([1.6, 2.1, 0]), run_time=.8)
        with self.beat(2):
            self.cue("Not too easy", FadeIn(tx("not too easy, not too hard: like the Rubik's cube and the robot dogs", 34, at=(0, -1.95))))
        with self.beat(3):
            self.cue("ninety-three percent", FadeIn(tx("tasks at random: 93\\% fewer discoveries", 40, RED, (0, -2.7))))
            self.cue("What you practise", FadeIn(tx("what you practise matters more than how", 34, GREEN, (0, -3.4))))


class S07(F):
    section, heading = 7, "What's the policy here?"

    def construct(self):
        with self.beat(0):
            self.show(box("program: state in, functions out", (0, .4), 7, 1, GREEN, 36))
        with self.beat(1):
            self.cue("a language model that", FadeIn(box("language model: writes programs", (0, 2.2), 7, 1, PURPLE, 36)), GrowArrow(Arrow([0, 1.65, 0], [0, .95, 0], buff=0, color=DIM)))
        with self.beat(2):
            e = eq(r"\pi_t(a|s)=\pi(a\mid s;\ ", r"\theta_{\text{fixed}}", r",\ ", r"\mathcal L_t", r")", size=54, at=(0, -1))
            self.cue("The weights stay", FadeIn(e), e[1].animate.set_color(DIM))
            self.cue("What grows is", e[3].animate.set_color(YELLOW), FadeIn(eq(r"\mathcal L_{t+1}=\mathcal L_t\cup\{f\}\ \text{if verified}(f)", size=46, color=YELLOW, at=(0, -1.9))))
            self.cue("You've got more recipes", FadeIn(tx("not a bigger brain, more recipes", 32, at=(0, -2.6))))
        with self.beat(3):
            self.cue("try, check, keep", FadeIn(tx("try, check, keep. Eureka keeps the best, Voyager keeps all that's checked", 32, GREEN, (0, -3.35))))


class S08(F):
    section, heading = 8, "The results"

    def construct(self):
        with self.beat(0):
            h = HBars([("Voyager", 63, YELLOW, "63"), ("next best", 19.1, DIM, "3.3 times fewer")], (0, 1.7), 5.5, .65, 1, 63, 36)
            self.show(tx("different items in 160 rounds", 30, DIM, (0, 2.95)), t=.3)
            self.cue("sixty-three different", *h.grow(0))
            self.cue("three point three times", *h.grow(1))
            k = HBars([("Voyager", 6, YELLOW, "6 rounds"), ("next best", 92, DIM, "92 rounds")], (0, -.9), 5.5, .65, 1, 92, 36)
            self.cue("The first wooden tool", *k.grow(0), FadeIn(tx("first wooden tool", 30, DIM, (0, .35))))
            self.cue("ninety-two", *k.grow(1))
            self.cue("The diamond level", FadeIn(tx("diamond: once in 3 runs, the others never", 32, BLUE, (0, -2.2))))
        with self.beat(1):
            self.wipe()
            self.show(tx("a new world, empty pockets, new goals", 38, at=(0, 2.6)))
            self.cue("all four tasks", FadeIn(tx("with the library: 4 of 4, in all runs", 36, GREEN, (0, 1.7))))
            self.cue("one and a half times", FadeIn(tx("without: almost all, 1.5 times as long", 36, YELLOW, (0, 1))))
        with self.beat(2):
            B = VGroup(*[book((-5 + .45 * i, -1.2), [BLUE, GREEN, YELLOW, PURPLE][i % 4], 1 + .1 * (i % 3)) for i in range(6)])
            a, b = tx("Voyager", 32, at=(-3.9, -1.7)), tx("AutoGPT", 32, at=(3.9, -1.7))
            self.show(B, a, b, t=.4)
            self.cue("Give the library", B.animate.shift(RIGHT * 7.8), t=1.5)
            t = VGroup(*[tx(s, 34, c) for s, c in (("0/3 $\\to$ 1/3", GREEN), ("0/3 $\\to$ 1/3", GREEN), ("0/3 $\\to$ 0/3", DIM), ("0/3 $\\to$ 2/3", GREEN))]).arrange(RIGHT, buff=.7).move_to([0, -2.6, 0])
            self.cue("Suddenly it solves", FadeIn(t))


class S09(F):
    section, heading = 9, "Not a robot, yet"

    def construct(self):
        with self.beat(0):
            for i, (w, ph) in enumerate((("seeing", "Voyager doesn't see"), ("walking", "Go to the tree"), ("grasping", "All the difficulties"))):
                self.cue(ph, FadeIn(box(w, (-3.6 + 3.6 * i, .3), 3.1, 1, DIM, 38)))
            self.show(tx("given by the game", 30, DIM, (0, -.6)), t=.3)
        with self.beat(1):
            self.cue("a thought experiment", *[FadeIn(box(w, (-3.6 + 3.6 * i, 2), 3.1, 1, YELLOW, 38)) for i, w in enumerate(("planning", "writing", "remembering"))])
        with self.beat(2):
            self.cue("fifteen times as much", FadeIn(tx("GPT-4: about 15 times the price, and the smaller model couldn't do it", 32, RED, (0, -1.3))))
        with self.beat(3):
            for i, (s, ph) in enumerate((("write down what works", "Write down what"), ("check before you save it", "Check before"), ("let the next task come from what you can do", "And let the next"))):
                self.cue(ph, FadeIn(tx(s, 38, GREEN, (0, -2.05 - .65 * i))))
