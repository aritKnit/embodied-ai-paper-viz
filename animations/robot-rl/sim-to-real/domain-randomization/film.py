"""Domain randomization: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/domain-randomization.md
Build:   python tools/build_film.py domain-randomization -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "domain-randomization"


rng = np.random.default_rng(4)


def scene_(at, s=1.0, bg=None, tab=DIM, cub=RED, lamp=None, junk=0, check=False, seed=0):
    """A small rendered table scene with a cube, in any palette."""
    r = np.random.default_rng(seed)
    g = VGroup(Rectangle(width=2.6, height=1.9, stroke_width=2, stroke_color=INK, fill_color=bg or PANEL, fill_opacity=1))
    g.add(Polygon([-1.25, -.85, 0], [1.25, -.85, 0], [.95, .05, 0], [-.95, .05, 0], stroke_width=0, fill_color=tab, fill_opacity=1))
    if check:
        for i in range(6):
            for j in range(3):
                if (i + j) % 2:
                    f = lambda u, v: np.array([(u - .5) * (2.5 - .6 * v), -.85 + .9 * v, 0])
                    g.add(Polygon(f(i / 6, j / 3), f((i + 1) / 6, j / 3), f((i + 1) / 6, (j + 1) / 3), f(i / 6, (j + 1) / 3), stroke_width=0, fill_color=BLACK, fill_opacity=.45))
    for _ in range(junk):
        c = [PURPLE, GREEN, BLUE, YELLOW][r.integers(4)]
        p = [r.uniform(-.8, .8), r.uniform(-.7, -.1), 0]
        g.add((Circle(.11) if r.random() < .5 else Triangle().scale(.13)).set_stroke(width=0).set_fill(c, 1).move_to(p))
    x, y = r.uniform(-.5, .5), r.uniform(-.55, -.3)
    g.add(cube3((x, y), .3, (cub, cub, INK)))
    if lamp is not None:
        g.add(Circle(.13, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([lamp, .7, 0]))
    return g.scale(s).move_to([*at, 0])


ODD = [("#3b1f5e", GREEN, YELLOW), ("#6b2d2d", BLUE, GREEN), ("#1f5e4a", PURPLE, RED), ("#5e551f", RED, BLUE), ("#22365e", YELLOW, PURPLE), ("#5e1f4c", INK, GREEN), ("#2d6b66", RED, YELLOW), ("#443322", GREEN, RED)]
odd = lambda i, at, s=1.0: scene_(at, s, ODD[i % 8][0], ODD[i % 8][1], ODD[i % 8][2], -1 + .28 * (i % 8), 1 + i % 4, i % 2 == 0, i + 3)


class S01(F):
    section, heading = 1, "Perfect labels, wrong pictures"

    def construct(self):
        with self.beat(0):
            a = scene_((0, .3), 2.1, lamp=.8, seed=2)
            self.show(a)
            self.cue("in centimetres", FadeIn(eq(r"(x,\ y,\ z)\ ?", size=50, color=YELLOW, at=(4.7, .3))))
        with self.beat(1):
            self.cue("Repeat fifty thousand", FadeIn(tx(r"$\times$ 50,000, by hand", 44, RED, (0, -2.6))))
        with self.beat(2):
            self.wipe()
            sim, real = scene_((-5, 1.6), 1.05, tab=BLUE, lamp=.8, seed=2), scene_((-5, -1.3), 1.05, "#3a342c", "#8a6f4d", "#b5432e", .3, 2, seed=2)
            net = box("network", (-1.4, .1), 2.2, 1.4, YELLOW, 38)
            self.show(sim, tx("rendered", 28, BLUE, (-5, .4)), net, arrow((-3.5, 1.4), net))
            t1 = VGroup(*[Dot([3 + .06 * np.cos(k), 1.6 + .06 * np.sin(k), 0], radius=.06, color=GREEN) for k in range(6)], Circle(.35, color=INK, stroke_width=3).move_to([3, 1.6, 0]))
            self.cue("accurate to a few", FadeIn(t1, tx("error: a few mm", 32, GREEN, (5.1, 1.6)), arrow(net, (2.4, 1.5))))
            self.cue("point it at a", FadeIn(real, tx("real", 28, RED, (-5, -2.5)), arrow((-3.5, -1.1), net)))
            t2 = VGroup(*[Dot([3 + rng.normal(0, .7), -1.3 + rng.normal(0, .5), 0], radius=.07, color=RED) for _ in range(12)], Circle(.35, color=INK, stroke_width=3).move_to([3, -1.3, 0]))
            self.cue("and it fails", LaggedStart(*[FadeIn(m) for m in t2], lag_ratio=.15), FadeIn(tx("everywhere", 32, RED, (5.6, -1.3))), t=1.3)
        with self.beat(3):
            self.cue("the reality gap", FadeIn(tx("the reality gap", 46, YELLOW, (0, -3))))


class S02(F):
    section, heading = 2, "Two ways to close the gap"

    def construct(self):
        ph = scene_((5.2, .3), 1.1, "#3a342c", "#8a6f4d", "#b5432e", .3, 2, seed=2)
        with self.beat(0):
            ln = Line([-5.8, .3, 0], [3.4, .3, 0], color=DIM, stroke_width=5)
            k = Dot([-5.6, .3, 0], color=BLUE, radius=.2)
            self.show(ln, k, ph, tx("reality", 30, INK, (5.2, -1.1)), tx("way 1: more realism", 40, BLUE, (0, 2.5)))
            for ph_, x in (("Measure the lamp", -2.2), ("Scan the wood", .2), ("Model the lens", 1.6)):
                self.cue(ph_, k.animate.move_to([x, .3, 0]))
        with self.beat(1):
            self.cue("it never ends", k.animate.move_to([2.1, .3, 0]), FadeIn(tx("never arrives", 34, RED, (0, -.6))))
        with self.beat(2):
            self.cue("collect some real", FadeIn(tx("way 2: real pictures, back to the ruler", 36, DIM, (0, -2.2))))
        with self.beat(3):
            self.wipe()
            pos = [(x, y) for y in (1.95, 0, -1.95) for x in (-4.9, -2.45, 0, 2.45, 4.9)]
            S = VGroup(*[odd(i, q, .85) for i, q in enumerate(pos)])
            self.until("Give the table")
            self.play(FadeIn(S[0], scale=.5), run_time=.6)
            self.cue("Make the floor purple", FadeIn(S[1], scale=.5), t=.5)
            self.cue("Move the lights", LaggedStart(*[FadeIn(S[i], scale=.5) for i in range(2, 15) if i != 7], lag_ratio=.12), t=2.5)
            r = scene_((0, 0), .85, "#3a342c", "#8a6f4d", "#b5432e", .3, 2, seed=2)
            self.cue("a real photograph", FadeIn(r, scale=1.4), Create(SurroundingRectangle(r, color=YELLOW, buff=.06, stroke_width=6)))
            self.show(tx("a real photo: one more strange picture", 34, YELLOW, (0, -3.3)), t=.4)


class S03(F):
    section, heading = 3, "Why it works, in one regression"

    def construct(self):
        with self.beat(0):
            self.show(eq(r"\hat y=w_1x_1+w_2x_2", size=54, at=(0, 2.4)))
        with self.beat(1):
            a, b = eq(r"x_1=y+0.3\,n", size=42, color=BLUE, at=(-3.6, 1.4)), eq(r"x_2=y\ \text{(simulator)}", size=42, color=RED, at=(3.4, 1.4))
            self.cue("an honest cue", FadeIn(a, tx("outline: honest", 32, BLUE, (-3.6, .75))))
            self.cue("an accident of", FadeIn(b, tx("shadow: a cheat", 32, RED, (3.4, .75))))
        w1, w2, er, es = ValueTracker(.5), ValueTracker(.5), ValueTracker(0), ValueTracker(0)
        sl = lambda x, w, c, n: always_redraw(lambda: VGroup(Line([x - 1.6, -.5, 0], [x + 1.6, -.5, 0], color=DIM, stroke_width=5), Dot([x - 1.6 + 3.2 * w.get_value(), -.5, 0], color=c, radius=.17), eq(rf"{n}={w.get_value():.2f}", size=38, color=c).move_to([x, .05, 0])))
        mt = lambda x, v, n: always_redraw(lambda: VGroup(tx(n, 32, DIM).move_to([x - 2.2, -2.3, 0]), Rectangle(width=max(.02, 1.6 * v.get_value()), height=.4, stroke_width=0, fill_color=RED if v.get_value() > 1 else GREEN, fill_opacity=.9).move_to([x - 1.4, -2.3, 0], aligned_edge=LEFT), tx(f"{v.get_value():.2f}", 34).move_to([x - .8 + 1.6 * v.get_value(), -2.3, 0])))
        with self.beat(2):
            self.show(sl(-3.6, w1, BLUE, "w_1"), sl(3.4, w2, RED, "w_2"))
            self.cue("All the weight goes", w1.animate.set_value(0), w2.animate.set_value(1), t=1.3)
            self.show(mt(-3, es, "error, sim"), t=.3)
            self.until("In the real world")
            self.show(mt(3.6, er, "error, real"), t=.3)
            self.play(er.animate.set_value(1.41), run_time=.9)
            self.cue("Worse than always", FadeIn(tx("always guessing the average: 1.00", 28, DIM, (3.4, -3))))
        with self.beat(3):
            self.cue("randomise the shadow", Transform(b, eq(r"x_2=\text{random}", size=42, color=RED, at=(3.4, 1.4))))
            self.cue("its weight goes to", w1.animate.set_value(1 / 1.09), w2.animate.set_value(0), t=1.2)
            self.cue("The error is now", es.animate.set_value(.29), er.animate.set_value(.29), t=1)
        with self.beat(4):
            self.cue("taken away what", FadeIn(tx("we took away what it could cheat with", 36, YELLOW, (0, -3.55))))


class S04(F):
    section, heading = 4, "The objective behind it"

    def construct(self):
        e = eq(r"\min_\theta\ ", r"\mathbb E_{\xi\sim p(\xi)}\ ", r"\mathbb E_{(x,y)\sim\text{sim}(\xi)}\big[\|f_\theta(x)-y\|^2\big]", size=48, at=(0, 2.4))
        e[1].set_color(YELLOW)
        with self.beat(0):
            self.cue("minimise the error over", Write(e[0]), Write(e[2]), t=1.3)
            self.cue("Now you minimise", Write(e[1]))
        p = Plot((0, 10), (0, 6), 6.4, 3.8, (-3, -1.1), "light", "texture")
        with self.beat(1):
            self.show(p, p.dot(3, 2.2, BLUE, .14), tx("one simulator", 28, BLUE).move_to(p.p(3, 1.5)))
            bx = Rectangle(width=p.p(8.5, 0)[0] - p.p(1.2, 0)[0], height=p.p(0, 5.3)[1] - p.p(0, .6)[1], color=YELLOW, fill_color=YELLOW, fill_opacity=.12).move_to((p.p(1.2, .6) + p.p(8.5, 5.3)) / 2)
            self.cue("work for all settings", Create(bx), *[FadeIn(p.dot(x, y, YELLOW, .05)) for x, y in zip(rng.uniform(1.3, 8.4, 60), rng.uniform(.7, 5.2, 60))])
            self.cue("Edges, corners", FadeIn(tx("what survives:\\\\edges, corners, shape", 36, GREEN, (4, .4))))
        with self.beat(2):
            st = Star(color=RED, fill_color=RED, fill_opacity=1).scale(.22).move_to(p.p(6.6, 4))
            self.cue("Reality must be in", FadeIn(st, scale=2.5), FadeIn(tx("reality", 30, RED).next_to(st, UP, buff=.1).add_background_rectangle(BG, .8, buff=.05)))
        with self.beat(3):
            self.cue("between which bounds", FadeIn(tx("not: what is the value?\\\\but: between which bounds?", 34, YELLOW, (4, -1.6))))


class S05(F):
    section, heading = 5, "What they randomise"

    def construct(self):
        with self.beat(0):
            S = [odd(i, (-4.8 + 3.2 * i, 1.4), 1.1) for i in (0, 1, 2, 3)]
            self.show(tx("ignore: wide ranges", 34, GREEN, (0, 3)), *S[:1])
            for s, ph in zip(S[1:], ("a gradient between", "Up to ten random", "The lamps change")):
                self.cue(ph, FadeIn(s), t=.4)
        with self.beat(1):
            self.cue("The camera moves", FadeIn(tx("need, but uncertain: narrow ranges", 34, YELLOW, (0, -.35))))
            R = [("camera position", r"$10\times5\times10$ cm"), ("camera tilt", "0.1 rad"), ("field of view", r"5\%")]
            for i, ((a, b), ph) in enumerate(zip(R, ("A box of ten", "a tenth of a radian", "five percent"))):
                self.cue(ph, FadeIn(tx(a, 32, at=(-2.4, -1.15 - .65 * i)), tx(b, 34, YELLOW, (2.6, -1.15 - .65 * i))), t=.4)
        with self.beat(2):
            self.cue("moves the image by", FadeIn(tx(r"0.1 rad $\times$ 1 m = 10 cm", 36, RED, (0, -3.2))))
        with self.beat(3):
            self.wipe()
            self.cue("Randomise what doesn't", FadeIn(tx("what doesn't matter: generously", 44, GREEN, (0, .7))))
            self.cue("Randomise what matters", FadeIn(tx("what matters: only as far as you don't know it", 40, YELLOW, (0, -.5))))


class S06(F):
    section, heading = 6, "The network, and one trap"

    def construct(self):
        with self.beat(0):
            hs = (3, 3, 2.4, 2.4, 1.7, 1.7, 1.1, 1.1, .7, .7, .5)
            L = VGroup(*[Rectangle(width=.42, height=h, color=BLUE, fill_color=BLUE, fill_opacity=.25).move_to([-3.4 + .62 * i, .6, 0]) for i, h in enumerate(hs)])
            self.show(tx(r"image\\$224\times224$", 32, at=(-5.6, .6)))
            self.play(LaggedStart(*[FadeIn(l) for l in L], lag_ratio=.1), run_time=1.3)
            self.cue("three numbers come", FadeIn(eq(r"(x,y,z)", size=52, color=YELLOW, at=(5, .6))))
            self.cue("Squared error, Adam", FadeIn(tx("VGG-16, squared error, Adam", 32, DIM, (0, -1.6))))
        with self.beat(1):
            self.cue("a regression", FadeIn(tx("a regression, no policy, no reward", 36, GREEN, (0, -2.5))))
        with self.beat(2):
            self.wipe()
            t = Rectangle(width=8, height=4.2, color=DIM, stroke_width=4).move_to([0, -.4, 0])
            T = [np.array([rng.uniform(-3.6, 3.6), rng.uniform(-2.2, 1.4), 0]) for _ in range(60)]
            P = VGroup(*[Dot([rng.normal(0, .06), -.4 + rng.normal(0, .06), 0], radius=.08, color=YELLOW) for _ in T])
            self.show(t, *[Circle(.13, color=FAINT, stroke_width=3).move_to(q) for q in T], tx("true positions and predictions (sketch)", 28, DIM, (0, -2.9)))
            lr = tx(r"learning rate $10^{-3}$: always the centre", 38, RED, (0, 2.4))
            self.cue("got stuck at", FadeIn(P, lr))
            l2 = tx(r"learning rate $10^{-4}$: it looks at the image", 38, GREEN, (0, 2.4))
            self.cue("ten times smaller", FadeOut(lr), FadeIn(l2), *[p.animate.move_to(q + np.array([*rng.normal(0, .07, 2), 0])) for p, q in zip(P, T)], t=1.6)


class S07(F):
    section, heading = 7, "What mattered"

    def construct(self):
        with self.beat(0):
            self.cue("four hundred and eighty", FadeIn(tx("480 real photos", 44, DIM, (0, 1))))
            self.cue("one and a half centimetres", FadeIn(tx(r"average error $\approx$ 1.5 cm", 54, YELLOW, (0, -.3))))
        with self.beat(1):
            self.wipe()
            R = [("distracting objects", 1.8, 7.2, "from one point eight"), ("camera moves", 1.3, 2.0, "from one point three"), ("image noise", 1.3, 1.4, "Leave out the image")]
            self.show(tx("error on real images (cm), with and without", 32, DIM, (0, 2.8)), t=.4)
            for i, (n, a, b, ph) in enumerate(R):
                y = 1.4 - 1.7 * i
                ba, bb = Rectangle(width=a, height=.45, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([-1.8, y + .27, 0], aligned_edge=LEFT), Rectangle(width=b, height=.45, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([-1.8, y - .27, 0], aligned_edge=LEFT)
                self.show(tx(n, 34, at=(-4.4, y)), ba, tx(str(a), 32, GREEN).next_to(ba, RIGHT, buff=.15), t=.3)
                self.cue(ph, GrowFromEdge(bb, LEFT), FadeIn(tx(str(b), 32, RED).next_to(bb, RIGHT, buff=.15)))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 4), (0, 1), 8, 4, (0, -.4), "number of textures", "error (sketch)", xt=((1, "10"), (2, "100"), (3, "1,000"), (4, "10,000")))
            self.show(p)
            self.play(Create(p.fn(lambda x: .22 + .6 / (1 + np.exp(3.2 * (x - 1.9))), YELLOW, 6)), run_time=1.6)
            self.cue("A thousand images", FadeIn(tx("1,000 images with 1,000 textures\\\\$\\approx$ 10,000 images with 1,000 textures", 32, GREEN, (1.6, 1.4))))
        with self.beat(3):
            self.cue("find out what", FadeIn(tx("find what it could cheat with, and randomise that", 36, YELLOW, (0, -3.6))))


class S08(F):
    section, heading = 8, "Then the robot uses it"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["camera", "detector", "$(x,y,z)$", "planner", "gripper"], 1.6, 2, 1, .6, [DIM, YELLOW, INK, BLUE, GREEN], 34)
            self.play(LaggedStart(*[FadeIn(m) for m in (bs[0], ar[0], bs[1], ar[1], bs[2], ar[2], bs[3], ar[3], bs[4])], lag_ratio=.3), run_time=2.5)
            self.cue("thirty-eight of forty", FadeIn(tx("38 of 40", 54, GREEN, (-3, -.5)), tx("cluttered scenes", 30, DIM, (-3, -1.2))))
            self.cue("nine out of ten", FadeIn(tx("9 of 10", 54, GREEN, (3, -.5)), tx("can of meat, among unseen items", 30, DIM, (3, -1.2))))
        with self.beat(1):
            self.cue("The learned part", Circumscribe(bs[1], color=YELLOW), FadeIn(tx("learned", 30, YELLOW, (bs[1].get_x(), 2.5))))
            self.cue("The classical part", Circumscribe(bs[3], color=BLUE), FadeIn(tx("classical", 30, BLUE, (bs[3].get_x(), 2.5))))
        with self.beat(2):
            self.wipe()
            u = .42
            g = VGroup(limb((-3.5 - 5 * u, 1.8), (-3.5 - 5 * u, -.8)), limb((-3.5 + 5 * u, 1.8), (-3.5 + 5 * u, -.8)), limb((-3.5 - 5 * u, 1.8), (-3.5 + 5 * u, 1.8)))
            c = Circle(1.5 * u, color=YELLOW, fill_color=YELLOW, fill_opacity=.3).move_to([-3.5, 0, 0])
            self.show(g, c, tx("10 cm opening: fine", 34, GREEN, (-3.5, -1.8)), tx(r"$\pm$1.5 cm", 30, YELLOW, (-3.5, 0)))
            pl = VGroup(Rectangle(width=.5, height=.9, color=INK, stroke_width=4).move_to([3.5, 0, 0]), Circle(1.5 * u, color=RED, fill_color=RED, fill_opacity=.3).move_to([3.5, 0, 0]))
            self.cue("inserting a plug", FadeIn(pl, tx("a plug: not fine", 34, RED, (3.5, -1.8))))
            self.cue("ask about your", FadeIn(tx("first ask about your tolerance", 40, YELLOW, (0, -2.9))))


class S09(F):
    section, heading = 9, "The price"

    def construct(self):
        p = Plot((0, 10), (0, 1), 8.5, 4, (0, -.2), "width of the range", "error in reality (qualitative)")
        with self.beat(0):
            self.show(p)
            self.play(Create(p.fn(lambda x: .22 + .7 * np.exp(-1.1 * x) + .0065 * x ** 2, YELLOW, 6)), run_time=2)
            self.show(tx("too narrow:\\\\reality is outside", 32, RED).move_to(p.p(2.6, .85)), t=.4)
            self.cue("The wider the range", FadeIn(tx("too wide:\\\\too hard", 32, RED).move_to(p.p(8.3, 1.0))))
        with self.beat(1):
            self.cue("on ice and on", FadeIn(tx("one gait for ice and rubber: timid on both", 34, at=(0, -3.4))))
        with self.beat(2):
            self.wipe()
            for ph, t, y, c in (("The hand that turned", "Dactyl: from pictures to physics", 1.3, BLUE), ("an algorithm widened", "Rubik's cube: the ranges grow by themselves", -.9, GREEN)):
                self.cue(ph, FadeIn(box(t, (0, y), 9, 1.1, c, 38)))
            self.show(box("RMA: find out which world you're in", (0, .2), 9, 1.1, YELLOW, 38).shift(UP * 0), t=.5)
