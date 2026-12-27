"""ACT and ALOHA: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/act-aloha.md
Build:   python tools/build_film.py act-aloha -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "act-aloha"
    domain = "embodied-ai"


class S01(F):
    section, heading = 1, "Five millimetres of slack"

    def construct(self):
        with self.beat(0):
            for i, (ph, w) in enumerate((("Slot a battery", "slot a battery"), ("Open a small", "open a sauce cup"), ("Thread a strip", "thread velcro"))):
                self.cue(ph, FadeIn(box(w, (-4.4 + 4.4 * i, 2.3), 3.8, 1, BLUE, 36)))
        with self.beat(1):
            A, B = arm((2.1, -1, -1), (-4.4, -2.4), scale=1.3), arm((2.1, -1, -1), (1.4, -2.4), scale=1.3)
            self.show(A, tx("industrial arm\\\\0.01 mm", 32, at=(-1.9, -1.9)))
            self.cue("The arms in this paper", FadeIn(B, tx("\\$5,600 each\\\\off by 5 to 8 mm", 32, YELLOW, (4.2, -1.9))))
            t = Dot([B.tip[0] + .75, B.tip[1], 0], color=RED, radius=.1)
            self.cue("they're off by", FadeIn(t, tx("target", 26, RED).next_to(t, RIGHT, buff=.12)))
        with self.beat(2):
            self.cue("They look, see", FadeIn(camera((5.4, .9), PI + .3, 1.1, YELLOW)), FadeIn(tx("look, correct, 50 times a second", 34, GREEN, (3, 1.35))))
            for a in ((2.05, -1.02, -.99), (1.98, -1.05, -.95), (1.76, -.95, -.83)):
                self.play(Transform(B, arm(a, (1.4, -2.4), scale=1.3)), run_time=.6)
        with self.beat(3):
            self.wipe()
            self.show(tx("the skill isn't in the hardware, it's in the feedback", 42, YELLOW, (0, 1.4)))
            self.cue("the cheap robot", FadeIn(box("the cheap robot: ALOHA", (-3.4, -.6), 5, 1.2, BLUE, 36)))
            self.cue("and the learner", FadeIn(box("the learner: ACT", (3.4, -.6), 5, 1.2, GREEN, 36)))


class S02(F):
    section, heading = 2, "Teaching with a twin"

    def construct(self):
        q = ValueTracker(0)
        Q = lambda k=0: (2.1 - .5 * q.get_value() - k, -1 - .3 * q.get_value(), -1 + .4 * q.get_value())
        ld = always_redraw(lambda: arm(Q(), (-4.2, -1.4), scale=1, color=YELLOW))
        fl = always_redraw(lambda: arm(Q(), (2.6, -1.4), scale=1.35))
        with self.beat(0):
            self.show(ld, fl, tx("leader: moved by hand", 32, YELLOW, (-4, -2)), tx("follower", 32, at=(2.8, -2)))
            self.cue("The large pair copies", q.animate.set_value(1), FadeIn(tx("joint angle to joint angle", 38, at=(0, 2.6))), t=1.3)
            self.play(q.animate.set_value(.2), run_time=1.2)
        with self.beat(1):
            self.cue("Not where the robot", FadeIn(tx("recorded action = where the leader is", 38, YELLOW, (0, -2.9))))
        with self.beat(2):
            self.wipe()
            wall = Rectangle(width=.25, height=2.2, stroke_width=0, fill_color=DIM, fill_opacity=.8).move_to([4.6, .3, 0])
            x = ValueTracker(0)
            ld_ = always_redraw(lambda: Line([-4 + 7.2 * x.get_value(), -.75, 0], [-4 + 7.2 * x.get_value(), 1.35, 0], color=YELLOW, stroke_width=6))
            fx = lambda: -4 + min(5.3, 7.2 * x.get_value())
            bt = always_redraw(lambda: Rectangle(width=1.3, height=.7, color=BLUE, fill_color=BLUE, fill_opacity=.7).move_to([fx() - .65, .3, 0]))
            n, bl = 9, tx("battery", 28, BLUE)
            sp = always_redraw(lambda: poly([[max(fx(), 1.0) + (4.45 - max(fx(), 1.0)) * i / (2 * n), .3 + (.25 if i % 2 else -.25) * (0 < i < 2 * n), 0] for i in range(2 * n + 1)], DIM, 4))
            self.show(wall, sp, bt, ld_, always_redraw(lambda: bl.move_to([fx() - .65, -.35, 0])))
            self.cue("the leading arm goes", x.animate.set_value(1), t=1.6)
            gap = DoubleArrow([1.3, 1.6, 0], [3.2, 1.6, 0], buff=0, color=RED, stroke_width=5)
            self.cue("That difference is the force", FadeIn(gap, tx("leader", 28, YELLOW, (3.2, -1.05))), FadeIn(tx("gap $\\times$ stiffness = force", 40, RED, (2.2, 2.2))))
        with self.beat(3):
            self.cue("at fifty hertz", FadeIn(tx("50 Hz", 44, GREEN, (-3, -2.4))))
            self.cue("At five hertz", FadeIn(tx("5 Hz: people need 62\\% more time", 38, RED, (2, -2.4))))


class S03(F):
    section, heading = 3, "Five hundred chances to go wrong"

    def construct(self):
        with self.beat(0):
            self.show(tx("50 demonstrations per task = 10 to 20 minutes", 40, BLUE, (0, 2.6)))
        with self.beat(1):
            p = Plot((0, 500), (0, 1), 9, 3.8, (0, -.6), "steps", "still on track", (100, 300, 500), (1,))
            self.cue("Fifty hertz is", FadeIn(p))
            self.cue("Suppose the network", Create(p.fn(lambda t: .99 ** t, YELLOW, 6)), FadeIn(tx("one slip in 100 steps (our example)", 28, DIM, (3.2, 1.2))), t=1.5)
            self.cue("less than one percent", FadeIn(p.dot(500, .0066, RED, .14), eq(r"0.99^{500}\approx0.007", size=50, color=RED, at=(3.2, .3))))
        with self.beat(2):
            self.wipe()
            mk = lambda x: photo((x, .9), 3, 2.1, [gripper((0, -.15), .8, .6), cup((0, -.4), .8)])
            self.cue("before and after the", FadeIn(mk(-2.6), mk(2.6)), FadeIn(tx("before the pause: wait", 32, BLUE, (-2.6, -.6)), tx("after the pause: go on", 32, GREEN, (2.6, -.6)), tx("$=$", 60, YELLOW, (0, .9))))
            self.cue("It stays there forever", FadeIn(tx("the same picture, so it waits forever", 38, RED, (0, -1.7))))
        with self.beat(3):
            self.cue("make fewer decisions", FadeIn(tx("so make fewer decisions", 44, YELLOW, (0, -2.8))))


class S04(F):
    section, heading = 4, "Chunks"

    def construct(self):
        with self.beat(0):
            st = VGroup(*[Rectangle(width=.018, height=.7, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([-6 + .024 * i, 2.2, 0]) for i in range(500)])
            self.show(tx("one episode: 500 steps", 30, DIM, (0, 3.0)), st, t=.4)
            bl = VGroup(*[Rectangle(width=2.3, height=.9, color=YELLOW, stroke_width=5).move_to([-4.8 + 2.4 * i, 2.2, 0]) for i in range(5)])
            self.cue("only five decisions", LaggedStart(*[Create(b) for b in bl], lag_ratio=.2), FadeIn(tx("5 decisions of 100 steps", 34, YELLOW, (0, 1.4))), t=1)
            self.cue("in ninety-five percent", FadeIn(eq(r"0.99^{5}\approx0.95", size=52, color=GREEN, at=(0, .6))))
        with self.beat(1):
            self.cue("one connected movement", FadeIn(eq(r"\pi_\theta(a_{t:t+k}\mid s_t)", size=54, at=(-3.8, -.6))))
            self.cue("like a word", FadeIn(tx("like a word, not letters", 34, at=(3.6, -.6))))
        with self.beat(2):
            self.cue("Wait half a second", FadeIn(tx("``wait half a second, then let go'' = one prediction", 36, BLUE, (0, -1.7))))
        with self.beat(3):
            self.wipe()
            p = Plot((0, 4), (0, 50), 8.6, 4, (0, 0), "chunk size", "success in \\%", ((0, "1"), (1, "10"), (3, "100"), (4, "400")), (20, 44))
            self.show(p, t=.4)
            self.cue("Chunk size one", FadeIn(p.dot(0, 1, RED, .13), tx("1\\%", 34, RED).move_to(p.p(.28, 5))))
            f = lambda x: 1 + 43 * np.exp(-((x - 3) / 1.45) ** 2 * (1 if x < 3 else 1.1)) - (43 * np.exp(-(3 / 1.45) ** 2)) * (1 - x / 3 if x < 3 else 0)
            self.cue("A hundred: forty-four", Create(p.fn(f, YELLOW, 5, 0, 3)), FadeIn(p.dot(3, 44, GREEN, .14), tx("44\\%", 38, GREEN).move_to(p.p(3, 49))))
            self.cue("it drops again", Create(p.fn(f, YELLOW, 5, 3, 4)))
            self.cue("almost blind", FadeIn(tx("too many decisions", 32, RED).move_to(p.p(.85, 30)), tx("almost blind", 32, RED, (5.6, 1.2)), tx("curve between the two values: sketch", 24, DIM, (4.6, -3.4))))


class S05(F):
    section, heading = 5, "Asking all the time anyway"

    def construct(self):
        with self.beat(0):
            self.show(tx("100 steps without looking?", 44, RED, (0, 2.6)))
        C = .62
        x = lambda s: -4.6 + C * s
        rows = [VGroup(*[Square(C - .08, stroke_width=0, fill_color=BLUE, fill_opacity=.75).move_to([x(r + j), 1.7 - .72 * r, 0]) for j in range(8)]) for r in range(4)]
        with self.beat(1):
            self.cue("Each time, it delivers", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.5), FadeIn(tx("asked now", 28, DIM, (4.4, -.46)), tx("asked 3 steps ago", 28, DIM, (3.1, 1.7))), t=1.6)
            fr = Rectangle(width=C + .06, height=3.1, color=YELLOW, stroke_width=5).move_to([x(4), .62, 0])
            self.cue("about the same moment", Create(fr), *[r[4 - i].animate.set_fill(YELLOW) for i, r in enumerate(rows)])
        w = np.exp(-.5 * np.arange(4))
        w /= w.sum()
        with self.beat(2):
            self.cue("With weights that fall", FadeIn(eq(r"a_t=\frac{\sum_i w_i\,\hat a_t^{(i)}}{\sum_i w_i},\quad w_i=e^{-m\,i}", size=42, at=(-3, -2.2))))
            self.cue("the oldest prediction", FadeIn(tx("$i=0$: the oldest", 32, YELLOW, (-3, -3.2))))
        with self.beat(3):
            v = VBars([(n, a, YELLOW, f"{100 * a:.0f}\\%") for n, a in zip(("oldest", "", "", "newest"), w)], (3.6, -2.35), .8, 1.3, 1.15, .46, 28)
            self.cue("forty-six", FadeIn(v))
            self.cue("three percentage points", FadeIn(tx("gain: 3 points", 34, GREEN, (4.6, .7))))


class S06(F):
    section, heading = 6, "People are inconsistent"

    def construct(self):
        c = cup((-3.6, .6), 1.5)
        a, b = np.array([-3.6, -1.8]), np.array([-3.6, 2.7])
        P = lambda s: curve([a, [-3.6 + 1.6 * s, .2], [-3.6 + 1.3 * s, 1.4], b], GREEN if s < 0 else BLUE, 6)
        with self.beat(0):
            self.show(c, Dot([*a, 0], radius=.1), Dot([*b, 0], radius=.1, color=YELLOW))
            self.cue("Once they move left", Create(P(-1)))
            self.cue("once right", Create(P(1)))
        with self.beat(1):
            r = Line([*a, 0], [*b, 0], color=RED, stroke_width=6)
            self.cue("you hit the cup", Create(r))
            self.cue("solves it by sampling", FadeIn(tx("Diffusion Policy: sampling", 32, at=(3.3, 2.7))))
            self.cue("with a hidden variable", FadeIn(tx("ACT: a hidden variable $z$", 36, YELLOW, (3.3, 2.1))))
        enc, pol = box("encoder\\\\(training only)", (2, .6), 2.8, 1.1, PURPLE, 28), box("policy", (2, -1.5), 2.8, 1, YELLOW, 34)
        z, lf = tx("$z$", 48, PURPLE, (4.6, -.4)), tx("``left, fast''", 32, GREEN, (5.6, .1))
        A1, A2 = arrow(enc, z), arrow(z, pol)
        with self.beat(2):
            self.cue("an additional network", FadeOut(r), FadeIn(enc))
            self.cue("a small vector, z", FadeIn(z), GrowArrow(A1))
            self.cue("Left, fast", FadeIn(lf))
            self.cue("The actual policy", FadeIn(pol), GrowArrow(A2))
        with self.beat(3):
            self.cue("z is charged for", FadeIn(eq(r"\mathcal L=\|\hat a-a\|_1+10\,D_{KL}\big(q_\phi(z|\cdot)\,\|\,\mathcal N(0,I)\big)", size=40, at=(1.4, -2.9))))
            self.cue("you simply set it to zero", FadeOut(enc, A1, lf), FadeIn(tx("running: $z=0$", 40, GREEN, (2, .6))))


class S07(F):
    section, heading = 7, "What that makes of the policy"

    def construct(self):
        with self.beat(0):
            self.show(tx("same image, same chunk", 44, YELLOW, (0, 2.5)))
            self.cue("It was sorted out", FadeIn(tx("the variation of people: sorted out", 36, at=(0, 1.6))))
        with self.beat(1):
            h = HBars([("human data, with $z$", 35.3, GREEN, "35.3\\%"), ("human data, without", 2, RED, "2\\%")], (0, -.6), 6, .7, 1.2, 40, 36)
            self.cue("thirty-five percent", *h.grow(0))
            self.cue("to two", *h.grow(1))
        with self.beat(2):
            self.wipe()
            X = lambda v: 3.6 * v
            self.show(Line([-6, 0, 0], [6, 0, 0], color=DIM), *[tx(f"${v}$", 30, DIM, (X(v), -.45)) for v in (-1, 0, 1)], *[Dot([X(-1), .25 + .32 * i, 0], color=BLUE, radius=.14) for i in range(7)], *[Dot([X(1), .25 + .32 * i, 0], color=BLUE, radius=.14) for i in range(3)], t=.5)
            self.cue("seven people go left", FadeIn(tx("7", 40, BLUE, (X(-1), 2.7)), tx("3", 40, BLUE, (X(1), 1.4))))
            self.cue("the mean is somewhere", FadeIn(Line([X(-.4), -.1, 0], [X(-.4), 1.6, 0], color=RED, stroke_width=7), tx("mean $-0.4$", 34, RED, (X(-.4), 1.95))))
            self.cue("The median is on the left", FadeIn(tx("median $-1$", 34, GREEN, (X(-1), -1.1))))
            self.show(eq(r"\arg\min_c\sum(x_i-c)^2", size=42, color=RED, at=(-3, -2.3)), eq(r"\arg\min_c\sum|x_i-c|", size=42, color=GREEN, at=(3, -2.3)), t=.4)


class S08(F):
    section, heading = 8, "The network, and the results"

    def construct(self):
        with self.beat(0):
            cs = VGroup(*[camera((-6, 2.4 - 1.1 * i), 0, 1) for i in range(4)])
            T = VGroup(*[tokens(10, (-3.2, 2.4 - 1.1 * i), BLUE, .3) for i in range(4)])
            self.cue("Four cameras", FadeIn(cs))
            self.cue("twelve hundred", FadeIn(T, tx("$4\\times300$ tokens", 30, BLUE, (-3.2, -1.6))))
            self.cue("the fourteen joint", FadeIn(tokens(1, (-1.2, 1.2), GREEN, .36), tokens(1, (-1.2, .4), PURPLE, .36), tx("joints", 26, GREEN, (-1.2, 1.7)), tx("$z$", 30, PURPLE, (-1.2, -.05))))
            d = box("transformer\\\\80 M parameters", (1.7, .8), 3, 1.6, YELLOW, 32)
            self.cue("A decoder queries", FadeIn(d), GrowArrow(Arrow([-.8, .8, 0], [.1, .8, 0], buff=0, color=DIM)))
            O = grid(12, 7, .24, (5.2, .8), DIM, GREEN, .8)
            self.cue("one hundred slots", FadeIn(O, tx("$100\\times14$", 32, GREEN, (5.2, -1))), GrowArrow(Arrow([3.3, .8, 0], [4.2, .8, 0], buff=0, color=DIM)))
            self.cue("One hundredth of", FadeIn(tx("0.01 s per prediction", 34, at=(1.7, -2.4))))
        with self.beat(1):
            self.wipe()
            R = [("battery", 96, "Slot the battery"), ("shoe", 92, "Put on the shoe"), ("zip bag", 88, "open the zip bag"), ("sauce cup", 84, "Open the cup"), ("velcro", 20, "")]
            h = HBars([(n, v, GREEN if v > 50 else RED, f"{v}\\%") for n, v, _ in R], (0, .5), 7, .55, .95, 100, 36)
            for i in (2, 0, 3, 1):
                self.cue(R[i][2], *h.grow(i))
        with self.beat(2):
            self.cue("they didn't have chunks", FadeIn(tx("the others had no chunks: with chunks they improve, too", 34, YELLOW, (0, -2.9))))
        with self.beat(3):
            self.cue("only twenty percent", *h.grow(4))
            self.cue("Black velcro", FadeIn(tx("black on black: no loop can correct what it can't see", 34, RED, (0, -3.5))))


class S09(F):
    section, heading = 9, "What it set in motion"

    def construct(self):
        with self.beat(0):
            k = tokens(6, (0, 2.3), YELLOW, .5)
            self.show(k, tx("the chunk", 34, YELLOW, (0, 1.6)))
            for i, (n, ph) in enumerate((("Diffusion Policy", "in Diffusion Policy"), ("Octo", "in Octo"), ("$\\pi_0$", "in pi zero"))):
                b = box(n, (-4 + 4 * i, 0), 3.3, 1, BLUE, 36)
                self.cue(ph, FadeIn(b), GrowArrow(Arrow([-1.2 + 1.2 * i, 1.3, 0], [-4 + 4 * i, .6, 0], buff=0, color=YELLOW, stroke_width=4)), t=.5)
        with self.beat(1):
            self.cue("its own network", FadeIn(tx("one network per task, no language, weak motors", 38, RED, (0, -1.15))))
        with self.beat(2):
            g = VGroup(arm((2, -1.1, -1), (0, 0), scale=.75), RoundedRectangle(width=1.6, height=.5, corner_radius=.1, color=INK, fill_color=PANEL, fill_opacity=1).move_to([0, -.35, 0]), *[Circle(.17, color=INK, fill_color=DIM, fill_opacity=1).move_to([x, -.68, 0]) for x in (-.5, .5)]).scale(.85).move_to([-4.5, -2.7, 0])
            self.show(g)
            self.play(g.animate.shift(RIGHT * 8.5), run_time=3.5, rate_func=linear)
            self.cue("the old data from", FadeIn(tx("next: Mobile ALOHA", 38, YELLOW, (-1.5, -2.7))))
