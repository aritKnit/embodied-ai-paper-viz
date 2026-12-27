"""UMI: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/umi.md
Build:   python tools/build_film.py umi -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "umi"
    domain = "embodied-ai"


def mirrored(at, s=1.0, flip=False):
    """Fisheye picture with two mirror regions. The mirrors show the cup's handle reversed until flipped."""
    c = Circle(1.6, color=INK, fill_color="#0b0f14", fill_opacity=1, stroke_width=4)
    g = VGroup(c, Arc(1.45, PI + .35, PI - .7, color="#7c5a3a", stroke_width=10), cup((0, .1), 1.1))
    for d in (-1, 1):
        m = Polygon([d * .8, .5, 0], [d * 1.35, .35, 0], [d * 1.35, -.45, 0], [d * .8, -.6, 0], color=YELLOW, stroke_width=3, fill_color=PANEL, fill_opacity=1)
        k = cup((0, 0), .55)
        if not flip:
            k.flip(UP)
        g.add(m, k.move_to([d * 1.08, -.05, 0]))
    return g.scale(s, about_point=ORIGIN).shift([*at, 0])


class S01(F):
    section, heading = 1, "The robot is in the way"

    def construct(self):
        with self.beat(0):
            st = poly([[-.4, -1.6], [.4, -1.6], [.4, -1], [1.2, -1], [1.2, -.4], [2, -.4], [2, .2], [2.8, .2]], DIM, 6)
            tr = VGroup(arm((1.9, -1, -.8), (.2, 0), scale=.9), Rectangle(width=2, height=1, color=INK, fill_color=PANEL, fill_opacity=1).move_to([0, -.55, 0]), *[Circle(.15, color=INK).move_to([x, -1.2, 0]) for x in (-.7, .7)]).move_to([-2.4, -.35, 0])
            self.show(tr, st)
            self.cue("carry it into many", tr.animate.shift(RIGHT * .55), t=.5)
            self.play(tr.animate.shift(LEFT * .3), run_time=.4)
            self.cue("from laboratories", FadeIn(tx("so the data comes from laboratories", 34, RED, (0, 2.4))))
        with self.beat(1):
            self.wipe()
            self.cue("What the gripper sees", FadeIn(box("what the gripper sees", (-3.4, 1.4), 5, 1.1, BLUE, 38)))
            self.cue("And how the gripper moves", FadeIn(box("how the gripper moves", (3.4, 1.4), 5, 1.1, GREEN, 38)))
            self.cue("The arm behind it", FadeIn(tx("the arm behind it: irrelevant", 36, DIM, (0, -.2))))
        with self.beat(2):
            self.wipe()
            G = VGroup(gripper((0, 0), 1.6, .8), camera((.75, 1.25), -PI / 2 - .3, .9, YELLOW))
            hnd = person((-3.2, -.4), 1.3, arms=((-.5, .1), (.95, .35))).set_color(BLUE)
            G.move_to([-1.75, -.55, 0])
            self.show(G, hnd)
            self.cue("a trigger", FadeIn(tx("3D-printed gripper: \\$73", 34, at=(3.4, 2.4))))
            self.cue("three hundred", FadeIn(tx("action camera: about \\$300", 34, YELLOW, (3.4, 1.7))))
        with self.beat(3):
            a = arm((1.55, -1.0, -2.1), (1.2, -2.9), L=(1.7, 1.3, .3), grip=.01, scale=1.1)
            self.cue("onto a robot arm", FadeOut(hnd), FadeIn(a), G.animate.move_to([a.tip[0] + .25, a.tip[1] - .85, 0]), t=1)
            self.cue("The view is the same", FadeIn(tx("the same view", 36, GREEN, (-3.4, 1.4))))


class S02(F):
    section, heading = 2, "Three gaps"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["hand", "data", "policy", "arm"], 2, 2.3, 1, 1, [BLUE, DIM, YELLOW, GREEN], 36)
            self.show(bs, ar)
        L = [(-3.3, "sees too little"), (0, "movement imprecise"), (3.3, "too late")]

        def leak(i, *more):
            x, s = L[i]
            return [FadeIn(Line([x, 1.95, 0], [x, .5, 0], color=RED, stroke_width=8), tx(s, 34, RED, (x, .15))), *more]
        with self.beat(1):
            self.cue("the view", *leak(0))
            self.cue("disappears from the picture", FadeIn(tx("the object leaves the picture\\\\when you get close", 28, at=(-4.3, -.8))))
        with self.beat(2):
            self.cue("the movement", *leak(1))
            self.cue("scaled wrongly", FadeIn(tx("wrong scale, blurred", 28, at=(0, -.65))))
        with self.beat(3):
            self.cue("time", *leak(2))
            self.cue("the image arrives late", FadeIn(tx("the image is late,\\\\the arm even later", 28, at=(4, -.8))))
            self.cue("When throwing", FadeIn(tx("decisive when throwing", 30, YELLOW, (4, -1.9))))
        with self.beat(4):
            self.cue("visual odometry", FadeIn(tx("much of it: visual odometry", 36, GREEN, (0, -2.9))))


class S03(F):
    section, heading = 3, "A fisheye and two mirrors"

    def construct(self):
        with self.beat(0):
            m = mirrored((-3.6, .7), 1.25)
            plain = VGroup(*m[:3])
            self.show(plain)
            self.cue("a hundred and fifty-five", FadeIn(tx("$155^\\circ$", 48, YELLOW, (-3.6, -1.9))))
            self.cue("The image isn't rectified", FadeIn(tx("not flattened: the network copes", 32, at=(3, 2.4))))
        with self.beat(1):
            self.cue("two small mirrors", FadeIn(*m[3:]))
            o = np.array([3, -.9, 0])
            cams = [camera((3, 1.5), -PI / 2, .9), camera((.9, .9), -PI / 2 + .75, .8, DIM), camera((5.1, .9), -PI / 2 - .75, .8, DIM)]
            self.cue("as if there were", FadeIn(*cams, cup((3, -.9), 1)), *[Create(DashedLine(c.get_center(), o, color=YELLOW, stroke_width=2)) for c in cams])
            self.cue("That's stereo", FadeIn(tx("two virtual cameras = stereo", 32, GREEN, (3, -1.7))))
        with self.beat(2):
            f = mirrored((-3.6, .7), 1.25, True)
            self.cue("flip the image regions", *[Transform(a, b) for a, b in zip(m[3:], f[3:])], FadeIn(tx("flipped back", 30, YELLOW, (-3.6, 2.95))), t=1.2)
        with self.beat(3):
            self.wipe()
            h = HBars([("ordinary view", 55, RED, "55\\%"), ("fisheye", 90, YELLOW, "90\\%"), ("mirrors, not flipped", 85, DIM, "85\\%"), ("mirrors, flipped", 100, GREEN, "100\\%")], (0, 0), 6, .65, 1.15, 100, 36)
            self.cue("With an ordinary view", *h.grow(0))
            self.cue("With a fisheye", *h.grow(1))
            self.cue("With flipped mirrors", *h.grow(2), *h.grow(3))


class S04(F):
    section, heading = 4, "How did the hand move?"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["camera", "SLAM", "pose of the gripper"], 2.4, 3, 1, .9, [BLUE, YELLOW, GREEN], 34)
            self.show(bs[0], t=.3)
            self.cue("comes from SLAM", FadeIn(bs[1], bs[2], ar))
            self.cue("an inertial sensor", FadeIn(tx("+ inertial sensor: real scale", 30, BLUE, (-3.9, 1.5))))
        rng = np.random.default_rng(8)
        with self.beat(1):
            P = [(-5.5 + .2 * i, 0) for i in range(56)] + [(-5.5, -.12 * i) for i in range(24)] + [(5.6, -.12 * i) for i in range(24)] + [(-2 + .15 * i, -1.4) for i in range(18)] + [(-2 + .15 * i, -2.1) for i in range(18)]
            C = VGroup(*[Dot([x + rng.normal(0, .05), y + rng.normal(0, .05), 0], radius=.035, color=DIM) for x, y in P])
            self.cue("make a map", FadeIn(C, tx("one map", 30, DIM, (4.4, .4))), t=1)
            g1, g2 = camera((-3.4, -2.4), .5, .9, YELLOW), camera((2.9, -2.4), PI - .5, .9, BLUE)
            self.cue("located in this map", FadeIn(g1))
            self.cue("if two hands", FadeIn(g2))
            self.cue("relative to the other", FadeIn(DoubleArrow([-3, -2.6, 0], [2.5, -2.6, 0], buff=0, color=GREEN, stroke_width=4)), FadeIn(eq(r"T_1^{-1}T_2", size=40, color=GREEN, at=(0, -3))))
        with self.beat(2):
            self.wipe()
            for i, (v, l, ph) in enumerate((("6.1 mm", "position", "six millimetres"), ("$3.5^\\circ$", "rotation", "three and a half"), ("10.1 mm", "between the grippers", "ten millimetres"))):
                self.cue(ph, FadeIn(big(v, l, (YELLOW, YELLOW, BLUE)[i], (-4.4 + 4.4 * i, 1.3), 64, 30)))
        with self.beat(3):
            self.cue("Not where the gripper", FadeIn(tx("not: where is the gripper in the caf\\'e?", 36, DIM, (0, -.8))))
            self.cue("Only how it moves", FadeIn(tx("only: how does it move from here?", 42, GREEN, (0, -1.8))))


class S05(F):
    section, heading = 5, "Actions relative to now"

    def construct(self):
        rng = np.random.default_rng(11)
        path = np.array([[.32 * i, .95 * np.sin(.42 * i)] for i in range(9)])
        cx = [-4.8, 0, 4.7]
        off = [np.array([c - 1.3, 1.1]) for c in cx]
        T_ = [tx(s, 34, c, (x, 2.8)) for s, c, x in (("absolute", RED, cx[0]), ("steps", YELLOW, cx[1]), ("relative trajectory", GREEN, cx[2]))]
        with self.beat(0):
            self.show(tx("in which coordinates do we state the actions?", 42, YELLOW, (0, .6)))
        with self.beat(1):
            self.wipe(.3)
            o = np.array([-6.5, -.8, 0])
            pts = path + off[0]
            self.cue("Absolute, in the room", FadeIn(T_[0]), FadeIn(Arrow(o, o + RIGHT * .8, buff=0, color=DIM), Arrow(o, o + UP * .8, buff=0, color=DIM)), *[GrowArrow(Arrow(o, [*q, 0], buff=0, color=RED, stroke_width=2.5, tip_length=.12)) for q in pts[1:]])
            self.cue("no agreed origin", FadeIn(tx("no origin in the caf\\'e", 28, RED, (cx[0], -1.2))))
        with self.beat(2):
            pts = path + off[1]
            self.cue("As steps", FadeIn(T_[1]), *[GrowArrow(Arrow([*a, 0], [*b, 0], buff=0, color=YELLOW, stroke_width=4, tip_length=.12)) for a, b in zip(pts[:-1], pts[1:])])
            self.cue("the errors add up", *[FadeIn(Circle(.07 + .035 * i, color=RED, stroke_width=2).move_to([*q, 0])) for i, q in enumerate(pts)])
            self.cue("about eight", FadeIn(eq(r"2\sqrt{16}=8\ \text{mm}", size=40, color=RED, at=(cx[1], -1.2))))
        with self.beat(3):
            pts = path + off[2]
            self.cue("The whole chunk is relative", FadeIn(T_[2]), *[GrowArrow(Arrow([*pts[0], 0], [*q, 0], buff=0, color=GREEN, stroke_width=2.5, tip_length=.12)) for q in pts[1:]])
            self.cue("all measured from", FadeIn(eq(r"\tilde T_{t_0+i}=T_{t_0}^{-1}T_{t_0+i}", size=38, color=GREEN, at=(cx[2], -1.2))))
        with self.beat(4):
            for x, v, c, ph in zip(cx, ("25\\%", "80\\%", "100\\%"), (RED, YELLOW, GREEN), ("twenty-five percent", "Steps, eighty", "Relative trajectory, a")):
                self.cue(ph, FadeIn(tx(v, 60, c, (x, -2.4))))


class S06(F):
    section, heading = 6, "Time, measured with a clock"

    def construct(self):
        with self.beat(0):
            Y = [2, .9, -.2, -1.3]
            N = ["image", "joint angles", "policy", "arm"]
            x = lambda t: -3.6 + 9.4 * t
            self.show(*[tx(n, 32, at=(-5.4, y)) for n, y in zip(N, Y)], *[Line([x(0), y, 0], [x(1), y, 0], color=FAINT, stroke_width=3) for y in Y], tx("time (not to scale)", 26, DIM, (4.5, 2.7)))
            now = DashedLine([x(.42), 2.5, 0], [x(.42), -1.8, 0], color=INK)
            self.play(Create(now), FadeIn(tx("now", 28, at=(x(.42), 2.75))), run_time=.4)
            im = Dot([x(.2), Y[0], 0], color=BLUE, radius=.13)
            self.cue("delivers the image", FadeIn(im))
            self.cue("a tenth of a second", FadeIn(tx("arm: 0.1 s late", 30, RED, (-4, -2.6))))
            self.cue("a hundred and twenty", FadeIn(tx("gripper: 0.12 s late", 30, RED, (0, -2.6))))
        with self.beat(1):
            j = Dot([x(.42), Y[1], 0], color=YELLOW, radius=.13)
            self.play(FadeIn(j), run_time=.3)
            self.cue("where the arm was", j.animate.move_to([x(.2), Y[1], 0]), Create(DashedLine([x(.2), 2, 0], [x(.2), .9, 0], color=BLUE)), t=1)
            self.cue("a consistent moment", FadeIn(tx("one consistent moment, in the past", 28, GREEN, (3.2, 1.45))))
        with self.beat(2):
            A = VGroup(*[Square(.36, stroke_width=0, fill_color=GREEN, fill_opacity=.85).move_to([x(.2 + .05 * i), Y[2], 0]) for i in range(16)])
            self.cue("delivers sixteen steps", LaggedStart(*[FadeIn(a) for a in A], lag_ratio=.05))
            self.cue("Throw them away", *[FadeIn(cross(a.get_center()[:2], s=.8)) for a in A[:7]])
            B = VGroup(*[a.copy() for a in A[7:]])
            self.cue("send each command earlier", B.animate.move_to([B.get_x() - .47, Y[3], 0]), FadeIn(eq(r"t_{\text{send}}(a_i)=t_{\text{obs}}+i\,\Delta t-\ell_{\text{exec}}", size=42, color=YELLOW, at=(0, -3.3))), t=1)
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(2)
            Q = VGroup(*[Square(.16, stroke_width=0, fill_color=INK if rng.random() < .5 or (r in (0, 9) and c in (0, 9)) else BG, fill_opacity=1).move_to([c * .16, -r * .16, 0]) for r in range(11) for c in range(11)]).move_to([-4, .8, 0])
            self.cue("a clock on a screen", FadeIn(Rectangle(width=2.6, height=2.3, color=DIM).move_to([-4, .8, 0]), Q, tx("screen: the time now", 30, at=(-4, -.8))))
            self.cue("Film it", FadeIn(camera((1.2, .8), PI, 1.6, YELLOW)))
            self.cue("The difference between", FadeIn(tx("time now $-$ filmed time = latency", 40, GREEN, (0, -2.1))))


class S07(F):
    section, heading = 7, "The policy is the known one"

    def construct(self):
        with self.beat(0):
            a, b = box("image", (-5.2, 2.2), 2.4, .85, BLUE, 32), box("own movement,\\\\relative", (-5.2, .9), 2.4, .95, BLUE, 28)
            d, o = box("Diffusion Policy\\\\16 denoising steps", (-.6, 1.5), 3.6, 1.6, PURPLE, 34), box("chunk", (4.4, 1.5), 2.6, 1, GREEN, 36)
            self.cue("Diffusion Policy", FadeIn(d))
            self.cue("It gets the image", FadeIn(a, b, arrow(a, d), arrow(b, d)))
            self.cue("shapes it into a chunk", FadeIn(o, arrow(d, o)))
        with self.beat(1):
            for i in range(5):
                self.play(FadeIn(person((-4 + 2 * i, -1.6), .8, interpolate_color(ManimColor(BLUE), ManimColor(YELLOW), i / 4), arms=((-.5, .1 + .12 * i), (.5, .6 - .12 * i)))), run_time=.25)
            self.cue("An averaging policy", FadeIn(tx("many people, many ways: averaging would fail", 34, RED, (0, -3))))
        with self.beat(2):
            self.wipe()
            g1, g2 = gripper((-2.4, .9), 1.1, .6, .4, BLUE), gripper((2.4, .9), 1.1, .6, -.4, YELLOW)
            self.show(g1, g2)
            self.cue("relative to itself", FadeIn(DoubleArrow([-2, 1.3, 0], [2, 1.3, 0], buff=.2, color=GREEN)), FadeIn(tx("where is the other one?", 32, GREEN, (0, 1.8))))
            h = HBars([("without", 30, RED, "30\\%"), ("with", 70, GREEN, "70\\%")], (0, -1.6), 5.5, .65, 1.1, 100, 36)
            self.cue("thirty percent", *h.grow(0))
            self.cue("in seventy", *h.grow(1))
        with self.beat(3):
            self.wipe()
            self.show(eq(r"\mathcal L=\|\epsilon-\epsilon_\theta(a^k,o,k)\|^2", size=56, at=(0, .8)))
            self.cue("This is a data paper", FadeIn(tx("a data paper: the learning rule stayed as it was", 38, YELLOW, (0, -.8))))


class S08(F):
    section, heading = 8, "Throwing, folding, and a fountain"

    def construct(self):
        with self.beat(0):
            self.show(arm((1.7, -.7, -.5), (-5.6, -2.4), scale=1.2), Line([-6.6, -2.55, 0], [6.4, -2.55, 0], color=DIM))
            bn = VGroup(Line([2.6, -1.3, 0], [2.7, -2.5, 0]), Line([2.7, -2.5, 0], [4.3, -2.5, 0]), Line([4.3, -2.5, 0], [4.4, -1.3, 0])).set_color(GREEN).set_stroke(width=6)
            self.show(bn, t=.3)
            s = np.array([-3.4, .3, 0])
            f = lambda vx, vy, x: [s[0] + vx * x, s[1] + vy * x - 2.2 * x * x, 0]
            T1 = lambda vx, vy: next(t for t in np.linspace(.1, 4, 800) if f(vx, vy, t)[1] < -2.3)
            good = curve([f(3.9, 2.8, t) for t in np.linspace(0, T1(3.9, 2.8), 30)], GREEN, 5)
            bad = curve([f(2.6, 2.4, t) for t in np.linspace(0, T1(2.6, 2.4), 30)], RED, 5)
            self.cue("Grasp an object", Create(good))
            self.cue("With the correction", FadeIn(tx("latency corrected: 87.5\\%", 34, GREEN, (3.4, 2.4))))
            self.cue("Without: fifty-seven", FadeIn(tx("not corrected: 57.5\\%", 34, RED, (3.4, 1.7))), Create(bad))
        with self.beat(1):
            self.wipe()
            S = VGroup(*[Circle(.32, color=BLUE, fill_color=BLUE, fill_opacity=.5).move_to([-4.5 + 1.5 * i, 1.6, 0]) for i in range(7)])
            self.show(S, VGroup(*[Line(S[i].get_right(), S[i + 1].get_left(), color=DIM) for i in range(6)]), tx("washing up: 7 steps in a row", 34, at=(0, 2.7)))
            self.cue("Seventy percent", FadeIn(tx("70\\%", 56, GREEN, (0, .5))))
        with self.beat(2):
            self.wipe()
            rng = np.random.default_rng(3)
            M = Rectangle(width=6, height=4.4, color=FAINT, fill_color=PANEL, fill_opacity=1).move_to([-3.6, -.1, 0])
            self.show(M, tx("illustration", 24, DIM, (-3.6, -2.6)), t=.3)
            D = [Dot([-3.6 + rng.uniform(-2.7, 2.7), -.1 + rng.uniform(-1.9, 1.9), 0], color=BLUE, radius=.08) for _ in range(30)]
            self.cue("in thirty places", LaggedStart(*[FadeIn(d) for d in D], lag_ratio=.05), FadeIn(lines("1,400 demonstrations", "30 places, 3 people", "12 hours", size=34, at=(3, 1.7))), t=1.2)
            self.cue("in front of a café", *[FadeIn(Star(5, outer_radius=.24, color=YELLOW, fill_color=YELLOW, fill_opacity=1).move_to([-3.6 + a, b, 0])) for a, b in ((-1.2, .9), (1.5, -1.1))])
            self.cue("Seventy-two percent", FadeIn(tx("new places: 71.7\\%", 40, GREEN, (3, -.1))))
            self.cue("seventy-five", FadeIn(tx("new cups: 75\\%", 40, GREEN, (3, -.9))))
        with self.beat(3):
            self.cue("zero. The same network", FadeIn(tx("laboratory data only: 0\\%", 40, RED, (3, -1.9))))


class S09(F):
    section, heading = 9, "What the hand can't know"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("movements some arms can't make", "ways that some arms"), ("SLAM fails at white walls", "SLAM fails"), ("felt forces aren't recorded", "feels forces"))):
                self.cue(ph, FadeIn(tx(s, 40, RED, (0, 2.2 - .9 * i))))
        with self.beat(1):
            h = HBars([("space mouse", 1, DIM, "1"), ("UMI", 3, GREEN, "3"), ("bare hand", 6, BLUE, "about 6")], (0, -1.9), 5, .5, .85, 6, 34)
            self.cue("slower than a bare hand", *h.grow(2), *h.grow(1), FadeIn(tx("speed", 28, DIM, (0, -.5))))
            self.cue("three times as fast", *h.grow(0))
        with self.beat(2):
            self.wipe()
            R = [("absolute $\\to$ relative", 25, 100), ("ordinary view $\\to$ fisheye + mirrors", 55, 100), ("latency ignored $\\to$ corrected", 57.5, 87.5), ("grippers unaware $\\to$ aware", 30, 70)]
            self.show(tx("the interface is part of the learning algorithm", 40, YELLOW, (0, 2.7)))
            X = lambda v: .6 + 5.4 * v / 100
            for i, (n, a, b) in enumerate(R):
                y = 1.4 - 1.1 * i
                self.play(FadeIn(tx(n, 32, at=(-3.4, y)), Dot([X(a), y, 0], color=RED), Dot([X(b), y, 0], color=GREEN), Line([X(a), y, 0], [X(b), y, 0], color=DIM, stroke_width=5), tx(f"{a:g}", 26, RED, (X(a), y + .35)), tx(f"{b:g}", 26, GREEN, (X(b), y + .35))), run_time=.5)
                self.wait(1)
