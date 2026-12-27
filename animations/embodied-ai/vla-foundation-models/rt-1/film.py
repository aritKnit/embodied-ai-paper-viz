"""RT-1: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/vla-foundation-models/rt-1.md
Build:   python tools/build_film.py rt-1 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "rt-1"
    domain = "embodied-ai"


def can(at, s=1.0, c=RED):
    return VGroup(RoundedRectangle(width=.42, height=.7, corner_radius=.08, stroke_width=0, fill_color=c, fill_opacity=1),
                  Line([-.21, .1, 0], [.21, .1, 0], color=INK, stroke_width=3)).scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Seventeen months in a kitchen"

    def construct(self):
        with self.beat(0):
            R = VGroup(*[arm((1.9, -.9, -.9), (-5.7 + .95 * i, 1.35), scale=.42) for i in range(13)])
            self.play(LaggedStart(*[FadeIn(r) for r in R], lag_ratio=.1), run_time=1.2)
            C = VGroup(*[Square(.5, color=FAINT, stroke_width=2, fill_color=BLUE, fill_opacity=0) for _ in range(17)]).arrange(RIGHT, buff=.12).move_to([0, .2, 0])
            self.cue("For seventeen months", FadeIn(C), t=.3)
            self.play(LaggedStart(*[c.animate.set_fill(BLUE, .8) for c in C], lag_ratio=.15), run_time=1.6)
            self.cue("In the end", FadeIn(big("130,000", "demonstrations, more than 700 instructions", YELLOW, (0, -1.6))))
        with self.beat(1):
            self.wipe()
            self.cue("a lot of varied data", FadeIn(box("varied data", (-4.3, 1.4), 3, 1, BLUE, 34)))
            self.cue("a network that can absorb it", FadeIn(box("a network that absorbs it", (0, 1.4), 4.4, 1, PURPLE, 34)))
            self.cue("abilities appear", FadeIn(box("new abilities", (4.5, 1.4), 3, 1, GREEN, 34)), *[GrowArrow(Arrow([a, 1.4, 0], [b, 1.4, 0], buff=0, color=DIM)) for a, b in ((-2.75, -2.25), (2.25, 2.95))])
        with self.beat(2):
            self.cue("Images from the internet", FadeIn(tx("an internet image: free", 34, BLUE, (-3.4, .2))))
            self.cue("A demonstration costs", FadeIn(tx("a demonstration: one minute of person and robot", 34, YELLOW, (2.2, -.45))))
        with self.beat(3):
            tb = Line([-4, -2.6, 0], [2.4, -2.6, 0], color="#a16207", stroke_width=10)
            c = VGroup(Circle(.3, stroke_width=0, fill_color=RED, fill_opacity=1), Line([0, 0, 0], [.28, 0, 0], color=INK, stroke_width=3)).move_to([-3, -2.25, 0])
            ck = VGroup(Circle(.55, color=YELLOW, stroke_width=5), Line([0, 0, 0], [0, .4, 0], color=YELLOW, stroke_width=5)).move_to([5, -2.2, 0])
            self.show(tb, c, ck)
            self.cue("While it's calculating", c.animate.shift(RIGHT * 4.9).rotate(-4.9 / .3), Rotate(ck[1], -TAU, about_point=ck[0].get_center()), t=2.6)


class S02(F):
    section, heading = 2, "A budget of a hundred milliseconds"

    def construct(self):
        with self.beat(0):
            b = Rectangle(width=10, height=.7, color=DIM, stroke_width=3).move_to([0, 2.2, 0])
            self.cue("three times a second", FadeIn(b, tx("one decision: 333 ms", 32, at=(0, 2.85))))
            n = Rectangle(width=3, height=.64, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-3.45, 2.2, 0])
            self.cue("a hundred milliseconds", GrowFromEdge(n, LEFT), FadeIn(tx("network: 100 ms", 28, BG, (-3.45, 2.2)), tx("camera, motors, the rest", 28, DIM, (1.5, 2.2))))
        with self.beat(1):
            im = VGroup(*[grid(9, 9, .13, (-5.8 + 1.4 * i, .8), BLUE, BLUE, .7, .03) for i in range(6)])
            self.cue("eighty-one tokens", FadeIn(im[0]), FadeIn(tx("81 tokens", 28, BLUE, (-5.8, -.1))))
            self.cue("the last six images", *[FadeIn(g) for g in im[1:]])
            self.cue("four hundred and eighty-six", FadeIn(tx("6 images: 486 tokens", 30, BLUE, (-1.8, -.1))))
            M = Square(2.6, stroke_width=2, color=RED, fill_color=RED, fill_opacity=.35).move_to([4.5, .1, 0])
            self.cue("two hundred and thirty-six thousand", GrowFromEdge(M, UL), FadeIn(tx("486 $\\times$ 486 = 236,196", 30, RED, (4.5, -1.55))))
        with self.beat(2):
            P = photo((-4.6, -1.9), 3, 2, [can((-.5, -.2), .8), gripper((.5, .1), .6)])
            self.show(P)
            self.cue("The can matters", Create(Circle(.42, color=YELLOW, stroke_width=5).move_to([-5.1, -2.1, 0])))
            self.cue("The gripper matters", Create(Circle(.42, color=YELLOW, stroke_width=5).move_to([-4.1, -1.8, 0])))
        with self.beat(3):
            self.cue("TokenLearner", FadeIn(tx("TokenLearner: 81 $\\to$ 8", 34, GREEN, (-.4, -1.3))))
            t = tokens(48, (-.2, -2), GREEN, .11, .025)
            self.cue("forty-eight tokens", FadeIn(t), FadeIn(tx("6 $\\times$ 8 = 48 tokens", 30, GREEN, (-.4, -2.5))))
            m = Square(2.6 * 48 / 486, stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to([4.5, -2.35, 0])
            self.cue("two thousand three hundred", FadeIn(m, tx("48 $\\times$ 48 = 2,304", 30, GREEN, (4.5, -2.85))))


class S03(F):
    section, heading = 3, "The eye that already knows the task"

    def construct(self):
        with self.beat(0):
            net = VGroup(*[Rectangle(width=.75, height=2.2 - .28 * i, color=BLUE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-3.4 + 1.1 * i, 1.4, 0]) for i in range(6)])
            self.cue("an EfficientNet", FadeIn(net, tx("EfficientNet, pretrained on photos", 30, BLUE, (-.6, 2.85))))
            s = box("instruction", (-5.9, -.4), 2.2, .8, YELLOW, 28)
            Ls = VGroup(*[VGroup(Line([x, -.75, 0], [x, .0, 0], color=DIM, stroke_width=4), Dot([x, -.38, 0], .12, color=YELLOW)) for x in [-3.4 + 1.1 * i for i in range(6)]])
            self.cue("the instruction is mixed", FadeIn(s, Ls))
            self.cue("Each channel is turned", *[l[1].animate.shift(UP * d) for l, d in zip(Ls, (.2, -.25, .3, -.1, .15, -.3))])
        with self.beat(1):
            self.cue("you destroy it", *[r.animate.set_stroke(RED) for r in net], t=.4)
            self.cue("the new layers start at zero", *[r.animate.set_stroke(BLUE) for r in net], *[l[1].animate.move_to([l[0].get_x(), -.38, 0]) for l in Ls])
            self.cue("The factor is one", FadeIn(eq(r"(1+W_\gamma z)\odot F+W_\beta z,\quad W_\gamma=W_\beta=0", size=42, color=GREEN, at=(0, -1.5))))
        with self.beat(2):
            self.cue("it's silent at the beginning", FadeIn(tx("a new part in an old network starts out silent", 34, GREEN, (0, -2.3))))
        with self.beat(3):
            self.wipe()
            P = photo((-4.7, .9), 3.2, 2.2, [can((-.6, -.2), .9), gripper((.6, .1), .7), cup((0, -.4), .5)])
            self.show(P)
            rng = np.random.default_rng(3)
            H = VGroup()
            for k in range(8):
                c = rng.uniform(.5, 5.5, 2)
                H.add(heat([[np.exp(-((r - c[0]) ** 2 + (q - c[1]) ** 2) / 1.6) for q in range(7)] for r in range(7)], .19, (-1.1 + 1.6 * (k % 4), 1.75 - 1.6 * (k // 4))))
            self.cue("eight attention maps", LaggedStart(*[FadeIn(h) for h in H], lag_ratio=.15), t=1.2)
            T_ = tokens(8, (1.3, -1.1), GREEN, .5, .2)
            self.cue("a weighted average", LaggedStart(*[TransformFromCopy(h, t) for h, t in zip(H, T_)], lag_ratio=.1), FadeIn(eq(r"t_k=\sum_{ij}\alpha^k_{ij}F_{ij}", size=44, at=(-4.4, -1.2))), t=1.3)
            self.cue("where something is", FadeIn(tx("spatial softmax: where", 34, DIM, (-3.4, -2.4))))
            self.cue("what is there", FadeIn(tx("TokenLearner: what", 34, GREEN, (3, -2.4))))


class S04(F):
    section, heading = 4, "Actions as a choice"

    def construct(self):
        with self.beat(0):
            g = VGroup(tokens(7, (0, 0), BLUE, .75, .12), tokens(3, (0, 0), YELLOW, .75, .12), tokens(1, (0, 0), GREEN, .75, .12)).arrange(RIGHT, buff=.6).move_to([0, 2.2, 0])
            for m, s, ph in zip(g, ("arm", "base", "who moves"), ("Seven for the arm", "Three for the base", "And one that says")):
                self.cue(ph, FadeIn(m, tx(s, 30, m[0].get_fill_color(), (m.get_x(), 1.45))))
        pl = Plot((0, 256), (0, 1.1), 6, 2, (-3.2, -.4), xt=(0, 255), x="bin")
        f = lambda x: .8 * np.exp(-((x - 60) / 13) ** 2) + np.exp(-((x - 190) / 13) ** 2)
        with self.beat(1):
            xs = np.arange(4, 256, 8)
            bars = VGroup(*[Rectangle(width=.14, height=max(.02, f(x) * 2 / 1.1), stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to(pl.p(x, 0), aligned_edge=DOWN) for x in xs])
            self.cue("two hundred and fifty-six bins", FadeIn(pl, bars))
            self.cue("a classification", FadeIn(tx("256 bins, choose one", 30, BLUE, (-3.2, .95))))
        h = HBars([("known, bins", 97, GREEN), ("known, regression", 68, RED), ("distractors, bins", 83, GREEN), ("distractors, regr.", 37, RED)], (3.6, -.4), 2.2, .42, .62, 97, 27)
        with self.beat(2):
            self.cue("ninety-seven to sixty-eight", *h.grow(0), *h.grow(1))
            self.cue("eighty-three to thirty-seven", *h.grow(2), *h.grow(3))
        with self.beat(3):
            self.cue("here or there", *[Create(Circle(.3, color=GREEN, stroke_width=5).move_to(pl.p(x, .45))) for x in (60, 190)])
            m = pl.p(128, 0)
            self.cue("in the middle", FadeIn(Line(m, m + UP * 1.2, color=RED, stroke_width=6)), FadeIn(tx("a single number: the middle, which nobody does", 34, RED, (0, -2.7))))


class S05(F):
    section, heading = 5, "All at once, or one after the other?"

    def construct(self):
        with self.beat(0):
            a = eq(r"\text{RT-2:}\ \sum_d\log p_\theta(a^d\mid o,a^{<d})", size=42, color=PURPLE, at=(-3.3, 2.3))
            b = eq(r"\text{RT-1:}\ \sum_{d=1}^{11}\log p_\theta(a^d\mid o)", size=42, color=YELLOW, at=(3.5, 2.3))
            self.cue("one after the other", FadeIn(a))
            self.cue("all eleven at the same time", FadeIn(b))
        with self.beat(1):
            def tab(x, v, c):
                g = VGroup(*[VGroup(Square(.9, color=DIM, stroke_width=2, fill_color=c, fill_opacity=.85 * w), tx(f"{w:g}", 26, INK).move_to([0, 0, 0])).move_to([x + .95 * (i % 2), .7 - .95 * (i // 2), 0]) for i, w in enumerate(v)])
                g.add(tx("clockwise", 22, DIM, (x - .1, 1.35)), tx("anti", 22, DIM, (x + .95, 1.35)), tx("left", 24, DIM, (x - .85, .7)), tx("right", 24, DIM, (x - .85, -.25)))
                return g
            A = tab(-4, (.5, 0, 0, .5), GREEN)
            self.cue("Suppose half", FadeIn(A, tx("what people do", 30, GREEN, (-3.6, -1.15))))
            B = tab(2.9, (.25,) * 4, RED)
            self.cue("Independent choices", FadeIn(B, tx("independent choices", 30, RED, (3.3, -1.15))), GrowArrow(Arrow([-1.9, .2, 0], [1.1, .2, 0], buff=0, color=DIM)))
            self.cue("Nobody ever did that", Create(Circle(.42, color=RED, stroke_width=6).move_to([3.85, .7, 0])))
        with self.beat(2):
            self.wipe()
            h = HBars([("all at once", 15, YELLOW, "15 ms"), ("one after the other", 36, PURPLE, "36 ms")], (0, 1.9), 5, .55, .8, 36, 32)
            self.cue("thirty-six milliseconds", *h.grow(1))
            self.cue("instead of fifteen", *h.grow(0))
            k = HBars([("all at once", 97, YELLOW, "97\\%"), ("one after the other", 85, PURPLE, "85\\%")], (0, 0), 5, .55, .8, 97, 32)
            self.cue("eighty-five instead", *k.grow(0), *k.grow(1))
        with self.beat(3):
            self.cue("Perhaps it's", FadeIn(tx("a guess: it sees its own last actions, and copies itself", 34, RED, (0, -1.7))))
            self.cue("a well-known disease", FadeIn(tx("causal confusion (not proven in the paper)", 28, DIM, (0, -2.4))))


class S06(F):
    section, heading = 6, "The policy and its loss"

    def construct(self):
        with self.beat(0):
            self.cue("a product of eleven", FadeIn(eq(r"\pi_\theta(a|o)=\prod_{d=1}^{11}p_\theta(a^d\mid o)", size=48, at=(0, 2.2))))
            self.cue("a sum of eleven logarithms", FadeIn(tx("$\\log\\pi$ is exact and free", 32, GREEN, (0, 1.25))))
        with self.beat(1):
            self.cue("The loss is", FadeIn(eq(r"\mathcal L=-\,\mathbb E_{(o,a)\sim\mathcal D}\sum_{d=1}^{11}\log p_\theta(\mathrm{bin}(a^d)\mid o_{t-5:t},\ell)", size=44, color=YELLOW, at=(0, .3))))
            fl = [("6 images", BLUE), ("6 $\\times$ 81", BLUE), ("48 tokens", GREEN), ("8 layers", PURPLE), ("11 $\\times$ 256", YELLOW)]
            bs, ar = flow([f[0] for f in fl], -1.2, 2.1, .9, .5, [f[1] for f in fl], 30)
            self.cue("The transformer has eight", FadeIn(bs, ar))
            self.cue("thirty-five million", FadeIn(tx("eye 16 M + transformer 19 M = 35 M parameters", 32, at=(0, -2.1))))
        with self.beat(2):
            self.cue("Without the history", FadeIn(tx("one image instead of six: 83 $\\to$ 50 with distractors", 34, RED, (0, -2.75))))
            self.cue("a single image isn't a state", FadeIn(tx("a single image isn't a state", 32, YELLOW, (0, -3.35))))


class S07(F):
    section, heading = 7, "Does it hold up?"

    def construct(self):
        with self.beat(0):
            h = HBars([("RT-1", 97, YELLOW, "97"), ("BC-Z", 72, DIM, "72"), ("Gato", 65, DIM, "65")], (-3.3, 1.3), 3.2, .5, .8, 97, 32)
            self.show(tx("known instructions", 30, DIM, (-3.3, 2.8)), t=.3)
            self.play(*h.grow(0))
            self.cue("BC-Z gets", *h.grow(1), *h.grow(2))
            k = HBars([("known", 97, YELLOW, "97"), ("new instructions", 76, YELLOW, "76"), ("new background", 59, YELLOW, "59")], (3.3, 1.3), 2.6, .5, .8, 97, 32)
            self.show(tx("RT-1 only", 30, DIM, (3.3, 2.8)), t=.3)
            self.cue("seventy-six", *k.grow(0), *k.grow(1))
            self.cue("fifty-nine", *k.grow(2))
        with self.beat(1):
            t = table([("with SayCan as the planner", "kitchen 1", "kitchen 2"), (("RT-1", YELLOW), ("67\\%", GREEN), ("67\\%", GREEN)), ("BC-Z", "53\\%", ("13\\%", RED)), ("Gato", "33\\%", ("0\\%", RED))], (0, -1.3), (5, 2.4, 2.4), .6, 32)
            self.cue("Then combine it", FadeIn(t[0]))
            self.cue("sixty-seven percent", FadeIn(t[1][0], t[1][1]))
            self.cue("also sixty-seven", FadeIn(t[1][2]))
            self.cue("The others collapse", FadeIn(t[2], t[3]))
        with self.beat(2):
            self.cue("every link holds", FadeIn(tx("a chain of ten steps only holds if every link holds", 34, YELLOW, (0, -3.1))))


class S08(F):
    section, heading = 8, "Quantity or variety?"

    def construct(self):
        def R(x, w, h, c, s):
            return VGroup(Rectangle(width=w, height=h, color=c, stroke_width=3, fill_color=c, fill_opacity=.45).move_to([x, .55, 0], aligned_edge=DOWN), tx(s, 30, c, (x, .15)))
        with self.beat(0):
            self.show(R(-4.4, 2.8, 1.9, BLUE, "all the data"), tx("tasks wide, repeats high", 26, DIM, (-4.4, 2.8)))
            self.cue("half of all demonstrations", FadeIn(R(0, 2.8, .95, YELLOW, "half the data")))
            self.cue("a quarter of the tasks", FadeIn(R(4.4, 2.1, 1.9, RED, "3/4 of the tasks")))
            self.cue("almost all of the data", FadeIn(tx("97\\% of the data", 26, DIM, (4.4, 2.8))))
        t = table([("", "100\\%", "51\\% of data", "75\\% of tasks"), ("new instructions", "76", "52", "67"), ("distractors", "83", "--", "42")], (0, -.95), (3.4, 2.2, 2.8, 2.8), .6, 32)
        with self.beat(1):
            self.cue("Halving the data", FadeIn(t[0], t[1][0], t[1][1]))
            self.cue("to fifty-two", FadeIn(t[1][2]))
            self.cue("sixty-seven for new", FadeIn(t[1][3]))
            self.cue("eighty-three to forty-two", FadeIn(t[2]))
        with self.beat(2):
            self.cue("variety is worth more", FadeIn(tx("variety is worth more than quantity", 38, GREEN, (0, -2.25))))
        with self.beat(3):
            self.cue("a completely different robot arm", FadeIn(tx("with data from another arm: its bin picking 22 $\\to$ 39, own tasks $-2$", 32, BLUE, (0, -3))))


class S09(F):
    section, heading = 9, "What it can't do"

    def construct(self):
        with self.beat(0):
            for i, (s, c, ph) in enumerate((("not better than the people", RED, "So it doesn't get better"), ("no movement that nobody showed", RED, "A movement that nobody"), ("pick, place, open", GREEN, "And the tasks are"), ("no threading, no folding", RED, "No threading"))):
                self.cue(ph, FadeIn(tx(s, 36, c, (0, 2.5 - .65 * i))))
        with self.beat(1):
            self.wipe()
            B = Square(4.2, stroke_width=0, fill_color=PURPLE, fill_opacity=.5).move_to([1.6, .5, 0])
            d = 4.2 * np.sqrt(35 / 55000)
            s = Square(d, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-3.4, .5, 0])
            self.cue("Collect broadly", FadeIn(s, tx("RT-1: 35 million", 32, YELLOW, (-3.4, -.1))))
            self.cue("a huge, pretrained one", GrowFromCenter(B), FadeIn(tx("RT-2: 55 billion", 34, at=(1.6, .5))))
        with self.beat(2):
            self.cue("in a hundred milliseconds", FadeIn(tx("what can it do in a hundred milliseconds?", 42, YELLOW, (0, -2.6))))
