"""UniSim: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/unisim.md
Build:   python tools/build_film.py unisim -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "unisim"
    domain = "embodied-ai"


def card_hand(c=INK):
    """A simple hand seen from above."""
    g = VGroup(RoundedRectangle(width=.8, height=.7, corner_radius=.2, stroke_width=0, fill_color=c, fill_opacity=1))
    g.add(*[RoundedRectangle(width=.15, height=.55, corner_radius=.07, stroke_width=0, fill_color=c, fill_opacity=1).move_to([-.28 + .19 * i, .55, 0]) for i in range(4)])
    g.add(RoundedRectangle(width=.16, height=.45, corner_radius=.07, stroke_width=0, fill_color=c, fill_opacity=1).rotate(.7).move_to([-.5, .1, 0]))
    return g


def film(at, n=4, w=1.0, c=INK):
    return VGroup(*[Rectangle(width=w, height=.72 * w, color=c, stroke_width=3, fill_color=PANEL, fill_opacity=1) for _ in range(n)]).arrange(RIGHT, buff=.08).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Who builds the kitchen?"

    def construct(self):
        with self.beat(0):
            k = VGroup(Rectangle(width=3.4, height=1, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), *[Rectangle(width=.95, height=.4, color=DIM, stroke_width=3).move_to([-1.1 + 1.1 * i, .15, 0]) for i in range(3)], *[Dot([-1.1 + 1.1 * i, .15, 0], .05, color=YELLOW) for i in range(3)]).move_to([-3.8, 1.2, 0])
            self.cue("Every cupboard", FadeIn(k, Circle(.2, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-4.6, 1.92, 0])))
            self.cue("mass, friction", FadeIn(tx("mass, friction, texture", 28, DIM, (-3.8, .35))))
            self.cue("days for one kitchen", FadeIn(tx("days for one kitchen", 30, RED, (-3.8, 2.6))))
        with self.beat(1):
            R = VGroup(*[film((3.8, 2.2 - .75 * i), 6, .75, BLUE).shift(RIGHT * (.25 * (i % 2))) for i in range(3)])
            self.cue("more videos on the internet", LaggedStart(*[FadeIn(r, shift=LEFT) for r in R], lag_ratio=.3), t=1.2)
            self.cue("The physics of the world", FadeIn(tx("the physics is in there, a million times", 30, BLUE, (3.7, .0))))
        f = film((-1.2, -1.5), 5, 1.1)
        c = VGroup(*[cup((f[i].get_x(), -1.5), .5) for i in range(5)])
        with self.beat(2):
            self.cue("continue such films", FadeIn(f, c))
            self.cue("pushed the cup to the left", *[c[i].animate.shift(LEFT * .085 * i) for i in range(5)], FadeIn(VGroup(Line([3, -1.9, 0], [2.6, -1.1, 0], color=YELLOW, stroke_width=8), Dot([2.6, -1.1, 0], .14, color=YELLOW), tx("action", 28, YELLOW, (3.9, -1.5)))))
        with self.beat(3):
            self.cue("A simulator is a video", FadeIn(tx("a simulator is a video model that listens", 40, YELLOW, (0, -2.8))))


class S02(F):
    section, heading = 2, "What's an action, anyway?"

    def construct(self):
        S = [("robot", "7 numbers", "Seven numbers"), ("onion video", "``cutting onions''", "there's a caption"), ("tour of a flat", "camera movement", "camera movements"), ("photo", "a line of text", "A photo on the internet")]
        with self.beat(0):
            for i, (a, b, ph) in enumerate(S):
                y = 2.3 - .95 * i
                self.cue(ph, FadeIn(box(a, (-5, y), 2.8, .75, BLUE, 30), tx(b, 30, YELLOW, (-1.7, y))), t=.4)
        with self.beat(1):
            self.cue("An action is whatever", FadeIn(tx("an action: whatever explains why the next image looks different", 34, GREEN, (0, -1.3))))
        with self.beat(2):
            P = {1: ("language model", "Text goes through"), 0: ("4,096 steps per number", "four thousand and ninety-six"), 2: ("``turn left''", "become words like"), 3: ("caption of a 1-image film", "A single photo is")}
            for i in (1, 0, 2, 3):
                self.cue(P[i][1], FadeIn(tx(P[i][0], 26, PURPLE, (3.6, 2.3 - .95 * i))), GrowArrow(Arrow([-.2, 2.3 - .95 * i, 0], [1.4, 2.3 - .95 * i, 0], buff=0, color=DIM, stroke_width=3)), t=.4)
            self.show(eq(r"o_t\sim p(o_t\mid h_{t-1},\,a_{t-1})", size=48, at=(0, -2.1)), t=.4)
        with self.beat(3):
            self.cue("Robot data teaches", FadeIn(tx("robot data: precise movements", 28, BLUE, (-4.3, -2.8))))
            self.cue("Videos of people teach", FadeIn(tx("videos: things, behaviour", 28, GREEN, (.4, -2.8))))
            self.cue("And pictures teach", FadeIn(tx("pictures: the look", 28, YELLOW, (4.7, -2.8))))


class S03(F):
    section, heading = 3, "One step of the simulator"

    def construct(self):
        rng = np.random.default_rng(0)
        with self.beat(0):
            f = film((-4.6, 2), 4, .85)
            self.cue("the last four images", FadeIn(f, *[cup((f[i].get_x() - .12 + .08 * i, 2), .4) for i in range(4)], tx("4 images", 28, BLUE, (-4.6, 1.3))))
            self.cue("and an action", FadeIn(box("action", (-4.6, .5), 1.8, .7, YELLOW, 30)))
            m = box("diffusion", (-.8, 1.4), 2.4, 1.1, PURPLE, 32)
            self.show(m, Arrow([-2.7, 2, 0], [-2.05, 1.65, 0], buff=0, color=DIM), Arrow([-3.6, .6, 0], [-2.05, 1.15, 0], buff=0, color=DIM), t=.4)
            out = photo((3.6, 1.5), 2.8, 1.8, [cup((.5, -.2), .9)])
            no = VGroup(*[Square(.2, stroke_width=0, fill_color=interpolate_color(ManimColor(DIM), ManimColor(INK), rng.uniform()), fill_opacity=1) for _ in range(126)]).arrange_in_grid(9, 14, buff=0).move_to([3.6, 1.5, 0])
            self.cue("It starts with noise", FadeIn(no), GrowArrow(Arrow([.5, 1.4, 0], [2.05, 1.4, 0], buff=0, color=DIM)))
            self.cue("out of it emerges", FadeIn(out), FadeOut(no), t=1.2)
        with self.beat(1):
            self.cue("The policy asks", FadeIn(box("policy: $\\pi(a\\mid o)$", (-3.2, -.7), 5, .9, GREEN, 34)))
            self.cue("The simulator asks", FadeIn(box("simulator: $p(o'\\mid o,a)$", (3.2, -.7), 5, .9, BLUE, 34)))
        with self.beat(2):
            self.cue("guess the noise", FadeIn(eq(r"\mathcal L=\big\|\epsilon-\epsilon_\theta(o^{(k)}_t,\,k\mid h_{t-1},a_{t-1})\big\|^2", size=44, at=(0, -1.8))))
        with self.beat(3):
            self.cue("five point six billion", FadeIn(tx("5.6 billion parameters", 30, YELLOW, (-4.2, -2.9))))
            self.cue("twenty-four by forty", FadeIn(tx("first $24\\times40$ pixels, then enlarged", 30, at=(.5, -2.9))))
            self.cue("five hundred and twelve", FadeIn(tx("512 TPUs, 20 days", 30, DIM, (5.1, -2.9))))


class S04(F):
    section, heading = 4, "Making it listen"

    def construct(self):
        y = 1.3
        with self.beat(0):
            H = [card_hand().scale(.8).set_opacity(.2 + .25 * i).move_to([3.4 - 1.1 * i, y, 0]) for i in range(4)]
            self.cue("a hand moving to the left", LaggedStart(*[FadeIn(h) for h in H], lag_ratio=.4), t=1.2)
            self.cue("And the action says", FadeIn(tx("action: ``to the right''", 34, YELLOW, (0, 2.7))))
            self.cue("lets the hand go left", FadeIn(card_hand(RED).scale(.8).move_to([-1.4, y, 0]), tx("a good film, a useless simulator", 30, RED, (-3.8, .3))))
        with self.beat(1):
            o = np.array([0, -.9, 0])
            self.cue("Once with the action", GrowArrow(Arrow(o, o + [-2.2, 0, 0], buff=0, color=RED)), GrowArrow(Arrow(o + [0, -.45, 0], o + [.7, -.45, 0], buff=0, color=BLUE)), FadeIn(tx("without the action", 28, RED, (-3.7, -.9)), tx("with the action", 28, BLUE, (2.2, -1.35)), Dot(o, .07), Dot(o + [0, -.45, 0], .07)))
            self.cue("Amplify it", GrowArrow(Arrow(o + [0, -.95, 0], o + [3.6, -.95, 0], buff=0, color=GREEN, stroke_width=9)), FadeIn(tx("amplified", 28, GREEN, (4.7, -1.85))))
        with self.beat(2):
            self.cue("the same formula", FadeIn(eq(r"\hat\epsilon=(1+\eta)\,\epsilon_\theta(o\mid h,a)-\eta\,\epsilon_\theta(o\mid h)", size=46, color=YELLOW, at=(0, -2.6))))
        with self.beat(3):
            d = Dot([-1, -3.3, 0], .13, color=YELLOW)
            self.cue("there's a dial", FadeIn(Line([-2.5, -3.3, 0], [2.5, -3.3, 0], color=DIM, stroke_width=5), d, tx("pretty", 28, at=(-3.3, -3.3)), tx("obedient", 28, at=(3.5, -3.3))))


class S05(F):
    section, heading = 5, "Long stories"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("open the drawer", "Open the drawer"), ("put the bowl in", "Put the bowl in"), ("close the drawer", "Close the drawer"))):
                self.cue(ph, FadeIn(film((-4.3 + 4.3 * i, 2.3), 4, .9, (BLUE, GREEN, YELLOW)[i]), tx(s, 28, (BLUE, GREEN, YELLOW)[i], (-4.3 + 4.3 * i, 1.6))))
        with self.beat(1):
            h = HBars([("last image only", 316, RED, "316"), ("four images", 211, GREEN, "211")], (-1.6, .5), 4, .45, .65, 316, 30)
            self.cue("only sees the last image", *h.grow(0), FadeIn(tx("FVD (lower is better)", 26, DIM, (4.7, .5))))
            self.cue("With four recent", *h.grow(1))
        with self.beat(2):
            V = [photo((-4 + 4 * i, -1.3), 2.2, 1.4, [cup((0, -.15), .8, (GREEN, None, BLUE)[i])] if i != 1 else []) for i in range(3)]
            self.cue("If the camera turns away", FadeIn(V[0]), t=.4)
            self.play(FadeIn(V[1]), run_time=.4)
            self.cue("may be a different one", FadeIn(V[2]))
            self.cue("What isn't in the picture", FadeIn(tx("not in the picture: not there", 30, RED, (0, -2.4))))
        with self.beat(3):
            self.cue("One knows everything", FadeIn(tx("classical: everything about a small world", 28, BLUE, (-3.4, -3.1))))
            self.cue("The other knows", FadeIn(tx("this one: a little about everything", 28, YELLOW, (3.6, -3.1))))


class S06(F):
    section, heading = 6, "A policy that lives in a film"

    def construct(self):
        h = VBars([("all, before", 58, DIM, "58\\%"), ("all, after", 81, GREEN, "81\\%"), ("pointing, before", 12, DIM, "12\\%"), ("pointing, after", 71, GREEN, "71\\%")], (3, .5), .9, 2.4, 1.75, 100, 22)
        with self.beat(0):
            self.cue("fifty-eight percent", *h.grow(0))
            self.cue("only twelve", *h.grow(2))
        with self.beat(1):
            p, v = box("policy", (-4.4, 2.3), 2.4, .9, GREEN, 32), box("video model", (-4.4, .2), 2.6, .9, BLUE, 32)
            self.cue("outputs a movement", FadeIn(p, v), GrowArrow(Arrow([-3.7, 1.8, 0], [-3.7, .7, 0], buff=0, color=YELLOW)), FadeIn(tx("action", 26, YELLOW, (-2.9, 1.25))))
            self.cue("shows what happens", GrowArrow(Arrow([-5.1, .7, 0], [-5.1, 1.8, 0], buff=0, color=BLUE)), FadeIn(tx("image", 26, BLUE, (-5.9, 1.25))))
            self.cue("REINFORCE", FadeIn(eq(r"\nabla_\theta J=\mathbb E\Big[\sum_t\hat A_t\,\nabla_\theta\log\pi_\theta(a_t\mid o_t,\ell)\Big],\quad o_{t+1}\sim\hat p(\cdot\mid o_t,a_t)", size=40, at=(0, -1.7))))
        with self.beat(2):
            self.cue("It's just the environment", FadeIn(tx("the video model is just the environment: no log probability needed", 30, BLUE, (0, -2.5))))
        with self.beat(3):
            self.cue("eighty-one percent", *h.grow(1))
            self.cue("seventy-one", *h.grow(3))
            self.cue("on a real robot", FadeIn(tx("then on a real robot, without further training", 32, GREEN, (0, -3.2))))


class S07(F):
    section, heading = 7, "Planning by looking back"

    def construct(self):
        with self.beat(0):
            B = VGroup(*[Square(.45, stroke_width=0, fill_color=c, fill_opacity=1).move_to([-5.6 + .9 * i, 2.3 - .35 * (i % 2), 0]) for i, c in enumerate((RED, BLUE, GREEN, YELLOW))])
            self.cue("push blocks", FadeIn(B))
            self.cue("A language model proposes", FadeIn(bubble("push the red block to the blue one", (2.6, 2.3), PURPLE, 30)))
        rng = np.random.default_rng(6)
        with self.beat(1):
            L, G = [], []
            for i in range(5):
                p = np.array([-5.5, .95 - .45 * i, 0]) + np.cumsum(np.vstack([np.zeros(3), np.c_[np.full(8, .72), rng.normal(0, .06, 8), np.zeros(8)]]), 0)
                L.append(poly(p, DIM, 3))
                G.append(VGroup(Dot(p[-1], .08, color=GREEN), tx("goal", 22, GREEN, (p[-1][0] + .5, p[-1][1]))))
            self.cue("Let the simulator run", LaggedStart(*[Create(l) for l in L], lag_ratio=.1), t=1.3)
            self.cue("that was the goal", *[FadeIn(g) for g in G], FadeIn(tx("10,000 sequences,", 28, YELLOW, (4, .5)), tx("each perfect for some goal", 28, YELLOW, (4, 0))))
        h = HBars([("demonstrations only", .11, DIM, "0.11"), ("with the simulator", .34, GREEN, "0.34")], (-.8, -2.05), 5, .45, .65, .34, 30)
        with self.beat(2):
            self.cue("three to four times", *h.grow(0), *h.grow(1))
        with self.beat(3):
            self.cue("how much closer", FadeIn(tx("how much closer the blocks get to the goal: a big step on something small", 30, RED, (0, -3.1))))


class S08(F):
    section, heading = 8, "When does it lie?"

    def construct(self):
        with self.beat(0):
            t = VGroup(Rectangle(width=4.6, height=.2, stroke_width=0, fill_color="#6b4a2f", fill_opacity=1).move_to([-3.6, .3, 0]), arm(at=(-5.3, .4), scale=.65))
            self.show(t)
            self.cue("Wash your hands", FadeIn(tx("``wash your hands''", 32, YELLOW, (-3.6, 2.7))))
            sk = VGroup(Arc(.7, PI, PI, color=BLUE, stroke_width=7), Line([-.7, 0, 0], [.7, 0, 0], color=BLUE, stroke_width=7), Line([.4, 0, 0], [.4, .6, 0], color=INK, stroke_width=7), Line([.4, .6, 0], [.05, .6, 0], color=INK, stroke_width=7)).move_to([-2.6, .7, 0])
            self.cue("a sink appears", GrowFromCenter(sk))
        with self.beat(1):
            g = gripper((3, 2), .9, .6)
            c = Square(.45, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([3, .6, 0])
            self.show(g, c, Line([1.4, .35, 0], [5.6, .35, 0], color=DIM, stroke_width=4), t=.4)
            self.cue("drawn to the gripper", c.animate.shift(UP * .55 + RIGHT * .2), g.animate.shift(RIGHT * .3), t=.8)
            self.cue("learn not to grasp", FadeIn(tx("the policy learns not to grasp (illustration)", 28, RED, (3.4, -.15))))
        with self.beat(2):
            self.cue("there are no forces", FadeIn(tx("no forces: a film doesn't show how hard you press", 32, PURPLE, (0, -1.2))))
        with self.beat(3):
            self.cue("Two hundred and fifty-six", FadeIn(tx("256 denoising steps for each piece of film", 32, DIM, (0, -2))))
            self.cue("a proof that it works", FadeIn(tx("a proof that it works, not yet a tool", 34, YELLOW, (0, -2.8))))


class S09(F):
    section, heading = 9, "Where it leads"

    def construct(self):
        u = box("UniSim", (-4.6, .6), 2.4, 1, YELLOW, 36)
        with self.beat(0):
            self.show(u)
            self.cue("which videos do I need", FadeIn(tx("which videos do I need so that a simulator emerges?", 34, YELLOW, (0, 2.5))))
        with self.beat(1):
            self.cue("That's what Genie", FadeIn(box("Genie: invents the actions itself", (2.4, 1.3), 6, .9, GREEN, 30)), GrowArrow(Arrow([-3.3, .8, 0], [-.75, 1.3, 0], buff=0, color=DIM)))
        with self.beat(2):
            self.cue("why do you still need", FadeIn(box("the film is the policy", (2.4, -.1), 6, .9, BLUE, 30)), GrowArrow(Arrow([-3.3, .4, 0], [-.75, -.1, 0], buff=0, color=DIM)))
            self.cue("the last three papers", FadeIn(tx("Video Policy, Cosmos Policy, DreamZero", 32, BLUE, (2.4, -1.1))))
