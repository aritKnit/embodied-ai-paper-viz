"""GR00T N1: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/gr00t-n1.md
Build:   python tools/build_film.py gr00t-n1 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "gr00t-n1"
    domain = "embodied-ai"


def humanoid(at, s=1.0, c=INK):
    g = person((0, 0), 1.2 * s, c, ((-.55, .25), (.6, .35)))
    return g.move_to([*at, 0])


def velocity(x, t):
    return (np.tanh(t * x / (1 - t) ** 2) - x) / (1 - t)


def euler(x, n):
    out = [x]
    for k in range(n):
        x = x + velocity(x, k / n) / n
        out.append(x)
    return out


class S01(F):
    section, heading = 1, "Eighty-eight hours"

    def construct(self):
        with self.beat(0):
            self.show(humanoid((-3.5, 1), 1.4), tx("humanoid", 28, DIM, (-3.5, -.95)))
            self.cue("a person puts on", FadeIn(person((3, 1), 1.6, BLUE, ((-.55, .25), (.6, .35))), *[Dot([3 + a, 1 + b, 0], .07, color=YELLOW) for a, b in ((-.9, .5), (.95, .6), (0, .95), (-.35, -1), (.35, -1))]), GrowArrow(Arrow([1.4, 1, 0], [-2, 1, 0], buff=0, color=DIM)))
            self.cue("eighty-eight hours", FadeIn(big("88 hours", "", YELLOW, (0, -1.7), 80)))
        with self.beat(1):
            self.wipe()
            h = HBars([("this humanoid", 1, YELLOW, "88 h"), ("$\\pi_0$", 3.05, GREEN, "10,000 h"), ("a language model", 6, BLUE, "thousands of years")], (0, 1.4), 5.5, .55, .9, 6, 32)
            self.cue("A language model reads", *h.grow(2))
            self.cue("Pi zero had", *h.grow(1))
            self.cue("Eighty-eight is nothing", *h.grow(0))
            self.show(tx("(sketch, log scale)", 24, DIM, (0, -.15)), t=.3)
        with self.beat(2):
            x = -5
            for w, c, s, ph in ((2.2, RED, "charging", "minus charging"), (2.2, RED, "repairs", "minus repairs"), (3.4, RED, "people sleep", "minus people"), (2.2, GREEN, "left over", "want to sleep")):
                b = Rectangle(width=w, height=.7, color=BG, stroke_width=3, fill_color=c, fill_opacity=.75).move_to([x, -1.1, 0], aligned_edge=LEFT)
                x += w
                self.cue(ph, FadeIn(b, tx(s, 26, BG).move_to(b)), t=.4)
        with self.beat(3):
            self.cue("where do I get experience", FadeIn(tx("where do I get experience, if my robot can't collect it?", 36, YELLOW, (0, -2.4))))


class S02(F):
    section, heading = 2, "The pyramid"

    def construct(self):
        def layer(y0, y1, c, s, sub):
            f = lambda y: 3.4 * (2.9 - y) / 4.2
            p = Polygon([-f(y0), y0, 0], [f(y0), y0, 0], [f(y1), y1, 0], [-f(y1), y1, 0], color=BG, stroke_width=4, fill_color=c, fill_opacity=.8).shift(LEFT * 2.6)
            return p, tx(s, 30, c, (3.6, (y0 + y1) / 2 + .2)), tx(sub, 26, DIM, (3.6, (y0 + y1) / 2 - .28))
        with self.beat(0):
            p, a, b = layer(-1.3, .1, BLUE, "videos of people", "2,517 h, no robot actions")
            self.cue("the widest layer", FadeIn(p, a))
            self.cue("Two and a half thousand", FadeIn(b))
        with self.beat(1):
            p, a, b = layer(.1, 1.4, PURPLE, "simulated and generated", "1,743 h + 827 h, not quite real")
            self.cue("In the middle", FadeIn(p, a, b))
        with self.beat(2):
            p, a, b = layer(1.4, 2.9, GREEN, "real robots", "3,289 h, of which 88 h humanoid")
            self.cue("At the top", FadeIn(p, a, b))
        with self.beat(3):
            self.cue("there's less of it", GrowArrow(Arrow([-6.4, -1.3, 0], [-6.4, 2.6, 0], buff=0, color=YELLOW)), FadeIn(tx("closer", 28, YELLOW, (-5.6, 2.6))))
            self.cue("goes into the same training", FadeIn(tx("all into the same training: so every layer needs an action", 34, at=(0, -2.1))))
            self.cue("the videos don't have any", FadeIn(tx("and the videos don't have any", 34, RED, (0, -2.8))))


def frame(at, x, c=INK):
    return photo(at, 2.2, 1.5, [cup((.5, -.25), .7), gripper((x, .25), .6)], c)


class S03(F):
    section, heading = 3, "Inventing actions for videos"

    def construct(self):
        with self.beat(0):
            a, b = frame((-5.2, 1.5), -.6), frame((-5.2, -.6), .5)
            self.show(a, b, tx("now", 26, DIM, (-5.2, 2.5)), tx("a moment later", 26, DIM, (-5.2, -1.6)))
            self.cue("something changed", FadeIn(tx("the change is the action", 32, YELLOW, (0, 2.6))))
        with self.beat(1):
            E = Polygon([-3.6, 1.8, 0], [-1.6, .9, 0], [-1.6, .1, 0], [-3.6, -.8, 0], color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1)
            self.cue("a network with a bottleneck", FadeIn(E, tx("encoder", 28, BLUE, (-2.6, .5))))
            bk = VGroup(*[Square(.34, stroke_width=0, fill_color=YELLOW if i == 6 else DIM, fill_opacity=1 if i == 6 else .35).move_to([-.6 + .4 * (i % 4), .9 - .4 * (i // 4), 0]) for i in range(12)])
            self.cue("a small code", FadeIn(bk, tx("code 17", 28, YELLOW, (0, -.4))))
            D = Polygon([1.6, .9, 0], [3.6, 1.8, 0], [3.6, -.8, 0], [1.6, .1, 0], color=GREEN, stroke_width=4, fill_color=PANEL, fill_opacity=1)
            self.cue("A second network", FadeIn(D, tx("decoder", 28, GREEN, (2.6, .5)), tx("+ first image", 24, DIM, (2.6, -1))))
            self.cue("must draw the second image", FadeIn(frame((5.2, .5), .5, GREEN)))
        with self.beat(2):
            self.cue("the hand moves to the right", FadeIn(tx("no room for the wallpaper: only ``the hand moves right''", 32, at=(0, -1.95))))
            self.cue("a latent action", FadeIn(tx("latent action", 34, YELLOW, (0, -2.5))))
        with self.beat(3):
            self.cue("simply another robot", FadeIn(tx("``human'' = one more robot, with its own action format", 34, GREEN, (0, -3.15))))


class S04(F):
    section, heading = 4, "Dreamed demonstrations"

    def construct(self):
        with self.beat(0):
            f = photo((-5.2, 1.4), 2.2, 1.5, [Rectangle(width=.7, height=.35, stroke_width=0, fill_color="#a16207", fill_opacity=1).move_to([.5, -.35, 0]), limb((-.7, -.4), (-.3, -.3), GREEN, 9)], GREEN)
            self.cue("a first image", FadeIn(f, tx("real", 28, GREEN, (-5.2, .4))))
            G = []
            for i in range(3):
                g = photo((-1.6 + 2.7 * i, 1.4), 2.2, 1.5, [Rectangle(width=.7, height=.35, stroke_width=0, fill_color="#a16207", fill_opacity=1).move_to([.5, -.35, 0]), limb((-.7 + .4 * (i + 1), -.4 + .35 * (1 if i < 2 else .6)), (-.3 + .4 * (i + 1), -.3 + .35 * (1 if i < 2 else .6)), GREEN, 9)], PURPLE)
                G.append(g)
            self.cue("It draws the rest", LaggedStart(*[FadeIn(g) for g in G], lag_ratio=.35), FadeIn(tx("dreamed", 28, PURPLE, (1.1, .4))), t=1.3)
        with self.beat(1):
            self.cue("A factor of ten", FadeIn(tx("88 h $\\to$ 827 h: about ten times as much", 36, YELLOW, (0, -.4))))
            self.cue("three thousand six hundred", FadeIn(tx("3,600 GPUs, a day and a half", 28, DIM, (0, -.95))))
        with self.beat(2):
            bs, ar = flow(["two images", "inverse model", "joint movement"], -1.8, 2.9, .8, .7, [PURPLE, BLUE, GREEN], 30)
            self.cue("two images in", FadeIn(bs, ar))
        with self.beat(3):
            self.cue("almost six percentage", FadeIn(tx("real robot: +5.8 points, simulation: +4 to +9", 36, GREEN, (0, -2.65))))
            self.cue("for electricity", FadeIn(tx("points for electricity instead of working hours", 30, DIM, (0, -3.2))))


class S05(F):
    section, heading = 5, "Two systems, two clocks"

    def construct(self):
        def clock(at, c, r=.75):
            return VGroup(Circle(r, color=c, stroke_width=5), Line(ORIGIN, UP * r * .8, color=c, stroke_width=5)).move_to([*at, 0])
        a, b = clock((-5.3, 1.7), PURPLE), clock((.9, 1.7), GREEN)
        with self.beat(0):
            self.cue("system two and system one", FadeIn(a, b, tx("system 2: slow", 34, PURPLE, (-2.9, 2.2)), tx("system 1: fast", 34, GREEN, (3.4, 2.2))))
        with self.beat(1):
            self.cue("ten times a second", FadeIn(tx("1.3 billion, 10 Hz", 28, at=(-2.8, 1.5))))
            self.cue("a hundred and twenty hertz", FadeIn(tx("diffusion transformer, 120 Hz", 28, at=(4.2, 1.5))))
            self.play(Rotate(a[1], -TAU / 6, about_point=a[0].get_center()), Rotate(b[1], -2 * TAU, about_point=b[0].get_center()), run_time=1.4, rate_func=linear)
        with self.beat(2):
            u = 10 / 133.3
            m = Rectangle(width=10, height=.55, stroke_width=0, fill_color=GREEN, fill_opacity=.85).move_to([-5, -.1, 0], aligned_edge=LEFT)
            c = Rectangle(width=63.9 * u, height=.55, stroke_width=0, fill_color=PURPLE, fill_opacity=.85).move_to([-5, -.9, 0], aligned_edge=LEFT)
            self.cue("a hundred and thirty-three", GrowFromEdge(m, LEFT), FadeIn(tx("16 actions at 120 Hz: 133 ms of movement", 28, BG).move_to(m)))
            self.cue("Calculating a chunk", GrowFromEdge(c, LEFT), FadeIn(tx("calculating: 64 ms", 28, BG).move_to(c)))
            self.cue("half of the time in reserve", FadeIn(tx("reserve", 28, YELLOW, (2.6, -.9))))
        with self.beat(3):
            L = VGroup(*[Rectangle(width=.32, height=.8, stroke_width=2, color=PURPLE, fill_color=PURPLE, fill_opacity=.15) for _ in range(16)]).arrange(RIGHT, buff=.1).move_to([-1.5, -2.2, 0])
            self.show(L, tx("(layers, sketch)", 24, DIM, (-5.8, -2.2)))
            self.cue("The twelfth", L[11].animate.set_fill(YELLOW, .9), FadeIn(box("system 1", (4.6, -2.2), 2.4, .8, GREEN, 30)), Create(CurvedArrow([L[11].get_x(), -2.65, 0], [4.6, -2.65, 0], angle=.5, color=YELLOW)))


class S06(F):
    section, heading = 6, "The policy: flow with four steps"

    def construct(self):
        with self.beat(0):
            self.cue("The learning rule is flow", FadeIn(eq(r"\mathcal L_{fm}=\mathbb E_\tau\big\|V_\theta(\phi_t,A^\tau_t,q_t)-(A_t-\varepsilon)\big\|^2", size=42, at=(0, 2.4))))
        with self.beat(1):
            pl = Plot((0, 1), (-1.15, 1.15), 4.4, 2.6, (-3.9, .2), yt=(-1, 0, 1), xt=())
            self.cue("Recall the toy", FadeIn(pl, pl.dot(0, .3, YELLOW), pl.dot(1, 1, GREEN), pl.dot(1, -1, GREEN)))
            for n, c, ph, s in ((1, RED, "With one step", "1 step: 0"), (2, YELLOW, "With two", "2 steps: 0.29"), (4, GREEN, "With four", None)):
                p = euler(.3, n)
                e = p[-1]
                self.cue(ph, Create(pl.line(np.linspace(0, 1, n + 1), p, c, 5)), FadeIn(tx(s or f"4 steps: {e:.2f}", 28, c, (-.5, {1: .0, 2: .5, 4: 1.1}[n]))))
        with self.beat(2):
            T_ = box("shared", (3.9, .3), 2, 2.4, PURPLE, 36)
            self.cue("a small translator", *[FadeIn(Rectangle(width=.5, height=.55, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, .95 - .65 * i, 0])) for i, c in enumerate((GREEN, BLUE, YELLOW)) for x in (2.4, 5.4)])
            self.cue("everything is shared", FadeIn(T_))
            self.show(*[tx(s, 26, c, (3.9, -1.3 - .42 * i)) for i, (s, c) in enumerate((("humanoid", GREEN), ("single arm", BLUE), ("human in the video", YELLOW)))], t=.4)
        with self.beat(3):
            self.cue("a new body with a new", FadeIn(tx("testable: a new body has to learn faster", 34, GREEN, (-2.2, -2.1))))
            self.cue("pure imitation", FadeIn(tx("no $\\log\\pi$: imitation of real, simulated and dreamed teachers", 32, DIM, (0, -3.05))))


class S07(F):
    section, heading = 7, "Six thousand five hundred hours overnight"

    def construct(self):
        with self.beat(0):
            a = curve([(-6.2, .6), (-5.4, 2), (-4, 1.6), (-3, .8)], BLUE, 6)
            b = curve([(-3, .8), (-2.2, 2.2), (-.8, 1.8), (0, .7)], GREEN, 6)
            self.cue("cuts the recording into pieces", Create(a), Create(b), FadeIn(cup((-3, .4), .7), cup((0, .3), .7, YELLOW)))
            a2, b2 = a.copy().shift(RIGHT * 7.2), b.copy().shift(RIGHT * 7.2 + DOWN * 0)
            k = curve([(3.4, 1.1), (4.3, 2.4), (5.6, 2), (6.4, 1)], GREEN, 6)
            self.cue("the piece is shifted there", TransformFromCopy(a, curve([(1.2, .6), (1.7, 1.9), (2.7, 1.8), (3.4, 1.1)], BLUE, 6)), TransformFromCopy(b, k), FadeIn(cup((3.4, .7), .7), cup((6.4, .6), .7, YELLOW)), t=1.2)
        with self.beat(1):
            g = grid(5, 24, .3, (-1.6, -1), GREEN, GREEN, .8, .06)
            bad = np.random.default_rng(8).choice(120, 26, replace=False)
            self.cue("One demonstration becomes", LaggedStart(*[FadeIn(q) for q in g], lag_ratio=.01), t=1.2)
            self.play(*[g[i].animate.set_color(RED).set_fill(RED, .8) for i in bad], run_time=.4)
            self.cue("six and a half thousand", FadeIn(big("6,500 h", "from 11 h of computing", GREEN, (4.6, -.9), 60, 28)))
        with self.beat(2):
            self.cue("What's in it", FadeIn(tx("new positions: yes", 34, GREEN, (-3.4, -2.4))))
            self.cue("What's not in it", FadeIn(tx("new ideas: no", 34, RED, (3.4, -2.4))))
        with self.beat(3):
            self.cue("something different", FadeIn(tx("each layer of the pyramid contributes something different", 34, YELLOW, (0, -3.15))))


class S08(F):
    section, heading = 8, "Does it help?"

    def construct(self):
        h = VBars([("DP, 10\\%", 10.2, DIM), ("DP, 100\\%", 46.4, DIM), ("GR00T, 10\\%", 42.6, GREEN), ("GR00T, 100\\%", 76.8, GREEN)], (0, 0), 1.5, 3.2, 2.7, 76.8, 30)
        h.shift(UP * (-1.4 - h.base.get_y()))
        with self.beat(0):
            self.cue("Against a Diffusion Policy", FadeIn(h.base, tx("DP = Diffusion Policy, same demonstrations", 28, DIM, (-2.5, 2.8))))
        with self.beat(1):
            self.cue("seventy-seven against", *h.grow(3), *h.grow(1))
            self.cue("forty-three against ten", *h.grow(2), *h.grow(0))
            self.cue("And compare across", FadeIn(tx("$\\approx$", 80, YELLOW, (0, 1))))
        with self.beat(2):
            self.cue("nine tenths", FadeIn(tx("pretraining replaces about nine tenths of the demonstrations", 34, YELLOW, (0, -2.5))))
        with self.beat(3):
            self.cue("forty-five against thirty-three", FadeIn(tx("simulation: 45 against 33 on average", 30, DIM, (0, -3.2))))


class S09(F):
    section, heading = 9, "What's open"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("stands at a table", "the robot stands"), ("short tasks", "The tasks are short"), ("dreams that break physics", "sometimes break"))):
                self.cue(ph, FadeIn(box(s, (-4.4 + 4.4 * i, 2.1), 4.1, .9, RED, 30)))
        with self.beat(1):
            self.cue("two point two billion", FadeIn(tx("open: 2.2 billion parameters, weights and part of the data", 34, GREEN, (0, .9))))
            self.cue("on a single one", FadeIn(tx("trained in 50,000 GPU hours, adapted on a single card", 32, at=(0, .25))))
        with self.beat(2):
            self.cue("you can invent one", FadeIn(tx("no action in the data? invent one that explains the change", 38, YELLOW, (0, -1))))
            self.cue("every video on the internet", FadeIn(tx("that opens up every video on the internet", 34, BLUE, (0, -1.8))))
            self.cue("simply predict the video", FadeIn(tx("later: models that simply predict the video itself", 32, PURPLE, (0, -2.6))))
