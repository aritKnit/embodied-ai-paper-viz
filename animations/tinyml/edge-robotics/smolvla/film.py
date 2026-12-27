"""SmolVLA: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/edge-robotics/smolvla.md
Build:   python tools/build_film.py smolvla -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "smolvla"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Two arms from the printer"

    def construct(self):
        with self.beat(0):
            self.show(arm(at=(-5.6, -.4), color=YELLOW), arm(q=(1.3, .8, .8), at=(-3.2, -.4), color=YELLOW), tx("two printed arms (SO-100)", 30, YELLOW, (-4.4, -1)))
        rng = np.random.default_rng(8)
        P = [(.6 + 1.75 * (i % 4), 2.3 - 1.5 * (i // 4)) for i in range(12)]
        tint = [BLUE, TEAL, GREEN, RED, PURPLE, YELLOW]
        W = VGroup(*[VGroup(Rectangle(width=1.5, height=.9, stroke_width=3, color=INK, fill_color=tint[i % 6], fill_opacity=.12 + .25 * rng.random()), poly([(-.5, -.45), (-.35, .05), (.1, .25), (.25, -.05)], INK, 3), Square(.16, stroke_width=0, fill_color=tint[(i + 2) % 6], fill_opacity=1).move_to([.35 * rng.random(), -.33, 0])).move_to([*p, 0]) for i, p in enumerate(P)])
        with self.beat(1):
            self.cue("put the recordings on the internet", LaggedStart(*[FadeIn(w) for w in W], lag_ratio=.12), t=1.4)
        names = ["top", "cam\\_2", "task one", "asdf", "top", "front", "test", "cam\\_1", "asdf", "side", "new", "top2"]
        with self.beat(2):
            self.cue("One calls the camera", LaggedStart(*[FadeIn(tx(n, 22, DIM, (p[0], p[1] - .65))) for n, p in zip(names, P)], lag_ratio=.1), t=1.2)
            self.play(FadeIn(tx("(illustration)", 22, DIM, (6, 3.05))), run_time=.2)
        with self.beat(3):
            self.cue("could you make something", FadeIn(tx("a model for everybody, by everybody?", 38, YELLOW, (0, -2.5))))
            self.cue("train it at home", FadeIn(tx("small enough to train at home", 32, INK, (0, -3.2))))


class S02(F):
    section, heading = 2, "Tidying up is half of the work"

    def construct(self):
        with self.beat(0):
            for i, (ph, n, s) in enumerate((("Four hundred and eighty-one", "481", "data sets"), ("Almost twenty-three thousand", "22.9K", "recordings"), ("Ten and a half million", "10.6M", "pictures"))):
                self.cue(ph, FadeIn(big(n, s, TEAL, (-4.6 + 4.6 * i, 2.1), 60)))
        with self.beat(1):
            h = HBars([("OpenVLA", 970, RED, "970K recordings"), ("SmolVLA", 22.9, GREEN, "22.9K")], (-1.4, .75), 6, .4, .6, 970, 28)
            self.cue("almost a million recordings", *h.grow(0), *h.grow(1))
        with self.beat(2):
            self.show(box("asdf", (-5.4, -1), 1.7, .8, RED, 32))
            self.cue("rewritten by another model", FadeIn(arrow((-4.4, -1), (-3.5, -1)), box("``Pick up the cube, and place it in the box.''", (.1, -1), 6.9, .8, GREEN, 28)))
            self.cue("from the top, from the wrist", FadeIn(tx("top, wrist, side", 28, BLUE, (5.4, -1))))
        with self.beat(3):
            k = HBars([("without", 51.7, DIM, "51.7\\%"), ("with", 78.3, GREEN, "78.3\\%")], (-1.4, -2.2), 6, .45, .68, 100, 30)
            self.cue("Without: fifty-two", *k.grow(0))
            self.cue("With: seventy-eight", *k.grow(1))
        with self.beat(4):
            self.cue("twenty-six points", FadeIn(tx("+26 points", 40, YELLOW, (4.9, -2.55))))


class S03(F):
    section, heading = 3, "Half a head is enough"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.show(photo((-5.2, 1.4), 2.4, 2.4, [cup((0, -.5), .7, RED)]), tx("512 $\\times$ 512", 28, DIM, (-5.2, -.1)))
            self.cue("sixty-four tokens", FadeIn(arrow((-3.8, 1.4), (-3.1, 1.4)), grid(8, 8, .27, (-1.8, 1.4), BG, TEAL, .8), tx("$8\\times8=64$ tokens", 28, TEAL, (-1.8, -.1))))
        L = [Rectangle(width=2.4, height=.09, stroke_width=0, fill_color=BLUE if i < 16 else DIM, fill_opacity=.9).move_to([1.9, -.55 + .108 * i + (.1 if i >= 16 else 0), 0]) for i in range(32)]
        with self.beat(2):
            lab = tx("32 layers", 28, INK, (1.9, -1))
            self.cue("has thirty-two layers", FadeIn(*L, lab), t=.5)
            self.cue("throw away the rest", *[FadeOut(x, shift=RIGHT * 1.2 + UP * .3) for x in L[16:]], FadeOut(lab), FadeIn(tx("16 layers left", 28, INK, (1.9, -1))), t=.9)
            v = VBars([("8", 75, DIM, "75.0"), ("16", 78.5, GREEN, "78.5"), ("24", 79.5, DIM, "79.5"), ("32", 80.3, DIM, "80.3")], (5.2, .1), .6, 2.6, .85, 90, 24)
            self.cue("from eighty point three", FadeIn(v.base), *v.grow(0), *v.grow(1), *v.grow(2), *v.grow(3), FadeIn(tx("success in \\% by layers kept", 24, DIM, (5.1, 2.85))))
        with self.beat(3):
            self.cue("to choose the next word", FadeIn(tx("rear layers: the next word", 32, DIM, (-3.4, -2))))
            self.cue("where the cube is", FadeIn(tx("middle: where is the cube?", 32, BLUE, (3.4, -2))))
            self.play(FadeIn(tx("(our explanation)", 24, DIM, (0, -2.5))), run_time=.2)
        with self.beat(4):
            self.cue("freeze it", FadeIn(SurroundingRectangle(VGroup(*L[:16]), color=TEAL, buff=.1, stroke_width=5), tx("one picture, half the layers, everything frozen", 36, TEAL, (0, -3.1))))


class S04(F):
    section, heading = 4, "The expert next door"

    def construct(self):
        Y = [-.35 + .75 * i for i in range(4)]
        A = VGroup(*[RoundedRectangle(width=2.4, height=.5, corner_radius=.08, color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.2).move_to([-5.2, y, 0]) for y in Y])
        B = VGroup(*[RoundedRectangle(width=1.8, height=.5, corner_radius=.08, color=YELLOW, stroke_width=4, fill_color=YELLOW, fill_opacity=.35).move_to([-1.5, y, 0]) for y in Y])
        with self.beat(0):
            self.show(A, tx("frozen head", 28, BLUE, (-5.2, 2.6)))
            self.cue("The action expert", FadeIn(B, tx("action expert, 100M", 28, YELLOW, (-1.5, 2.6))))
        with self.beat(1):
            self.cue("what do you see", FadeIn(*[arrow((-3.95, Y[i]), (-2.45, Y[i]), GREEN) for i in (0, 2)], tx("asking", 26, GREEN, (-3.2, Y[2] + .3))))
            self.cue("it talks to itself", FadeIn(*[VGroup(Arc(radius=.24, start_angle=-2.2, angle=4.4, color=PURPLE, stroke_width=5).move_to([-.4, Y[i], 0])) for i in (1, 3)], tx("itself", 26, PURPLE, (.3, Y[3]))))
        with self.beat(2):
            v = VBars([("ask", 79, GREEN, "79"), ("itself", 74.5, PURPLE, "74.5"), ("both", 85.5, YELLOW, "85.5")], (4.6, .5), .9, 2.8, 1.5, 100, 28)
            self.show(v.base)
            self.cue("Only asking", *v.grow(0))
            self.cue("Only talking to itself", *v.grow(1))
            self.cue("Both in turn", *v.grow(2))
        with self.beat(3):
            M = VGroup(*[Square(.24, color=BG, stroke_width=1, fill_color=YELLOW if j <= i else DIM, fill_opacity=.9 if j <= i else .2).move_to([-5.9 + .25 * j, -1.35 - .25 * i, 0]) for i in range(7) for j in range(7)])
            self.cue("only look at the earlier", FadeIn(M, tx("only earlier steps:\\\\7 points better", 26, YELLOW, (-2.6, -2.1))))
        with self.beat(4):
            self.cue("it uses flow matching", FadeIn(eq(r"x_\tau=\tau\,\epsilon+(1-\tau)A,\quad u=\epsilon-A", size=36, at=(3.5, -1.9))))
            self.cue("And take a small step", FadeIn(eq(r"x_{\tau-0.1}=x_\tau-0.1\,v_\theta", size=40, color=GREEN, at=(3.5, -2.6))))
            self.cue("there are fifty actions", FadeIn(tx("10 steps, then 50 actions", 28, INK, (3.5, -3.3))))


class S05(F):
    section, heading = 5, "The robot freezes"

    def construct(self):
        def lane(y, n, mv, th):
            x, g = -5.6, []
            for _ in range(n):
                for w, c in ((mv, BLUE), (th, DIM)):
                    g.append(Rectangle(width=w, height=.55, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([x, y, 0], aligned_edge=LEFT))
                    x += w
            return g
        with self.beat(0):
            self.cue("while it's calculating", LaggedStart(*[FadeIn(r) for r in lane(2, 3, 3, .7)], lag_ratio=.4), FadeIn(tx("move", 28, BLUE, (-5, 2.65)), tx("think", 28, DIM, (-2.2, 2.65))), t=1.4)
        with self.beat(1):
            self.cue("Freeze. Move. Freeze", FadeIn(tx("move, freeze, move, freeze (sketch)", 28, DIM, (0, 1.35))))
        with self.beat(2):
            self.cue("it's blind", FadeIn(eq(r"50\cdot33\ \text{ms}\approx1.65\ \text{s blind}", size=44, color=RED, at=(-3.2, .4))))
            c = Square(.5, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([3.6, -.2, 0])
            self.play(FadeIn(VGroup(Line([3.25, 1, 0], [3.25, .4, 0], color=INK, stroke_width=7), Line([3.95, 1, 0], [3.95, .4, 0], color=INK, stroke_width=7), Line([3.25, 1, 0], [3.95, 1, 0], color=INK, stroke_width=7)), c), run_time=.3)
            self.cue("nudges the cube", c.animate.shift(RIGHT * 1.7), t=.5)
            self.cue("grabs at nothing", FadeIn(tx("?", 44, RED, (3.6, -.1))))
        with self.beat(3):
            v = HBars([("50 steps", 51.8, RED, "51.8\\%"), ("30 steps", 70.8, DIM, "70.8\\%"), ("10 steps", 82.8, GREEN, "82.8\\%"), ("1 step", 80.3, DIM, "80.3\\%")], (-2.6, -1), 4.6, .36, .52, 100, 26)
            self.cue("After ten steps", *[a for i in range(4) for a in v.grow(i)])
            self.cue("it freezes five times", FadeIn(tx("but it freezes\\\\five times as often", 30, YELLOW, (4.2, -1.6))))
        with self.beat(4):
            self.cue("So attentive, or fluid", FadeIn(tx("attentive or fluid? Who says that they take turns?", 34, YELLOW, (0, -3.25))))


class S06(F):
    section, heading = 6, "Think while you're moving"

    def construct(self):
        with self.beat(0):
            pass
        X = lambda i: -6.1 + .25 * i
        Q = [Rectangle(width=.21, height=.7, stroke_width=0, fill_color=BLUE, fill_opacity=.95).move_to([X(i), 1.6, 0]) for i in range(50)]
        with self.beat(1):
            self.cue("takes the next action from a queue", LaggedStart(*[FadeIn(q) for q in Q], lag_ratio=.01), FadeIn(tx("queue: 50 actions", 28, BLUE, (-4.9, 2.4))), t=.8)
            self.cue("down to a certain level", LaggedStart(*[q.animate.set_fill(DIM, .25) for q in Q[:15]], lag_ratio=.1), t=1)
            ask = arrow((X(15), 1.15), (3.9, .1), YELLOW)
            self.cue("sends off a new picture", FadeIn(box("computer", (5.2, -.1), 2.4, .9, YELLOW, 30), ask, tx("new picture", 26, YELLOW, (-1.2, .15))))
        with self.beat(2):
            self.cue("Before the queue's empty", FadeIn(eq(r"g\ \ge\ \frac{\mathbb E[\ell]/\Delta t}{n}", size=48, color=YELLOW, at=(-4.6, -1.2))))
            self.cue("nine actions while waiting", FadeIn(eq(r"\frac{0.3/0.033}{50}\approx0.18", size=48, at=(-.4, -1.2)), tx("(300 ms: our number)", 24, DIM, (-.4, -2))))
        with self.beat(3):
            self.cue("Their example takes seventy", FadeIn(tx("their example: $g=0.7$", 32, GREEN, (4.4, -1.2))))
            new = [Rectangle(width=.21, height=.5, stroke_width=0, fill_color=GREEN, fill_opacity=.95).move_to([X(i), .85, 0]) for i in range(24, 50)]
            self.cue("it overlaps with the old one", *[q.animate.set_fill(DIM, .25) for q in Q[15:24]], FadeIn(*new), FadeOut(ask), t=.6)
            self.cue("are combined", *[q.animate.set_fill(TEAL) for q in Q[24:]], FadeIn(tx("overlap: combined", 26, TEAL, (4.7, 2.4))))
        with self.beat(4):
            self.cue("put the next pot on", FadeIn(tx("put the next pot on before the first one is empty", 34, YELLOW, (0, -3))))


class S07(F):
    section, heading = 7, "What does it bring?"

    def construct(self):
        self_cols = [("taking turns", RED, -3.6), ("at the same time", GREEN, 3.6)]
        with self.beat(0):
            for n, c, x in self_cols:
                self.show(tx(n, 34, c, (x, 2.7)))
            self.cue("seventy-three with the new", FadeIn(tx("success 73.3\\%", 30, INK, (3.6, 2.1))))
            self.cue("seventy-eight with the old", FadeIn(tx("success 78.3\\%", 30, INK, (-3.6, 2.1))))
            self.cue("how many attempts", FadeIn(tx("attempts: not stated", 26, DIM, (0, 1.6))))
        with self.beat(1):
            self.cue("nine point seven seconds", FadeIn(big("9.7 s", "per task", GREEN, (3.6, 1), 56)))
            self.cue("thirteen point seven five", FadeIn(big("13.75 s", "per task", RED, (-3.6, 1), 56)))
            cubes = lambda n, x, c: VGroup(*[Square(.36, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([x - 1.98 + .44 * (i % 10), -.45 - .46 * (i // 10), 0]) for i in range(n)])
            self.cue("nineteen cubes", LaggedStart(*[FadeIn(q) for q in cubes(19, 3.6, GREEN)], lag_ratio=.05), FadeIn(tx("19 cubes in a minute", 28, GREEN, (3.6, -1.45))), t=1)
            self.play(FadeIn(cubes(9, -3.6, RED), tx("9 cubes in a minute", 28, RED, (-3.6, -1.45))), run_time=.3)
        with self.beat(2):
            self.cue("Only the order", FadeIn(tx("same model, same computer, not one weight changed: only the order", 32, YELLOW, (0, -2.3))))
        with self.beat(3):
            self.cue("somewhere else in the house", FadeIn(tx("and the computer can stand somewhere else in the house", 30, BLUE, (0, -3.1))))


class S08(F):
    section, heading = 8, "How good is it, honestly?"

    def construct(self):
        with self.beat(0):
            h = HBars([("SmolVLA", 78.3, GREEN, "78.3\\%"), ("$\\pi_0$", 61.7, BLUE, "61.7\\%"), ("ACT", 48.3, DIM, "48.3\\%")], (-3.4, 1.7), 4.6, .5, .78, 100, 30)
            self.show(tx("three real tasks", 28, DIM, (-3.4, 3)))
            self.cue("seventy-eight percent", *h.grow(0))
            self.cue("sixty-two. ACT", *h.grow(1))
            self.cue("forty-eight", *h.grow(2))
        with self.beat(1):
            self.show(tx("in simulation, against $\\pi_0$", 28, DIM, (3.8, 2.75)))
            self.cue("a touch better", FadeIn(tx("LIBERO: 87.3 against 86.0", 30, INK, (3.8, 1.8))))
            self.cue("fifty-seven against", FadeIn(tx("Meta-World: 57.3 against 47.9", 30, INK, (3.8, 1))))
        with self.beat(2):
            self.cue("The arm in the test", FadeIn(box("home game", (0, -.6), 3.4, .9, YELLOW, 38)))
        with self.beat(3):
            for i, (ph, n) in enumerate((("a single type of robot", "other robots"), ("The tasks are short", "long tasks"), ("And it only imitates", "reinforcement"))):
                x = -4.2 + 4.2 * i
                self.cue(ph, FadeIn(Rectangle(width=1, height=1.2, color=RED, stroke_width=5).move_to([x - 1.2, -2, 0]), Dot([x - .9, -2, 0], .07, color=RED), tx(n, 28, INK, (x + .55, -2))), t=.4)
        with self.beat(4):
            self.cue("an existence proof", FadeIn(tx("an existence proof, not a final result", 36, GREEN, (0, -3.15))))


class S09(F):
    section, heading = 9, "The circle closes"

    def construct(self):
        rng = np.random.default_rng(80)
        def cloud(n, cx, cy, c, sx=1.5, sy=1.0):
            p = []
            while len(p) < n:
                q = np.array([cx + rng.uniform(-sx, sx), cy + rng.uniform(-sy, sy)])
                if all(np.hypot(*(q - r)) > .27 for r in p): p.append(q)
            return p
        E, R, T = cloud(37, -4.2, 1.5, BLUE, 1.9, 1.2), cloud(22, 0, 1.6, YELLOW, 1.4, 1.1), cloud(21, 4.4, 1.5, TEAL, 1.5, 1.1)
        D = lambda P, c: LaggedStart(*[FadeIn(Dot([*p, 0], .09, color=c)) for p in P], lag_ratio=.03)
        with self.beat(0):
            self.show(tx("the map: 80 papers", 28, DIM, (0, 3.15)))
        with self.beat(1):
            self.cue("At the beginning", D(E, BLUE), FadeIn(tx("37 embodied AI", 28, BLUE, (-4.2, -.1))), t=1.6)
            self.cue("Ones that stumbled", D(R, YELLOW), FadeIn(tx("22 robot RL", 28, YELLOW, (0, -.1))), t=1.2)
            self.cue("who squeezed networks", D(T, TEAL), FadeIn(tx("21 TinyML", 28, TEAL, (4.4, -.1))), t=1.2)
        X = lambda mb: -5 + 10 * (np.log10(mb) + 1) / 4
        with self.beat(2):
            self.cue("Here, the two roads meet", FadeIn(Line([-6, -1.5, 0], [6, -1.5, 0], color=DIM, stroke_width=4), Dot([X(450), -1.5, 0], .15, color=GREEN), tx("SmolVLA, 450 MB (int8)", 28, GREEN, (X(450), -1)), Dot([X(.5), -1.5, 0], .15, color=TEAL), tx("chip in the drone, 0.5 MB", 28, TEAL, (X(.5), -1))))
        with self.beat(3):
            self.cue("a thousand times too large", FadeIn(eq(r"\frac{450\ \text{MB}}{0.5\ \text{MB}}\approx900", size=42, at=(0, -2.2))))
            self.cue("The space in between is empty", FadeIn(Rectangle(width=.05, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([0, -1.2, 0])))
        with self.beat(4):
            self.cue("Perhaps that's you", FadeIn(tx("what of it is really necessary?", 40, YELLOW, (0, -3.15))))
