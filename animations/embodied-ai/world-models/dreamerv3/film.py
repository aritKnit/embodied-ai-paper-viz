"""DreamerV3: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/dreamerv3.md
Build:   python tools/build_film.py dreamerv3 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "dreamerv3"
    domain = "embodied-ai"


def symlog(x):
    return np.sign(x) * np.log(abs(x) + 1)


def diamond(at, s=1.0):
    return Polygon([-.5, .25, 0], [-.25, .55, 0], [.25, .55, 0], [.5, .25, 0], [0, -.55, 0], color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.5).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "A diamond without a teacher"

    def construct(self):
        N = ("log", "planks", "sticks", "table", "wood pick", "cobble", "stone pick", "iron ore", "furnace", "iron", "iron pick", "diamond")
        ST = VGroup(*[Rectangle(width=.98, height=.3 + .22 * i, stroke_width=1, color=BG, fill_color=BLUE if i == 11 else DIM, fill_opacity=.8).move_to([-5.5 + 1 * i, -1, 0], aligned_edge=DOWN) for i in range(12)])
        L = VGroup(*[tx(s, 20).move_to([-5.5 + i, -.55 + .22 * i, 0]) for i, s in enumerate(N)])
        with self.beat(0):
            self.cue("fell trees", LaggedStart(*[FadeIn(a, b) for a, b in zip(ST[:5], L[:5])], lag_ratio=.4), t=2.5)
            self.cue("Then stone", LaggedStart(*[FadeIn(a, b) for a, b in zip(ST[5:11], L[5:11])], lag_ratio=.4), t=2.5)
            self.cue("Then dig deep down", FadeIn(ST[11], L[11], diamond((5.5, 2.6), .8)))
            self.cue("there's one point", FadeIn(tx("one point per stage, the first time; otherwise nothing", 30, YELLOW, (-2, 2.6))))
        with self.beat(1):
            self.cue("practically impossible", FadeIn(tx("by random tries: practically impossible", 30, RED, (-2, 2))))
        with self.beat(2):
            self.cue("Only from images", FadeIn(tx("only from images and points, no human video", 30, GREEN, (-2, 1.4))))
        with self.beat(3):
            self.cue("the same settings", FadeIn(box("settings", (0, -2.7), 2.2, .8, YELLOW, 32)))
            for i, s in enumerate(("pendulum", "Atari", "robot", "Minecraft")):
                b = box(s, (-5.4 + 3.6 * i, -1.65), 2.2, .6, BLUE, 26)
                self.play(FadeIn(b), Create(Line(b.get_bottom(), [-.75 + .5 * i, -2.3, 0], color=DIM, stroke_width=3)), run_time=.35)
            self.cue("Nobody turned a dial", FadeIn(tx("nobody turned a dial", 30, GREEN, (4, -2.7))))


class S02(F):
    section, heading = 2, "The real enemy is the scale"

    def construct(self):
        with self.beat(0):
            for i, (s, c, ph) in enumerate((("game A: +1", BLUE, "In one game"), ("game B: +10,000", RED, "In the next"), ("game C: $-1$ per second", PURPLE, "In a third"))):
                self.cue(ph, FadeIn(box(s, (-4.3 + 4.3 * i, 2.4), 4, .85, c, 32)))
        with self.beat(1):
            self.cue("zero point zero one", FadeIn(eq(r"(0.1\cdot1)^2=0.01", size=44, color=BLUE, at=(-4.3, 1.3)), Rectangle(width=1, height=.03, stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to([-4.3, -1.5, 0])))
            self.cue("a million", FadeIn(eq(r"(0.1\cdot10^4)^2=10^6", size=44, color=RED, at=(0, 1.3))), GrowFromEdge(Rectangle(width=1, height=2.4, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([0, -1.5, 0], aligned_edge=DOWN), DOWN))
            self.cue("The gradient explodes", FadeIn(tx("(not to scale: it leaves the picture)", 26, DIM, (3.3, -.4))))
        with self.beat(2):
            self.cue("a gold bar", FadeIn(tx("cut off at 1: a gold bar is worth a crumb", 32, YELLOW, (0, -2.1))))
        with self.beat(3):
            self.cue("We need a function", FadeIn(tx("small numbers: leave them. Large ones: squeeze. Negative and reversible too.", 32, GREEN, (0, -2.9))))


class S03(F):
    section, heading = 3, "Symlog"

    def construct(self):
        pl = Plot((-20, 20), (-3.2, 3.2), 5.6, 3.9, (-3.5, .3))
        with self.beat(0):
            self.cue("The sign, times", FadeIn(eq(r"\text{symlog}(x)=\text{sign}(x)\,\ln(|x|+1)", size=44, color=YELLOW, at=(3, 2.5))))
            self.show(pl, pl.hline(0, DIM), pl.vline(0, DIM), t=.3)
            self.play(Create(pl.fn(lambda x: symlog(x), YELLOW, 6, -20, 20)), run_time=1)
            R = [("0.1", "0.095", "Zero point one"), ("1", "0.693", "One: zero"), ("10", "2.398", "Ten: two"), ("1{,}000", "6.909", "A thousand"), ("100{,}000", "11.513", "A hundred thousand")]
            for i, (a, b, ph) in enumerate(R):
                an = [FadeIn(eq(rf"{a}\ \to\ {b}", size=40, at=(3, 1.55 - .6 * i)))]
                if i in (1, 2):
                    v = float(a)
                    an.append(FadeIn(pl.dot(v, symlog(v), GREEN)))
                self.cue(ph, *an, t=.4)
        with self.beat(1):
            self.cue("minus twenty and plus", FadeIn(tx("all games fit between $-20$ and $+20$", 32, GREEN, (0, -2.1))))
        with self.beat(2):
            self.cue("you apply the inverse", FadeIn(eq(r"\text{symexp}(x)=\text{sign}(x)\,(e^{|x|}-1)", size=42, color=BLUE, at=(0, -2.7))))
        with self.beat(3):
            self.cue("by what do I divide", FadeIn(tx("it replaces the question: by what do I divide?", 30, at=(0, -3.35))))


class S04(F):
    section, heading = 4, "Two-hot: when the return is a gamble"

    def construct(self):
        with self.beat(0):
            pl = Plot((0, 11), (0, 1), 4, 1.5, (-4, 2.05), xt=(0, 10), x="return", y="how often")
            self.cue("zero in most cases", FadeIn(pl, Rectangle(width=.35, height=1.2, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to(pl.p(.45, 0), aligned_edge=DOWN)))
            self.cue("sometimes to one of ten", FadeIn(Rectangle(width=.35, height=.35, stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to(pl.p(10, 0), aligned_edge=DOWN)))
            self.cue("learns the average", Create(pl.vline(2.2, RED)), FadeIn(tx("average: never happens", 28, RED, (-2.9, 2.1))))
        with self.beat(1):
            self.cue("They're placed", FadeIn(eq(r"B=\text{symexp}(-20\ ..\ 20)", size=42, color=YELLOW, at=(3.4, 2.4)), tx("dense near zero, wide apart outside", 28, at=(3.4, 1.7))))
        B = [0, 1.718, 6.389, 19.086]
        u = 10.6 / 20
        X = lambda v: -5.6 + u * v
        with self.beat(2):
            ax = Line([X(0), -1.1, 0], [X(20), -1.1, 0], color=DIM, stroke_width=3)
            self.cue("An example with the boxes", FadeIn(ax, *[VGroup(Line([X(b), -1.2, 0], [X(b), -1, 0], color=INK, stroke_width=5), tx(s, 28, at=(X(b), -1.5))) for b, s in zip(B, ("0", "1.7", "6.4", "19"))]))
            self.cue("The target is three", FadeIn(Triangle(color=RED, fill_color=RED, fill_opacity=1).scale(.11).rotate(PI).move_to([X(3), -.9, 0]), tx("3", 28, RED, (X(3), -.6))))
            self.cue("seventy-three percent", GrowFromEdge(Rectangle(width=.4, height=1.6 * .726, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([X(B[1]), -1, 0], aligned_edge=DOWN), DOWN), FadeIn(tx("73\\%", 28, GREEN, (X(B[1]), .42))))
            self.cue("twenty-seven", GrowFromEdge(Rectangle(width=.4, height=1.6 * .274, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([X(B[2]), -1, 0], aligned_edge=DOWN), DOWN), FadeIn(tx("27\\%", 28, GREEN, (X(B[2]), -.3))))
            self.cue("you get exactly three", FadeIn(eq(r"0.726\cdot1.718+0.274\cdot6.389=3", size=40, color=GREEN, at=(0, -2.2)), tx("(our boxes)", 24, DIM, (4.6, -2.2))))
        with self.beat(3):
            self.cue("The size is in the boxes", FadeIn(tx("the size is in the boxes, not in the error: the gradient stays small", 32, YELLOW, (0, -3))))


class S05(F):
    section, heading = 5, "Two directions of the KL"

    def construct(self):
        a, b = box("eyes open $q$", (-4.6, 1.6), 2.8, 1, BLUE, 32), box("eyes closed $p$", (4.6, 1.6), 2.8, 1, YELLOW, 32)
        with self.beat(0):
            m = eq(r"KL[\,q\,\|\,p\,]", size=44, at=(0, 2.1))
            l = DoubleArrow([-3.1, 1.6, 0], [3.1, 1.6, 0], buff=0, color=DIM)
            self.show(a, b, m, l)
        with self.beat(1):
            self.cue("the model stops looking", FadeIn(tx("pull too hard on the seeing, and the model stops looking", 30, RED, (0, .4))))
        with self.beat(2):
            self.cue("Now they're separated", FadeOut(l, m))
            self.cue("For the prediction", GrowArrow(Arrow([3.1, 1.9, 0], [-3.1, 1.9, 0], buff=0, color=YELLOW, stroke_width=12)), FadeIn(eq(r"\mathcal L_{dyn}=\max(1,\,KL[\text{sg}(q)\|p])\cdot 1", size=34, color=YELLOW, at=(0, 2.5))))
            self.cue("For the seeing", GrowArrow(Arrow([-3.1, 1.4, 0], [3.1, 1.4, 0], buff=0, color=BLUE, stroke_width=3)), FadeIn(eq(r"\mathcal L_{rep}=\max(1,\,KL[q\|\text{sg}(p)])\cdot 0.1", size=34, color=BLUE, at=(0, .95))))
            self.cue("below one nat", FadeIn(tx("below 1 nat: both off", 28, GREEN, (0, -.25))))
        with self.beat(3):
            rng = np.random.default_rng(2)
            H = np.zeros(32); H[11], H[12], H[19] = .7, .2, .1
            die = VGroup(*[Rectangle(width=.28, height=max(.01, 1.3 * h), stroke_width=0, fill_color=PURPLE, fill_opacity=.9).move_to([-5.4 + .34 * i, -2.3, 0], aligned_edge=DOWN) for i, h in enumerate(H)])
            self.cue("dice instead of bells", FadeIn(die, tx("one die: 32 faces", 28, PURPLE, (-4.2, -.9))))
            self.cue("mix in one percent", FadeIn(*[Rectangle(width=.28, height=.09, stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to([-5.4 + .34 * i, -2.3, 0], aligned_edge=UP) for i in range(32)], tx("1\\% pure chance everywhere", 28, GREEN, (2.6, -.9))))
            self.cue("three in ten thousand", FadeIn(eq(r"p\ \ge\ \frac{0.01}{32}\approx0.0003,\qquad KL\ \le\ \ln\frac{32}{0.01}\approx8", size=40, at=(0, -3.1))))


class S06(F):
    section, heading = 6, "The policy: back to REINFORCE"

    def construct(self):
        with self.beat(0):
            for i, s in enumerate(("jump", "hit", "open the menu")):
                self.cue(("jump", "hit", "open the menu")[i], FadeIn(box(s, (-4 + 4 * i, 2.4), 3, .8, BLUE, 30)), t=.35)
            self.cue("differentiate through a choice", FadeIn(tx("you can't differentiate through a choice", 30, RED, (0, 1.6))))
        with self.beat(1):
            e = eq(r"\nabla_\theta J=\mathbb E\big[\,A\ \nabla_\theta\log\pi_\theta(a\mid s)\,\big]", size=50, color=YELLOW, at=(0, .6))
            self.cue("Advantage times", FadeIn(e))
            self.cue("a flood of imagined", FadeIn(tx("in the dream, attempts cost nothing: the variance drowns", 30, GREEN, (0, -.2))))
        with self.beat(2):
            self.cue("a bonus for randomness", FadeIn(eq(r"+\ \eta\,\mathcal H[\pi_\theta]", size=50, color=PURPLE, at=(0, -1))))
            P = Polygon([0, -2.2, 0], [-.25, -2.8, 0], [.25, -2.8, 0], color=DIM, fill_color=DIM, fill_opacity=1)
            bar = VGroup(Line([-2.4, -2.15, 0], [2.4, -2.15, 0], color=INK, stroke_width=6), tx("advantage", 28, YELLOW, (-2.4, -1.8)), tx("bonus", 28, PURPLE, (2.4, -1.8)))
            self.show(P, bar, t=.3)
            self.cue("the bonus is meaningless", Rotate(bar, .14, about_point=[0, -2.15, 0]), FadeIn(tx("large rewards: bonus meaningless", 26, YELLOW, (-4.6, -3.1))))
            self.cue("only does random", Rotate(bar, -.28, about_point=[0, -2.15, 0]), FadeIn(tx("small rewards: only random", 26, PURPLE, (4.6, -3.1))))


class S07(F):
    section, heading = 7, "Normalising, but not at any price"

    def construct(self):
        with self.beat(0):
            self.cue("So divide the advantages", FadeIn(tx("divide by the typical size: which one?", 34, YELLOW, (0, 2.7))))
            n = VGroup(*[Rectangle(width=.18, height=h, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-5.6 + .3 * i, 1.3, 0]) for i, h in enumerate((.05, .08, .04, .07, .06, .09, .05, .07))])
            self.cue("a bit of noise", FadeIn(n, tx("nothing found: $\\pm0.02$", 28, DIM, (-4.6, .4))))
            n2 = VGroup(*[Rectangle(width=.18, height=h, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-.9 + .3 * i, 1.3, 0]) for i, h in enumerate((.9, 1.5, .7, 1.3, 1.1, 1.65, .9, 1.3))])
            self.cue("huge signals", GrowArrow(Arrow([-3.1, 1.3, 0], [-1.3, 1.3, 0], buff=0, color=RED)), FadeIn(n2, eq(r"\frac{0.02}{0.02}=1", size=40, color=RED, at=(2.8, 1.3))))
            self.cue("from nothing", FadeIn(tx("noise becomes conviction", 28, RED, (5.1, .5))))
        with self.beat(1):
            self.cue("between the fifth", FadeIn(eq(r"S=\text{Per}(R^\lambda,95)-\text{Per}(R^\lambda,5)", size=44, at=(-2.8, -.5))))
            self.cue("never divide by less", FadeIn(eq(r"\frac{A}{\max(1,\,S)}", size=54, color=GREEN, at=(4, -.6))))
            self.cue("Large returns are made", FadeIn(eq(r"\frac{400}{800}=0.5", size=42, color=GREEN, at=(3.4, -1.9)), tx("found something", 26, DIM, (5.7, -1.9))))
            self.cue("Small ones are left", FadeIn(eq(r"\frac{0.02}{1}=0.02", size=42, color=GREEN, at=(-3.4, -1.9)), tx("found nothing", 26, DIM, (-5.8, -1.9))))
        with self.beat(2):
            self.cue("from curiosity to greed", FadeIn(tx("the switch from curiosity to greed happens by itself", 36, YELLOW, (0, -3))))


class S08(F):
    section, heading = 8, "A hundred and fifty tasks"

    def construct(self):
        with self.beat(0):
            G = VGroup(*[Square(.24, color=BLUE, stroke_width=2, fill_color=BLUE, fill_opacity=.45) for _ in range(150)]).arrange_in_grid(5, 30, buff=.08).move_to([-1.7, 2.1, 0])
            self.cue("more than a hundred and fifty", FadeIn(G, tx("150+ tasks", 32, BLUE, (5.2, 2.1))))
            h = HBars([("DreamerV3", 830, GREEN, "830\\%"), ("PPO", 180, DIM, "180\\%")], (-1.2, .45), 5, .45, .65, 830, 30)
            self.cue("eight hundred and thirty", *h.grow(0), FadeIn(tx("Atari median, human = 100\\%", 26, DIM, (4.7, .1))))
            self.cue("a hundred and eighty", *h.grow(1))
        with self.beat(1):
            self.cue("Every one of the ten", FadeIn(*[diamond((-6 + .75 * i, -1), .5) for i in range(10)], tx("in all 10 runs", 30, BLUE, (3, -1))))
            self.cue("two hundred and fifty episodes", FadeIn(tx("but only in 1 of 250 episodes: a proof, not a miner", 30, YELLOW, (0, -1.8))))
        with self.beat(2):
            self.cue("From twelve to four hundred", FadeIn(*[Square(.3 + .2 * i, color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=.4).move_to([-5 + 1.2 * i, -3.1 + .1 * i, 0]) for i in range(4)], tx("12M to 400M parameters: larger is simply better", 30, GREEN, (2.7, -2.9))))


class S09(F):
    section, heading = 9, "What does the work?"

    def construct(self):
        P = VGroup(*[Rectangle(width=.25, height=1.5, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-6 + .9 * i, 1.3, 0]) for i in range(10)])
        br = VGroup(*[Rectangle(width=.88, height=.25, stroke_width=1, color=BG, fill_color=INK, fill_opacity=.9).move_to([-6 + .9 * i, 2.2, 0]) for i in range(10)])
        with self.beat(0):
            self.show(P, br)
            for k in (3, 7):
                self.play(FadeOut(P[k]), br[k].animate.shift(DOWN * 1.4).rotate(.3), run_time=.7)
            for i, (s, ph) in enumerate((("1. the KL part", "the KL part"), ("2. normalisation", "Then the normalisation"), ("3. the boxes", "Then the boxes"))):
                self.cue(ph, FadeIn(tx(s, 30, YELLOW).move_to([3.4, 2.2 - .55 * i, 0], aligned_edge=LEFT)), t=.4)
            self.cue("removes a way to die", FadeIn(tx("each one removes a way to die", 32, GREEN, (0, .1))))
        with self.beat(1):
            im, rw, ag = box("images", (-4, -.9), 2.4, .8, BLUE, 32), box("reward", (4, -.9), 2.4, .8, RED, 32), box("agent", (0, -.9), 2.2, .9, PURPLE, 32)
            self.cue("They cut off the gradients", FadeIn(im, rw, ag, Line([-2.8, -.9, 0], [-1.1, -.9, 0], color=BLUE, stroke_width=16), Line([2.8, -.9, 0], [1.1, -.9, 0], color=RED, stroke_width=3)))
            self.cue("Not from the reward", FadeIn(tx("most of it comes from predicting the world", 34, BLUE, (0, -1.9))))
        with self.beat(2):
            self.cue("all the videos in the world", FadeIn(tx("so why not learn it from all the videos in the world?", 36, YELLOW, (0, -2.8))))
