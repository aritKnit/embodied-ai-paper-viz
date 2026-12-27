"""Pi Zero Point Seven: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/pi0-7.md
Build:   python tools/build_film.py pi0-7 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "pi0-7"
    domain = "embodied-ai"


def form(fields, at, w=4.6, h=.62, title=""):
    """A prompt drawn as a form. fields = [(name, value, colour)]. Returns (names, values)."""
    N, V = VGroup(), VGroup()
    for i, (n, v, c) in enumerate(fields):
        y = at[1] - i * h
        N.add(VGroup(Rectangle(width=w, height=h - .06, color=FAINT, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([at[0], y, 0]), tx(n, 28, DIM).move_to([at[0] - w / 2 + .2, y, 0], aligned_edge=LEFT)))
        V.add(tx(v, 28, c).move_to([at[0] + w / 2 - .2, y, 0], aligned_edge=RIGHT))
    return N, V


class S01(F):
    section, heading = 1, "The data problem nobody likes to talk about"

    def construct(self):
        rng = np.random.default_rng(5)
        q = rng.uniform(0, 1, 60)
        G = VGroup(*[Rectangle(width=.42, height=.3, stroke_width=0, fill_color=GREEN if v > .72 else (YELLOW if v > .4 else RED), fill_opacity=.85).move_to([-5.6 + .5 * (i % 10), 2.3 - .38 * (i // 10), 0]) for i, v in enumerate(q)])
        with self.beat(0):
            self.show(G, t=1)
            for i, (s, c, ph) in enumerate((("elegant", GREEN, "Some are elegant"), ("slow", YELLOW, "Some are slow"), ("failed", RED, "half of them failed"))):
                self.cue(ph, FadeIn(tx(s, 32, c, (-5 + 1.7 * i, -.2))), t=.4)
        with self.beat(1):
            self.cue("except the best", FadeIn(box("only the best: little variety", (3.5, 1.8), 5, .9, GREEN, 30)))
            self.cue("the robot learns the average", FadeIn(box("everything: the average", (3.5, .5), 5, .9, DIM, 30)))
        with self.beat(2):
            self.cue("gets worse with every robot", FadeIn(tx("and it gets worse with every robot that collects", 32, RED, (0, -1.3))))
        with self.beat(3):
            self.cue("Write on it", FadeIn(tx("throw nothing away: write on it what it is", 42, YELLOW, (0, -2.4))))


class S02(F):
    section, heading = 2, "Labels on the box"

    def construct(self):
        N, V = form([("task", "fold the shirt", INK), ("speed", "slow", YELLOW), ("quality", "2 of 5", RED), ("mistakes", "yes", RED)], (-3.4, 2.1))
        with self.beat(0):
            self.show(N, V[0], tx("training: read off the recording", 28, DIM, (-3.4, 2.8)))
            for i, ph in ((1, "How fast was it"), (2, "from one to five"), (3, "Was there a mistake")):
                self.cue(ph, FadeIn(V[i]), t=.4)
        with self.beat(1):
            self.cue("quickly and well", FadeIn(tx("``quickly and well''", 32, GREEN, (3.4, 1.2))))
            self.cue("slowly and badly", FadeIn(tx("``slowly and badly''", 32, RED, (3.4, .5))))
        with self.beat(2):
            W = form([("task", "fold the shirt", INK), ("speed", "fastest 15\\%", GREEN), ("quality", "5 of 5", GREEN), ("mistakes", "no", GREEN)], (-3.4, 2.1))[1]
            for i, ph in ((2, "Quality: five"), (3, "Mistakes: none"), (1, "Speed: like")):
                self.cue(ph, FadeOut(V[i]), FadeIn(W[i]), t=.5)
            self.show(tx("in operation: what you want", 28, GREEN, (-3.4, -.35)), t=.3)
        with self.beat(3):
            self.cue("it was one word", FadeIn(tx("$\\pi^*_{0.6}$: one word, computed by a judge", 32, DIM, (0, -1.4))))
            self.cue("turn quality from a filter", FadeIn(tx("quality: from a filter to an input", 40, YELLOW, (0, -2.2))))
            self.show(eq(r"\pi(a\mid o,\ell,m),\quad m=(\text{speed},\text{quality},\text{mistake})", size=40, at=(0, -3)), t=.4)


class S03(F):
    section, heading = 3, "More of the bad stuff makes it better?"

    def construct(self):
        pl = Plot((20, 105), (0, 1.1), 7, 3.2, (-2.4, .8), xt=[(v, f"{v}\\%") for v in (30, 50, 80, 100)], x="share of the data, best first (sketch)")
        with self.beat(0):
            self.show(pl, tx("performance", 28, DIM, (-5, 2.8)))
            for v, ph in ((30, "best thirty percent"), (50, "best fifty"), (80, "Then eighty"), (100, "Then everything")):
                self.cue(ph, FadeIn(pl.vline(v, FAINT)), t=.3)
        with self.beat(1):
            self.cue("Without labels", Create(pl.line((30, 50, 80, 100), (.45, .55, .5, .38), RED, 6)), FadeIn(tx("without labels", 30, RED, (3.1, .2))))
            self.cue("With labels", Create(pl.line((30, 50, 80, 100), (.5, .65, .82, .95), GREEN, 6)), FadeIn(tx("with labels", 30, GREEN, (3.1, 2.3))))
        with self.beat(2):
            self.cue("how fabric behaves", FadeIn(tx("bad recordings still show how the world behaves", 34, YELLOW, (0, -2))))
        with self.beat(3):
            self.cue("Once at random", FadeIn(tx("take away 20\\%: at random hurts less, the most varied hurts more", 32, at=(0, -2.8))))


class S04(F):
    section, heading = 4, "Turning up the label"

    def construct(self):
        x0, u = -4.8, 11.5
        def ar(y, a, b, c):
            return Arrow([x0 + u * a, y, 0], [x0 + u * b, y, 0], buff=0, color=c, stroke_width=10)
        with self.beat(0):
            self.cue("when you say nothing", FadeIn(tx("no label", 32, DIM, (-5.8, 2.2))), GrowArrow(ar(2.2, 0, .2, DIM)))
            self.cue("when you say", FadeIn(tx("``five''", 32, GREEN, (-5.8, 1.4))), GrowArrow(ar(1.4, 0, .5, GREEN)))
            self.cue("is the direction", GrowArrow(ar(1.8, .2, .5, YELLOW)), FadeIn(tx("``better''", 30, YELLOW, (2.2, 1.85))))
        with self.beat(1):
            self.cue("one point three", FadeIn(eq(r"v_\beta=v(o,\ell)+\beta\,\big(v(o,\ell,m^*)-v(o,\ell)\big)", size=46, at=(0, -.9))))
            B = [tx(s, 34, YELLOW, (-2 + 2 * i, -1.7)) for i, s in enumerate(("1.3", "1.7", "2.2"))]
            self.show(*B, tx("$\\beta=$", 34, YELLOW, (-3.2, -1.7)), t=.4)
        with self.beat(2):
            self.cue("zero point two. With", FadeIn(tx("0.2", 32, DIM, (x0 + u * .2 + .5, 2.2))))
            self.cue("zero point five", FadeIn(tx("0.5", 32, GREEN, (x0 + u * .5 + .5, 1.4))))
            self.cue("With a factor of", Indicate(B[1], color=YELLOW), GrowArrow(ar(.4, 0, .71, RED)), FadeIn(tx("$0.2+1.7\\times0.3=0.71$", 34, RED, (x0 + u * .35, -.05))))
            self.add(tx("(our numbers)", 24, DIM, (5.6, .4)))
        with self.beat(3):
            self.cue("leaving the area of the data", FadeIn(tx("you're leaving the area of the data: keep the factors small", 34, RED, (0, -2.7))))


def towel(at, d=0.0, c=BLUE):
    """A bar with a towel; d is how much further the left side hangs down."""
    g = VGroup(Line([-1.1, .55, 0], [1.1, .55, 0], color=INK, stroke_width=6),
               Polygon([-.45, .6, 0], [.45, .6, 0], [.45, -.1, 0], [0, -.1, 0], [0, -.1 - d, 0], [-.45, -.1 - d, 0], color=c, fill_color=c, fill_opacity=.6, stroke_width=3))
    return g.shift([*at, 0])


def pic(at, m, c=INK):
    return VGroup(Rectangle(width=2.8, height=1.9, color=c, stroke_width=4, fill_color="#0b0f14", fill_opacity=1).move_to([*at, 0]), m)


class S05(F):
    section, heading = 5, "A picture says it more precisely"

    def construct(self):
        with self.beat(0):
            self.cue("Put the towel", FadeIn(tx("``the left side hangs down a bit further''", 32, at=(0, 2.7))))
        with self.beat(1):
            a = pic((-4.8, .9), towel((-4.8, 1), 0), INK)
            self.show(a, tx("now", 28, at=(-4.8, -.35)))
            g = box("image generator, 14 billion", (0, .9), 4.4, 1, PURPLE, 30)
            self.cue("from the recording itself", FadeIn(tx("training: a later image of the recording", 28, DIM, (0, -.35))))
            self.cue("an image generator", FadeIn(g), GrowArrow(Arrow([-3.3, .9, 0], [-2.3, .9, 0], buff=0, color=DIM)))
            self.cue("draws the goal", FadeIn(pic((4.8, .9), towel((4.8, 1), .5), GREEN), tx("goal, new every 4 s", 28, GREEN, (4.8, -.35))), GrowArrow(Arrow([2.3, .9, 0], [3.3, .9, 0], buff=0, color=DIM)))
        with self.beat(2):
            self.cue("So one model imagines", FadeIn(tx("one imagines what it should look like", 32, PURPLE, (-3.4, -1.3))))
            self.cue("The other works out", FadeIn(tx("the other works out how to get there", 32, GREEN, (3.4, -1.3))))
        with self.beat(3):
            self.cue("a way around the lack", FadeIn(tx("the generator has learned from countless pictures, not from robots", 34, YELLOW, (0, -2.4))))


class S06(F):
    section, heading = 6, "Leave out what you'd like to rely on"

    def construct(self):
        N, V = form([("task", "always there", INK), ("goal image", "in 25\\% of examples", GREEN), ("all labels", "missing in 15\\%", YELLOW), ("each label alone", "missing in 5\\%", YELLOW), ("memory: 6 images", "missing in 30\\%", RED)], (-2.6, 2.4), 7, .68)
        with self.beat(0):
            self.cue("a long form", FadeIn(N, V[0]))
        with self.beat(1):
            self.cue("in a quarter of the", FadeIn(V[1]))
            self.cue("fifteen percent", FadeIn(V[2]))
            self.cue("each one now and then", FadeIn(V[3]))
            self.cue("without a label", FadeIn(lines("by-product: the version", "``without a label''", size=30, color=YELLOW, at=(4, 1), left=False)))
        with self.beat(2):
            I = VGroup(*[Rectangle(width=.9, height=.65, color=BLUE, stroke_width=3, fill_color=PANEL, fill_opacity=1) for _ in range(6)]).arrange(RIGHT, buff=.15).move_to([-2.9, -1.7, 0])
            self.cue("up to six earlier", FadeIn(I, tx("one image per second", 28, BLUE, (2.5, -1.7))))
            self.cue("thirty percent", FadeIn(V[4]), I.animate.set_opacity(.15))
            self.cue("copy its own past", FadeIn(tx("otherwise it copies its own past, like RT-1 and Octo", 32, RED, (0, -2.45))))
        with self.beat(3):
            self.cue("Leaving out is a tool", FadeIn(tx("leaving out decides what the model may lean on", 36, GREEN, (0, -3.2))))


class S07(F):
    section, heading = 7, "While it's thinking"

    def construct(self):
        f = lambda x: .45 * np.sin(x * .8) + .06 * x
        def pl(y, new, lock):
            xs = np.linspace(-5.5, 0, 40)
            old = poly([[x, y + f(x), 0] for x in xs], BLUE, 6)
            xn = np.linspace(-1.4 if lock else 0, 5.5, 40)
            n = poly([[x, y + new(x), 0] for x in xn], GREEN if lock else RED, 6)
            return old, n
        with self.beat(0):
            self.cue("two hundred and forty", FadeIn(tx("5 billion parameters: 240 ms = 12 steps at 50 Hz", 34, YELLOW, (0, 2.8))))
            o, n = pl(1.25, lambda x: f(x) + .5, False)
            self.cue("with the old plan", Create(o), FadeIn(tx("old plan", 26, BLUE, (-6.2, 1.5))))
        with self.beat(1):
            self.cue("The movement jumps", Create(n), FadeIn(tx("jump", 32, RED, (.8, 1.05))))
            self.cue("throw away the expired", FadeIn(tx("UMI: throw away the expired steps", 28, DIM, (3.6, .75))))
        with self.beat(2):
            o2, n2 = pl(-.6, f, True)
            lk = Rectangle(width=1.4, height=1, color=YELLOW, stroke_width=4, fill_color=YELLOW, fill_opacity=.15).move_to([-.7, -.6 + f(-.7), 0])
            self.cue("already fixed", Create(o2), FadeIn(lk, tx("fixed: 0 to 12 steps", 28, YELLOW, (-.7, .35 - .1))))
            self.cue("joins on smoothly", Create(n2), FadeIn(tx("smooth", 32, GREEN, (4.2, -1.1))))
        with self.beat(3):
            self.cue("a flow over fifty steps", FadeIn(tx("flow over 50 steps in 5 integration steps, 15 or 25 carried out", 32, at=(0, -2.1))))
            self.cue("the gradient of the flow", FadeIn(tx("no flow gradient into the language model: there, actions are tokens", 32, PURPLE, (0, -2.8))))


class S08(F):
    section, heading = 8, "What comes out of it"

    def construct(self):
        with self.beat(0):
            self.cue("as well on the dexterous", FadeIn(tx("one general model: as good as the specialists trained with RL", 34, GREEN, (0, 2.7))))
            self.cue("even faster", FadeIn(tx("laundry and boxes: even faster", 30, DIM, (0, 2.1))))
        with self.beat(1):
            self.cue("The UR5", FadeIn(arm(at=(-5.2, -.7), scale=1), tx("UR5: no demonstration of this", 28, YELLOW, (-4.2, -1.15))))
            h = HBars([("$\\pi_{0.7}$", 80, GREEN, "80\\%"), ("people by hand", 80.6, BLUE, "80.6\\%")], (2.6, .5), 4, .6, .95, 80.6, 32)
            self.cue("eighty percent of cases", *h.grow(0))
            self.cue("eighty-one percent", *h.grow(1))
        with self.beat(2):
            self.cue("sixty to eighty", FadeIn(box("new: 60 to 80\\%", (-3, -2), 4.6, .9, YELLOW, 34)))
            self.cue("over ninety", FadeIn(box("known: often over 90\\%", (3, -2), 4.6, .9, GREEN, 34)))
        with self.beat(3):
            self.cue("nobody can say for certain", FadeIn(tx("but with such large datasets: what does ``new'' even mean?", 32, at=(0, -3))))


class S09(F):
    section, heading = 9, "The thread through the cluster"

    def construct(self):
        L = [("RT-1", "actions as a choice", "R T one"), ("RT-2", "a language model that acts", "R T two"), ("Open X", "data from everybody", "Open X"), ("Octo", "modular", "Octo"), ("OpenVLA", "open", "OpenVLA"), ("$\\pi_0$", "flow", "Pi zero: flow"), ("$\\pi_{0.5}$", "into strange homes", "Pi zero point five"), ("$\\pi_{0.7}$", "you can steer it", "a model that you can steer")]
        with self.beat(0):
            for i, (n, s, ph) in enumerate(L):
                x, y = -4.8 + 3.2 * (i % 4), 2.2 - 1.35 * (i // 4)
                self.cue(ph, FadeIn(box(n, (x, y), 2.6, .7, BLUE if i < 7 else YELLOW, 32), tx(s, 24, DIM, (x, y - .55))), t=.4)
        with self.beat(1):
            E = [r"\pi(a\mid o", r",\ \ell", r",\ \hat\ell", r",\ g,m,c", r")"]
            e = eq(*E, size=60, color=YELLOW, at=(0, -.8))
            self.cue("First, just the image", FadeIn(e[0], e[4]))
            self.cue("Then a sentence", FadeIn(e[1]))
            self.cue("a self-written sentence", FadeIn(e[2]))
            self.cue("a whole form", FadeIn(e[3]))
        with self.beat(2):
            self.cue("a person who coaches", FadeIn(tx("long tasks still need a person who coaches it", 32, DIM, (0, -1.8))))
        with self.beat(3):
            self.cue("before you throw away", FadeIn(tx("before you throw away bad data, try to describe it", 40, GREEN, (0, -2.8))))
