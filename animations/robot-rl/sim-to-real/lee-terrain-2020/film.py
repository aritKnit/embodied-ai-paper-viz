"""Blind locomotion: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/lee-terrain-2020.md
Build:   python tools/build_film.py lee-terrain-2020 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "lee-terrain-2020"


def ground(seed=2, amp=.35, lo=-7, hi=7):
    """A bumpy but smooth ground line as a function of x."""
    r = np.random.default_rng(seed)
    a, p, f = r.uniform(.3, 1, 4), r.uniform(0, 6, 4), np.array([.7, 1.3, 2.1, 3.7])
    return lambda x: -2.2 + amp * np.sum(a / f * np.sin(f * x + p))


def land(g, c=DIM, lo=-7, hi=7, fill=.15):
    xs = np.linspace(lo, hi, 200)
    top = [[x, g(x), 0] for x in xs]
    return VGroup(Polygon(*top, [hi, -3.9, 0], [lo, -3.9, 0], stroke_width=0, fill_color=c, fill_opacity=fill), poly(top, c, 5))


def trot(g, v, s=1.2, speed=5.0):
    """A quadruped walking on ground g at position v (a ValueTracker)."""
    def f():
        x = v.get_value()
        near = [g(x + d * s) for d in np.linspace(-.8, .8, 9)]
        return quad((x, np.mean(near) + .82 * s), speed * x, s, tilt=.7 * np.arctan((near[-1] - near[0]) / (1.6 * s)), ground=g)
    return always_redraw(f)


class S01(F):
    section, heading = 1, "Eyes closed"

    def construct(self):
        g = ground()
        v = ValueTracker(-5)
        with self.beat(0):
            L = land(g)
            snow = poly([[x, -1.55 + .05 * np.sin(2 * x), 0] for x in np.linspace(-7, 7, 80)], INK, 4)
            fill = Polygon(*[[x, -1.55 + .05 * np.sin(2 * x), 0] for x in np.linspace(-7, 7, 80)], *[[x, g(x), 0] for x in np.linspace(7, -7, 80)], stroke_width=0, fill_color=INK, fill_opacity=.18)
            q = trot(g, v)
            self.show(L, q)
            self.cue("under the snow", FadeIn(fill, snow))
            rays = VGroup(*[Line([-3.7, -.9, 0], [x, -1.55, 0], color=GREEN, stroke_width=2) for x in (-2.4, -1.4, -.2, 1.2, 2.8)])
            self.cue("laser scanners sees", Create(rays), FadeIn(tx("laser: ``a smooth floor''", 34, GREEN, (1.5, .4))))
            self.cue("snow looks like", FadeOut(rays), v.animate.set_value(-3.5), t=1.5)
        with self.beat(1):
            self.cue("You put your foot", v.animate.set_value(0), t=3)
        with self.beat(2):
            self.cue("gets no camera", *[FadeIn(tx(n, 36, RED, (x, 2.5)), cross((x, 2.5), RED, 1.6)) for n, x in (("camera", -4.8), ("laser", -2.4))])
            self.cue("joint angles, joint", FadeIn(tx("joint angles, joint speeds, tilt", 36, GREEN, (2.8, 2.5))))
        with self.beat(3):
            self.cue("training only has", FadeOut(fill, snow), FadeIn(tx("training: only hard, rigid ground", 38, YELLOW, (0, 1.5))))
            self.play(v.animate.set_value(3), run_time=3, rate_func=linear)


class S02(F):
    section, heading = 2, "Direct training fails"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["2 s of joint history", "policy", "difficult ground"], 1.6, 3.6, 1.1, .9, [BLUE, YELLOW, RED], 36)
            for i, ph in enumerate(("Take the learning", "two seconds of history", "Put it on difficult")):
                j = (1, 0, 2)[i]
                self.cue(ph, FadeIn(bs[j]), *([FadeIn(ar[0])] if j == 0 else [FadeIn(ar[1])] if j == 2 else []))
        with self.beat(1):
            self.cue("fails to learn", FadeIn(tx("fails to learn to walk", 50, RED, (0, -.3))))
        with self.beat(2):
            self.wipe()
            B = RoundedRectangle(width=8.5, height=2.6, corner_radius=.2, color=INK, fill_color=PANEL, fill_opacity=1, stroke_width=4).move_to([.6, .5, 0])
            self.show(B)
            self.cue("how to walk on stairs", FadeIn(tx("how do I step?", 40, YELLOW, (2.6, .5))))
            self.cue("to recognise from", FadeIn(tx("what's the ground?", 40, BLUE, (-1.5, .5))))
            self.cue("only one signal", GrowArrow(Arrow([-6.6, .5, 0], [-3.75, .5, 0], buff=0, color=RED, stroke_width=2)), FadeIn(tx("one number:\\\\the reward", 30, RED, (-5.5, 1.3))))
        with self.beat(3):
            self.cue("separate the two", Create(DashedLine([.65, 1.8, 0], [.65, -.8, 0], color=GREEN, stroke_width=6)), FadeIn(tx("can we separate them?", 38, GREEN, (.6, -1.6))))


class S03(F):
    section, heading = 3, "First cheat, then teach"

    def construct(self):
        T = [box(n, (x, 1.5), w, 1.2, c, 34) for n, x, w, c in (("terrain, friction,\\\\contacts, pushes", -4.6, 3.8, GREEN), ("teacher", 0, 2.6, YELLOW), ("action", 4.2, 2.4, INK))]
        S = [box(n, (x, -1.5), w, 1.2, c, 34) for n, x, w, c in (("2 s of joint\\\\history", -4.6, 3.8, BLUE), ("student", 0, 2.6, YELLOW), ("action", 4.2, 2.4, INK))]
        with self.beat(0):
            self.cue("a teacher that's", FadeIn(T[1], T[2], arrow(T[1], T[2])))
            self.cue("the height of the terrain", FadeIn(T[0], arrow(T[0], T[1])))
            self.cue("The reinforcement learning works", FadeIn(tx("reinforcement learning, $\\approx$ 12 h", 32, GREEN, (0, 2.6))))
        with self.beat(1):
            self.cue("Then a student", FadeIn(S[1], S[2], arrow(S[1], S[2])))
            self.cue("two seconds of its", FadeIn(S[0], arrow(S[0], S[1])))
            w = VGroup(*[Line([3.15 + .14 * i, .85, 0], [3.15 + .14 * i, -.85, 0], color=GREEN, stroke_width=4) for i in range(16)])
            self.cue("sixteen numbers", LaggedStart(*[Create(l) for l in w], lag_ratio=.06), FadeIn(tx("16 numbers,\\\\every step", 30, GREEN, (6.25, 0)).scale(.85)), t=1.3)
            self.cue("Ordinary regression", FadeIn(tx("regression, $\\approx$ 4 h", 32, GREEN, (0, -2.6))))
        with self.beat(2):
            self.cue("You know this from", FadeIn(tx("RMA: the same idea, a year later", 32, DIM, (0, -3.4))))


class S04(F):
    section, heading = 4, "The student's loss"

    def construct(self):
        e = eq(r"\mathcal L=", r"\|\bar a-a\|^2", r"\ +\ ", r"\|\bar l-l\|^2", size=60, at=(0, 2.2))
        e[1].set_color(YELLOW), e[3].set_color(PURPLE)
        with self.beat(0):
            self.cue("the same action", Write(e[:2]), FadeIn(tx("act the same", 32, YELLOW, (e[1].get_x(), 1.4))))
            self.cue("think the same", Write(e[2:]), FadeIn(tx("think the same", 32, PURPLE, (e[3].get_x(), 1.4))))
        with self.beat(1):
            self.cue("which information is", FadeIn(tx("the second term says what is worth looking for", 36, at=(0, .3))))
        with self.beat(2):
            p = Plot((-3, 3), (0, 1), 7, 1.8, (0, -1.6), "foot correction", "")
            self.show(p, t=.3)
            self.cue("could be stairs", FadeIn(p.dot(2, .0, BLUE, .15), p.dot(-1.2, .0, BLUE, .15), tx("if stairs", 30, BLUE).move_to(p.p(2, .3)), tx("if a stone", 30, BLUE).move_to(p.p(-1.2, .3))))
            self.cue("is the average", FadeIn(p.dot(.4, 0, YELLOW, .2), tx("student: the average", 32, YELLOW).move_to(p.p(.4, .75))))
        with self.beat(3):
            self.wipe(keep=(e,))
            car = VGroup(RoundedRectangle(width=4.6, height=1.1, corner_radius=.25, color=INK, fill_color=PANEL, fill_opacity=1).move_to([0, -1.1, 0]), poly([[-1.6, -.55, 0], [-1.1, .5, 0], [1.1, .5, 0], [1.6, -.55, 0]], INK, 5), *[Circle(.36, color=INK, fill_color=PANEL, fill_opacity=1, stroke_width=6).move_to([x, -1.7, 0]) for x in (-1.4, 1.4)])
            h = lambda x, c: Circle(.23, color=c, fill_color=c, fill_opacity=.8).move_to([x, -.12, 0])
            self.cue("The student.", FadeIn(car, h(.55, YELLOW), tx("student drives", 34, YELLOW, (3.9, .1))))
            self.cue("The teacher sits", FadeIn(h(-.55, GREEN), tx("teacher comments", 34, GREEN, (-4.1, .1))))
            self.cue("never its own mistakes", FadeIn(tx("so the data contains the student's own mistakes", 36, at=(0, -2.9))))


class S05(F):
    section, heading = 5, "Memory as a convolution"

    def construct(self):
        rng = np.random.default_rng(2)
        with self.beat(0):
            Z = np.array([.5 + .5 * np.sin(np.linspace(0, rng.uniform(6, 26), 60) + rng.uniform(0, 6)) for _ in range(9)])
            G = VGroup(*[Rectangle(width=.18, height=.2, stroke_width=0, fill_color=interpolate_color(ManimColor(PANEL), ManimColor(BLUE), Z[r, c]), fill_opacity=1).move_to([-5.31 + .18 * c, 2.4 - .2 * r, 0]) for c in range(60) for r in range(9)])
            self.show(G, tx("100 snapshots, 2 seconds", 30, DIM, (0, .4)))
            Y = (-.3, -1.1, -1.9)
            for i, y in enumerate(Y):
                d = (1, 2, 4)[i]
                pt = [Dot([-5 + .5 * k, y, 0], radius=.07, color=FAINT) for k in range(21)]
                hi = [Dot([5 - .5 * d * k, y, 0], radius=.11, color=YELLOW) for k in range(5) if 5 - .5 * d * k >= -5]
                self.play(FadeIn(*pt, *hi, tx(f"reach {d}", 28, YELLOW, (6.3, y))), run_time=.6)
        with self.beat(1):
            self.cue("a recurrent network", FadeIn(tx("faster to train than a recurrent network", 34, GREEN, (0, -2.7))))
            self.cue("a fixed window", FadeIn(tx("fixed window: nothing older than 2 s", 34, at=(0, -3.4))))
        with self.beat(2):
            self.wipe()
            self.cue("The longer the memory", FadeIn(tx("longer memory, higher steps", 42, YELLOW, (0, .9))))
            self.cue("with fifty newtons", FadeIn(tx("50 N push: a third less drift with 2 s", 42, GREEN, (0, -.3))))
        with self.beat(3):
            self.wipe()
            g = poly([[-6, -2, 0], [.5, -2, 0], [.5, -1, 0], [6, -1, 0]], DIM, 6)
            u = 8
            arc = lambda x0, x1, y0, y1, h, c: curve([[x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 4 * u * h * t * (1 - t), 0] for t in np.linspace(0, 1, 30)], c, 6)
            self.show(g)
            a = arc(-4.6, -1.6, -2, -2, .129, BLUE)
            self.cue("When a foot gets caught", Create(curve([[x, -2 + 1.2 * (x + 1.6) * (1.6 - .9 * (x + 1.6)) * .55, 0] for x in np.linspace(-1.6, .5, 20)], RED, 6)), Flash([.5, -1.4, 0], color=RED))
            self.cue("from thirteen", Create(a), FadeIn(tx("13 cm", 36, BLUE, (-3.1, -.5))))
            self.cue("to over twenty", Create(arc(-.9, 2.6, -2, -1, .225, YELLOW)), FadeIn(tx("22.5 cm", 36, YELLOW, (.8, .9))))
            self.cue("Nobody programmed", FadeIn(tx("nobody programmed that reflex", 38, GREEN, (0, 2.3))))


class S06(F):
    section, heading = 6, "What the policy controls"

    def construct(self):
        t = ValueTracker(0)
        ck = lambda x, o: always_redraw(lambda: VGroup(Circle(.8, color=DIM, stroke_width=4), Arc(.8, 0, PI, color=YELLOW, stroke_width=8), Line(ORIGIN, .75 * np.array([np.cos(t.get_value() + o), np.sin(t.get_value() + o), 0]), color=INK, stroke_width=6)).move_to([0, 0, 0], aligned_edge=ORIGIN).shift([x, 1.5, 0]))
        X = [-4.8, -1.6, 1.6, 4.8]
        with self.beat(0):
            self.show(*[ck(x, o) for x, o in zip(X, (0, PI, PI, 0))])
            self.play(t.animate.set_value(6), run_time=5, rate_func=linear)
            self.cue("On the first half", FadeIn(tx("lower half: on the ground", 32, DIM, (-3.2, .1))))
            self.cue("On the second, it swings", FadeIn(tx("upper half: swing up by 20 cm", 32, YELLOW, (3.2, .1))))
        with self.beat(1):
            a = lambda c, d=0, h=.8: curve([[-2 + 4 * s, -2.8 + (d * s) + 4 * h * s * (1 - s) * (1 + d * .5), 0] for s in np.linspace(0, 1, 30)], c, 6)
            n = a(DIM)
            self.show(n, Line([-5, -2.8, 0], [5, -2.8, 0], color=FAINT))
            self.cue("how far the foot", TransformFromCopy(n, a(YELLOW, .7)), FadeIn(tx("correction", 32, YELLOW, (2.8, -1.3))), t=1)
            self.cue("Four legs, four", FadeIn(eq(r"4\times(1+3)=16", size=48, color=GREEN, at=(-4.6, -1.5))))
        with self.beat(2):
            self.cue("marches on the spot", t.animate.set_value(12), FadeIn(tx("output 0: march on the spot", 36, GREEN, (0, -3.4))), t=3)
        with self.beat(3):
            self.wipe()
            self.show(tx("teacher: Gaussian over 16 numbers, TRPO, advantage", 38, YELLOW, (0, .6)))
            self.cue("The student is pure", FadeIn(tx(r"student: regression, no $\log\pi$, no reward", 38, BLUE, (0, -.5))))


class S07(F):
    section, heading = 7, "Terrain that's just right"

    def construct(self):
        with self.beat(0):
            for i, (n, f, ph) in enumerate((("hills", lambda s: .35 * np.sin(7 * s) + .2 * np.sin(17 * s), "Hills,"), ("steps", lambda s: .5 * ((int(s * 5) * 7) % 3) / 2, "steps and"), ("stairs", lambda s: .22 * int(s * 6), "stairs,"))):
                x = -4.4 + 4.4 * i
                self.cue(ph, Create(poly([[x - 1.7 + 3.4 * s, .4 + f(s), 0] for s in np.linspace(0, .999, 200)], YELLOW, 6)), FadeIn(tx(n, 36, at=(x, -.6))), t=.5, lead=.1)
        p = Plot((0, 10), (0, 10), 6.4, 4.6, (-2.9, -.4), "step width", "step height")
        band = lambda h, a=.8: Polygon(p.p(0, h - 1 + .0), p.p(10, h + 1.8), p.p(10, h + 3.4), p.p(0, h + .6), stroke_width=0, fill_color=GREEN, fill_opacity=.25)
        rng = np.random.default_rng(5)
        with self.beat(1):
            self.wipe()
            self.show(p)
            h = ValueTracker(1.4)
            B = always_redraw(lambda: band(h.get_value()))
            self.cue("between fifty and ninety", FadeIn(B), FadeIn(tx(r"crossed 50 to 90\% of the time", 34, GREEN, (4.2, 1.6))))
        U = rng.uniform(.8, 9.2, 10)
        V = rng.normal(0, .35, 10)
        with self.beat(2):
            pt = always_redraw(lambda: VGroup(*[p.dot(u, h.get_value() + .15 + .28 * u + .3 * v, YELLOW, .1) for u, v in zip(U, V)]))
            ini = VGroup(*[p.dot(u, rng.uniform(.3, 9), YELLOW, .1) for u in U])
            self.cue("a particle filter", FadeIn(ini), FadeIn(tx("particle filter", 40, YELLOW, (4.2, .5))))
            self.cue("Draw again", *[a.animate.move_to(b) for a, b in zip(ini, pt)], FadeIn(tx("weigh, resample, wander", 32, DIM, (4.2, -.2))), t=1.3)
            self.remove(ini)
            self.add(pt)
        with self.beat(3):
            self.play(h.animate.set_value(5.6), run_time=4)
            self.cue("the edge of what", FadeIn(tx("it tracks the edge of\\\\what the robot can do", 36, at=(4.2, -1.6))))


class S08(F):
    section, heading = 8, "Out into the open"

    def construct(self):
        with self.beat(0):
            h = HBars([("moss, old", 20, DIM, "20 cm/s"), ("moss, learned", 45, YELLOW, "45 cm/s"), ("mud, old", 20, DIM, "20 cm/s"), ("mud, learned", 34, YELLOW, "34 cm/s")], (0, .2), 6, .6, 1.05, 45, 34)
            self.show(tx("no adaptation", 36, GREEN, (0, 2.8)), t=.4)
            self.cue("forty-five against", *h.grow(0), *h.grow(1))
            self.cue("thirty-four against", *h.grow(2), *h.grow(3))
        with self.beat(1):
            self.wipe()
            v = ValueTracker(-4.5)
            G = lambda x: -2.2 + (.33 if x > -.5 else 0) + (.33 if x > 2 else 0)
            s_ = lambda x: np.mean([G(x + d) for d in np.linspace(-.8, .8, 11)])
            st = poly([[-7, -2.2, 0], [-.5, -2.2, 0], [-.5, -1.87, 0], [2, -1.87, 0], [2, -1.54, 0], [7, -1.54, 0]], DIM, 6)

            def rob():
                x = v.get_value()
                y = s_(x) + 1.1
                return VGroup(quad((x, y), 6 * x, 1.3, ground=G, tilt=.6 * np.arctan((s_(x + .5) - s_(x - .5)))), Rectangle(width=1.1, height=.5, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([x, y + .54, 0]), tx("10 kg", 26, BLACK).move_to([x, y + .54, 0]))
            self.show(st, always_redraw(rob))
            self.play(v.animate.set_value(3.4), run_time=5, rate_func=linear)
            self.cue("steps of thirteen", FadeIn(tx("13 cm steps, load never seen in training", 38, YELLOW, (0, 1.9))))
        with self.beat(2):
            self.wipe()
            self.show(tx("DARPA Subterranean Challenge, Urban Circuit", 34, DIM, (0, 2.5)), t=.4)
            self.cue("four missions", LaggedStart(*[FadeIn(box("60 min", (-4.5 + 3 * i, .9), 2.5, 1.1, BLUE, 38)) for i in range(4)], lag_ratio=.3), t=1.2)
            self.cue("The number of falls", FadeIn(tx("falls because of the locomotion: 0", 50, GREEN, (0, -1))))
        with self.beat(3):
            self.cue("mud feels like", FadeIn(tx("mud feels like a foot that sinks and slips", 36, YELLOW, (0, -2.4))))


class S09(F):
    section, heading = 9, "The limit of feeling"

    def construct(self):
        with self.beat(0):
            self.show(poly([[-7, -.8, 0], [1.4, -.8, 0], [1.4, -3.9, 0]], DIM, 6))
            q = quad((-1.9, .3), .9, 1.35)
            self.show(q)
            self.cue("For a cliff", FadeIn(tx("?", 110, RED, (2.6, -.3))), q.animate.shift(RIGHT * 1.6), t=1.2)
            self.cue("doesn't recognise a drop", FadeIn(tx("it can't recognise a drop", 38, RED, (0, 2.3))))
        with self.beat(1):
            self.cue("joined the two", FadeIn(tx("later: see where possible, feel when the eyes lie", 34, GREEN, (-2.9, -2.2))))
        with self.beat(2):
            self.wipe()
            bs, ar = flow(["give away", "solve", "distil"], .4, 3, 1.3, 1.1, [GREEN, YELLOW, BLUE], 44)
            for i, ph in enumerate(("give away for free", "Solve that easier", "turn what you gave")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])))
