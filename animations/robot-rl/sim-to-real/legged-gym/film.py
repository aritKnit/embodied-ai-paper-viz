"""Legged Gym: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/legged-gym.md
Build:   python tools/build_film.py legged-gym -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "legged-gym"


class S01(F):
    section, heading = 1, "The slowest part of your research"

    def construct(self):
        with self.beat(0):
            G = grid(5, 6, .8, (-3.4, 0), FAINT)
            self.show(G, tx("one idea per day", 34, DIM, (-3.4, 2.7)))
            self.cue("After a month", LaggedStart(*[c.animate.set_fill(YELLOW, .7) for c in G], lag_ratio=.05), t=2)
            self.show(tx("30 ideas", 50, YELLOW, (3, 0)), t=.4)
        with self.beat(1):
            self.wipe()
            c, g = box("processor\\\\physics", (-4, .6), 3.4, 1.8, BLUE, 38), box("graphics card\\\\network", (4, .6), 3.4, 1.8, YELLOW, 38)
            self.cue("The physics runs", FadeIn(c))
            self.cue("The network runs", FadeIn(g))
            cp = VGroup(*[Square(.24, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([-1.8 + .4 * i, .9 if i % 2 else .3, 0]) for i in range(10)])
            cl = tx("copying, at every step", 34, RED, (0, -.9))
            self.cue("data is copied", LaggedStart(*[FadeIn(x) for x in cp], lag_ratio=.1), FadeIn(cl), t=1.2)
        with self.beat(2):
            a = box("graphics card: physics, observations, network, learning", (0, .6), 11, 1.8, GREEN, 38)
            self.cue("The physics, the observations", FadeOut(c, g, cp, cl), FadeIn(a))
            self.cue("but thousands", FadeIn(tx("not 30 robots, thousands", 40, GREEN, (0, -1.9))))
        with self.beat(3):
            self.wipe()
            self.cue("in twenty minutes", FadeIn(tx("rough ground: 20 min", 54, YELLOW, (0, 1))))
            self.cue("in under four", FadeIn(tx("flat ground: under 4 min", 54, BLUE, (0, -.2))))


class S02(F):
    section, heading = 2, "More robots, or longer steps?"

    def construct(self):
        with self.beat(0):
            r = Rectangle(width=6.5, height=.35, color=YELLOW, fill_color=YELLOW, fill_opacity=.35).move_to([0, 1.2, 0])
            l1 = tx(r"10 robots $\times$ 10,000 steps", 38, at=(0, 2.5))
            self.cue("from ten robots", FadeIn(r, l1))
            l2 = tx(r"4,096 robots $\times$ 24 steps = 98,304", 38, at=(0, 2.7))
            self.cue("Or from four thousand", Transform(r, Rectangle(width=1, height=3, color=YELLOW, fill_color=YELLOW, fill_opacity=.35).move_to([0, .6, 0])), FadeOut(l1), FadeIn(l2), t=1.2)
            self.show(tx("robots", 30, DIM, (-1.3, .6)), tx("steps", 30, DIM, (0, -1.3)), t=.3)
        with self.beat(1):
            self.cue("as many robots as possible", FadeIn(tx("as many robots as possible, as few steps as possible?", 36, YELLOW, (0, -2.4))))
        with self.beat(2):
            self.wipe()
            self.cue("Twenty-four steps are half", FadeIn(tx("24 steps = 0.5 s: less than one stride", 40, at=(0, 2.7))))
            p = Plot((0, 80), (0, 1.05), 9, 3.8, (0, -.4), "steps ahead", r"weight $(\gamma\lambda)^k$", xt=(24, 80), yt=(1,))
            self.cue("By the critic", FadeIn(p))
        with self.beat(3):
            f = lambda k: .9405 ** k
            self.cue("zero point nine four", Create(p.fn(f, BLUE, 6)), t=1)
            xs = np.linspace(24, 80, 40)
            self.cue("twenty-three percent", FadeIn(p.vline(24, RED), p.dot(24, f(24), YELLOW, .15), tx("0.23", 38, YELLOW).move_to(p.p(29, .36)), p.area(xs, [f(x) for x in xs], RED, .3)))
            self.cue("training begin to suffer", FadeIn(tx("fewer than about 25 steps: training suffers", 34, RED, (0, -3.5))))


class S03(F):
    section, heading = 3, "The bug that everybody has once"

    def construct(self):
        t = ValueTracker(0)
        with self.beat(0):
            q = always_redraw(lambda: quad((-3 + .8 * t.get_value(), .8), 5 * t.get_value(), 1.2))
            ck = always_redraw(lambda: VGroup(Circle(.6, color=DIM, stroke_width=5), Line(ORIGIN, .5 * np.array([np.sin(TAU * t.get_value() / 5), np.cos(TAU * t.get_value() / 5), 0]), color=YELLOW, stroke_width=6)).move_to([4.6, 1.4, 0]))
            self.show(Line([-6, -.16, 0], [6, -.16, 0], color=DIM, stroke_width=5), q, ck, tx("20 s", 34, YELLOW, (4.6, .5)))
            self.play(t.animate.set_value(5), run_time=4.5, rate_func=linear)
        with self.beat(1):
            self.cue("Value almost zero", FadeIn(tx("treated like a fall: value $\\approx 0$", 38, RED, (0, -1.4))))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 6), (0, 115), 9.5, 3.8, (0, .2), "time (illustration)", "critic's value", yt=(1, 100))
            self.show(p)
            self.cue("this state is worth", Create(p.line([0, 1.98], [100, 100], GREEN, 6)), FadeIn(tx("100", 34, GREEN).move_to(p.p(1, 109))))
            xs = np.linspace(0, 6, 400)
            y = [100 - 99 * np.exp(-((x % 2) / .1)) * (x > 1.9) - 99 * np.exp(-((2 - x % 2) / .1)) for x in xs]
            self.cue("Now it's told", Create(p.line(xs, y, RED, 5)), FadeIn(tx("a tooth at\\\\every reset", 32, RED).move_to(p.p(3, 55))), t=1.4)
        with self.beat(3):
            self.wipe()
            a = box("fell:\\quad $r+0$", (-3.3, 1.4), 5, 1.3, RED, 46)
            b = box(r"time-out:\quad $r+\gamma V(s_T)$", (3.3, 1.4), 6, 1.3, GREEN, 46)
            self.cue("If the end is a time-out", FadeIn(b))
            self.cue("If it's a fall", FadeIn(a))
            self.show(tx("1", 44, RED, (-3.3, .2)), tx("1 + 99 = 100", 44, GREEN, (3.3, .2)), t=.4)
            self.cue("ten to twenty percent", FadeIn(tx(r"one line of code, 10 to 20\% more reward", 40, YELLOW, (0, -1.6))))


class S04(F):
    section, heading = 4, "A video game for robots"

    def construct(self):
        rng = np.random.default_rng(3)
        R, C = 8, 5
        with self.beat(0):
            pass
        cs = [interpolate_color(ManimColor(GREEN), ManimColor(RED), i / (R - 1)) for i in range(R)]
        X = lambda r: -5.6 + 1.6 * r
        Y = lambda c: 1.9 - .95 * c
        with self.beat(1):
            M = VGroup(*[Rectangle(width=1.6, height=.95, stroke_width=2, stroke_color=BLACK, fill_color=cs[r], fill_opacity=.28).move_to([X(r), Y(c), 0]) for r in range(R) for c in range(C)])
            self.cue("Build one large map", FadeIn(M))
            self.cue("it gets harder", GrowArrow(Arrow([-6, -2.7, 0], [6, -2.7, 0], buff=0, color=DIM)), FadeIn(tx("5 cm steps", 30, GREEN, (-5.2, -3.1)), tx("20 cm steps", 30, RED, (5, -3.1))))
            n = 260
            col, o = rng.integers(0, C, n), rng.uniform(-1, 1, (n, 2)) * [.7, .4]
            D = VGroup(*[Dot([X(0) + a, Y(c) + b, 0], radius=.045, color=INK) for c, (a, b) in zip(col, o)])
            self.cue("put the robots on", FadeIn(D))
        lev = np.zeros(n)

        def step(k, up, lo=.25):
            nonlocal lev
            for _ in range(k):
                pu = np.clip(up - lev / R * .55, .05, .95)
                lev = lev + np.where(rng.random(n) < pu, 1, np.where(rng.random(n) < lo, -1, 0))
                lev = np.where(lev < 0, 0, lev)
                lev = np.where(lev >= R, rng.integers(0, R, n), lev)
            return [d.animate.move_to([X(l) + a, Y(c) + b, 0]) for d, l, c, (a, b) in zip(D, lev, col, o)]
        with self.beat(2):
            self.cue("moves up one level", *step(1, .75), FadeIn(tx("made it: up", 30, GREEN, (-4.4, 2.75))))
            self.cue("moves down", *step(1, .7), FadeIn(tx("under half the distance: down", 30, RED, (0, 2.75))))
            self.cue("sent back to a random", *step(2, .8), FadeIn(tx("done: random level", 30, YELLOW, (4.6, 2.75))))
        with self.beat(3):
            for _ in range(3):
                self.play(*step(1, .85, .1), run_time=.9)
            self.cue("where the crowd is", FadeIn(tx("the crowd shows how good the policy is", 34, YELLOW, (0, -3.6))))


class S05(F):
    section, heading = 5, "The policy and its reward"

    def construct(self):
        with self.beat(0):
            q = quad((-3.6, .2), .9, 1.5)
            self.show(q)
            H = VGroup(*[Dot([-3.6 + .42 * (i - 5) + .18 * (j - 4), -1.35 - .14 * j, 0], radius=.045, color=YELLOW) for i in range(12) for j in range(9)])
            self.cue("a hundred and eight", LaggedStart(*[FadeIn(h) for h in H], lag_ratio=.01), FadeIn(tx("108 height measurements", 32, YELLOW, (-3.6, -3))), t=1.4)
            self.cue("twelve joint targets", FadeIn(tx("12 joint targets,\\\\50 times a second", 38, GREEN, (-3.6, 2.4))))
        with self.beat(1):
            p = Plot((-1.2, 1.2), (0, 1.05), 4.8, 3, (3.6, .2), "velocity error (m/s)", "", xt=(-.5, .5))
            f = lambda x: np.exp(-x * x / .25)
            self.cue("e to the minus error", FadeIn(p, eq(r"e^{-\|v^*-v\|^2/0.25}", size=46, color=YELLOW, at=(3.6, 2.6))), Create(p.fn(f, YELLOW, 6)))
            self.cue("you get the full", FadeIn(p.dot(0, 1, GREEN, .14)))
            self.cue("thirty-seven percent", FadeIn(p.dot(.5, f(.5), RED, .14), tx("0.37", 34, RED).move_to(p.p(.85, .45))))
        with self.beat(2):
            self.wipe()
            N = ["track velocity", "don't bounce", "little torque", "smooth actions", "long steps"]
            for i, (n, ph) in enumerate(zip(N, ("The others are small", "Don't bounce", "Don't use much", "Don't change the action", "a reward for long"))):
                x = -5 + 2.5 * i
                k = Dot([x, (1.7, -.6, -.9, -.7, .1)[i], 0], color=YELLOW if i in (0, 4) else RED, radius=.18)
                self.cue(ph, FadeIn(Line([x, -1.4, 0], [x, 2, 0], color=FAINT, stroke_width=7), k, tx(n, 30, at=(x, -1.9))), t=.4)
            self.show(tx("5 of the 9 terms, slider heights illustrative", 28, DIM, (0, 2.8)), t=.3)
        with self.beat(3):
            self.cue("after twenty minutes", FadeIn(tx("still handwork, but you know after 20 minutes", 38, GREEN, (0, -3))))


class S06(F):
    section, heading = 6, "PPO, with a thermostat"

    def construct(self):
        with self.beat(0):
            self.show(tx(r"PPO: clip 0.2, 5 passes, 4 pieces of $\approx$ 24,000", 38, at=(0, 2.5)))
        with self.beat(1):
            x = lambda v: -5 + 10 * v / .03
            y = .4
            self.cue("measure the KL", FadeIn(Line([x(0), y, 0], [x(.03), y, 0], color=DIM, stroke_width=6), Line([x(.005), y, 0], [x(.02), y, 0], color=GREEN, stroke_width=14), *[tx(s, 30, DIM, (x(v), y - .55)) for s, v in (("0.005", .005), ("0.01", .01), ("0.02", .02))], tx("KL per update", 30, DIM, (0, y + .9))))
            v = ValueTracker(.011)
            nd = always_redraw(lambda: Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=1).scale(.17).rotate(PI).move_to([x(v.get_value()), y + .35, 0]))
            self.add(nd)
            self.cue("more than twice", v.animate.set_value(.027), FadeIn(tx(r"learning rate $\div1.5$", 34, RED, (4.4, -.9))))
            self.cue("Less than half", v.animate.set_value(.002), FadeIn(tx(r"learning rate $\times1.5$", 34, BLUE, (-4.4, -.9))))
            self.cue("The target is", v.animate.set_value(.01))
        with self.beat(2):
            self.cue("nobody needs to know", FadeIn(tx("a thermostat for behaviour", 36, YELLOW, (0, -1.8))))
        with self.beat(3):
            self.wipe()
            self.cue("Fifteen hundred updates", Write(eq(r"1{,}500\times98{,}304\approx147\ \text{million steps}", size=52, at=(0, 1.6))), t=1.2)
            self.cue("thirty-four days", FadeIn(tx("= 34 days of walking", 50, YELLOW, (0, .3))))
            self.cue("in twenty minutes", FadeIn(tx("in 20 minutes", 50, GREEN, (0, -.8))))


class S07(F):
    section, heading = 7, "How many robots is too many?"

    def construct(self):
        p = Plot((0, 10), (0, 1.1), 9.5, 4, (0, -.2), "number of robots, same batch size", "reward (sketch)", xt=((4.6, "2,048"), (6, "4,096")))
        with self.beat(0):
            self.show(p)
            self.play(Create(p.fn(lambda x: .92 / (1 + np.exp(-1.5 * (x - 2))) / (1 + np.exp(1.7 * (x - 8.3))), YELLOW, 6)), run_time=2)
            self.cue("the result gets worse", FadeIn(tx("too short", 34, RED).move_to(p.p(9.2, .85))))
        with self.beat(1):
            self.cue("all the data looks", FadeIn(tx("too similar", 34, RED).move_to(p.p(1.1, .75))))
        with self.beat(2):
            b = Rectangle(width=p.p(6.4, 0)[0] - p.p(4.2, 0)[0], height=4, stroke_width=0, fill_color=GREEN, fill_opacity=.18).move_to([p.p(5.3, 0)[0], -.2, 0])
            self.cue("The best range", FadeIn(b))
            self.cue("nine gigabytes", FadeIn(tx("4,096 robots: at most 9 GB", 36, GREEN, (0, 2.8))))
        with self.beat(3):
            self.cue("It's short of variety", FadeIn(tx("not short of samples, short of variety", 36, YELLOW, (0, -3.4))))


class S08(F):
    section, heading = 8, "On the robot"

    def construct(self):
        with self.beat(0):
            p = Plot((5, 25), (0, 105), 8.5, 3.8, (0, .1), "step height (cm)", r"success \% (sketch)", xt=(5, 10, 15, 20), yt=(100,))
            self.show(p)
            self.play(Create(p.fn(lambda x: 99 / (1 + np.exp(1.7 * (x - 22.6))), GREEN, 6)), run_time=1.5)
            self.cue("twenty-five degrees", FadeIn(tx(r"slopes: up to $25^\circ$", 36, YELLOW, (0, -3))))
        with self.beat(1):
            self.wipe()
            for i, (n, ph) in enumerate((("measurement noise", "noise on all"), ("random friction", "random friction"), ("a push every 10 s", "a push every"), ("learned motor model", "the learned motor"))):
                self.cue(ph, FadeIn(box(n, (-4.8 + 3.2 * i, 1.6), 3, 1, BLUE, 30)), t=.4)
        with self.beat(2):
            g = [[-6.5, -2.6, 0], [-1.2, -2.6, 0], [-1.2, -2.2, 0], [.3, -2.2, 0], [.3, -1.8, 0], [6.5, -1.8, 0]]
            mp = [[-6.5, -2.55, 0], [-1.2, -2.55, 0], [-1.2, -2.15, 0], [.3, -2.15, 0], [.3, -1.75, 0], [1.9, -1.75, 0], [1.9, -2.7, 0], [2.8, -2.7, 0], [2.8, -1.75, 0], [6.5, -1.75, 0]]
            h = lambda x: -2.6 if x < -1.2 else -2.2 if x < .3 else -1.8
            self.show(poly(g, DIM, 7), quad((-.6, -.95), 1, 1.2, ground=h, tilt=.2))
            self.cue("zero point six metres", FadeIn(tx("max 0.6 m/s", 32, DIM, (-4.6, -.6))))
            self.cue("The weak point is", Create(poly(mp, RED, 4)), FadeIn(tx("the map is wrong here,\\\\and the policy trusts it", 32, RED, (4.2, -.4))))
        with self.beat(3):
            self.cue("They wanted a fast one", FadeIn(tx("the goal: fast, not the most robust", 36, YELLOW, (0, .5))))


class S09(F):
    section, heading = 9, "What it changed"

    def construct(self):
        with self.beat(0):
            self.show(tx("the code was published", 46, GREEN, (0, 1)))
        with self.beat(1):
            self.cue("Eureka, which lets", FadeIn(tx("Eureka: 16 rewards at a time", 42, YELLOW, (0, -.3))))
        with self.beat(2):
            self.wipe()
            a, b = box("simulation: samples are cheap\\\\PPO", (-3.5, .6), 5.8, 1.9, BLUE, 38), box("reality: samples are dear\\\\off-policy, models, demonstrations", (3.5, .6), 6, 1.9, YELLOW, 34)
            self.cue("simplicity wins", FadeIn(a))
            self.cue("On a real robot", FadeIn(b))
            self.cue("where we're going", FadeIn(tx("next: DayDreamer, SERL", 38, GREEN, (3.5, -1.3))))
