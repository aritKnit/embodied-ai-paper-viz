"""V-JEPA 2: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/v-jepa-2.md
Build:   python tools/build_film.py v-jepa-2 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "v-jepa-2"
    domain = "embodied-ai"


def tree(at, n=70, seed=1):
    rng = np.random.default_rng(seed)
    L = VGroup(*[Ellipse(width=.2, height=.11, stroke_width=0, fill_color=GREEN, fill_opacity=.85).rotate(rng.uniform(0, PI)).move_to([1.05 * np.sqrt(r) * np.cos(a), .85 * np.sqrt(r) * np.sin(a) + 1.2, 0]) for r, a in zip(rng.uniform(0, 1, n), rng.uniform(0, TAU, n))])
    return VGroup(Rectangle(width=.22, height=1.1, stroke_width=0, fill_color="#6b4a2f", fill_opacity=1), L).move_to([*at, 0])


def feat(at, c=BLUE, n=8, seed=0, w=.3):
    rng = np.random.default_rng(seed)
    return VGroup(*[Rectangle(width=w, height=.17, color=BG, stroke_width=1, fill_color=c, fill_opacity=.25 + .7 * v) for v in rng.uniform(0, 1, n)]).arrange(DOWN, buff=.02).move_to([*at, 0])


def clip(at, hide=(), s=.42):
    g = VGroup()
    for j in range(4):
        for i in range(6):
            c = "#23476b" if j < 3 else "#3a2f25"
            if (i, j) in ((1, 1), (2, 1), (1, 2), (2, 2)):
                c = GREEN
            if (i, j) == (4, 2):
                c = RED
            h = (i, j) in hide
            g.add(Square(s, color=BG, stroke_width=1, fill_color=DIM if h else c, fill_opacity=1).move_to([i * s, -j * s, 0]))
    return g.move_to([*at, 0])


class S01(F):
    section, heading = 1, "Leaves in the wind"

    def construct(self):
        t = tree((-3.8, 1.2))
        g = Line([-6.2, -.2, 0], [-.6, -.2, 0], color=DIM, stroke_width=4)
        b = Circle(.17, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-1, 0, 0])
        rng = np.random.default_rng(2)
        with self.beat(0):
            self.show(t, g)
            self.cue("Every single leaf", *[l.animate(rate_func=there_and_back).shift([rng.normal(.08, .06), rng.normal(0, .05), 0]).rotate(rng.normal(0, .5)) for l in t[1]], t=1.4)
            self.cue("many pixels", FadeIn(tx("effort goes where the pixels are: the leaves", 30, GREEN, (3, 2.3))))
        with self.beat(1):
            self.cue("a ball rolls", FadeIn(b), t=.3)
            self.play(b.animate.move_to([-1.9, 0, 0]), run_time=.8)
            self.cue("the only thing", FadeIn(tx("what matters: the ball", 30, RED, (3, 1.6))), Create(Circle(.33, color=YELLOW, stroke_width=4).move_to([-1.9, 0, 0])))
        with self.beat(2):
            self.cue("Or it drew them blurred", FadeIn(tx("a model that draws: every leaf, or a blur", 30, DIM, (3, .9))))
        with self.beat(3):
            self.cue("You shouldn't predict the image", FadeIn(tx("don't predict the image", 40, DIM, (0, -1.5))))
            self.cue("what the image means", FadeIn(tx("predict what the image means", 44, YELLOW, (0, -2.4))))


class S02(F):
    section, heading = 2, "Covering up, and guessing the meaning"

    def construct(self):
        H = {(i, j) for i in (2, 3, 4) for j in (0, 1, 2)} | {(0, 2), (1, 3)}
        up, lo = clip((-5.2, 1.6), H), clip((-5.2, -1.2))
        with self.beat(0):
            self.cue("cover large parts", FadeIn(up))
            self.cue("An encoder sees", FadeIn(box("encoder", (-2.1, 1.6), 1.8, .9, BLUE, 30)), GrowArrow(Arrow([-3.8, 1.6, 0], [-3.05, 1.6, 0], buff=0, color=DIM)))
            self.cue("the predictor", FadeIn(box("predictor", (1.1, 1.6), 2, .9, PURPLE, 30)), GrowArrow(Arrow([-1.15, 1.6, 0], [.05, 1.6, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("Which features", FadeIn(feat((3.6, 1.6), PURPLE, 8, 3)), GrowArrow(Arrow([2.15, 1.6, 0], [3.3, 1.6, 0], buff=0, color=DIM)))
            self.cue("a second encoder", FadeIn(lo, box("second encoder", (-1.6, -1.2), 2.8, .9, GREEN, 30)), GrowArrow(Arrow([-3.8, -1.2, 0], [-3.05, -1.2, 0], buff=0, color=DIM)))
            self.cue("are the target", FadeIn(feat((3.6, -1.2), GREEN, 8, 4)), GrowArrow(Arrow([-.15, -1.2, 0], [3.3, -1.2, 0], buff=0, color=DIM)))
        with self.beat(2):
            self.cue("Foliage, moving", FadeIn(lines("``foliage,", "moving''", size=28, color=GREEN, at=(5.3, -1.2), left=False)))
        with self.beat(3):
            self.cue("the absolute difference", FadeIn(DoubleArrow([3.6, .75, 0], [3.6, -.35, 0], buff=0, color=YELLOW), tx("L1", 34, YELLOW, (4.2, .2))))
            self.cue("No image is ever painted", FadeIn(eq(r"\min\ \big\|P_\phi(\Delta_y,\,E_\theta(x))-\text{sg}\big(E_{\bar\theta}(y)\big)\big\|_1", size=44, at=(0, -2.9))))


class S03(F):
    section, heading = 3, "Why doesn't it cheat?"

    def construct(self):
        rng = np.random.default_rng(1)
        D = VGroup(*[Dot([-4.2 + rng.normal(0, .8), 1.1 + rng.normal(0, .55), 0], .06, color=BLUE) for _ in range(60)])
        with self.beat(0):
            self.show(D)
            self.cue("outputs the same vector", *[d.animate.move_to([-4.2, 1.1, 0]) for d in D], t=1)
            self.cue("Loss zero", FadeIn(tx("loss 0, nothing learned", 32, RED, (-4.2, -.4))))
        with self.beat(1):
            self.cue("That's called collapse", FadeIn(tx("collapse", 40, RED, (-4.2, 2.6))))
        with self.beat(2):
            self.cue("no gradient flows", FadeIn(tx("1. no gradient into the target", 32, YELLOW, (2.6, 2.6)), eq(r"\text{sg}\big(E_{\bar\theta}(y)\big)", size=42, at=(2.6, 1.8))))
            self.cue("it's a slow copy", FadeIn(tx("2. the target is a slow copy", 32, YELLOW, (2.6, .8)), eq(r"\bar\theta\leftarrow m\bar\theta+(1-m)\theta", size=42, at=(2.6, 0))))
            f = lambda x: .35 * np.sin(1.4 * x) + .1 * np.sin(5 * x)
            xs = np.linspace(0, 6, 200)
            ys = np.array([f(x) for x in xs]); sl = np.zeros(200)
            for i in range(1, 200):
                sl[i] = .96 * sl[i - 1] + .04 * ys[i]
            self.cue("chases after a target", Create(poly([[-.4 + x, -1.2 + y, 0] for x, y in zip(xs, ys)], BLUE, 4)), Create(poly([[-.4 + x, -1.2 + y, 0] for x, y in zip(xs, sl)], GREEN, 5)), FadeIn(tx("$\\theta$", 30, BLUE, (-.8, -.95)), tx("$\\bar\\theta$", 30, GREEN, (-.8, -1.45))), t=1.4)
        with self.beat(3):
            self.cue("Is that a proof", FadeIn(tx("not a proof: it works in practice", 30, DIM, (-3.6, -2.2))))
            self.cue("monitor the spread", FadeIn(tx("building it yourself? monitor the spread of the features", 34, GREEN, (0, -3))))


class S04(F):
    section, heading = 4, "A million hours"

    def construct(self):
        V = (84.2, 85.2, 86.7, 87.5, 88.2)
        N = ("start", "more data", "larger model", "longer training", "resolution")
        K = ("Over a million hours", "more data, a point", "one and a half", "a bit less", "Higher resolution")
        with self.beat(0):
            for i in range(5):
                h = .5 + .5 * (V[i] - 84.2)
                x = -5.4 + 1.75 * i
                self.cue(K[i], GrowFromEdge(Rectangle(width=1.5, height=h, stroke_width=0, fill_color=BLUE, fill_opacity=.45 + .12 * i).move_to([x, -.2, 0], aligned_edge=DOWN), DOWN), FadeIn(tx(f"{V[i]}", 28, BLUE, (x, h + .05)), tx(N[i], 22, DIM, (x, -.45))), t=.5)
            self.show(tx("average over video tests, \\% (axis cut)", 24, DIM, (-2, 2.85)), t=.3)
        with self.beat(1):
            self.cue("the encoder is frozen", FadeIn(box("encoder, frozen", (4.9, 2.2), 3, .8, DIM, 28)))
            self.cue("seventy-seven percent", FadeIn(tx("movements: 77.3\\%", 30, GREEN, (4.9, 1.2))))
            self.cue("eight times its size", FadeIn(tx("next action in the kitchen:", 28, at=(4.9, .5)), tx("39.7 against 27.6", 30, GREEN, (4.9, 0))))
        with self.beat(2):
            self.cue("No text, no captions", FadeIn(tx("no text, no captions: it only guessed what's behind the covers", 34, YELLOW, (0, -1.5))))
        with self.beat(3):
            self.cue("an observer", FadeIn(tx("an observer: it lacks an action", 38, RED, (0, -2.6))))


class S05(F):
    section, heading = 5, "Sixty-two hours for the hands"

    def construct(self):
        with self.beat(0):
            self.cue("train a new predictor", FadeIn(box("new predictor", (0, 2), 3, 1, PURPLE, 32)))
            self.cue("It gets the features", FadeIn(tx("features, arm position, action", 30, at=(-4.4, 2))), GrowArrow(Arrow([-2.1, 2, 0], [-1.55, 2, 0], buff=0, color=DIM)))
            self.cue("a quarter of a second", FadeIn(tx("features, 0.25 s later", 30, GREEN, (4.2, 2))), GrowArrow(Arrow([1.55, 2, 0], [2.3, 2, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("sixty-two hours", FadeIn(tx("62 h of a robot arm, failures included", 30, YELLOW, (0, 1))))
        with self.beat(2):
            self.cue("a million hours", FadeIn(Rectangle(width=10, height=.4, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-.6, .25, 0]), tx("1,000,000 h", 28, BG, (-.6, .25)), Line([-5.6, -.2, 0], [-5.6, -.55, 0], color=YELLOW, stroke_width=1.5), tx("62 h (even thinner than this line)", 26, YELLOW, (-3.2, -.38))))
        def row(y, n, real, c):
            C = VGroup(*[Circle(.24, color=GREEN if (i <= real) else RED, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-1 + 1.5 * i, y, 0]) for i in range(n)])
            return VGroup(C, *[Arrow([-.7 + 1.5 * i, y, 0], [.2 + 1.5 * i, y, 0], buff=0, color=c) for i in range(n - 1)])
        with self.beat(3):
            self.cue("always gets the real past", FadeIn(tx("one step from the truth", 28, GREEN, (-4.2, -1.4)), row(-1.4, 4, 3, GREEN)))
            self.cue("continue from its own", FadeIn(tx("two steps, from its own output", 28, RED, (-4.2, -2.2)), row(-2.2, 3, 0, RED)))
            self.cue("gets lost at the first", FadeIn(tx("or it gets lost at the first mistake of its own", 32, YELLOW, (0, -3.1))))


class S06(F):
    section, heading = 6, "Planning without a policy"

    def construct(self):
        with self.beat(0):
            self.show(tx("no policy, only a question", 38, YELLOW, (3.4, 2.7)))
        pl = Plot((-1, 1), (-1, 1), 4.6, 3.4, (-3.8, .7), x="$\\Delta x$", y="$\\Delta y$")
        opt = np.array([.2, -.4])
        rng = np.random.default_rng(7)
        with self.beat(1):
            self.cue("a photo of the goal", FadeIn(photo((2.2, 1.4), 1.8, 1.2, [cup((.3, -.1), .6)]), tx("goal photo", 26, GREEN, (2.2, .55))))
            self.cue("turns it into features", FadeIn(feat((4.2, 1.4), GREEN, 7, 1)), GrowArrow(Arrow([3.2, 1.4, 0], [3.9, 1.4, 0], buff=0, color=DIM)))
            self.cue("is called the energy", FadeIn(eq(r"\text{energy}=\big\|P(a;\,s,z)-z_g\big\|_1", size=40, at=(3.3, -.1))))
        with self.beat(2):
            c = pl.p(*opt)
            self.cue("search for the action", FadeIn(pl, *[Ellipse(width=4 * k, height=2.4 * k, color=BLUE, stroke_width=2.5, stroke_opacity=1 - .8 * k).move_to(c) for k in (.15, .3, .48, .66)]))
            Z = rng.normal(0, 1, (160, 2))
            def cl(m, s):
                return VGroup(*[Dot(pl.p(*np.clip(m + s * z, -1, 1)), .035, color=YELLOW) for z in Z])
            P = cl(np.zeros(2), .5)
            self.cue("Eight hundred random", FadeIn(P))
            for k, ph in enumerate(("Look at the best ones", "Draw new ones", "Ten rounds")):
                m = opt * (.5, .85, 1)[k]
                self.cue(ph, Transform(P, cl(m, (.3, .15, .05)[k])), t=.7)
            self.cue("Carry out the first", FadeIn(tx("act, look, search again", 32, GREEN, (3.4, -1.1))))
        with self.beat(3):
            self.cue("the policy is an optimisation", FadeIn(eq(r"\hat a_{1:T}=\arg\min_{a_{1:T}}\big\|P(a_{1:T};s_k,z_k)-z_g\big\|_1", size=44, color=YELLOW, at=(1.2, -2.5))))
            self.cue("Only a new photo", FadeIn(tx("a new goal: only a new photo", 30, GREEN, (0, -3.3))))


class S07(F):
    section, heading = 7, "Sixteen seconds"

    def construct(self):
        def watch(x, frac, c):
            return VGroup(Circle(.75, color=INK, stroke_width=5), Sector(radius=.68, angle=-TAU * frac, start_angle=PI / 2, stroke_width=0, fill_color=c, fill_opacity=.7), Line([0, .75, 0], [0, .95, 0], color=INK, stroke_width=8)).move_to([x, 1.8, 0])
        with self.beat(0):
            self.cue("eight thousand questions", FadeIn(tx("V-JEPA 2: 8,000 questions", 32, GREEN, (-3.4, .6))))
            self.cue("Sixteen seconds", FadeIn(watch(-3.4, 16 / 240, GREEN), tx("16 s", 36, GREEN, (-1.9, 1.8))))
            self.cue("two thousandths", FadeIn(eq(r"\frac{16\ \mathrm s}{800\cdot10}=2\ \text{ms}", size=42, at=(-3.4, -.3))))
        with self.beat(1):
            self.cue("a video model that draws", FadeIn(tx("Cosmos: 800 questions", 32, RED, (3.4, .6))))
            self.cue("four minutes", FadeIn(watch(3.4, 1, RED), tx("240 s", 36, RED, (5, 1.8))))
            self.cue("Three tenths of a second", FadeIn(eq(r"\frac{240\ \mathrm s}{80\cdot10}=300\ \text{ms}", size=42, at=(3.4, -.3))))
        with self.beat(2):
            h = HBars([("V-JEPA 2", 80, GREEN, "80\\%"), ("Cosmos", 0, RED, "0\\%")], (-.6, -1.75), 5, .45, .65, 100, 30)
            self.cue("eighty percent", *h.grow(0), FadeIn(tx("putting the cup down", 26, DIM, (5, -1.75))))
            self.cue("zero", *h.grow(1))
        with self.beat(3):
            self.cue("paint the wallpaper", FadeIn(tx("you don't have to paint the wallpaper", 34, YELLOW, (0, -2.75))))
            self.cue("a thinker, not a juggler", FadeIn(tx("a thinker, not a juggler", 30, DIM, (0, -3.3))))


class S08(F):
    section, heading = 8, "In two unknown laboratories"

    def construct(self):
        with self.beat(0):
            self.show(tx("one ordinary camera, not calibrated, no additional training", 32, YELLOW, (0, 2.85)))
        h = HBars([("reach", 100, GREEN, "100\\%"), ("grasp the cup", 65, BLUE, "65\\%"), ("grasp the box", 25, RED, "25\\%"), ("cup: pick up, put down", 80, GREEN, "80\\%"), ("Octo, same task", 15, DIM, "15\\%")], (.4, 1.1), 5, .42, .62, 100, 28)
        with self.beat(1):
            for i, ph in enumerate(("Reaching for a place", "sixty-five percent", "only twenty-five", "eighty percent", "fifteen")):
                self.cue(ph, *h.grow(i))
        with self.beat(2):
            G = [photo((-3.6 + 3.6 * i, -1.7), 2, 1.15, [cup((-.5 + .5 * i, (-.15, .2, -.15)[i]), .5), gripper((-.5 + .5 * i, (.25, .5, .3)[i]), .35, .7)]) for i in range(3)]
            self.cue("at the object", FadeIn(G[0]), t=.4)
            self.cue("holding it", FadeIn(G[1]), t=.4)
            self.cue("at the target", FadeIn(G[2]), t=.4)
            self.cue("by a human being", FadeIn(tx("three goal photos: the long planning is done by a person", 30, YELLOW, (0, -2.6))))
        with self.beat(3):
            self.cue("one step ahead", FadeIn(tx("the plan itself looks one step ahead", 30, RED, (0, -3.2))))


class S09(F):
    section, heading = 9, "What's missing"

    def construct(self):
        with self.beat(0):
            self.cue("One weakness is telling", FadeIn(tx("base not visible? then what does ``forward'' mean?", 32, RED, (0, 2.7))))
        with self.beat(1):
            self.cue("Tidy up", FadeIn(tx("goals are photos. ``Tidy up'' isn't a photo.", 32, RED, (0, 2))))
        with self.beat(2):
            self.cue("separate understanding from", FadeIn(tx("separate understanding from drawing", 42, YELLOW, (0, 1))))
        with self.beat(3):
            self.cue("take the opposite side", FadeIn(VGroup(RoundedRectangle(width=5.4, height=2.2, corner_radius=.15, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1), tx("features", 38, BLUE).shift(UP * .6), tx("leave out what doesn't matter", 28).shift(DOWN * .05), tx("V-JEPA 2", 26, DIM).shift(DOWN * .65)).move_to([-3.2, -1.5, 0])))
            self.cue("in a good film", FadeIn(VGroup(RoundedRectangle(width=5.4, height=2.2, corner_radius=.15, color=GREEN, stroke_width=4, fill_color=PANEL, fill_opacity=1), tx("pixels", 38, GREEN).shift(UP * .6), tx("in a good film the action is there", 28).shift(DOWN * .05), tx("Video Policy, Cosmos Policy, DreamZero", 24, DIM).shift(DOWN * .65)).move_to([3.2, -1.5, 0])))
