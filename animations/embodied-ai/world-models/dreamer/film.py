"""Dreamer: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/dreamer.md
Build:   python tools/build_film.py dreamer -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "dreamer"
    domain = "embodied-ai"


def bell(at, w, h, c, m=0, s=.22):
    xs = np.linspace(-.5, .5, 60)
    return poly([[at[0] + w * x, at[1] + h * np.exp(-.5 * ((x - m) / s) ** 2), 0] for x in xs], c, 5)


def chain(n, y, x0, dx, c=PURPLE, r=.35, lab=None):
    C = VGroup(*[Circle(r, color=c, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([x0 + dx * i, y, 0]) for i in range(n)])
    A = VGroup(*[Arrow([x0 + dx * i + r + .05, y, 0], [x0 + dx * (i + 1) - r - .05, y, 0], buff=0, color=DIM) for i in range(n - 1)])
    T_ = VGroup(*[tx(lab(i), 28).move_to(C[i]) for i in range(n)]) if lab else VGroup()
    return C, A, T_


class S01(F):
    section, heading = 1, "Breeding or calculating"

    def construct(self):
        G = VGroup(*[RoundedRectangle(width=.34, height=.2, corner_radius=.05, stroke_width=0, fill_color=BLUE, fill_opacity=.9) for _ in range(64)]).arrange_in_grid(8, 8, buff=.12).move_to([-4.6, 1.2, 0])
        with self.beat(0):
            self.cue("Sixty-four candidates", FadeIn(G, tx("64 candidates", 30, BLUE, (-4.6, 2.8))))
            rng = np.random.default_rng(1)
            keep = set(rng.choice(64, 14, replace=False))
            self.cue("the best survive", *[g.animate.set_fill(GREEN if i in keep else DIM, .95 if i in keep else .25) for i, g in enumerate(G)])
        with self.beat(1):
            self.cue("It doesn't know why", FadeIn(tx("knows who lived longer, not why", 28, RED, (-4.3, -.45))))
        with self.beat(2):
            C, A, _ = chain(5, 1.4, .2, 1.5)
            self.cue("Every arrow in it", FadeIn(C, A, tx("reward", 28, GREEN, (6.2, 2.1)), tx("steering", 28, YELLOW, (.2, 2.1))))
            self.cue("with the chain rule", Create(CurvedArrow([6.2, .95, 0], [.2, .95, 0], angle=-.5, color=YELLOW, stroke_width=6)), FadeIn(tx("the chain rule", 30, YELLOW, (3.2, -.35))), t=1.2)
        with self.beat(3):
            self.cue("which driver was better", FadeIn(tx("which driver was better?", 34, DIM, (-3.6, -1.6))))
            self.cue("which direction makes", FadeIn(tx("which direction makes this driver better?", 34, GREEN, (3, -1.6))))
            self.cue("hundreds of thousands", FadeIn(tx("so the policy can have hundreds of thousands of parameters", 34, YELLOW, (0, -2.7))))


class S02(F):
    section, heading = 2, "A state you can dream in"

    def construct(self):
        C, A, T_ = chain(4, .3, -4.5, 3, lab=lambda i: f"$s_{i + 1}$")
        im = VGroup(*[photo((-4.5 + 3 * i, -1.35), 1.3, .85, [cup((-.3 + .2 * i, -.1), .4)]) for i in range(4)])
        up = VGroup(*[Arrow([-4.5 + 3 * i, -.9, 0], [-4.5 + 3 * i, -.1, 0], buff=0, color=BLUE) for i in range(4)])
        with self.beat(0):
            self.show(C, A, T_)
        with self.beat(1):
            B = VGroup(*[bell((-4.5 + 3 * i, 1), 1.8, 1, BLUE, .06, .15) for i in range(4)])
            O = VGroup(*[bell((-4.5 + 3 * i, 1), 1.8, .8, YELLOW, -.12, .2) for i in range(4)])
            self.cue("One with your eyes open", FadeIn(im, up, B, tx("eyes open: $p(s_t\\mid s_{t-1},a_{t-1},o_t)$", 30, BLUE, (-3.4, 2.75))))
            self.cue("with your eyes closed", FadeIn(O, tx("eyes closed: $q(s_t\\mid s_{t-1},a_{t-1})$", 30, YELLOW, (3.4, 2.75))))
        with self.beat(2):
            self.cue("both should say the same", *[Transform(B[i], bell((-4.5 + 3 * i, 1), 1.8, .95, BLUE, -.02, .165)) for i in range(4)], *[Transform(O[i], bell((-4.5 + 3 * i, 1), 1.8, .9, YELLOW, -.05, .175)) for i in range(4)], t=1)
            self.cue("there are no images", FadeOut(im, up, B))
        with self.beat(3):
            self.cue("With the KL divergence", FadeIn(eq(r"D_{KL}\big[\,p\,\|\,q\,\big]", size=52, color=GREEN, at=(0, -1.6)), tx("the bridge between waking and dreaming", 32, GREEN, (0, -2.7))))


class S03(F):
    section, heading = 3, "The loss, term by term"

    def construct(self):
        with self.beat(0):
            for i, (s, e, c, ph) in enumerate((("draw the image", r"\ln q(o_t\mid s_t)", BLUE, "Draw the image"), ("say the reward", r"+\ \ln q(r_t\mid s_t)", GREEN, "Say the reward"), ("stay together", r"-\ D_{KL}[\,p\,\|\,q\,]", RED, "don't let the two bells"))):
                self.cue(ph, FadeIn(eq(e, size=44, color=c, at=(-4.4 + 4.4 * i, 2.4)), tx(s, 28, c, (-4.4 + 4.4 * i, 1.7))))
        with self.beat(1):
            self.cue("makes the prediction better", FadeIn(tx("better prediction", 30, GREEN, (4.4, 1))))
            self.cue("holds back the seeing", FadeIn(tx("but it holds back the seeing", 30, RED, (4.4, .5))))
        with self.beat(2):
            self.cue("both bells are the same", FadeIn(bell((-4.4, -.1), 2.4, 1.1, BLUE), bell((-4.4, -.1), 2.4, 1.05, YELLOW)))
            self.cue("A perfect prediction", FadeIn(tx("KL = 0: a perfect prediction of nothing", 28, RED, (-4, -.6))))
        with self.beat(3):
            pl = Plot((0, 8), (0, 8), 4.6, 2.1, (3.2, -1.8), xt=(3,), yt=(3,), x="KL in nats", y="cost")
            self.cue("Up to three nats", FadeIn(pl), Create(pl.line([0, 3, 8], [3, 3, 8], YELLOW, 6)))
            self.cue("They're called free nats", FadeIn(tx("free nats: up to 3 no gradient", 30, YELLOW, (-3.4, -1.7)), eq(r"\max(3,\ D_{KL})", size=44, color=YELLOW, at=(-3.4, -2.5))))


class S04(F):
    section, heading = 4, "The policy inside the dream"

    def construct(self):
        with self.beat(0):
            self.cue("squashed with a hyperbolic", FadeIn(eq(r"a_\tau=\tanh\big(\mu_\phi(s_\tau)+\sigma_\phi(s_\tau)\,\epsilon\big),\quad \epsilon\sim\mathcal N(0,I)", size=44, at=(0, 2.4))))
            self.cue("mean plus spread", FadeIn(tx("mean + spread $\\cdot$ fixed noise", 30, YELLOW, (0, 1.65))))
        C, A, T_ = chain(4, .5, -4.8, 3.2, lab=lambda i: f"$s_{i + 1}$")
        with self.beat(1):
            self.show(C, A, T_, *[tx(f"$a_{i + 1}$", 28, YELLOW, (-3.2 + 3.2 * i, .9)) for i in range(3)])
            self.cue("The chain has no gap", *[a.animate.set_color(GREEN) for a in A])
        with self.beat(2):
            self.cue("The policy gradient", FadeIn(tx("score function", 34, BLUE, (-3.6, -.7)), VGroup(Arrow([-.3, 0, 0], [-.3, .8, 0], buff=0, color=GREEN), Arrow([.3, .8, 0], [.3, 0, 0], buff=0, color=RED)).move_to([-5.9, -1.6, 0]), lines("more likely, or less likely", "needs $\\log\\pi$, no derivative of the world", size=28, at=(-2.5, -1.6))))
            self.cue("And the way here", FadeIn(tx("pathwise", 34, YELLOW, (3.6, -.7)), Arrow([1.3, -2, 0], [2, -1.2, 0], buff=0, color=YELLOW), lines("a direction for each action", "needs $\\partial$world, no $\\log\\pi$", size=28, at=(4.1, -1.6))))
        with self.beat(3):
            self.cue("only the first is possible", FadeIn(tx("real world: only this one", 28, DIM, (-3.6, -2.5))))
            self.cue("you can use the second", FadeIn(tx("in your own dream: this one", 28, GREEN, (3.6, -2.5))), Create(CurvedArrow([4.8, .1, 0], [-4.8, .1, 0], angle=-.12, color=YELLOW, stroke_width=5)))


class S05(F):
    section, heading = 5, "Beyond the horizon"

    def construct(self):
        x0, dx, y = -6, .36, .6
        D = VGroup(*[Dot([x0 + dx * i, y, 0], .09, color=PURPLE) for i in range(16)])
        with self.beat(0):
            self.show(D[0], t=.3)
            self.cue("Fifteen steps", LaggedStart(*[FadeIn(d) for d in D[1:]], lag_ratio=.1), FadeIn(tx("15 dreamed steps", 30, PURPLE, (-3.3, .05))), t=1)
        goal = VGroup(Line([0, 0, 0], [0, .8, 0], color=INK, stroke_width=4), Polygon([0, .8, 0], [.55, .6, 0], [0, .4, 0], stroke_width=0, fill_color=GREEN, fill_opacity=1)).move_to([x0 + 20 * dx + .27, y + .35, 0])
        with self.beat(1):
            self.cue("twenty steps away", FadeIn(goal, tx("20 steps away", 28, GREEN, (1.6, .05))))
            self.cue("It stays put", FadeIn(Line([x0, y + .3, 0], [x0 + 15 * dx, y + .3, 0], color=RED, stroke_width=5), tx("no reward in sight: flat", 28, RED, (-4.4, 1.6))))
        with self.beat(2):
            self.cue("The critic", FadeIn(box("critic $v(s_{15})$", (-.7, 2.3), 2.8, .8, YELLOW, 30)), Create(poly([[x0 + dx * i, y + .3 + .75 * .83 ** (15 - i), 0] for i in range(16)], YELLOW, 6)))
        with self.beat(3):
            pl = Plot((0, 45), (0, 1), 4.6, 2.1, (0, -1.9), xt=(10, 20, 30, 40), x="dream horizon (sketch)", y="result")
            self.cue("Dream horizon ten", FadeIn(pl))
            self.cue("Without a critic", Create(pl.line([10, 15, 20, 30, 40], [.2, .42, .55, .66, .5], RED, 5)), FadeIn(tx("without", 28, RED, (3.4, -2.5))))
            self.cue("With a critic", Create(pl.line([10, 15, 20, 30, 40], [.8, .85, .85, .84, .82], GREEN, 5)), FadeIn(tx("with critic", 28, GREEN, (3.4, -1.1))))
            self.cue("makes the short dream long", FadeIn(lines("the critic makes", "the short dream long", size=32, color=YELLOW, at=(-4.7, -1.8), left=False)))


class S06(F):
    section, heading = 6, "Three ways of adding up"

    def construct(self):
        def bars(y, n, crit, c):
            g = VGroup(*[Rectangle(width=.42, height=.5, color=BG, stroke_width=2, fill_color=c, fill_opacity=.8).move_to([-5.6 + .45 * i, y, 0]) for i in range(n)])
            if crit:
                g.add(Rectangle(width=.42, height=.5, color=BG, stroke_width=2, fill_color=YELLOW, fill_opacity=.95).move_to([-5.6 + .45 * n, y, 0]))
            return g
        with self.beat(0):
            self.show(tx("dreamed rewards and the critic: three versions", 30, DIM, (3, 2.95)))
        with self.beat(1):
            self.cue("only the rewards up to", FadeIn(bars(2.5, 8, False, BLUE), tx("rewards only: short-sighted", 28, RED, (.6, 2.5))))
            self.cue("then the critic", FadeIn(bars(1.75, 5, True, BLUE), tx("$k$ rewards, then the critic", 28, YELLOW, (.6, 1.75))))
            self.cue("a mixture of all", FadeIn(VGroup(*[bars(1.05 - .18 * k, k + 1, True, GREEN).stretch(.32, 1).set_opacity(.95 * .8 ** k) for k in range(6)]), tx("all $k$, weighted with $\\lambda$", 28, GREEN, (.6, .6))))
        with self.beat(2):
            for i, (v, ph) in enumerate((("1.76", "one point seven six"), ("1.62", "one point six two"), ("1.48", "one point four eight"))):
                self.cue(ph, FadeIn(VGroup(Circle(.45, color=GREEN, stroke_width=4, fill_color=PANEL, fill_opacity=1), tx(v, 28)).move_to([6.2 - 1.3 * i, 1.7, 0])))
            self.cue("the same formula", FadeIn(eq(r"V_\lambda=(1-\lambda)\sum_{n=1}^{H-1}\lambda^{n-1}V^n+\lambda^{H-1}V^H", size=44, at=(0, -.75))))
        with self.beat(3):
            v = box("$V_\\lambda$", (0, -2.3), 1.5, 1, GREEN, 40)
            self.cue("The actor wants", FadeIn(v, box("actor: make it large", (-4.2, -2.3), 3.8, .85, YELLOW, 30)), GrowArrow(Arrow([-2.2, -2.3, 0], [-.85, -2.3, 0], buff=0, color=YELLOW)))
            self.cue("The critic wants", FadeIn(box("critic: predict it", (4.2, -2.3), 3.8, .85, BLUE, 30)), GrowArrow(Arrow([2.2, -2.3, 0], [.85, -2.3, 0], buff=0, color=BLUE)))
            self.cue("is held fixed", FadeIn(tx("for the critic the target is held fixed: sg($V_\\lambda$)", 30, RED, (0, -3.25))))


class S07(F):
    section, heading = 7, "The loop"

    def construct(self):
        with self.beat(0):
            N = [box("real episode", (-4.6, 2), 3.2, .9, GREEN, 32), box("improve the model", (0, 2), 3.4, .9, PURPLE, 32), box("dream: actor, critic", (4.6, 2), 3.4, .9, YELLOW, 32)]
            self.cue("Drive for one episode", FadeIn(N[0]))
            self.cue("Improve the model", FadeIn(N[1]), GrowArrow(arrow(N[0], N[1])))
            self.cue("Start a dream", FadeIn(N[2]), GrowArrow(arrow(N[1], N[2])))
            self.cue("Then the next real", Create(CurvedArrow([4.6, 1.5, 0], [-4.6, 1.5, 0], angle=-.45, color=DIM)), FadeIn(tx("after 100 training steps", 26, DIM, (0, .5))))
        with self.beat(1):
            self.cue("Two and a half thousand", FadeIn(eq(r"50\times50=2{,}500\ \text{states}", size=42, at=(-3.4, -.4))))
            self.cue("thirty-seven thousand", FadeIn(eq(r"2{,}500\times15=37{,}500\ \text{dreamed steps}", size=42, color=YELLOW, at=(3, -.4))))
        with self.beat(2):
            a, m, r = box("actor", (-4.2, -1.7), 2, .85, YELLOW, 32), box("model", (0, -1.7), 2.4, 1, PURPLE, 32), box("$V_\\lambda$", (4.2, -1.7), 1.6, .85, GREEN, 34)
            self.cue("The gradient of the actor", FadeIn(a, m, r), GrowArrow(Arrow([3.3, -1.7, 0], [1.3, -1.7, 0], buff=0, color=YELLOW)), GrowArrow(Arrow([-1.3, -1.7, 0], [-3.1, -1.7, 0], buff=0, color=YELLOW)))
            self.cue("it doesn't change it", m[0].animate.set_stroke(RED, 7), FadeIn(tx("frozen", 26, RED, (0, -2.42))))
            self.cue("invent rewards", FadeIn(tx("or it would invent rewards", 28, RED, (4, -2.6))))
        with self.beat(3):
            self.cue("The dreamer mustn't", FadeIn(tx("the dreamer mustn't write the dream", 38, YELLOW, (0, -3.2))))


class S08(F):
    section, heading = 8, "What it achieves"

    def construct(self):
        h = HBars([("Dreamer, 5M steps", 823, GREEN, "823"), ("PlaNet, 5M steps", 333, BLUE, "333"), ("best without model, 100M", 786, DIM, "786")], (.2, 1.55), 5, .5, .75, 1000, 30)
        with self.beat(0):
            self.show(tx("20 control tasks from images, average out of 1000", 30, YELLOW, (0, 2.95)))
            self.cue("eight hundred and twenty", *h.grow(0))
            self.cue("three hundred and thirty", *h.grow(1))
        with self.beat(1):
            self.cue("seven hundred and eighty", *h.grow(2))
            self.cue("twenty times as many", FadeIn(tx("20 times the steps", 28, RED, (5.2, .3))))
        with self.beat(2):
            self.cue("PlaNet has to try out", FadeIn(tx("PlaNet: thousands of action sequences for each decision", 30, BLUE, (0, -.4))))
            self.cue("Whoever has practised", FadeIn(tx("Dreamer: one pass, done", 30, GREEN, (0, -.95))))
        with self.beat(3):
            for i, (s, r, c, ph) in enumerate((("draw images", "works best", GREEN, "Drawing images"), ("tell images apart", "about half of the tasks", YELLOW, "about half"), ("reward only", "hardly at all", RED, "hardly at all"))):
                self.cue(ph, FadeIn(VGroup(RoundedRectangle(width=4, height=1.4, corner_radius=.12, color=c, stroke_width=3, fill_color=PANEL, fill_opacity=1), tx(s, 32).shift(UP * .3), tx(r, 28, c).shift(DOWN * .3)).move_to([-4.3 + 4.3 * i, -2.4, 0])))


class S09(F):
    section, heading = 9, "What follows"

    def construct(self):
        C, A, _ = chain(6, 1.6, -5, 2)
        with self.beat(0):
            self.show(C, A)
            self.cue("You can't differentiate", FadeOut(A[2]), FadeIn(tx("left or right?", 30, RED, (0, 2.5))), C[2].animate.set_stroke(RED), Create(cross((0, 1.6), RED, 1)))
            self.cue("How large is the reward", FadeIn(tx("and new settings for each kind of task", 30, RED, (0, .5))))
        with self.beat(1):
            self.cue("One setting for", FadeIn(tx("DreamerV3: one setting for 150 tasks", 38, GREEN, (0, -.7))))
            d = Polygon([-.5, .25, 0], [-.25, .55, 0], [.25, .55, 0], [.5, .25, 0], [0, -.55, 0], color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.5).move_to([5.3, -.7, 0])
            self.cue("digs for diamonds", FadeIn(d))
        with self.beat(2):
            self.cue("every link is a formula", FadeIn(tx("as long as the chain isn't torn, you can tell", 34, YELLOW, (0, -2))))
            self.cue("what it'll lead to", FadeIn(tx("every action what it'll lead to", 34, YELLOW, (0, -2.6))))
