"""Habitat: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/navigation-and-simulators/habitat.md
Build:   python tools/build_film.py habitat -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "habitat"
    domain = "embodied-ai"


def plan(at, s=1.0):
    """A small flat from above, with a wall between start and goal."""
    return VGroup(Rectangle(width=5, height=3.2, color=DIM, stroke_width=5), Line([.2, 1.6, 0], [.2, -.7, 0], color=DIM, stroke_width=5), Line([-1.3, -1.6, 0], [-1.3, -.2, 0], color=DIM, stroke_width=5)).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "An old argument"

    def construct(self):
        with self.beat(0):
            self.cue("There are two schools", FadeIn(tx("two schools", 40, YELLOW, (0, 2.7))))
        with self.beat(1):
            rng = np.random.default_rng(2)
            f = plan((-3.8, .7), .85)
            edge = np.array([[x, y] for x in np.linspace(-2.1, 2.1, 24) for y in (-1.36, 1.36)] + [[x, y] for y in np.linspace(-1.3, 1.3, 14) for x in (-2.12, 2.12)] + [[.17, y] for y in np.linspace(-.5, 1.3, 9)])
            P = VGroup(*[Dot([-3.8 + x + rng.normal(0, .035), .7 + y + rng.normal(0, .035), 0], .045, color=BLUE) for x, y in edge])
            self.cue("Track points", LaggedStart(*[FadeIn(p) for p in P], lag_ratio=.02), t=1.6)
            self.cue("enter the walls", FadeIn(f), t=.6)
            self.cue("That's SLAM", FadeIn(tx("SLAM: 40 years of geometry", 32, BLUE, (-3.8, -1.05))))
        with self.beat(2):
            b = box("network", (3.8, .7), 2.4, 1.6, PURPLE, 36)
            self.cue("A network sees", FadeIn(b, camera((1.4, .7))), GrowArrow(Arrow([1.8, .7, 0], [2.55, .7, 0], buff=0, color=DIM)), GrowArrow(Arrow([5.05, .7, 0], [5.8, .7, 0], buff=0, color=DIM)), FadeIn(tx("``left''", 32, GREEN, (6.2, 1.15))))
            self.cue("It's learned it", FadeIn(tx("learned by trying", 32, PURPLE, (3.8, -1.05))))
        with self.beat(3):
            self.cue("geometry won", FadeIn(tx("so far: geometry won, clearly", 32, at=(0, -1.8))))
            r = Rectangle(width=9, height=.4, color=DIM, stroke_width=3).move_to([0, -2.5, 0])
            self.cue("five million steps", FadeIn(r), GrowFromEdge(Rectangle(width=.6, height=.36, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-4.5, -2.5, 0], aligned_edge=LEFT), LEFT), FadeIn(tx("5 million steps, of 75", 28, RED, (-2.2, -2.95))))
        with self.beat(4):
            self.cue("somebody else's rendering", FadeIn(tx("an idea against somebody else's rendering speed", 34, YELLOW, (0, -3.5))))


class S02(F):
    section, heading = 2, "A building made of photos"

    def construct(self):
        with self.beat(0):
            r = VGroup(Polygon([-6, 2.4, 0], [-4.4, 1.7, 0], [-4.4, -.2, 0], [-6, -1, 0], color=BLUE, fill_color="#26313d", fill_opacity=1, stroke_width=3), Polygon([-4.4, 1.7, 0], [-1.8, 1.7, 0], [-1.8, -.2, 0], [-4.4, -.2, 0], color=BLUE, fill_color="#2f3b47", fill_opacity=1, stroke_width=3), Polygon([-4.4, -.2, 0], [-1.8, -.2, 0], [-.2, -1, 0], [-6, -1, 0], color=BLUE, fill_color="#3a2f25", fill_opacity=1, stroke_width=3), Rectangle(width=.7, height=1.3, color=INK, stroke_width=2, fill_color="#55606d", fill_opacity=1).move_to([-3.6, .5, 0]), Rectangle(width=.7, height=.5, color=YELLOW, stroke_width=2, fill_color=YELLOW, fill_opacity=.3).move_to([-2.4, 1, 0]))
            self.cue("Somebody walked through", FadeIn(r, camera((-3.2, -1.6), PI / 2)))
            self.cue("Matterport and Gibson", FadeIn(tx("Matterport, Gibson: scans of real buildings", 30, BLUE, (-3, 2.75))))
        with self.beat(1):
            self.cue("The fridge is a picture", FadeIn(tx("a picture of a fridge", 32, RED, (3.4, 1.6))), Create(cross((-3.6, .5), RED, 1.6)))
        with self.beat(2):
            self.cue("nothing has to be simulated", FadeIn(tx("nothing moves: a step only draws a picture", 32, GREEN, (3.2, .7))))
            d = VGroup(Arc(.9, PI, -PI, color=DIM, stroke_width=8), Line([0, 0, 0], [-.75, .15, 0], color=GREEN, stroke_width=7)).move_to([3.2, -.6, 0])
            self.show(d, t=.3)
            self.cue("breathtaking speed", Rotate(d[1], -PI * .85, about_point=d[1].get_start()), t=1)
        with self.beat(3):
            self.cue("things that react", FadeIn(box("AI2-THOR: things that react", (-3.3, -2.6), 5.8, .9, YELLOW, 32)))
            self.cue("things that are real", FadeIn(box("Habitat: real, and fast", (3.3, -2.6), 5.8, .9, BLUE, 32)))


class S03(F):
    section, heading = 3, "The arithmetic of patience"

    def construct(self):
        with self.beat(0):
            h = HBars([("one process", 4093, BLUE, "4,093 images/s"), ("five processes", 10592, GREEN, "10,592 images/s")], (0, 2.2), 5, .5, .75, 10592, 32)
            self.cue("about four thousand", *h.grow(0))
            self.cue("more than ten thousand", *h.grow(1))
        with self.beat(1):
            D = VGroup(*[Square(.62, color=DIM, stroke_width=3) for _ in range(9)]).arrange(RIGHT, buff=.1).move_to([-2.6, .4, 0])
            self.cue("You want seventy-five million", FadeIn(tx("75 million steps", 34, YELLOW, (3.6, .4)), D))
            self.cue("eight and a half days", LaggedStart(*[Create(cross(q.get_center()[:2], RED, .7)) for q in D[:8]], Create(Line(D[8].get_corner(DL), D[8].get_center(), color=RED, stroke_width=6)), lag_ratio=.15), FadeIn(eq(r"\frac{75\cdot10^6}{100/\mathrm s}\approx8.7\ \text{days}", size=40, color=RED, at=(-3.4, -.75))), t=1.2)
            self.cue("two hours", FadeIn(eq(r"\frac{75\cdot10^6}{10^4/\mathrm s}\approx2.1\ \mathrm h", size=40, color=GREEN, at=(3.4, -.75))))
        with self.beat(2):
            self.cue("one of them may be stupid", FadeIn(tx("ten ideas a day, and one of them may be stupid", 34, GREEN, (0, -1.8))))
        with self.beat(3):
            r = Rectangle(width=10, height=.45, stroke_width=0, fill_color=PURPLE, fill_opacity=.85).move_to([0, -2.6, 0])
            self.cue("four hundred and seventy-five", FadeIn(r, tx("whole training of a depth agent: 475 GPU hours", 28, BG, (0, -2.6))))
            self.cue("the network is the slow one", FadeIn(Rectangle(width=.05, height=.6, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-5, -2.6, 0]), tx("once the drawing is fast, the network is the slow one", 30, YELLOW, (0, -3.2))))


class S04(F):
    section, heading = 4, "A task that you can state in one line"

    def construct(self):
        f = plan((-3.4, .8), 1.15)
        s, g = np.array([-5.6, 1.6, 0]), np.array([-1.3, 1.9, 0])
        with self.beat(0):
            self.cue("Go to the point", FadeIn(tx("``5 m ahead and 3 to the left''", 36, YELLOW, (2.9, 2.6))))
            self.cue("The agent starts", FadeIn(f, Dot(s, .16, color=BLUE), Dot(g, .16, color=GREEN)))
            self.cue("a perfect compass", GrowArrow(Arrow(s, g, buff=.2, color=YELLOW, stroke_width=6)))
        B = []
        with self.beat(1):
            for i, (t_, ph) in enumerate((("forward 25 cm", "Forward by"), ("left $10^\\circ$", "Ten degrees left"), ("right $10^\\circ$", "ten degrees right"), ("stop", "And stop"))):
                B.append(box(t_, (1.6 + 2.8 * (i % 2), 1.5 - 1 * (i // 2)), 2.6, .8, INK, 28))
                self.cue(ph, FadeIn(B[-1]), t=.4)
        with self.beat(2):
            self.cue("Stop is the hardest", B[3][0].animate.set_stroke(RED, 7), FadeIn(tx("within 20 cm, and say it yourself", 30, RED, (3, -.4))))
        with self.beat(3):
            p = curve([(-5.6, 1.5), (-5.2, .8), (-4.2, .4), (-3.3, -.4), (-2.6, -.4), (-1.8, .6), (-1.35, 1.7)], GREEN, 6)
            self.cue("there's a wall", Create(p), t=1.4)
            self.cue("The compass says where", FadeIn(tx("the compass says where, it doesn't say how", 38, YELLOW, (0, -2.4))))


class S05(F):
    section, heading = 5, "A score that can't be fooled"

    def construct(self):
        with self.beat(0):
            self.cue("The share of successes", FadeIn(tx("success alone: search the whole building", 32, RED, (-3.4, 2.7))))
            self.cue("The length of the path", FadeIn(tx("path alone: stop immediately", 32, RED, (3.6, 2.7))))
        with self.beat(1):
            self.cue("So multiply", FadeIn(eq(r"\text{SPL}=\frac1N\sum_{i=1}^{N}S_i\,\frac{\ell_i}{\max(p_i,\ell_i)}", size=46, at=(0, 1.7))))
            self.cue("success weighted by path", FadeIn(tx("success weighted by path length", 28, DIM, (0, .55))))
        with self.beat(2):
            u = .3
            for i, (L, v, c, ph, ph2) in enumerate(((12.5, "0.8", GREEN, "You needed twelve", "zero point eight"), (20, "0.5", YELLOW, "You needed twenty", "zero point five"), (9, "0", RED, "You needed ten", "too early"))):
                y = -.2 - .6 * i
                self.cue(ph, Create(Line([-5, y, 0], [-5 + L * u, y, 0], color=c, stroke_width=12)), FadeIn(tx(("10 of 12.5 m", "10 of 20 m", "1 m too early")[i], 28, c, (2.8, y))))
                self.cue(ph2, FadeIn(tx(v, 38, c, (5, y))))
            self.add(DashedLine([-5 + 10 * u, .1, 0], [-5 + 10 * u, -1.7, 0], color=INK))
        with self.beat(3):
            self.cue("Always arrived, with twice", FadeIn(tx("always arrived, twice the path: 0.5", 32, at=(-3.4, -2.4))))
            self.cue("Or arrived perfectly", FadeIn(tx("perfect every other time: 0.5", 32, at=(3.6, -2.4))))
            self.cue("look at both numbers", FadeIn(tx("so look at both: success and SPL", 34, YELLOW, (0, -3.15))))


class S06(F):
    section, heading = 6, "The policy and its reward"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["image", "3 convolutions", "GRU memory", "4 actions"], 2.3, 2.5, .9, .6, [BLUE, PURPLE, PURPLE, YELLOW], 30)
            self.cue("A small network with three", FadeIn(bs[0], bs[1], ar[0]))
            self.cue("a G R U", FadeIn(bs[2], ar[1]))
            self.cue("four probabilities", FadeIn(bs[3], ar[2]))
        with self.beat(1):
            self.cue("Ten points at the end", FadeIn(eq(r"r_t=10\cdot\mathbf 1[\text{arrived}]", size=44, color=GREEN, at=(-3.4, 1))))
            self.cue("as you've come closer", FadeIn(eq(r"+\ (d_{t-1}-d_t)", size=44, at=(1, 1))))
            self.cue("a hundredth of a point", FadeIn(eq(r"-\ 0.01", size=44, color=RED, at=(3.6, 1))))
        with self.beat(2):
            T_ = [eq(s, size=44, at=(-4.4 + 1.95 * i, -.5)) for i, s in enumerate(("(10-9)", "+(9-8)", "+(8-7)", "+(7-6)", r"+\cdots"))]
            self.cue("Ten minus nine", FadeIn(*T_))
            self.cue("cancels out", *[Create(Line([-3.95 + 1.95 * i, -.75, 0], [-3.55 + 1.95 * i, -.25, 0], color=RED, stroke_width=5)) for i in range(4)], *[Create(Line([-3.0 + 1.95 * i, -.75, 0], [-2.6 + 1.95 * i, -.25, 0], color=RED, stroke_width=5)) for i in range(3)])
            self.cue("the start minus the end", FadeIn(eq(r"\sum_t(d_{t-1}-d_t)=d_0-d_T", size=48, color=YELLOW, at=(0, -1.6))))
            self.cue("potential-based shaping", FadeIn(tx("potential-based shaping: it points the way, without moving the goal", 34, GREEN, (0, -2.8))))


class S07(F):
    section, heading = 7, "Who wins?"

    def construct(self):
        with self.beat(0):
            self.cue("nobody's ever seen", FadeIn(tx("75 million steps, unseen buildings", 34, YELLOW, (0, 2.75))))
        h = HBars([("map (SLAM)", .51, BLUE, "0.51"), ("colour camera", .46, DIM, "0.46"), ("depth camera", .79, GREEN, "0.79"), ("colour + depth", .70, YELLOW, "0.70"), ("blind", .42, RED, "0.42")], (3.4, .7), 3.2, .42, .68, .79, 28)
        with self.beat(1):
            for i, ph in enumerate(("zero point five one", "zero point four six", "zero point seven nine")):
                self.cue(ph, *h.grow(i))
        with self.beat(2):
            pl = Plot((0, 76), (0, .9), 5, 3, (-3.7, .6), xt=(5, 10, 75), x="million steps (curve: sketch)", y="SPL")
            self.cue("And now the curve", FadeIn(pl, pl.hline(.51, BLUE)), Create(pl.fn(lambda x: .79 * (1 - np.exp(-(x / 10) ** .72 * 1.04)), GREEN, 6, .01)), t=1.4)
            self.cue("At ten million", FadeIn(pl.dot(10, .51, YELLOW, .12)))
            self.cue("At five million", FadeIn(pl.vline(5, RED)))
            self.cue("the same curve", FadeIn(tx("both were right, at different points of one curve", 32, YELLOW, (0, -2.2))))
        with self.beat(3):
            self.cue("Colour and depth together", *h.grow(3))
            self.cue("a blind agent", *h.grow(4))
            self.cue("suspicious", FadeIn(tx("the blind one feels its way: be suspicious of the colour camera's 0.46", 32, RED, (0, -2.9))))


class S08(F):
    section, heading = 8, "Read the small print"

    def construct(self):
        L = [("movement: perfect", "wheel slip", "The movement is perfect"), ("compass: perfect", "drift", "The compass is perfect"), ("depth: perfect", "glass, noise", "The depth camera"), ("slides along walls", "gets stuck", None)]
        def row(i):
            y = 2.4 - .75 * i
            return FadeIn(tick((-6, y), GREEN, .8), tx(L[i][0], 32).move_to([-5.5, y, 0], aligned_edge=LEFT), tx("real: " + L[i][1], 32, RED).move_to([.2, y, 0], aligned_edge=LEFT))
        with self.beat(0):
            for i in range(3):
                self.cue(L[i][2], row(i))
        with self.beat(1):
            self.cue("zero point one three", FadeIn(tx("with noisy depth: learner $-0.13$", 32, YELLOW, (-3.2, -1))))
            self.cue("zero point zero two", FadeIn(tx("map builder $-0.02$", 32, BLUE, (3.2, -1))))
        with self.beat(2):
            self.cue("would be too much", FadeIn(tx("``learning beats SLAM'': too much", 32, RED, (0, -1.8))))
            self.cue("This learner", FadeIn(tx("this learner, this much experience, perfect sensors, this SLAM pipeline", 32, GREEN, (0, -2.4))))
        with self.beat(3):
            self.cue("it slides along it", row(3))
            self.cue("It gets stuck", FadeIn(tx("a real robot gets stuck", 32, YELLOW, (0, -3.2))))


class S09(F):
    section, heading = 9, "What speed changes"

    def construct(self):
        with self.beat(0):
            self.cue("Not the zero point seven", FadeIn(tx("not the 0.79", 36, DIM, (0, 2.6))))
        with self.beat(1):
            self.cue("a scientific variable", FadeIn(tx("the speed of a tool is a scientific variable", 40, YELLOW, (0, 1.9))))
        with self.beat(2):
            ax = Line([-6, -2, 0], [6, -2, 0], color=DIM, stroke_width=4)
            f = lambda k: poly([[-6 + x, -2 + 2.6 * (1 - np.exp(-(x * k) ** .5)), 0] for x in np.linspace(0, 12, 200)], GREEN, 6)
            c = f(.12)
            m = Dot([5, -2, 0], .14, color=RED)
            t = tx("75 million", 30, RED, (5, -2.45))
            self.cue("still rising", FadeIn(ax, m, t), Create(c), t=1.2)
            self.cue("At two and a half billion", Transform(c, f(3.6)), m.animate.move_to([-5.67, -2, 0]), t.animate.move_to([-5.3, -2.45, 0]), FadeIn(tx("2.5 billion", 30, YELLOW, (5.2, -2.45))), t=2)
            self.cue("You need sixty-four", FadeIn(tx("64 machines, kept in step", 34, BLUE, (0, -3.1))))
