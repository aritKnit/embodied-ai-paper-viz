"""RT-2: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/rt-2.md
Build:   python tools/build_film.py rt-2 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "rt-2"
    domain = "embodied-ai"


def banana(at, s=1.0):
    return VGroup(Arc(.5, PI * 1.05, .9 * PI, color=YELLOW, stroke_width=16)).scale(s).move_to([*at, 0])


def number(n, at, c=INK):
    return VGroup(RoundedRectangle(width=.9, height=1.2, corner_radius=.1, color=c, stroke_width=3, fill_color=PANEL, fill_opacity=1), tx(str(n), 56, c)).move_to([*at, 0])


ACT = (1, 128, 124, 136, 121, 158, 111, 255)
NAMES = ("end", "$\\Delta x$", "$\\Delta y$", "$\\Delta z$", "rot $x$", "rot $y$", "rot $z$", "gripper")


class S01(F):
    section, heading = 1, "An instruction the robot was never taught"

    def construct(self):
        with self.beat(0):
            tb = Line([-5, .2, 0], [5, .2, 0], color="#a16207", stroke_width=10)
            self.cue("Move the banana", FadeIn(tx("``Move the banana near the sum of two plus one.''", 40, YELLOW, (0, 2.7))), FadeIn(tb, banana((-3.5, .6))))
            self.cue("cards with numbers", *[FadeIn(number(n, (x, .9))) for n, x in ((1, 0), (2, 1.8), (3, 3.6))])
        T_ = {}
        with self.beat(1):
            for i, (s, ph) in enumerate((("arithmetic", "you need arithmetic"), ("reading", "read a card"), ("recognition", "recognise a banana"), ("motion", "move an arm"))):
                T_[s] = box(s, (-4.5 + 3 * i, -1), 2.6, .8, INK, 32)
                self.cue(ph, FadeIn(T_[s]))
        with self.beat(2):
            self.cue("The robot demonstrations", T_["motion"].animate.move_to([4, -2.2, 0]), FadeIn(tx("robot data", 32, GREEN, (4, -2.95))))
            self.cue("vision-language model", *[T_[s].animate.move_to([-5 + 2.75 * i, -2.2, 0]) for i, s in enumerate(("arithmetic", "reading", "recognition"))], FadeIn(tx("web data", 32, BLUE, (-2.25, -2.95))))
        with self.beat(3):
            self.cue("the narrowest bridge", Create(Line([1.9, -2.2, 0], [2.6, -2.2, 0], color=YELLOW, stroke_width=10)), FadeIn(tx("?", 48, YELLOW, (2.25, -1.75))))


class S02(F):
    section, heading = 2, "The obvious bridge, and what it loses"

    def construct(self):
        a, b = box("planner", (-4.6, 1), 3, 1.6, BLUE, 38), box("controller", (4.6, 1), 3, 1.6, GREEN, 38)
        with self.beat(0):
            pipe = Line([-3.1, 1, 0], [3.1, 1, 0], color=DIM, stroke_width=4)
            self.cue("plan in words", FadeIn(a))
            self.cue("a separate low-level policy", FadeIn(b), Create(pipe))
            w = tx("``Pick up banana. Place near three.''", 30, YELLOW, (0, 1.45))
            self.cue("Pick up banana", FadeIn(w))
        with self.beat(1):
            q = tx("banana = ?", 38, RED, (4.6, -.2))
            self.cue("an object it has never seen", FadeIn(banana((-4.6, 2.5), .8)), FadeIn(q))
            self.cue("The planner knows", FadeIn(tx("knows", 34, GREEN, (-4.6, -.2))))
        with self.beat(2):
            self.cue("a thin message", pipe.animate.set_stroke(RED, 4), FadeIn(tx("a thin message: the rest is lost", 34, RED, (0, .5))))
        with self.beat(3):
            self.cue("no interface", FadeIn(box("the same weights recognise the banana and produce the motion", (0, -1.8), 11, 1.2, YELLOW, 36)))


class S03(F):
    section, heading = 3, "An action is eight integers"

    def construct(self):
        with self.beat(0):
            self.show(tx("a motion, written as tokens", 40, YELLOW, (0, 2.4)))
        X = [-5.6 + 1.6 * i for i in range(8)]
        C = [RED, BLUE, BLUE, BLUE, PURPLE, PURPLE, PURPLE, GREEN]
        B = [box("", (x, 1.1), 1.4, .9, c) for x, c in zip(X, C)]
        N = [tx(n, 26, c, (x, .35)) for n, x, c in zip(NAMES, X, C)]
        with self.beat(1):
            for ph, r in (("One flag", range(0, 1)), ("Three numbers for the change", range(1, 4)), ("Three for the change", range(4, 7)), ("One for the gripper", range(7, 8))):
                self.cue(ph, *[FadeIn(B[i], N[i]) for i in r])
            self.cue("two hundred and fifty-six equal bins", FadeIn(grid(1, 64, .18, (0, -.6), DIM, BLUE, .4, .03), tx("256 equal bins", 30, BLUE, (0, -1.05))))
        with self.beat(2):
            self.cue("a hundred millimetres in", FadeIn(eq(r"\frac{100\ \mathrm{mm}}{256}\approx0.4\ \mathrm{mm},\quad\text{worst rounding error }0.2\ \mathrm{mm}", size=40, at=(0, -2))))
            self.cue("just for scale", FadeIn(tx("(the $\\pm5$ cm range is ours, for scale)", 26, DIM, (0, -2.8))))
        with self.beat(3):
            self.wipe(keep=[*B, *N])
            V = [tx(str(v), 38, INK, (x, 1.1)) for v, x in zip(ACT, X)]
            self.cue("I'm hungry", FadeIn(tx("``I'm hungry.''", 38, YELLOW, (0, 2.4))))
            for v, ph in zip(V, ("one, one twenty-eight", "one twenty-eight", "one twenty-four", "one thirty-six", "one twenty-one", "one fifty-eight", "one eleven", "two fifty-five")):
                self.cue(ph, FadeIn(v, shift=UP * .2), t=.3, lead=.1)
        with self.beat(4):
            y0 = -1.5
            self.cue("The middle of the scale", FadeIn(DashedLine([-6.4, y0, 0], [6.4, y0, 0], color=DIM), tx("127.5", 24, DIM, (6.75, y0))))
            for i, ph in ((1, "almost no motion"), (2, "a small step"), (3, "a slightly larger")):
                d = ACT[i] - 127.5
                self.cue(ph, GrowArrow(Arrow([X[i], y0, 0], [X[i], y0 + d * .1, 0], buff=0, color=BLUE, stroke_width=8, max_tip_length_to_length_ratio=.4)), FadeIn(tx(f"{d:+.1f}".replace("-", "$-$"), 28, BLUE, (X[i], y0 + (-.35 if d > 0 else .35)))))
            for i in (4, 5, 6):
                d = ACT[i] - 127.5
                self.play(GrowArrow(Arrow([X[i], y0, 0], [X[i], y0 + d * .045, 0], buff=0, color=PURPLE, stroke_width=8, max_tip_length_to_length_ratio=.4)), FadeIn(tx(f"{d:+.1f}".replace("-", "$-$"), 28, PURPLE, (X[i], y0 + (-.35 if d > 0 else .35)))), run_time=.3)
            self.cue("the gripper, at one end", Indicate(B[7], color=GREEN), FadeIn(tx("end of range", 24, GREEN, (X[7], -.5))))


class S04(F):
    section, heading = 4, "What the model thinks a number is"

    def construct(self):
        with self.beat(0):
            for i, (s, c, ph) in enumerate((("128", GREEN, "one twenty-eight is not a quantity"), ("129", RED, "close to one twenty-nine"), ("5", RED, "predicting five"))):
                self.cue(ph, FadeIn(box(s, (-3 + 3 * i, 2.2), 1.6, 1, c, 44)))
            self.cue("punished equally", FadeIn(tx("129 and 5 are equally wrong: symbols, not quantities", 34, RED, (0, 1.2))))
        pl = Plot((0, 256), (0, 1.15), 6.4, 2, (-3.1, -.6), xt=(0, 255), x="bin")
        f = lambda x: np.exp(-((x - 65) / 15) ** 2) + np.exp(-((x - 190) / 15) ** 2)
        with self.beat(1):
            self.cue("a probability for every bin", FadeIn(pl), Create(pl.fn(f, BLUE, 5)))
            self.cue("a peak on each side", FadeIn(tx("left", 28, BLUE, (pl.p(65, 0)[0], -1.1)), tx("right", 28, BLUE, (pl.p(190, 0)[0], -1.1))))
            m = pl.p(127.5, 0)
            self.cue("drive down the middle", FadeIn(DashedLine(m, m + UP * 1.7, color=RED), tx("average", 26, RED, (m[0] + .65, m[1] + 1.5))))
        with self.beat(2):
            q = [Square(.52, color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=0).move_to([1.4 + .68 * i, .3, 0]) for i in range(8)]
            self.cue("one at a time", LaggedStart(*[Succession(FadeIn(s, run_time=.2), s.animate(run_time=.2).set_fill(opacity=.8)) for s in q], lag_ratio=.5), t=1.6)
            self.cue("to the power eight", FadeIn(eq(r"\text{joint table: }256^8=2^{64}", size=40, color=RED, at=(3.8, -.6))))
            self.cue("just eight choices", FadeIn(eq(r"\text{in sequence: }8\times256", size=40, color=GREEN, at=(3.8, -1.3))))
        with self.beat(3):
            self.cue("PaLI-X", FadeIn(tx("PaLI-X: has a token for every integer up to 1,000", 32, BLUE, (0, -2.75))))
            self.cue("least used tokens", FadeIn(tx("PaLM-E: 256 rarest words become motor commands", 32, YELLOW, (0, -3.35))))


class S05(F):
    section, heading = 5, "The policy, written down"

    def construct(self):
        p = eq(r"\pi_\theta(a\mid o,\ell)=\prod_{i=1}^{8}p_\theta(b_i\mid o,\ell,b_{<i})", size=48, at=(0, 2.2))
        with self.beat(0):
            self.cue("The probability of the whole", FadeIn(p))
        with self.beat(1):
            self.cue("The product becomes a sum", FadeIn(eq(r"\mathcal L=-\sum_{i=1}^{8}\log p_\theta(b_i\mid o,\ell,b_{<i})", size=48, color=YELLOW, at=(0, .65))))
            self.cue("is behaviour cloning", FadeIn(tx("next-token prediction on robot data = behaviour cloning", 34, GREEN, (0, -.35))))
        with self.beat(2):
            pr = [.05, .1, .2, .35, .15, .1, .05]
            y = -2.6
            Bs = [Rectangle(width=.55, height=3 * v, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([-5.6 + .75 * i, y, 0], aligned_edge=DOWN) for i, v in enumerate(pr)]
            self.cue("softmax turns scores", FadeIn(*Bs))
            self.cue("predicted probability, minus", FadeIn(eq(r"\frac{\partial\mathcal L_i}{\partial z_{i,j}}=p_{i,j}-\mathbf 1[j=b_i]", size=46, at=(3.2, -1.5))))
            self.cue("Push up the bin", Bs[4].animate.set_fill(GREEN), GrowArrow(Arrow([-2.6, y + .5, 0], [-2.6, y + 1.7, 0], buff=0, color=GREEN, stroke_width=9)))
            self.cue("Push down everything", *[GrowArrow(Arrow([-5.6 + .75 * i, y, 0], [-5.6 + .75 * i, y - 2 * v, 0], buff=0, color=RED, stroke_width=6, max_tip_length_to_length_ratio=.4)) for i, v in enumerate(pr) if i != 4])
        with self.beat(3):
            self.wipe()
            self.show(tx("a policy that knows nothing", 36, DIM, (0, 2.6)), t=.4)
            self.cue("five point five five", FadeIn(eq(r"\ln 256=5.55\ \text{per token}", size=50, at=(0, 1.7))))
            self.cue("forty-four point four", FadeIn(eq(r"8\times5.545=44.4", size=60, color=YELLOW, at=(0, .7))))
            self.cue("wired correctly", FadeIn(tx("start near 44.4: the labels are wired correctly", 34, GREEN, (0, -.3))))
        with self.beat(4):
            self.cue("No reward", FadeIn(tx("no reward, no advantage, no exploration", 34, RED, (0, -1.4))))
            self.cue("it can tell you log pi", FadeIn(tx("but $\\log\\pi$ for any action, exactly: ready for policy gradients", 34, GREEN, (0, -2.2))))


class S06(F):
    section, heading = 6, "Don't let it forget"

    def construct(self):
        with self.beat(0):
            m = Rectangle(width=6, height=.5, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-3, 1.9, 0], aligned_edge=LEFT)
            self.show(m, Rectangle(width=6, height=.5, color=DIM, stroke_width=3).move_to([0, 1.9, 0]), tx("web knowledge", 32, BLUE, (0, 2.5)))
            self.cue("the model can drift away", m.animate.stretch_to_fit_width(1.6, about_edge=LEFT).set_fill(opacity=.4), FadeIn(tx("train long enough on kitchens, and it fades", 34, RED, (0, 1.1))), t=1.2)
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(4)
            K = VGroup(*[box("web" if w else "robot", (0, 0), 1.35, .75, BLUE if w else GREEN, 28) for w in rng.permutation([1, 0] * 4)]).arrange(RIGHT, buff=.2).move_to([0, 2.2, 0])
            self.cue("They call it co-fine-tuning", LaggedStart(*[FadeIn(k, shift=DOWN * .2) for k in K], lag_ratio=.1), t=1)
            self.cue("Robot data is weighted", FadeIn(tx("robot share: about 1/2 for PaLI-X, about 2/3 for PaLM-E", 32, at=(0, 1.35))))
        with self.beat(2):
            self.cue("only choose from valid", FadeIn(tx("robot prompt: only the action tokens are allowed", 32, YELLOW, (0, .7))))
        with self.beat(3):
            h = VBars([("5B scratch", 9, RED), ("5B robot", 42, BLUE), ("5B mixed", 44, GREEN), ("55B robot", 52, BLUE), ("55B mixed", 63, GREEN)], (0, 0), 1.3, 2.1, 2.3, 63, 28)
            h.shift(UP * (-2.6 - h.base.get_y()))
            for i, ph in enumerate(("nine percent", "forty-two", "forty-four", "fifty-two", "sixty-three")):
                self.cue(ph, *h.grow(i))
        with self.beat(4):
            x = lambda i: (i - 2) * 2.3
            for a, s, c, ph in ((0, "+33", YELLOW, "pretraining at all"), (1, "+2", DIM, "adds two points"), (3, "+11", GREEN, "eleven on the large")):
                self.cue(ph, FadeIn(tx(s, 38, c, (x(a) + 1.15, -.35 if a else -1.6))))


class S07(F):
    section, heading = 7, "The price is time"

    def construct(self):
        with self.beat(0):
            self.show(tx("what happens inside a real control loop?", 38, at=(0, 2.5)))
        with self.beat(1):
            self.wipe()
            self.cue("one to three hertz", FadeIn(tx("55B: 1 to 3 Hz", 36, PURPLE, (-3.2, 2.5))))
            self.cue("about five hertz", FadeIn(tx("5B: about 5 Hz", 36, BLUE, (3.2, 2.5))))
            r, c = arm(at=(-4.4, .75), scale=.55), box("TPU cluster", (4, 1.4), 3, .9, DIM, 30)
            self.cue("over the network", FadeIn(r, c), GrowArrow(DoubleArrow([-2.9, 1.4, 0], [2.4, 1.4, 0], buff=0, color=DIM)))
        with self.beat(2):
            for i, (hz, d, cc, ph) in enumerate(((1, "10 cm", RED, "ten centimetres between"), (3, "3.3 cm", YELLOW, "a little over three"), (5, "2 cm", GREEN, "stand still"))):
                y = -.1 - .75 * i
                g = VGroup(Line([-4, y, 0], [5, y, 0], color=FAINT, stroke_width=4), *[Dot([-4 + 9 * k / (2 * hz), y, 0], .1, color=cc) for k in range(2 * hz + 1)], tx(f"{hz} Hz", 30, cc, (-5, y)), tx(d, 30, cc, (5.8, y)))
                self.cue(ph, FadeIn(g))
            self.add(tx("hand at 10 cm/s (our number, for scale)", 26, DIM, (.4, .42)))
        with self.beat(3):
            self.cue("A faster low-level controller", FadeIn(box("RT-2: slow outer loop", (-3.1, -2.85), 5, .9, PURPLE, 32), box("tracking: fast inner loop", (3.1, -2.85), 5, .9, GREEN, 32), Arrow([-.55, -2.85, 0], [.55, -2.85, 0], buff=0, color=DIM)))


class S08(F):
    section, heading = 8, "What the web bought, and what it didn't"

    def construct(self):
        t = [("seen tasks", 91, 92, (0, 1)), ("unseen", 62, 32, (0, 1)), ("emergent", 60, 17, (0, 1))]
        G = []
        for i, (n, a, b, _) in enumerate(t):
            h = VBars([("RT-2", a, PURPLE), ("RT-1", b, YELLOW)], (0, 0), 1, 2.2, 1.35, 92, 28)
            h.shift(RIGHT * ((i - 1) * 4.2 - h.base.get_center()[0]) + UP * (-.2 - h.base.get_y()))
            G.append((h, tx(n, 34, at=((i - 1) * 4.2, -1.05))))
        for b, ph in ((0, "ninety-one percent"), (1, "sixty-two"), (2, "averages sixty percent")):
            with self.beat(b):
                h, n = G[b]
                self.cue(ph, *h.grow(0), *h.grow(1), FadeIn(n))
        with self.beat(3):
            self.wipe()
            o = np.array([-4, -1.8, 0])
            self.show(Arrow(o, o + RIGHT * 9, buff=0, color=DIM), Arrow(o, o + UP * 4, buff=0, color=DIM), tx("situations", 32, at=(4, -2.25)), tx("motions", 32, at=(-4, 2.5)))
            r = Rectangle(width=2.6, height=2.2, stroke_width=0, fill_color=YELLOW, fill_opacity=.6).move_to(o, aligned_edge=DL)
            self.cue("does not learn any new motions", FadeIn(r))
            self.cue("widened the set of situations", r.animate.stretch_to_fit_width(7.4).move_to(o, aligned_edge=DL), t=1.4)
            self.cue("wiping, or folding", FadeIn(tx("wiping, folding: no demonstration", 32, RED, (.6, 1.1))))
        with self.beat(4):
            self.cue("Knowledge of what", FadeIn(tx("knowledge of \\emph{what} transfers, knowledge of \\emph{how} does not", 36, GREEN, (0, -3))))


class S09(F):
    section, heading = 9, "Thinking out loud, and what came next"

    def construct(self):
        with self.beat(0):
            for i, (s, c, ph) in enumerate((("Instruction: I'm hungry.", INK, "I'm hungry"), ("Plan: pick rxbar chocolate.", YELLOW, "plan, pick rxbar"), ("Action: 1 128 124 136 121 158 111 255", GREEN, "writes the numbers"))):
                self.cue(ph, FadeIn(Text(s, font="DejaVu Sans Mono", font_size=30, color=c).move_to([-5.4, 2.3 - .75 * i, 0], aligned_edge=LEFT)))
            self.cue("not a measured score", FadeIn(tx("examples, not a measured score", 28, DIM, (0, .05))))
        with self.beat(1):
            self.cue("OpenVLA asks", FadeIn(box("OpenVLA: smaller, open", (-3.4, -1.2), 5.4, 1, BLUE, 34)))
            self.cue("drops the tokens", FadeIn(box("$\\pi_0$: smooth continuous motion", (3.4, -1.2), 5.8, 1, GREEN, 34)))
        with self.beat(2):
            self.show(tokens(8, (0, -2.4), YELLOW, .6, .1), t=.4)
            self.cue("eight integers wide", FadeIn(tx("a bridge, eight integers wide", 38, YELLOW, (0, -3.2))))
