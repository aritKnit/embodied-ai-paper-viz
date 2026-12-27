"""Octo: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/octo.md
Build:   python tools/build_film.py octo -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "octo"
    domain = "embodied-ai"


def mask(at, cell=.42, second=False):
    """Block mask: sentence, main camera, wrist camera, readout (and a second readout). Bright = may look."""
    n = 5 if second else 4
    g = VGroup()
    for r in range(n):
        for c in range(n):
            ok = c <= r and (c < 3 or c == r)
            col = YELLOW if r >= 3 else BLUE
            g.add(Square(cell - .04, stroke_width=1, stroke_color=FAINT, fill_color=col, fill_opacity=.85 if ok else .04).move_to([(c - 1.5) * cell, (1.5 - r) * cell, 0]))
    return g.shift([*at, 0])


class S01(F):
    section, heading = 1, "It fits, except for your robot"

    def construct(self):
        with self.beat(0):
            m = box("pretrained model", (0, 1.6), 3.6, 1.2, PURPLE, 34)
            self.show(m)
            self.cue("one camera from the front", FadeIn(camera((-4.6, 1.95)), tx("``sentence''", 28, YELLOW, (-4.6, 1.3))), GrowArrow(Arrow([-3.6, 1.6, 0], [-1.9, 1.6, 0], buff=0, color=DIM)))
            self.cue("a movement of the hand", FadeIn(gripper((4.4, 1.6), .9)), GrowArrow(Arrow([1.9, 1.6, 0], [3.6, 1.6, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("two cameras", FadeIn(camera((-5, -.8)), camera((-4, -.8))))
            self.cue("A force sensor", FadeIn(box("force", (-1.8, -.8), 1.8, .8, RED, 30)))
            self.cue("two arms", FadeIn(arm(at=(1.7, -1.5), scale=.7), arm(at=(3.6, -1.5), scale=.7), tx("joint angles", 28, at=(3, -1.95))))
        with self.beat(2):
            self.cue("baked in", m[0].animate.set_stroke(RED, 6), FadeIn(tx("inputs and outputs baked in", 34, RED, (0, .5))))
        with self.beat(3):
            self.cue("so that somebody else", FadeIn(tx("what must a model look like, so somebody else can change it?", 36, YELLOW, (0, -2.8))))


class S02(F):
    section, heading = 2, "Everything becomes tokens"

    def construct(self):
        g = VGroup(tokens(4, (0, 0), YELLOW, .34), tokens(16, (0, 0), BLUE, .34), tokens(8, (0, 0), GREEN, .34)).arrange(RIGHT, buff=.35).move_to([-.8, 2.2, 0])
        with self.beat(0):
            for m, s, ph in zip(g, ("sentence: 16", "main camera: 256", "wrist: 64"), ("The sentence: sixteen", "two hundred and fifty-six", "sixty-four")):
                self.cue(ph, FadeIn(m), FadeIn(tx(s, 28, m[0].get_fill_color(), (m.get_x(), 1.7))))
            f = tokens(3, (5.3, 2.2), RED, .34)
            self.cue("attach its tokens", FadeIn(f, shift=LEFT * .4), FadeIn(tx("force", 28, RED, (5.3, 1.7))))
        with self.beat(1):
            self.cue("the old ones behave differently", *[Create(CurvedArrow([m.get_x(), 1.4, 0], [5.2, 1.4, 0], angle=.5, color=RED, stroke_width=3, tip_length=.15)) for m in g], FadeIn(tx("the old tokens suddenly attend to something new", 32, RED, (-.4, .35))))
        with self.beat(2):
            self.wipe(keep=[*g])
            M = mask((-2.6, -1), .75)
            for i in (3, 7, 11, 12, 13, 14, 15):
                M[i].set_opacity(0)
            self.cue("In blocks", FadeIn(M), *[FadeIn(tx(s, 28, c, (-4.95, -1 + (1.5 - i) * .75))) for i, (s, c) in enumerate((("sentence", YELLOW), ("camera", BLUE), ("wrist", GREEN)))], FadeIn(tx("bright: may look at", 28, DIM, (-2.95, .75))))
            self.cue("a camera is missing", M[8].animate.set_opacity(.02), M[9].animate.set_opacity(.02), M[10].animate.set_opacity(.02), g[2].animate.set_opacity(.1), FadeIn(tx("wrist camera missing: masked", 34, GREEN, (3.2, -.6))))
            self.cue("never existed", FadeIn(tx("for the rest, it never existed", 34, at=(3.2, -1.4))))


class S03(F):
    section, heading = 3, "Observers: the readout tokens"

    def construct(self):
        M = mask((-3.6, .7), .75)
        N = ["sentence", "camera", "wrist", "readout"]
        with self.beat(0):
            self.show(M, *[tx(s, 28, YELLOW if i == 3 else BLUE, (-6.1, .7 + (1.5 - i) * .75)) for i, s in enumerate(N)])
            self.cue("They may look at everything", *[Indicate(M[i], color=YELLOW) for i in (12, 13, 14, 15)])
            self.cue("nobody may look at them", Create(Rectangle(width=.75, height=2.25, color=RED, stroke_width=5).move_to([-3.6 + 1.5 * .75, .7 + .375, 0])), FadeIn(tx("a column of zeros", 28, RED, (-1, 2.6))))
        with self.beat(1):
            self.cue("silent observers", *[FadeIn(person((x, 1.1), .8, c)) for x, c in ((1.2, BLUE), (2.4, BLUE), (3.6, BLUE))], FadeIn(person((5.1, 1.1), .8, YELLOW), tx("takes notes", 28, YELLOW, (5.1, -.1))))
        with self.beat(2):
            self.cue("a second observer", FadeIn(person((6.3, 1.1), .8, PURPLE)), *[FadeIn(Square(.71, stroke_width=1, stroke_color=FAINT, fill_color=PURPLE, fill_opacity=.85 if c != 3 else .04).move_to([-3.6 + (c - 1.5) * .75, .7 - 2.5 * .75, 0])) for c in range(5)], FadeIn(tx("readout 2", 28, PURPLE, (-6.1, .7 - 2.5 * .75))))
            self.cue("exactly as it was", FadeIn(tx("output of the old tokens: identical", 34, GREEN, (3.2, -1))))
        with self.beat(3):
            self.cue("In a mask", FadeIn(eq(r"h_i=\sum_j\frac{M_{ij}\,e^{q_i\cdot k_j/\sqrt d}}{\sum_l M_{il}\,e^{q_i\cdot k_l/\sqrt d}}\,v_j,\qquad M_{i,\text{readout}}=0", size=40, at=(0, -2.6))))


class S04(F):
    section, heading = 4, "A small head that dreams"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("average", "No average"), ("bins", "No bins"))):
                b = box(s, (-4 + 3 * i, 2.4), 2.3, .8, DIM, 32)
                self.cue(ph, FadeIn(b), Create(cross((-4 + 3 * i, 2.4), RED, 1.6)))
            self.cue("A diffusion head", FadeIn(box("diffusion head", (3, 2.4), 3.4, .8, GREEN, 34)))
        T_, H = box("large transformer", (-4, .6), 4, 1.5, PURPLE, 34), box("head: 3 layers", (.6, .6), 2.8, 1, GREEN, 32)
        with self.beat(1):
            self.cue("exactly once per decision", FadeIn(T_), Flash(T_, color=PURPLE), FadeIn(tx("runs once", 28, PURPLE, (-4, -.5))))
            self.cue("It delivers a vector", FadeIn(H), GrowArrow(arrow(T_, H)))
            rng = np.random.default_rng(2)
            xs = np.linspace(2.9, 6.4, 24)
            goal = .6 + .55 * np.sin((xs - 2.9) * 1.5)
            noise = rng.normal(0, .55, 24)
            k = ValueTracker(1)
            P = always_redraw(lambda: poly([[x, g + k.get_value() * n, 0] for x, g, n in zip(xs, goal, noise)], YELLOW, 5))
            self.cue("takes noise", FadeIn(P))
            for j in range(4):
                self.play(k.animate.set_value(.7 - .233 * j), H[0].animate.set_stroke(YELLOW if j % 2 == 0 else GREEN), run_time=.45)
            self.show(tx("20 steps", 28, GREEN, (.6, -.2)), t=.3)
        with self.beat(2):
            self.cue("guess the noise", FadeIn(eq(r"\mathcal L=\mathbb E\|\epsilon-\epsilon_\theta(x_k,e,k)\|^2", size=42, at=(0, -1.05))))
        with self.beat(3):
            h = HBars([("squared error", 35, RED, "35\\%"), ("256 bins", 18, RED, "18\\%"), ("diffusion", 83, GREEN, "83\\%")], (0, -2.6), 5.5, .4, .6, 83, 30)
            for i, ph in enumerate(("thirty-five percent", "eighteen", "eighty-three")):
                self.cue(ph, *h.grow(i))


class S05(F):
    section, heading = 5, "What the three failures look like"

    def construct(self):
        X = (-4.6, 0, 4.6)
        with self.beat(0):
            for x in X:
                self.add(Line([x - 1.9, -.6, 0], [x + 1.9, -.6, 0], color="#a16207", stroke_width=8), cup((x - 1, -.25), .7, BLUE), cup((x + 1, -.25), .7, BLUE))
            self.show(*[tx(s, 32, c, (x, 2.7)) for s, c, x in zip(("squared error", "bins", "diffusion"), (RED, YELLOW, GREEN), X)], t=.4)
        G = [gripper((x, 1.9), .7) for x in X]
        ends = ((-4.6, .35), (1.42, .35), (5.6, .35))
        S = ("hesitates, goes in between", "decisive, a centimetre off", "decisive and precise")
        for b, ph, i in ((1, "towards a point between", 0), (2, "misses it by a centimetre", 1), (3, "decisive, and precise", 2)):
            with self.beat(b):
                self.show(G[i], t=.3)
                self.cue(ph, G[i].animate.move_to([*ends[i], 0]), FadeIn(tx(S[i], 28, (RED, YELLOW, GREEN)[i], (X[i], -1.1))), t=1.6)
        with self.beat(4):
            self.cue("bins aren't bad in themselves", FadeIn(tx("RT-2 and OpenVLA use bins, too, and are very good", 34, at=(0, -2.1))))
            self.cue("In this network", FadeIn(tx("in this network, with this amount of data, bins lost", 34, YELLOW, (0, -2.8))))


class S06(F):
    section, heading = 6, "Data: weigh it, don't just pour it in"

    def construct(self):
        with self.beat(0):
            self.cue("eight hundred thousand", FadeIn(tx("1.5 million episodes $\\to$ 800,000, from 25 datasets", 36, at=(0, 2.6))))
        with self.beat(1):
            h = HBars([("one robot's data", 43, RED, "43\\%"), ("RT-X mixture", 60, BLUE, "60\\%"), ("Octo's mixture", 83, GREEN, "83\\%")], (0, 1.1), 5.5, .45, .7, 83, 30)
            for i, ph in ((1, "sixty percent"), (2, "eighty-three"), (0, "forty-three")):
                self.cue(ph, *h.grow(i))
        with self.beat(2):
            self.cue("Only about half do", FadeIn(tx("with a sentence: 56\\%", 30, DIM, (-4.6, -.5))))
            ph_ = [photo((-3.6 + 2.4 * i, -1.7), 2, 1.3, [cup((-.5 + .32 * i, -.2), .6), gripper((-.5 + .32 * i, .25), .45)], GREEN if i == 3 else INK) for i in range(4)]
            self.cue("take an image from later", *[FadeIn(p) for p in ph_], Create(CurvedArrow([-3.6, -.95, 0], [3.6, -.95, 0], angle=-.45, color=GREEN)))
            self.cue("this was the goal", FadeIn(tx("goal", 32, GREEN, (5.2, -1.7))))
        with self.beat(3):
            self.cue("instructed in both ways", FadeIn(tx("instruct it by sentence, or by goal image", 34, YELLOW, (0, -2.95))))


class S07(F):
    section, heading = 7, "Making it yours"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("100 demonstrations", "a hundred demonstrations"), ("50,000 steps", "fifty thousand steps"), ("5 hours, one card", "five hours"))):
                self.cue(ph, FadeIn(box(s, (-4.4 + 4.4 * i, 2.4), 4, .9, BLUE, 32)))
        with self.beat(1):
            R = VGroup(*[arm((1.9, -.9, -.9), (-5.4 + 2.05 * i, .55), scale=.5, color=(RED, YELLOW, PURPLE, INK, INK, INK)[i]) for i in range(6)])
            self.play(LaggedStart(*[FadeIn(r) for r in R], lag_ratio=.12), run_time=.9)
            for i, (s, ph) in enumerate((("force sensor", "a force sensor"), ("joint angles", "joint angles"), ("two arms", "two arms"))):
                self.cue(ph, FadeIn(tx(s, 26, (RED, YELLOW, PURPLE)[i], (-5.25 + 2.05 * i, .2))))
            h = HBars([("from scratch", 20, DIM, "20\\%"), ("pretrained eye", 15, DIM, "15\\%"), ("Octo", 72, GREEN, "72\\%")], (0, -1.15), 5.5, .45, .68, 72, 30)
            self.cue("seventy-two percent", *h.grow(2))
            self.cue("twenty. With", *h.grow(0))
            self.cue("fifteen", *h.grow(1))
        with self.beat(2):
            self.cue("ten percent from scratch", FadeIn(tx("the peg with the force sensor: 10\\% from scratch, 70\\% with Octo", 34, YELLOW, (0, -2.6))))
            self.cue("never seen a force", FadeIn(tx("it had never seen a force before", 30, DIM, (0, -3.2))))


class S08(F):
    section, heading = 8, "Without any adaptation"

    def construct(self):
        with self.beat(0):
            self.cue("Better than R T one X", FadeIn(tx("29 points better than RT-1-X, about as good as RT-2-X", 34, at=(0, 2.7))))
            R = 1.5
            self.cue("ninety-three million", FadeIn(Circle(R / np.sqrt(591), stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-3, .8, 0]), tx("Octo: 93 million", 30, YELLOW, (-3, .3))))
            self.cue("fifty-five billion", GrowFromCenter(Circle(R, stroke_width=0, fill_color=PURPLE, fill_opacity=.6).move_to([2.6, .8, 0])), FadeIn(tx("55 billion", 32, at=(2.6, .8))))
            self.cue("about six hundred", FadeIn(tx("factor 600", 34, DIM, (-.6, .8))))
        with self.beat(1):
            self.cue("twenty-five percent better", FadeIn(tx("goal image instead of a sentence: 25\\% better", 34, GREEN, (0, -1.3))))
            self.cue("it gets worse", FadeIn(tx("joint angles as an extra input: worse, it probably copies", 34, RED, (0, -2))))
        with self.beat(2):
            self.cue("a whole page", FadeIn(tx("and a whole page of what didn't work", 34, YELLOW, (0, -2.9))))


class S09(F):
    section, heading = 9, "What's missing"

    def construct(self):
        with self.beat(0):
            self.cue("extinct", FadeIn(tx("``extinct'': means nothing to it", 34, RED, (0, 2.7))))
            self.cue("five percent", FadeIn(tx("a new skill that isn't in the data: 5\\%", 34, RED, (0, 2.1))))
        def plan(x, n, a, b, h, c):
            t = box(a, (x, -.35), 3.6, h, c, 30)
            d = box(b, (x, -.35 + h / 2 + .5), 3.6, .7, GREEN if "bins" not in b else YELLOW, 28)
            return VGroup(t, d, tx(n, 34, at=(x, -1.75)))
        with self.beat(1):
            self.cue("a small, flexible model", FadeIn(plan(-4.4, "Octo", "small trunk", "diffusion head", .6, BLUE)))
            self.cue("take a large language model", FadeIn(plan(0, "OpenVLA", "large trunk", "bins", 1.6, PURPLE).align_to([0, -1.9, 0], DOWN)))
        with self.beat(2):
            self.cue("wants to have both", FadeIn(plan(4.4, "$\\pi_0$", "large trunk", "flow head", 1.6, PURPLE).align_to([0, -1.9, 0], DOWN)))
            self.cue("That's pi zero", FadeIn(tx("one that understands, and one that moves", 36, GREEN, (0, -2.8))))
