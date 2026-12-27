"""Open X-Embodiment: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/open-x-embodiment.md
Build:   python tools/build_film.py open-x-embodiment -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "open-x-embodiment"
    domain = "embodied-ai"


def rob(at, i, s=.55, c=INK):
    """Robots that look different: joints, proportions."""
    P = [((1.9, -.9, -.9), (1.1, 1, .55)), ((1.4, -1.2, -.6), (.8, .8, .7)), ((2.1, -1.4, -.5), (1.3, .7, .5)), ((1.7, -.6, -1.4), (.9, 1.2, .5))]
    q, L = P[i % 4]
    return arm(q, at, L, c, scale=s)


class S01(F):
    section, heading = 1, "Everyone starts from zero"

    def construct(self):
        with self.beat(0):
            L = [("Freiburg", "drawers", BLUE, "in Freiburg"), ("Berkeley", "pots", YELLOW, "in Berkeley"), ("New York", "doors", GREEN, "in New York")]
            H = VGroup()
            for i, (n, t, c, ph) in enumerate(L):
                x = -4.4 + 4.4 * i
                h = VGroup(*[Square(.24, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([x - .5 + .28 * (k % 5), -.95 + .28 * (k // 5), 0]) for k in range(10)])
                H.add(h)
                self.cue(ph, FadeIn(rob((x - .3, .4), i, .8, c), tx(n + ": " + t, 32, c, (x, 2.7)), h))
            self.cue("starts from zero", FadeIn(tx("each starts from zero", 34, RED, (0, -1.6))))
        with self.beat(1):
            self.cue("shared datasets", FadeIn(tx("with images, shared datasets ended this", 32, at=(0, -2.3))))
        with self.beat(2):
            self.wipe()
            for i, ph in enumerate(("Six joints", "Camera on the left", "on the wrist", "Large or small")):
                self.cue(ph, FadeIn(rob((-4.8 + 3 * i, .6), i, [.8, .7, .9, .5][i], [BLUE, YELLOW, GREEN, PURPLE][i])))
        with self.beat(3):
            self.cue("does it learn anything", FadeIn(tx("if my robot watches yours, does it learn anything?", 38, YELLOW, (0, -.5))))
            self.cue("More than twenty", FadeIn(tx("21 institutions, 60 datasets", 34, at=(0, -1.3))))
            self.cue("Over a million", FadeIn(tx("over 1 million recordings, 22 types of robot", 40, GREEN, (0, -2.2))))


class S02(F):
    section, heading = 2, "The obvious way: do it cleanly"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("calibrate all cameras", "All cameras"), ("one coordinate system", "All movements"), ("one speed, one scale", "All speeds"))):
                self.cue(ph, FadeIn(box(s, (-4.4 + 4.4 * i, 2.1), 4, .9, DIM, 32)))
        with self.beat(1):
            self.cue("hopeless", *[Create(cross((-4.4 + 4.4 * i, 2.1), RED, 2)) for i in range(3)])
        with self.beat(2):
            self.wipe()
            t = [("one camera per dataset, one size", "One camera"), ("7 numbers: shift, rotation, gripper", "seven numbers"), ("normalised per dataset", "normalised for itself")]
            for i, (s, ph) in enumerate(t):
                self.cue(ph, FadeIn(tx(s, 32, GREEN, (0, 2.6 - .55 * i))))
        with self.beat(3):
            a, b = rob((-4, -1.6), 0, 1, BLUE), rob((3, -1.6), 2, 1, YELLOW)
            self.cue("The coordinate systems aren't", FadeIn(a, b, tx("$(0.5,\\,0,\\,0,\\dots)$", 36, at=(-.2, .3))))
            self.cue("plus x means forward", GrowArrow(Arrow([-2.6, -.4, 0], [-.7, -.4, 0], buff=0, color=BLUE, stroke_width=8)), FadeIn(tx("$+x$: forward", 28, BLUE, (-1.6, -.85))))
            self.cue("to the left", GrowArrow(Arrow([2.4, -.8, 0], [.8, -1.6, 0], buff=0, color=YELLOW, stroke_width=8)), FadeIn(tx("$+x$: left", 28, YELLOW, (1.2, -2))))
            self.cue("the network isn't told", FadeIn(tx("and the network isn't told", 38, RED, (0, -2.9))))


class S03(F):
    section, heading = 3, "Why that can work at all"

    def construct(self):
        with self.beat(0):
            self.show(tx("why doesn't it average out into nonsense?", 38, YELLOW, (0, 2.7)))
        tr = box("mug, handle, next to", (0, .9), 4.6, 1.4, PURPLE, 36)
        with self.beat(1):
            ph1 = photo((-5, 1.6), 2.4, 1.5, [rob((-.4, -.5), 1, .45, YELLOW)], YELLOW)
            ph2 = photo((-5, -.4), 2.4, 1.5, [rob((-.4, -.5), 2, .45, BLUE)], BLUE)
            self.cue("A black WidowX", FadeIn(ph1))
            self.cue("A grey Google robot", FadeIn(ph2))
            self.cue("a policy per robot", FadeIn(tr), *[GrowArrow(Arrow([-3.7, y, 0], [-2.4, .9, 0], buff=0, color=DIM)) for y in (1.6, -.4)])
            X = [(5, 2.1 - .8 * i) for i in range(4)]
            self.play(*[FadeIn(box(s, p, 2.2, .62, c, 26), Arrow([2.4, .9, 0], [3.85, p[1], 0], buff=0, color=c, stroke_width=4)) for p, s, c in zip(X, ("$+x$: left", "$+x$: forward", "robot 3", "robot 4"), (YELLOW, BLUE, GREEN, DIM))], run_time=.8)
        with self.beat(2):
            self.cue("the same everywhere", FadeIn(tx("shared: what it is, where to grasp it", 32, PURPLE, (0, -.2))))
        with self.beat(3):
            self.cue("A completely new robot", FadeIn(box("a new robot: no exit", (3.4, -1.9), 4.2, .9, RED, 34)))
            self.cue("it didn't test it", FadeIn(tx("the paper says so, and didn't test it", 32, DIM, (3.4, -2.75))))
            self.play(FadeIn(tx("dataset $k$ is never given, only visible in $o$", 30, at=(-3.6, -2.2))), run_time=.6)


class S04(F):
    section, heading = 4, "The policy: known from two videos"

    def construct(self):
        with self.beat(0):
            self.cue("R T one, small", FadeIn(box("RT-1-X: 35 million", (-3, 2), 5, 1, YELLOW, 36)))
            self.cue("R T two, the", FadeIn(box("RT-2-X: 55 billion", (3, 2), 5, 1, PURPLE, 36)))
        with self.beat(1):
            self.cue("two hundred and fifty-six bins", FadeIn(tokens(7, (-.4, .5), BLUE, .7, .12), tokens(1, (3, .5), RED, .7, .12), tx("7 for the movement, 1 for ``finished'', 256 bins each", 30, at=(0, -.2))))
            self.cue("plain imitation", FadeIn(tx("cross-entropy, imitation, $\\log\\pi$ available", 32, GREEN, (0, -.85))))
        with self.beat(2):
            C = [BLUE, YELLOW, GREEN, PURPLE, RED, INK, DIM, "#a16207", "#d6b08c"]
            g = VGroup(*[Rectangle(width=.75, height=.6, stroke_width=0, fill_color=c, fill_opacity=.85) for c in C]).arrange(RIGHT, buff=.08).move_to([0, -1.7, 0])
            self.cue("nine kinds of arm", LaggedStart(*[FadeIn(q) for q in g], lag_ratio=.12), t=1)
            self.play(FadeIn(tx("trained on 9 kinds of arm, not on 22", 32, YELLOW, (0, -2.3))), run_time=.5)
        with self.beat(3):
            self.cue("a clean experiment", FadeIn(tx("same network, with foreign data and without", 34, GREEN, (0, -3.05))))


class S05(F):
    section, heading = 5, "Small laboratories win"

    def construct(self):
        r = [(1, 1.6), (1, 1.7), (1, 1.45), (1, 1.9), (1, .8)]
        with self.beat(0):
            self.show(tx("five laboratories, little data each", 36, at=(0, 2.7)), Line([-6, -1.3, 0], [6, -1.3, 0], color=DIM))
            A = [Rectangle(width=.7, height=1.3 * a, stroke_width=0, fill_color=DIM, fill_opacity=.9).move_to([-4.8 + 2.4 * i - .4, -1.3, 0], aligned_edge=DOWN) for i, (a, b) in enumerate(r)]
            B = [Rectangle(width=.7, height=1.3 * b, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-4.8 + 2.4 * i + .4, -1.3, 0], aligned_edge=DOWN) for i, (a, b) in enumerate(r)]
            self.cue("its own method", *[GrowFromEdge(a, DOWN) for a in A], *[FadeIn(tx(f"lab {i + 1}", 28, at=(-4.8 + 2.4 * i, -1.65))) for i in range(5)])
        with self.beat(1):
            self.cue("In four of five", LaggedStart(*[GrowFromEdge(b, DOWN) for b in B], lag_ratio=.15), t=1.1)
            self.add(tx("own method", 28, DIM, (-3.6, 2.05)), tx("RT-1-X", 28, YELLOW, (3.6, 2.05)), tx("(sketch: which lab is which, see Fig. 4)", 24, DIM, (0, -2.05)))
            self.cue("fifty percent better", FadeIn(tx("on average 50\\% better", 42, GREEN, (0, -2.6))))
        with self.beat(2):
            self.cue("does it better", *[Indicate(b, color=YELLOW, scale_factor=1.05) for b in B[:4]])
        with self.beat(3):
            self.cue("what you share", FadeIn(tx("little data: what you share outweighs what's special", 34, at=(0, -3.3))))


class S06(F):
    section, heading = 6, "Large laboratories need large networks"

    def construct(self):
        t = table([("", "local data only", "RT-1-X (35M)", "RT-2-X (55B)"), ("Google's own tasks", "92", ("73", RED), ("91", GREEN)), ("the other dataset", "40", "--", ("50", GREEN))], (0, 1.9), (4, 2.9, 2.9, 2.9), .7, 32)
        with self.beat(0):
            self.cue("Two datasets", FadeIn(t[0], t[1][0], t[1][1]))
            self.cue("Seventy-three instead", FadeIn(t[1][2]))
        def glass(x, w, h, lvl, c):
            return VGroup(Rectangle(width=w - .1, height=lvl, stroke_width=0, fill_color=c, fill_opacity=.7).move_to([x, -2.55, 0], aligned_edge=DOWN), VMobject(color=INK, stroke_width=5).set_points_as_corners([[x - w / 2, -2.55 + h, 0], [x - w / 2, -2.6, 0], [x + w / 2, -2.6, 0], [x + w / 2, -2.55 + h, 0]]))
        with self.beat(1):
            g = glass(-3.2, 1.2, 1.8, 1.78, YELLOW)
            self.cue("The small network is full", FadeIn(g, tx("35 million", 30, YELLOW, (-3.2, -3))))
            self.cue("underfitting", *[FadeIn(Dot([-3.2 + s * (.75 + .12 * k), -.8 - .35 * k, 0], .09, color=YELLOW)) for s in (-1, 1) for k in range(4)], FadeIn(tx("underfitting", 34, RED, (-5.3, -1.4))))
        with self.beat(2):
            self.cue("And the large one", FadeIn(glass(2.8, 4.4, 1.8, 1, PURPLE), tx("55 billion", 30, PURPLE, (2.8, -3))))
            self.cue("ninety-one percent", FadeIn(t[1][3]))
            self.cue("fifty against forty", FadeIn(t[2]))
        with self.beat(3):
            self.cue("Capacity and data", FadeIn(tx("capacity and data have to grow together", 38, GREEN, (0, .2))))


class S07(F):
    section, heading = 7, "Skills that wander over"

    def construct(self):
        with self.beat(0):
            a, b = rob((-5.4, .9), 1, .8, YELLOW), rob((4.6, .9), 2, 1, BLUE)
            self.show(a, b, tx("WidowX, Berkeley", 28, YELLOW, (-4.8, .5)), tx("Google robot", 28, BLUE, (5, .5)))
            self.cue("Put the apple", FadeIn(tx("``Put the apple between the can and the orange''", 32, at=(0, 2.9))), Create(DashedLine([-3.4, 1.7, 0], [3.4, 1.7, 0], color=GREEN)))
        h = HBars([("without foreign data", 27.3, DIM, "27.3\\%"), ("with it, but no WidowX", 42.8, BLUE, "42.8\\%"), ("with everything", 75.8, GREEN, "75.8\\%")], (0, -.9), 6, .5, .75, 75.8, 32)
        with self.beat(1):
            self.cue("twenty-seven percent", *h.grow(0))
            self.cue("seventy-six", *h.grow(2))
        with self.beat(2):
            self.cue("drops to forty-three", *h.grow(1))
        with self.beat(3):
            self.cue("about two thirds", FadeIn(eq(r"\frac{75.8-42.8}{75.8-27.3}=\frac{33.0}{48.5}\approx0.68", size=44, color=YELLOW, at=(0, -2.7))))


class S08(F):
    section, heading = 8, "Reading the table of ablations"

    def construct(self):
        h = HBars([("5B, one image", 14.5, DIM, "14.5"), ("5B, image history", 44.4, BLUE, "44.4"), ("5B, no web pretraining", .3, RED, "0"), ("55B, history, web", 75.8, GREEN, "75.8")], (0, 1.4), 6, .5, .8, 75.8, 32)
        with self.beat(0):
            self.cue("A short history", *h.grow(0), *h.grow(1))
            self.cue("without it, zero", *h.grow(2))
        with self.beat(1):
            self.play(*h.grow(3))
            self.cue("The robots teach", FadeIn(tx("robots teach each other movements", 34, GREEN, (0, -1))))
            self.cue("The web teaches", FadeIn(tx("the web teaches them the words", 34, BLUE, (0, -1.6))))
        with self.beat(2):
            self.cue("hardly any difference", FadeIn(tx("mixing web data in, or first web then robots: hardly any difference here", 32, at=(0, -2.4))))
            self.cue("ask about the setting", FadeIn(tx("somebody tells you a general law? ask about the setting", 32, YELLOW, (0, -3.05))))


class S09(F):
    section, heading = 9, "What it became"

    def construct(self):
        with self.beat(0):
            r = box("Open X-Embodiment", (0, 2.2), 5, 1, YELLOW, 38)
            self.show(r)
            for x, s, ph in ((-4, "Octo", "Octo, OpenVLA"), (0, "OpenVLA", "OpenVLA"), (4, "$\\pi_0$", "pi zero")):
                b = box(s, (x, .4), 2.6, .9, BLUE, 38)
                self.cue(ph, FadeIn(b), GrowArrow(arrow(r, b)))
            self.cue("the mixture is uneven", FadeIn(tx("uneven, often without language, some almost worthless", 32, RED, (0, -.6))))
        with self.beat(1):
            self.cue("When does transfer help", FadeIn(tx("when does transfer help, and when does it hurt?", 38, YELLOW, (0, -1.6))))
            self.cue("they have no rule", FadeIn(tx("no rule yet", 34, DIM, (0, -2.3))))
        with self.beat(2):
            self.cue("anybody can download", FadeIn(tx("next: models that anybody can download and adapt", 34, GREEN, (0, -3.1))))
