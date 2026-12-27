"""Video Generators: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/video-generators-robot-policies.md
Build:   python tools/build_film.py video-generators-robot-policies -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "video-generators-robot-policies"
    domain = "embodied-ai"


def drawer(at, o=0.0, s=1.0, hx=None):
    """A drawer unit from the side, opened by o, with a gripper at the handle."""
    g = VGroup(Rectangle(width=1.5, height=1.5, color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-.75, 0, 0]),
               Rectangle(width=1.1, height=.4, color=YELLOW, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-.55 + o, .1, 0]), Dot([.07 + o, .1, 0], .06, color=YELLOW))
    x = (.32 + o) if hx is None else hx
    g.add(VGroup(Line([.55, 0, 0], [.2, 0, 0], color=BLUE, stroke_width=6), Line([.2, .15, 0], [.2, -.15, 0], color=BLUE, stroke_width=6), Line([.2, .15, 0], [0, .15, 0], color=BLUE, stroke_width=6), Line([.2, -.15, 0], [0, -.15, 0], color=BLUE, stroke_width=6)).move_to([x + .1, .1, 0]))
    return g.scale(s).move_to([*at, 0])


def frame_(at, m, w=2.0, h=1.3):
    return VGroup(Rectangle(width=w, height=h, color=INK, stroke_width=3, fill_color=BG, fill_opacity=1).move_to([*at, 0]), m)


class S01(F):
    section, heading = 1, "The director and the stuntman"

    def construct(self):
        d, s = person((-5.4, .7), .9, YELLOW), person((3.2, .7), .9, BLUE)
        with self.beat(0):
            self.cue("Imagine a film director", FadeIn(d, tx("director", 30, YELLOW, (-5.4, -.35))))
            self.cue("open the drawer", FadeIn(tx("``open the drawer''", 30, at=(-5, 2.7))))
            F_ = [frame_((-3.4 + 2.15 * i, 1.4), drawer((-3.4 + 2.15 * i, 1.4), (0, .15, .5)[i], .62, (.9, None, None)[i])) for i in range(3)]
            for i, ph in enumerate(("The hand moves forward", "takes hold", "handle, pulls")):
                self.cue(ph, FadeIn(F_[i]), t=.4)
        with self.beat(1):
            self.cue("there's a stuntman", FadeIn(s, tx("stuntman", 30, BLUE, (3.2, -.35))))
            self.cue("then the joint has to go", FadeIn(arm(at=(5.3, .1), scale=.7)), GrowArrow(Arrow([3.8, .9, 0], [4.7, .9, 0], buff=0, color=DIM)))
        with self.beat(2):
            self.cue("The director. They", FadeIn(tx("handles, where to pull, what's next", 28, YELLOW, (-3.9, -1.2))))
            self.cue("The stuntman's job", FadeIn(tx("always the same translation", 28, BLUE, (4, -1.2))))
        with self.beat(3):
            self.cue("The video generator is", FadeIn(tx("the video generator is the policy, the rest is an adapter", 38, GREEN, (0, -2.6))))


class S02(F):
    section, heading = 2, "What imitation usually learns from"

    def construct(self):
        with self.beat(0):
            b = VGroup(*[Rectangle(width=.3, height=.3 + .12 * ((i * 5) % 7), stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([-4.9 + .4 * i, 1.5, 0], aligned_edge=DOWN) for i in range(7)])
            self.cue("seven numbers as feedback", FadeIn(b, tx("7 numbers per image", 32, RED, (-3.7, .95))))
        with self.beat(1):
            self.cue("it finds shortcuts", FadeIn(photo((-3.7, -.8), 3, 1.9, [Circle(.2, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-1.1, .6, 0])])))
            self.cue("move to the right", GrowArrow(Arrow([-4.2, -1.1, 0], [-2.9, -1.1, 0], buff=0, color=YELLOW)), FadeIn(tx("red at the top left? go right", 28, YELLOW, (-3.7, -2.15))))
        with self.beat(2):
            G = VGroup(*[VGroup(Rectangle(width=1.05, height=.7, color=GREEN, stroke_width=2.5, fill_color=PANEL, fill_opacity=1), drawer((0, 0), .55 * i / 23, .32)).move_to([.95 + 1.09 * (i % 6), 2.2 - .78 * (i // 6), 0]) for i in range(24)])
            self.cue("Every pixel of the next", LaggedStart(*[FadeIn(g) for g in G], lag_ratio=.06), FadeIn(tx("every pixel of the next images", 32, GREEN, (3.9, -.85))), t=1.6)
            self.cue("No shortcut paints", FadeIn(tx("no shortcut paints a correct film", 32, GREEN, (3.9, -1.5))))
        with self.beat(3):
            self.cue("already seen millions", FadeIn(tx("and it had already seen millions of films", 34, YELLOW, (0, -3))))


class S03(F):
    section, heading = 3, "The building plan"

    def construct(self):
        rng = np.random.default_rng(3)
        n, x0, dx = 10, -5, 1.08
        def fog(k, y, c):
            q = k / (n - 1)
            base = drawer((x0 + dx * k, y), .5, .36) if c == GREEN else curve([(x0 + dx * k - .35, y - .2), (x0 + dx * k - .1, y + .15), (x0 + dx * k + .35, y + .1)], YELLOW, 5)
            base = base.set_opacity(.12 + .88 * q ** 1.5) if c == GREEN else base.set_stroke(opacity=.12 + .88 * q ** 1.5)
            N_ = VGroup(*[Square(.11, stroke_width=0, fill_color=INK, fill_opacity=(1 - q) * rng.uniform(.1, .55)).move_to([x0 + dx * k - .39 + .115 * i, y - .27 + .115 * j, 0]) for i in range(8) for j in range(6)])
            return VGroup(Rectangle(width=.98, height=.76, color=c, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x0 + dx * k, y, 0]), base, N_)
        U = [fog(k, 1.6, GREEN) for k in range(n)]
        L = [fog(k, -.9, YELLOW) for k in range(n)]
        with self.beat(0):
            self.cue("a finished video model", FadeIn(tx("Stable Video Diffusion: the film", 30, GREEN, (-3, 2.6)), U[0]))
        with self.beat(1):
            self.cue("The second is small", FadeIn(tx("small action network: the path, 32 steps", 30, YELLOW, (-2.6, -1.8)), L[0]))
        with self.beat(2):
            W = VGroup(*[Line([x0 - .3 + .15 * j, 1.18, 0], [x0 - .3 + .15 * j, -.48, 0], color=PURPLE, stroke_width=3) for j in range(5)])
            self.cue("five layers", FadeIn(W, tx("5 layers tapped", 28, PURPLE, (.8, 2.6))))
        with self.beat(3):
            self.cue("So both become clear", LaggedStart(*[FadeIn(a, b, W.copy().shift(RIGHT * dx * k).set_stroke(opacity=.5)) for k, (a, b) in enumerate(zip(U[1:], L[1:]), 1)], lag_ratio=.35), t=4)
            self.cue("In step thirty", FadeIn(tx("30 denoising steps (10 drawn)", 26, DIM, (4, 2.6))))
            self.cue("It grows along with it", FadeIn(tx("the action doesn't wait for the film: it grows along with it", 34, GREEN, (0, -2.8))))


class S04(F):
    section, heading = 4, "Two losses and a barrier"

    def construct(self):
        v, a = box("video model", (-4.2, 2), 3, 1, GREEN, 32), box("action head", (-4.2, -.2), 3, .8, YELLOW, 32)
        with self.beat(0):
            self.cue("For the film", FadeIn(v, eq(r"\mathcal L_{video}=\mathbb E\|\epsilon-\mu_\theta(z_i,\dots)\|^2", size=40, color=GREEN, at=(2, 2))))
            self.cue("For the action", FadeIn(a, eq(r"\mathcal L_{action}=\mathbb E\|\epsilon-\alpha_\theta(a_i,\,i,\,\text{sg}(h_i))\|^2", size=40, color=YELLOW, at=(2.4, -.2))))
        with self.beat(1):
            self.show(Arrow([-4.8, 1.45, 0], [-4.8, .25, 0], buff=0, color=PURPLE), t=.3)
            self.cue("may the second one change", GrowArrow(Arrow([-3.6, .25, 0], [-3.6, 1.45, 0], buff=0, color=RED)), FadeIn(tx("?", 44, RED, (-2.3, .85))))
        with self.beat(2):
            self.cue("Put up a barrier", Create(Line([-4.2, .85, 0], [-2.6, .85, 0], color=RED, stroke_width=14)), FadeIn(tx("the video model learns only from films", 30, GREEN, (2, .9))))
        with self.beat(3):
            self.cue("would draw the shortcuts", FadeIn(tx("7 numbers would draw the shortcuts into the large model", 32, RED, (0, -1.4))))
            for i, (s, ph) in enumerate((("$\\pi_{0.7}$: knowledge insulation", "in pi zero point seven"), ("Dreamer: read, don't write", "And in Dreamer"), ("Video Policy: only films", "Three papers"))):
                self.cue(ph, FadeIn(box(s, (-4.4 + 4.4 * i, -2.7), 4.2, .85, BLUE, 28)), t=.4)


class S05(F):
    section, heading = 5, "Is it a policy?"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["image, sentence", "video + action", "a path"], 2.3, 3, .85, .8, [BLUE, PURPLE, YELLOW], 30)
            self.cue("Image and sentence go in", FadeIn(bs, ar))
            self.cue("it's a distribution", FadeIn(tx("a distribution, but its probability can't be looked up", 30, at=(0, 1.5))))
        with self.beat(1):
            self.cue("It first decides", FadeIn(tx("first: what should the world look like? Then: how do you get there?", 32, YELLOW, (0, .7))))
        with self.beat(2):
            self.cue("as a product", FadeIn(eq(r"\pi(a\mid o,c)=\int \underbrace{p(v\mid o,c)}_{\text{director}}\ \underbrace{p(a\mid v)}_{\text{stuntman}}\ dv", size=52, at=(0, -.6))))
            self.cue("inverse dynamics", FadeIn(tx("inverse dynamics: from a change to a movement, the same for every task", 30, BLUE, (0, -1.9))))
        with self.beat(3):
            self.cue("a prediction that you can test", FadeIn(tx("so: train it on some tasks, use it for others", 36, GREEN, (0, -2.9))))


class S06(F):
    section, heading = 6, "The test"

    def construct(self):
        X = [-5.75 + .5 * i for i in range(24)]
        with self.beat(0):
            G = VGroup(*[Square(.42, color=DIM, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([x, 2.4, 0]) for x in X])
            self.cue("Twenty-four kitchen tasks", FadeIn(G))
            self.cue("films of all twenty-four", FadeIn(*[Square(.34, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([x, 1.85, 0]) for x in X], tx("films: all 24", 28, GREEN, (-4.8, 1.4))))
            self.cue("for only twelve", FadeIn(*[Square(.34, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([x, .9, 0]) for x in X[:12]], tx("actions: only 12", 28, YELLOW, (1.8, .9))))
        h = HBars([("Diffusion Policy, 12", 21, DIM, "21\\%"), ("Video Policy, 12", 41, GREEN, "41\\%"), ("Video Policy, actions for all", 63, BLUE, "63\\%")], (.6, -.75), 5, .45, .68, 63, 28)
        with self.beat(1):
            self.cue("twenty-one percent", *h.grow(0), FadeIn(tx("average over all 24 tasks", 26, DIM, (4.9, -.75))))
            self.cue("forty-one", *h.grow(1))
        with self.beat(2):
            self.cue("sixty-three", *h.grow(2))
        with self.beat(3):
            self.cue("can be recorded by anybody", FadeIn(tx("anybody can record a film; a demonstration costs time and a robot", 32, YELLOW, (0, -2.8))))


class S07(F):
    section, heading = 7, "How far must it look ahead?"

    def construct(self):
        R = (("none", 0, 30, RED, "No preview"), ("16 steps", 16, 55, YELLOW, "Sixteen steps: fifty"), ("32 steps", 32, 67, GREEN, "Thirty-two: sixty"))
        with self.beat(0):
            for i, (s, k, v, c, ph) in enumerate(R):
                y = 2.5 - .75 * i
                g = VGroup(tx(s, 30, c, (-5.6, y)), *[Rectangle(width=.13, height=.4, stroke_width=0, fill_color=c, fill_opacity=.7).move_to([-4.4 + .16 * j, y, 0]) for j in range(k)])
                self.play(FadeIn(g), run_time=.5)
        with self.beat(1):
            for i, (s, k, v, c, ph) in enumerate(R):
                y = 2.5 - .75 * i
                self.cue(ph, GrowFromEdge(Rectangle(width=3.6 * v / 67, height=.45, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([1.4, y, 0], aligned_edge=LEFT), LEFT), FadeIn(tx(f"{v}\\%", 32, c, (1.4 + 3.6 * v / 67 + .6, y))))
        with self.beat(2):
            self.cue("It's the looking ahead", FadeIn(tx("same network, same size: it's the looking ahead", 34, YELLOW, (0, -.1))))
        with self.beat(3):
            self.cue("Nine percent", FadeIn(tx("films in general, never a robot: 9\\%", 32, RED, (0, -1.2))))
        with self.beat(4):
            self.cue("sixty-three", FadeIn(tx("first the film, then the action: 63\\%", 32, GREEN, (-3.3, -2.4))))
            self.cue("fifty-seven", FadeIn(tx("both together: 57\\%", 32, DIM, (3.8, -2.4))))


class S08(F):
    section, heading = 8, "Numbers, and where it fails"

    def construct(self):
        h = HBars([("Video Policy, 50 demos", 63, GREEN, "63\\%"), ("GR00T, 300 demos", 50, DIM, "50\\%"), ("Video Policy", 94, GREEN, "94\\%"), ("$\\pi_0$", 85, DIM, "85\\%")], (0, 1.75), 4.6, .42, .6, 100, 28)
        with self.beat(0):
            self.cue("sixty-three percent", *h.grow(0), FadeIn(tx("kitchen tasks", 26, DIM, (5.2, 2.35))))
            self.cue("three hundred demonstrations", *h.grow(1))
            self.cue("ninety-four", *h.grow(2), FadeIn(tx("another collection", 26, DIM, (5.4, 1.15))))
            self.cue("eighty-five", *h.grow(3))
        with self.beat(1):
            self.cue("Drawers", FadeIn(tx("real robot, drawers: 8 to 10 of 10", 30, GREEN, (-3.4, .1))))
            self.cue("Stacking cups", FadeIn(tx("stacking cups: 2 or 3 of 10", 30, RED, (3.6, .1))))
        with self.beat(2):
            for i, (r, dy, ph) in enumerate(((0, 0, "The film is already wrong"), (-1.1, 0, "The cup tips over"), (0, 0, "rights itself"))):
                x = -3.4 + 3.4 * i
                self.cue(ph, FadeIn(frame_((x, -1.3), VGroup(cup((x + .0, -1.6), .7, GREEN), cup((x + (0, .35, 0)[i], -1.15), .7, BLUE).rotate(r)), 2.6, 1.6)), t=.4)
            self.cue("faithfully copies", FadeIn(tx("(illustration)", 24, DIM, (5.7, -1.3))))
        with self.beat(3):
            self.cue("Here, you watch the film", FadeIn(tx("when it fails, you can watch what it was thinking", 34, YELLOW, (0, -2.8))))


class S09(F):
    section, heading = 9, "Nine seconds per thought"

    def construct(self):
        with self.beat(0):
            self.show(Circle(1, color=INK, stroke_width=5).move_to([-4, 1.4, 0]), t=.2)
            hand_ = Line([-4, 1.4, 0], [-4, 2.2, 0], color=RED, stroke_width=6)
            self.show(hand_, t=.2)
            b = Circle(.22, stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to([-1.4, 1, 0])
            self.show(b, Line([-1.8, .75, 0], [6, .75, 0], color=DIM, stroke_width=4), t=.2)
            self.cue("takes nine seconds", FadeIn(tx("9 s", 48, RED, (-4, -.1))), Rotate(hand_, -TAU * 9 / 60, about_point=[-4, 1.4, 0]), b.animate.move_to([5.6, 1, 0]), t=2)
        with self.beat(1):
            self.cue("make video diffusion faster", FadeIn(tx("there are methods to make it faster", 30, DIM, (2.2, 0))))
        with self.beat(2):
            self.cue("Do you need two networks", FadeIn(box("two networks, or one?", (-3.3, -1.6), 5.4, .95, YELLOW, 32)))
            self.cue("can it be done fast", FadeIn(box("fast enough to react?", (3.3, -1.6), 5.4, .95, GREEN, 32)))
        with self.beat(3):
            self.cue("Cosmos Policy", FadeIn(tx("Cosmos Policy", 34, YELLOW, (-3.3, -2.6))))
            self.cue("DreamZero", FadeIn(tx("DreamZero", 34, GREEN, (3.3, -2.6))))
