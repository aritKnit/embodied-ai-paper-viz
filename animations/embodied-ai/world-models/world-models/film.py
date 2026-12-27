"""World Models: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/world-models.md
Build:   python tools/build_film.py world-models -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "world-models"
    domain = "embodied-ai"


def track(at=(0, 0), s=1.0):
    P = [(-2.6, -1), (-2.2, .3), (-1.2, 1), (0, .5), (1, .9), (2.3, .4), (2.4, -.7), (1.2, -1.1), (0, -.7), (-1.4, -1.3), (-2.6, -1)]
    return [(at[0] + s * x, at[1] + s * y) for x, y in P]


def car(at, c=BLUE, a=0, s=1.0):
    return VGroup(RoundedRectangle(width=.75, height=.36, corner_radius=.1, stroke_width=0, fill_color=c, fill_opacity=1), Rectangle(width=.22, height=.28, stroke_width=0, fill_color=BG, fill_opacity=.8).shift(RIGHT * .1)).scale(s).rotate(a).move_to([*at, 0])


def road(b, at, w=1.7):
    """A small top view of a road that bends by b."""
    g = VGroup(Square(w, stroke_width=3, color=INK, fill_color="#2c4a35", fill_opacity=1))
    ys = np.linspace(-w / 2, w / 2, 20)
    xs = b * ((ys + w / 2) / w) ** 2
    g.add(Polygon(*[[x - .22, y, 0] for x, y in zip(xs, ys)], *[[x + .22, y, 0] for x, y in zip(xs[::-1], ys[::-1])], stroke_width=0, fill_color=DIM, fill_opacity=1), car((0, -w / 2 + .3), RED, PI / 2, .6))
    return g.move_to([*at, 0])


def fire(at, r=.16):
    return VGroup(Circle(r, stroke_width=0, fill_color=RED, fill_opacity=.9), Circle(r * .55, stroke_width=0, fill_color=YELLOW, fill_opacity=1)).move_to([*at, 0])


def monster(at, s=1.0):
    return VGroup(RoundedRectangle(width=.7, height=.8, corner_radius=.25, stroke_width=0, fill_color=PURPLE, fill_opacity=1), Dot([-.15, .12, 0], .07, color=BG), Dot([.15, .12, 0], .07, color=BG)).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "The racing driver doesn't wait for the picture"

    def construct(self):
        P = [(-6, -.6), (-4.6, -.5), (-3, .2), (-2, 1.4), (-1.6, 2.6)]
        r = curve(P, DIM, 60)
        g, b = car((-3.6, -.15), DIM, .4), car((-2.35, .9), BLUE, .9)
        with self.beat(0):
            self.show(r)
            self.cue("What the driver sees", FadeIn(g.set_opacity(.55), tx("seen", 28, DIM, (-3.7, -1.05))))
            self.cue("is already past", FadeIn(b, tx("really there", 28, BLUE, (-.6, .8))))
        with self.beat(1):
            self.cue("a model in their head", FadeIn(person((2.2, .3), 1)))
            self.cue("what's about to happen", FadeIn(Ellipse(width=2.7, height=1.6, color=YELLOW, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([4.8, 2, 0]), Dot([3.4, 1.35, 0], .1, color=YELLOW), Dot([3, 1.25, 0], .06, color=YELLOW), curve([(4, 1.6), (4.6, 1.75), (5.1, 2.4)], DIM, 22), car((5, 2.25), YELLOW, 1, .7)))
        with self.beat(2):
            self.cue("on our idea of it", FadeIn(tx("we don't act on the world, we act on our idea of it", 38, YELLOW, (0, -1.8))))
        with self.beat(3):
            self.cue("first learns how", FadeIn(box("1. learn how the world works", (-3.3, -2.8), 5.8, .85, BLUE, 32)))
            self.cue("then practises", FadeIn(box("2. practise in that idea", (3.3, -2.8), 5.8, .85, GREEN, 32)))


class S02(F):
    section, heading = 2, "Why not just learn everything at once?"

    def construct(self):
        im = road(.6, (-5.4, 1.5))
        with self.beat(0):
            self.cue("A picture from the game", FadeIn(im, eq(r"64\cdot64\cdot3=12{,}288", size=34, at=(-5, .3))))
            self.cue("decides on three", FadeIn(tx("steering, gas, brake", 32, YELLOW, (4.6, 1.9))))
            self.cue("a score at the end", FadeIn(tx("a score at the end", 32, RED, (4.6, 1.1))))
        big_ = box("millions of parameters", (-.6, 1.5), 4, 1.7, PURPLE, 32)
        with self.beat(1):
            self.cue("one single thin wire", FadeIn(big_), Create(Line([1.4, 1.1, 0], [3.1, 1.1, 0], color=RED, stroke_width=2)))
            self.cue("credit assignment problem", FadeIn(tx("credit assignment: which one was to blame?", 32, RED, (0, .0))))
        with self.beat(2):
            self.cue("contains twelve thousand", FadeIn(Polygon([-4.5, 1.9, 0], [-2.6, 1.9, 0], [-2.6, 1.1, 0], [-4.5, 1.1, 0], stroke_width=0, fill_color=BLUE, fill_opacity=.45)))
            self.cue("None of that needs", FadeIn(tx("no reward needed", 28, BLUE, (-4.2, 2.75))))
        with self.beat(3):
            self.cue("The large part", FadeIn(box("large part: learns from images", (-3, -1.6), 5.8, 1.5, BLUE, 32)))
            self.cue("only a tiny part", FadeIn(box("tiny", (2, -1.6), 1.1, .6, RED, 26), tx("learns from the score", 32, RED, (4.6, -1.6))))


class S03(F):
    section, heading = 3, "V: seeing"

    def construct(self):
        a = ValueTracker(.7)
        with self.beat(0):
            self.show(always_redraw(lambda: road(a.get_value(), (-5.2, 1.3))))
            self.cue("A variational autoencoder", FadeIn(box("encoder", (-2.9, 1.3), 1.7, .9, BLUE, 30), box("decoder", (2.6, 1.3), 1.7, .9, BLUE, 30)), GrowArrow(Arrow([-4.3, 1.3, 0], [-3.8, 1.3, 0], buff=0, color=DIM)))
            S = VGroup(*[Line([-1.5 + .19 * (i % 16), 1.85 - 1.25 * (i // 16), 0], [-1.5 + .19 * (i % 16), 2.75 - 1.25 * (i // 16) - .15, 0], color=DIM, stroke_width=3) for i in range(32)]).shift(DOWN * .3 + RIGHT * -.05)
            rng = np.random.default_rng(1)
            K = VGroup(*[Dot(l.point_from_proportion(rng.uniform(.1, .9)), .06, color=YELLOW) for l in S])
            self.cue("thirty-two numbers", FadeIn(S, K, tx("32 numbers", 28, YELLOW, (-.1, 2.75))))
            self.cue("draw it again", FadeIn(always_redraw(lambda: road(a.get_value() * .93, (5.2, 1.3)))), GrowArrow(Arrow([3.5, 1.3, 0], [4.3, 1.3, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("the curve of the road", a.animate.set_value(-.6), K[3].animate.shift(UP * .3), t=1.2)
            self.play(a.animate.set_value(.5), K[3].animate.shift(DOWN * .3), run_time=1)
        with self.beat(2):
            self.cue("Ten thousand runs", FadeIn(tx("data: 10,000 runs of a random driver", 32, at=(0, -.6))))
            self.show(eq(r"\mathcal L_V=\|x-\hat x\|^2+D_{KL}\big(\mathcal N(\mu,\sigma^2)\,\|\,\mathcal N(0,I)\big)", size=42, at=(0, -1.5)))
        with self.beat(3):
            self.cue("many pixels", FadeIn(tx("it learns what fills many pixels, not what matters for driving", 34, RED, (0, -2.5))))
            self.cue("what a model should keep", FadeIn(tx("what should a model keep?", 34, YELLOW, (0, -3.2))))


class S04(F):
    section, heading = 4, "M: predicting"

    def construct(self):
        with self.beat(0):
            m = VGroup(*[box("LSTM", (-4.4 + 3 * i, 1.5), 1.6, .85, PURPLE, 30) for i in range(3)])
            self.cue("a recurrent network", FadeIn(m), *[GrowArrow(Arrow([-3.6 + 3 * i, 1.5, 0], [-2.2 + 3 * i, 1.5, 0], buff=0, color=PURPLE)) for i in range(2)])
            self.cue("the current code", FadeIn(*[tx("$z_t,\\,a_t$", 30, BLUE, (-4.4 + 3 * i, .35)) for i in range(3)], *[Arrow([-4.4 + 3 * i, .6, 0], [-4.4 + 3 * i, 1.08, 0], buff=0, color=BLUE, stroke_width=4) for i in range(3)]))
            self.cue("predicts the next code", FadeIn(*[tx("$z_{t+1}$", 30, YELLOW, (-4.4 + 3 * i, 2.75)) for i in range(3)], *[Arrow([-4.4 + 3 * i, 1.95, 0], [-4.4 + 3 * i, 2.5, 0], buff=0, color=YELLOW, stroke_width=4) for i in range(3)]))
        with self.beat(1):
            self.cue("a monster may shoot", FadeIn(monster((4.6, 2.2)), fire((5.5, 2.1), .2)))
            self.cue("half a fireball", FadeIn(tx("average: half a fireball", 28, RED, (4.6, 1.2))))
        pl = Plot((-3, 3), (0, .45), 5.4, 1.8, (-3.4, -1.4))
        g = lambda x, m, s: np.exp(-.5 * ((x - m) / s) ** 2) / s / 2.5066
        with self.beat(2):
            self.cue("A mixture of five", FadeIn(pl), Create(pl.fn(lambda x: .4 * g(x, -1.4, .45) + .4 * g(x, 1.4, .4) + .08 * g(x, 0, .5) + .06 * g(x, -2.3, .3) + .06 * g(x, 2.4, .3), YELLOW, 6)), t=1)
            self.cue("One can stand", FadeIn(tx("shoots", 28, RED, pl.p(-1.4, .43)[:2])))
            self.cue("doesn't shoot", FadeIn(tx("doesn't", 28, GREEN, pl.p(1.4, .47)[:2])))
            self.cue("maximise the probability", FadeIn(eq(r"P(z_{t+1}\mid\cdot)=\sum_{k=1}^{5}\pi_k\,\mathcal N(\mu_k,\sigma_k^2)", size=38, at=(3.6, -.6)), eq(r"\mathcal L_M=-\log P(z_{t+1}\mid\cdot)", size=38, at=(3.6, -1.7))))
        with self.beat(3):
            self.cue("two hundred and fifty-six", FadeIn(tx("the memory $h$: 256 numbers that already know something about the future", 32, PURPLE, (0, -3.1))))


class S05(F):
    section, heading = 5, "C: acting with 867 numbers"

    def construct(self):
        with self.beat(0):
            self.cue("thirty-two numbers", FadeIn(Rectangle(width=.35, height=.4, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-6, 2.5, 0]), tx("$z$: 32", 28, BLUE, (-5.1, 2.5))))
            self.cue("two hundred and fifty-six", FadeIn(Rectangle(width=.35, height=2, stroke_width=0, fill_color=PURPLE, fill_opacity=.9).move_to([-6, 1.2, 0]), tx("$h$: 256", 28, PURPLE, (-5.05, 1.2))))
            self.cue("A single matrix", FadeIn(eq(r"a_t=W_c\,[z_t\ h_t]+b_c", size=46, at=(-1.3, 1.5))), GrowArrow(Arrow([-4.4, 1.5, 0], [-3.7, 1.5, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("Do the sum", FadeIn(eq(r"3\cdot288+3=867", size=52, color=YELLOW, at=(-1.4, .5))))
            self.cue("almost five million", FadeIn(Square(2.2, color=DIM, stroke_width=3, fill_color=DIM, fill_opacity=.3).move_to([4.2, 1.4, 0]), tx("V and M: 5 million", 28, DIM, (4.2, 2.8)), Dot([5.9, 1.4, 0], .025, color=YELLOW), tx("C", 28, YELLOW, (6.3, 1.4))))
        with self.beat(2):
            self.cue("deterministic policy", FadeIn(tx("deterministic: no log probability, no gradient", 30, at=(-2, -.4))))
            self.cue("You can breed it", FadeIn(tx("breed it", 34, GREEN, (4.2, -.4))))
        rng = np.random.default_rng(3)
        Z = rng.normal(0, 1, (64, 2))
        opt = np.array([4.6, -2.1])
        def cloud(c, L):
            return VGroup(*[Dot([*(np.array(c) + L @ z), 0], .05, color=YELLOW) for z in Z])
        with self.beat(3):
            self.show(*[Ellipse(width=1.6 * k, height=.6 * k, color=GREEN, stroke_width=2, stroke_opacity=1 - .17 * k).rotate(.4).move_to([*opt, 0]) for k in (.5, 1, 1.7, 2.5)], tx("better", 26, GREEN, (5.6, -3.2)), t=.4)
            R = lambda a, sx, sy: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([sx, sy])
            c = cloud((-4, -2.4), R(0, .5, .5))
            self.cue("Draw sixty-four sets", FadeIn(c))
            self.cue("Move and stretch the bell", Transform(c, cloud((-2, -2.3), R(.1, .9, .4))), t=.8)
            self.play(Transform(c, cloud((1.6, -2.1), R(.15, 1, .35))), run_time=.8)
            self.play(Transform(c, cloud(opt, R(.4, .4, .15))), run_time=.8)
            self.cue("a version that also learns", FadeIn(tx("CMA-ES: 64 drivers per generation", 28, YELLOW, (-3.4, -3.3))))


class S06(F):
    section, heading = 6, "How much is the memory worth?"

    def construct(self):
        T_ = track((-3.5, .6), 1.15)
        with self.beat(0):
            self.show(curve(T_, "#3a414c", 34))
            self.cue("nine hundred points", FadeIn(tx("solved: 900 points on average", 32, YELLOW, (0, 2.85))))
        h = VBars([("only V", 632, RED, "$632\\pm251$"), ("V and M", 906, GREEN, "$906\\pm21$")], (3.8, .6), 1.4, 2.7, 2.4, 1000, 30)
        rng = np.random.default_rng(5)
        with self.beat(1):
            w = [(x + rng.normal(0, .17), y + rng.normal(0, .17)) for x, y in T_[:-1]]
            c = curve(w + [w[0]], RED, 4)
            self.cue("six hundred and thirty-two", *h.grow(0))
            self.cue("It wobbles", Create(c), t=1.8)
        with self.beat(2):
            self.cue("nine hundred and six", *h.grow(1), FadeIn(DashedLine([1.6, h.base.get_y() + 2.43, 0], [6, h.base.get_y() + 2.43, 0], color=YELLOW)))
            self.cue("takes the bends smoothly", FadeOut(c), Create(curve(T_, GREEN, 5)), t=1.6)
        with self.beat(3):
            self.cue("nothing at all was dreamed", FadeIn(tx("nothing dreamed yet: M is only an eye with a sense of time", 32, at=(0, -2.1))))
            self.cue("Good predictions make", FadeIn(tx("good predictions make good features", 38, YELLOW, (0, -2.9))))


class S07(F):
    section, heading = 7, "In the dream"

    def construct(self):
        def game(x, c, dim=1):
            return VGroup(Rectangle(width=5, height=3, color=c, stroke_width=4, fill_color=BG, fill_opacity=1), monster((-1.5, .9), .8), monster((0, .9), .8), monster((1.5, .9), .8)).move_to([x, 1, 0])
        a, b = game(-3.6, GREEN), game(3.4, YELLOW)
        with self.beat(0):
            self.show(a, tx("the real game", 30, GREEN, (-3.6, 2.8)))
            self.cue("one more output", FadeIn(b, tx("M's dream", 30, YELLOW, (3.4, 2.8))))
            self.cue("A state, a transition", FadeIn(tx("state, transition, end: that's a game", 28, at=(3.4, -.85))))
            self.cue("switch off the real game", FadeIn(veil(a, .85)))
        with self.beat(1):
            p = person((3.4, .0), .5, BLUE)
            self.cue("It plays in M", FadeIn(p))
            x = 0
            for k, d in enumerate((-1.2, 1, -.6, 1.3, -.9)):
                f = fire((3.4 + (-1.5, 0, 1.5)[k % 3], 1.5))
                self.play(FadeIn(f), run_time=.15)
                self.play(f.animate.move_to([3.4 + x, -.35, 0]), p.animate.move_to([3.4 + d, p.get_y(), 0]), run_time=.7)
                self.play(FadeOut(f), run_time=.12)
                x = d
        with self.beat(2):
            self.cue("Put it into the real game", FadeIn(game(-3.6, GREEN), person((-3.6, 0), .5, BLUE)))
            self.cue("eleven hundred", FadeIn(tx("needed: 750 steps, reached: 1092", 36, GREEN, (0, -1.8))))
        with self.beat(3):
            self.cue("And the skill was real", FadeIn(tx("learned in a dream, and the skill was real", 38, YELLOW, (0, -2.8))))


class S08(F):
    section, heading = 8, "The dream that cheats"

    def construct(self):
        with self.beat(0):
            M = VGroup(*[monster((-5.4 + 1.3 * i, 2.2), .8) for i in range(3)])
            p = person((-4.1, .9), .55, BLUE)
            self.show(M, p, t=.3)
            self.cue("to and fro", p.animate(rate_func=there_and_back).shift(RIGHT * 1), t=.7)
            self.play(p.animate(rate_func=there_and_back).shift(LEFT * 1), run_time=.7)
            self.cue("it was immortal", FadeIn(tx("dream: immortal", 30, GREEN, (-4.1, .1))))
            self.cue("it died straight away", FadeIn(tx("real game: dead straight away", 30, RED, (-4.1, -.45))))
        with self.beat(1):
            self.cue("finds the errors", FadeIn(tx("whoever optimises finds the errors in the model", 32, YELLOW, (0, -3.2))))
        pl = Plot((0, 1.35), (0, 2200), 5.4, 3.2, (3, .9), xt=(.1, .5, 1, 1.3), yt=(1000, 2000), x="temperature $\\tau$", y="survival steps")
        D, R_ = [(.1, 2086), (.5, 2060), (1, 1145), (1.15, 918), (1.3, 732)], [(.1, 193), (.5, 196), (1, 868), (1.15, 1092), (1.3, 753)]
        with self.beat(2):
            self.cue("There's a dial", FadeIn(pl))
            self.cue("over two thousand", FadeIn(pl.dot(.1, 2086, YELLOW, .1)))
            self.cue("a hundred and ninety-three", FadeIn(pl.dot(.1, 193, GREEN, .1)), Create(pl.hline(210, DIM)), FadeIn(tx("pure chance 210", 24, DIM, pl.p(.95, 330)[:2])))
        with self.beat(3):
            self.cue("Turned up to one point", Create(pl.line(*zip(*D), YELLOW, 5)), Create(pl.line(*zip(*R_), GREEN, 5)), *[FadeIn(pl.dot(x, y, YELLOW, .08)) for x, y in D], *[FadeIn(pl.dot(x, y, GREEN, .08)) for x, y in R_], FadeIn(tx("dream", 28, YELLOW, pl.p(.72, 1950)[:2]), tx("reality", 28, GREEN, pl.p(.6, 640)[:2])), t=1)
            self.cue("makes you robust", FadeIn(eq(r"\pi_k\propto\pi_k^{1/\tau},\quad \sigma_k^2\leftarrow\tau\sigma_k^2", size=38, at=(-3.6, -1.4)), eq(r"(0.9,\,0.1)\ \xrightarrow{\tau=0.1}\ (1,\ 3\cdot10^{-10})", size=38, color=RED, at=(-3.6, -2.2))))
            self.cue("domain randomisation", FadeIn(tx("domain randomisation, from the other side", 28, GREEN, (3.4, -2.2))))


class S09(F):
    section, heading = 9, "What was missing"

    def construct(self):
        with self.beat(0):
            self.cue("a random player never", FadeIn(tx("a random player never sees the second room", 32, RED, (0, 2.7))))
            N = [box(s, p, 2.6, .85, BLUE, 32) for s, p in (("collect", (-4.4, .9)), ("model", (0, .9)), ("practise", (4.4, .9)))]
            self.cue("collect with the agent", FadeIn(N[0]))
            self.cue("improve the model", FadeIn(N[1]), GrowArrow(arrow(N[0], N[1])))
            self.cue("practise, collect", FadeIn(N[2]), GrowArrow(arrow(N[1], N[2])))
            self.cue("In a loop", Create(CurvedArrow([4.4, .4, 0], [-4.4, .4, 0], angle=-.7, color=BLUE)))
        with self.beat(1):
            self.cue("a thousand numbers", FadeIn(tx("evolution: fine for a thousand numbers, not for a million", 32, at=(0, 1.8))))
        with self.beat(2):
            C = VGroup(*[Circle(.35, color=PURPLE, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-5 + 2 * i, -2.3, 0]) for i in range(5)])
            self.cue("You can differentiate", FadeIn(C, *[Arrow([-4.6 + 2 * i, -2.3, 0], [-3.4 + 2 * i, -2.3, 0], buff=0, color=DIM) for i in range(4)]))
            self.cue("Why breed", Create(CurvedArrow([3, -2.75, 0], [-5, -2.75, 0], angle=-.35, color=YELLOW, stroke_width=6)), t=1)
            self.cue("It's called Dreamer", FadeIn(tx("next: Dreamer", 36, YELLOW, (5.6, -2.3))))
