"""Genie: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/genie.md
Build:   python tools/build_film.py genie -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "genie"
    domain = "embodied-ai"


def hero(at, c=RED, s=1.0):
    return VGroup(RoundedRectangle(width=.32, height=.42, corner_radius=.08, stroke_width=0, fill_color=c, fill_opacity=1), Dot([-.06, .09, 0], .035, color=BG), Dot([.07, .09, 0], .035, color=BG)).scale(s).move_to([*at, 0])


def level(at, w=4.2, h=2.4, c=GREEN, hx=-.9, hy=0.0, hc=RED, frame=INK, s=1.0):
    """A small platform game: ground, two platforms, a figure at (hx, hy above the ground)."""
    g = VGroup(Rectangle(width=w, height=h, color=frame, stroke_width=3, fill_color="#121d2b", fill_opacity=1))
    g.add(Rectangle(width=w, height=.4, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([0, -h / 2 + .2, 0]))
    g.add(Rectangle(width=w * .25, height=.14, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([w * .22, -h * .08, 0]), Rectangle(width=w * .16, height=.14, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([-w * .25, h * .15, 0]))
    g.add(hero((hx, -h / 2 + .62 + hy), hc))
    return g.scale(s).move_to([*at, 0])


def pad(at, on=None, label="?"):
    g = VGroup(RoundedRectangle(width=2.6, height=1.1, corner_radius=.45, color=DIM, stroke_width=4, fill_color=PANEL, fill_opacity=1), Line([-1, 0, 0], [-.5, 0, 0], color=DIM, stroke_width=9), Line([-.75, .25, 0], [-.75, -.25, 0], color=DIM, stroke_width=9), Circle(.17, stroke_width=0, fill_color=on or DIM, fill_opacity=1).move_to([.85, .1, 0]), Circle(.17, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([.45, -.15, 0]), tx(label, 30, on or DIM, (0, .85)))
    return g.move_to([*at, 0])


COL = [RED, YELLOW, GREEN, BLUE, PURPLE, INK, "#ff9f5a", "#7a8cff"]


class S01(F):
    section, heading = 1, "The controller outside the picture"

    def construct(self):
        L = level((-3.4, 1.1), 5.4, 3)
        h = L[-1]
        with self.beat(0):
            self.show(L)
            self.cue("runs, jumps", h.animate.shift(RIGHT * .8), t=.4)
            self.play(h.animate(rate_func=there_and_back).shift(UP * .8 + RIGHT * .1), run_time=.6)
            p = pad((-3.4, -1.55))
            self.cue("the hands on the controller", FadeIn(p))
        with self.beat(1):
            self.cue("Image, button", FadeIn(tx("image, button, next image: nobody recorded it", 30, RED, (3.4, 2.4))))
        with self.beat(2):
            self.cue("this data is useless", FadeIn(tx("``useless, collect new data''", 30, DIM, (3.4, 1.6))))
        with self.beat(3):
            self.cue("If the figure has jumped", h.animate(rate_func=there_and_back).shift(UP * .8), t=.7)
            self.cue("pressed", FadeOut(p), FadeIn(pad((-3.4, -1.55), GREEN, "jump")))
            self.cue("The button's in the video", FadeIn(tx("the button is in the video", 38, YELLOW, (3.4, .3))))
            self.cue("every video in the world", FadeIn(tx("every video becomes a world you can play in", 36, GREEN, (0, -2.7))))


class S02(F):
    section, heading = 2, "A bottleneck with eight exits"

    def construct(self):
        with self.beat(0):
            self.show(tx("nobody has named it? Build a bottleneck.", 36, YELLOW, (0, 2.75)))
        with self.beat(1):
            a, b = box("finds the action", (-3.6, .9), 3, 1.3, BLUE, 30), box("draws the next image", (3.6, .9), 3.6, 1.3, GREEN, 30)
            self.cue("One network sees", FadeIn(a, tx("past and next image", 26, DIM, (-3.6, 1.9))))
            tube = VGroup(Line([-2.05, 1.1, 0], [1.75, 1.1, 0], color=INK, stroke_width=4), Line([-2.05, .7, 0], [1.75, .7, 0], color=INK, stroke_width=4))
            self.cue("a single message", FadeIn(tube))
            self.cue("A second network", FadeIn(b, tx("only the past", 26, DIM, (3.6, 1.9))))
        with self.beat(2):
            self.cue("A choice from eight", FadeIn(*[Dot([-1.6 + .43 * i, .9, 0], .12, color=COL[i]) for i in range(8)]))
            self.cue("Three bits", FadeIn(eq(r"a_t\in\{1,\dots,8\},\qquad \log_2 8=3\ \text{bits}", size=42, color=YELLOW, at=(0, -.3))))
        with self.beat(3):
            for i, (s, ph) in enumerate((("clouds", "Not the clouds"), ("colour of the wall", "Not the colour"))):
                self.cue(ph, FadeIn(tx(s, 32, DIM, (-4.4 + 3.6 * i, -1.3)), cross((-2.9 + 4.2 * i, -1.3), RED, .7)), t=.5)
            self.cue("Left, right, jump", FadeIn(tx("left, right, jump", 32, GREEN, (4, -1.3)), tick((5.9, -1.3), GREEN, .8)))
            self.cue("nothing more useful", FadeIn(eq(r"\min\ \|D(x_{1:t},a_{1:t})-x_{t+1}\|^2", size=44, at=(0, -2.3)), tx("the player's decision is the only thing that can't be guessed", 32, YELLOW, (0, -3.1))))


class S03(F):
    section, heading = 3, "What are they called?"

    def construct(self):
        B = VGroup(*[VGroup(Circle(.33, color=COL[i], stroke_width=4, fill_color=PANEL, fill_opacity=1), tx(str(i + 1), 30, COL[i])).move_to([-3.85 + 1.1 * i, 2.5, 0]) for i in range(8)])
        with self.beat(0):
            self.cue("eight buttons without labels", FadeIn(B))
            self.cue("press button three", B[2][0].animate.set_fill(GREEN, .5), B[2].animate.scale(1.2), t=.4)
        with self.beat(1):
            G = VGroup(*[level((-5.1 + 3.4 * i, .6), 3.1, 2.1, c, -1.1, 0, hc) for i, (c, hc) in enumerate(((GREEN, INK), (BLUE, GREEN), (YELLOW, PURPLE), (DIM, RED)))])
            self.cue("In a game with a knight", FadeIn(G), t=.8)
            self.cue("The figure goes", *[g[-1].animate.shift(RIGHT * 1.1) for g in G], t=1)
            self.cue("Nobody demanded", FadeIn(tx("the same button, the same movement: nobody demanded it", 34, YELLOW, (0, -1))))
        with self.beat(2):
            e = box("finds the action", (-3.4, -2.1), 3.4, .9, BLUE, 30)
            self.show(e, box("table with 8 buttons", (1.2, -2.1), 3.8, .9, GREEN, 30), t=.4)
            self.cue("is thrown away", FadeOut(e, shift=DOWN), t=.7)
            self.cue("the person presses", FadeIn(person((-3.4, -2.2), .7)), GrowArrow(Arrow([-2.8, -2.1, 0], [-.8, -2.1, 0], buff=0, color=YELLOW)))
        with self.beat(3):
            self.cue("Do you remember", FadeIn(tx("GR00T: the same idea, with human hands", 30, PURPLE, (0, -3.2))))


class S04(F):
    section, heading = 4, "Images as tokens"

    def construct(self):
        n, m, T_ = 6, 4, 5
        def pos(t, i, j):
            return np.array([-5.6 + 1.05 * t + .27 * i, 1.9 - .27 * j - .36 * t, 0])
        C = [[[Square(.24, color=BG, stroke_width=1, fill_color=BLUE, fill_opacity=.55).move_to(pos(t, i, j)) for i in range(n)] for j in range(m)] for t in range(T_)]
        FR = [VGroup(*[c for r in f for c in r]) for f in C]
        for t, f in enumerate(FR):
            f.set_z_index(t)
        with self.beat(0):
            self.cue("Each little tile", LaggedStart(*[FadeIn(f) for f in FR], lag_ratio=.2), t=1)
            self.cue("nine hundred and twenty", FadeIn(tx("one image: 920 tokens", 32, BLUE, (3.6, 2.4))))
            self.cue("nearly fifteen thousand", FadeIn(eq(r"16\cdot920=14{,}720", size=42, at=(3.6, 1.7))))
        with self.beat(1):
            self.cue("two hundred million pairs", FadeIn(eq(r"(16\cdot920)^2=2.17\cdot10^8", size=44, color=RED, at=(3.6, .8))))
        with self.beat(2):
            self.cue("within the same image", FR[-1].animate.set_fill(YELLOW, .9), FadeIn(tx("space: within one image", 28, YELLOW, (-3.4, -1))))
            self.cue("looks back in time", *[C[t][1][2].animate.set_fill(GREEN, 1) for t in range(T_)], FadeIn(tx("time: one tile, all images", 28, GREEN, (-3.4, -1.5))))
        with self.beat(3):
            self.cue("fourteen million", FadeIn(eq(r"16\cdot920^2+920\cdot16^2=1.38\cdot10^7", size=38, color=GREEN, at=(3.8, -.2))))
            self.cue("sixteen times less", FadeIn(tx("16 times less", 38, GREEN, (3.6, -1.1))))
            self.cue("only grows linearly", FadeIn(tx("and the main part grows only linearly with the number of images", 32, at=(0, -2.6))))


class S05(F):
    section, heading = 5, "Filling in the gaps"

    def construct(self):
        W, H = 20, 12
        rng = np.random.default_rng(4)
        def colour(i, j):
            if j >= 10:
                return GREEN, 0
            if (12 <= i <= 16 and j == 6) or (3 <= i <= 5 and j == 4):
                return GREEN, 1
            if i in (7, 8) and j in (8, 9):
                return RED, 3
            return "#23476b", 0
        S, lev = [], []
        for j in range(H):
            for i in range(W):
                c, l = colour(i, j)
                near = min(abs(i - 7.5), 9) / 9
                S.append(Square(.27, color=BG, stroke_width=.8, fill_color=c, fill_opacity=1).move_to([-6.1 + .28 * i, 2.45 - .28 * j, 0]))
                lev.append(l + rng.uniform(0, 1.6) + (.8 if l == 0 and near < .25 else 0))
        cov = VGroup(*[Square(.27, color=BG, stroke_width=.8, fill_color=DIM, fill_opacity=1).move_to(s) for s in S])
        order = np.argsort(lev)
        cuts = [0, 40, 100, 170, 225, 240]
        with self.beat(0):
            self.show(cov)
            self.cue("nine hundred and twenty tokens", FadeIn(tx("920 tokens for the next image", 32, YELLOW, (3.5, 2.5))))
        with self.beat(1):
            self.cue("One by one", FadeIn(tx("one by one: 920 passes", 30, RED, (3.5, 1.7))))
            names = ("the sky, the ground", "The rest is covered", "with more context")
            for k in range(5):
                a = LaggedStart(*[FadeIn(S[i]) for i in order[cuts[k]:cuts[k + 1]]], lag_ratio=.01)
                if k < 3:
                    self.cue(names[k], a, t=.8)
                else:
                    self.play(a, run_time=.7)
            self.cue("After twenty-five rounds", FadeIn(tx("in rounds: 25 passes", 30, GREEN, (3.5, 1.1))))
        with self.beat(2):
            self.cue("a crossword puzzle", FadeIn(tx("like a crossword: the easy words first", 30, at=(3.5, .3))))
        with self.beat(3):
            self.cue("cover a random part", FadeIn(eq(r"\mathcal L=-\sum_{i\in\text{masked}}\log p_\theta\big(z_{t+1}^{(i)}\mid z_{1:t},\,a_{1:t},\,z_{t+1}^{\text{visible}}\big)", size=42, at=(0, -1.9))))
            self.cue("Ten billion parameters", FadeIn(tx("10 billion parameters, 940 billion tokens", 32, YELLOW, (0, -3))))


class S06(F):
    section, heading = 6, "Does it really listen?"

    def construct(self):
        with self.beat(0):
            self.show(tx("a film that ignores you can be beautiful", 34, RED, (0, 2.8)))
        X = (-4.5, 0, 4.5)
        with self.beat(1):
            self.cue("Take a real video", FadeIn(level((X[1], .9), 3.8, 2.3, hx=.3), tx("original", 28, at=(X[1], -.55))))
            self.cue("Let the model redraw", FadeIn(level((X[0], .9), 3.8, 2.3, hx=.26), tx("its own actions", 28, GREEN, (X[0], -.55))))
            self.cue("with random buttons", FadeIn(level((X[2], .9), 3.8, 2.3, hx=-1.2, hy=.7), tx("random buttons", 28, RED, (X[2], -.55))))
        with self.beat(2):
            self.cue("the influence of the buttons", FadeIn(eq(r"\Delta\text{PSNR}=\text{PSNR}(x,\hat x)-\text{PSNR}(x,\hat x'),\quad \text{PSNR}=10\log_{10}\tfrac1{\text{MSE}}", size=38, color=YELLOW, at=(0, -1.35))))
        with self.beat(3):
            h = HBars([("from pixels", 1.91, GREEN, "1.91 dB"), ("from tokens", 1.33, DIM, "1.33 dB")], (-2.4, -2.55), 3.4, .42, .6, 1.91, 28)
            self.cue("the raw pixels", FadeIn(tx("image quality, FVD: 40.1 or 38.8 (lower is better)", 26, DIM, (4, -2.3))))
            self.cue("one point nine", *h.grow(0), *h.grow(1))
            self.cue("a measure for beauty", FadeIn(tx("beauty alone would choose wrongly", 28, YELLOW, (4, -2.85))))


class S07(F):
    section, heading = 7, "From the game to the arm"

    def construct(self):
        with self.beat(0):
            self.cue("throw the motor commands", FadeIn(tx("robot videos, motor commands thrown away", 34, YELLOW, (0, 2.8))))
            self.cue("two and a half billion", FadeIn(tx("2.5 billion parameters", 28, DIM, (0, 2.2))))
        Q = ((1.1, -1.2, -1.0), (1.5, -.5, -.6), (2.1, -.9, -.6))
        with self.beat(1):
            for i, (s, ph) in enumerate((("down", "Arm down"), ("up", "arm up"), ("left", "arm to the left"))):
                fr = Rectangle(width=3.8, height=2.6, color=DIM, stroke_width=3).move_to([-4.3 + 4.3 * i, .5, 0])
                self.cue(ph, FadeIn(fr, arm(Q[i], (-4.5 + 4.3 * i, -.6), scale=.75), tx(s, 30, COL[i + 1], (-4.3 + 4.3 * i, -1.2))), t=.5)
        with self.beat(2):
            self.cue("behaves like a command", FadeIn(tx("from videos alone: something that behaves like a command", 34, GREEN, (0, -2.1))))
        with self.beat(3):
            self.cue("Eight buttons are plenty", FadeIn(tx("8 buttons: enough for a frog, not for a hand with 20 joints", 32, RED, (0, -3))))


class S08(F):
    section, heading = 8, "Learning a policy from watching"

    def construct(self):
        with self.beat(0):
            f = VGroup(*[level((-5.2 + 2.6 * i, 1.9), 3.8, 2.3, hx=-1.2 + .5 * i, hy=(0, .4, .8, .5, 0)[i], s=.62) for i in range(5)])
            self.show(f)
            K = (5, 5, 2, 2, 5)
            self.cue("button five, button five", FadeIn(*[VGroup(Circle(.24, color=COL[k - 1], stroke_width=4), tx(str(k), 26, COL[k - 1])).move_to([-5.2 + 2.6 * i, .85, 0]) for i, k in enumerate(K)]))
        with self.beat(1):
            self.cue("Then ordinary imitation", FadeIn(eq(r"\pi(\tilde a\mid x):\ \text{a choice from 8, trained with cross-entropy}", size=38, at=(0, .1))))
        with self.beat(2):
            self.cue("write it down in a table", FadeIn(table([("button", "real"), ("5", ("jump", GREEN)), ("2", ("right", BLUE)), ("1", ("left", YELLOW))], (-4.4, -1.75), (1.5, 1.6), .5, 28)))
            self.cue("a few recordings", FadeIn(eq(r"\pi(a\mid x)=\sum_{\tilde a}p(a\mid\tilde a)\,\pi(\tilde a\mid x)", size=42, color=YELLOW, at=(1.6, -1.2))))
        with self.beat(3):
            self.cue("only two hundred", FadeIn(tx("200 labelled examples: as good as all the real buttons", 32, GREEN, (1.9, -2.3))))
            self.cue("a minute of playing", FadeIn(tx("a minute of playing, the rest came from watching", 28, at=(1.9, -2.95))))


class S09(F):
    section, heading = 9, "One image per second"

    def construct(self):
        with self.beat(0):
            self.cue("about one image per second", FadeIn(tx("about 1 image per second", 32, RED, (-3.6, 2.6))))
            self.cue("sixteen images", FadeIn(tx("remembers 16 images", 32, RED, (3.6, 2.6))))
        with self.beat(1):
            self.cue("Newer versions", FadeIn(tx("newer versions: real time, in three dimensions", 32, GREEN, (0, 1.8))))
        with self.beat(2):
            self.cue("whatever is left over", FadeIn(tx("next image $-$ what was predictable = action", 44, YELLOW, (0, .7))))
        with self.beat(3):
            rng = np.random.default_rng(9)
            S = VGroup(*[Square(.2, stroke_width=0, fill_color=interpolate_color(ManimColor(BLUE), ManimColor(GREEN), rng.uniform()), fill_opacity=.8).move_to([-3 + .21 * i, -.6 - .21 * j, 0]) for j in range(8) for i in range(29)])
            keep = {29 * j + i for j in (5, 6) for i in (13, 14)}
            self.show(S, t=.4)
            for k in keep:
                S[k].set_fill(RED, 1)
            self.cue("have to paint every pixel", *[s.animate.set_opacity(.08) for i, s in enumerate(S) if i not in keep], t=1.5)
            self.cue("For planning", FadeIn(tx("does a model of the world have to paint every pixel?", 34, at=(0, -3))))
