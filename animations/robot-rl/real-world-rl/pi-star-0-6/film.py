"""pi*0.6: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/real-world-rl/pi-star-0-6.md
Build:   python tools/build_film.py pi-star-0-6 -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "pi-star-0-6"


class S01(F):
    section, heading = 1, "The model that never gets better"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("fold laundry", "fold laundry"), ("build boxes", "build boxes"), ("make coffee", "make coffee"))):
                self.cue(ph, FadeIn(box(n, (-4.2 + 4.2 * i, 2.2), 3.6, 1, BLUE, 36)), t=.35, lead=.1)
            self.cue("Seven times out of", FadeIn(*[(tick if i in (0, 1, 3, 4, 5, 7, 9) else cross)((-4 + .9 * i, 1), GREEN if i in (0, 1, 3, 4, 5, 7, 9) else RED) for i in range(10)]))
        p = Plot((0, 10), (0, 1), 9, 2.4, (0, -1.6), "one day (illustration)", "quality")
        with self.beat(1):
            self.cue("runs for a day", FadeIn(p), Create(p.fn(lambda x: .55, BLUE, 6)), t=1.8)
            self.cue("the same mistakes tomorrow", FadeIn(tx("same mistakes tomorrow", 32, RED).move_to(p.p(7.6, .35))))
        with self.beat(2):
            pass
        with self.beat(3):
            self.cue("with small networks", Create(p.fn(lambda x: 1 - .95 * np.exp(-x / 1.4), GREEN, 6)), FadeIn(tx("small network, RL", 32, GREEN).move_to(p.p(4.4, .8))))


class S02(F):
    section, heading = 2, "Why the normal tools don't fit"

    def construct(self):
        with self.beat(0):
            e = eq(r"\frac{\pi_{\text{new}}(a\mid s)}{\pi_{\text{old}}(a\mid s)}", size=52, color=RED, at=(-4, 1.7))
            self.cue("divided by the old", FadeIn(e, tx("PPO needs", 32, DIM, (-4, 3))))
            t = table([("flow model", ""), ("sample", ""), ("train", ""), ("probability", "")], (3, 1.2), (3.6, 1.6), .85, 38)
            self.cue("flow matching", FadeIn(t))
            for i, ph, m in ((1, "You can sample", tick), (2, None, tick), (3, "very expensive", cross)):
                k = m((t[0][-1].get_right()[0] - .8, t[i][0].get_y()))
                self.cue(ph, FadeIn(k)) if ph else self.play(FadeIn(k), run_time=.3)
        with self.beat(1):
            self.cue("tiny steps", FadeIn(tx("approximate PPO: only tiny steps, hardly any change", 34, RED, (0, -1.2))))
        with self.beat(2):
            self.wipe()
            rng = np.random.default_rng(5)
            w = np.exp(3.2 * rng.normal(0, 1, 90))
            w = np.clip(w / np.sort(w)[-4], .003, 1)
            D = VGroup(*[Dot([rng.uniform(-5.8, 5.8), rng.uniform(-1.3, 1.9), 0], color=BLUE, radius=.13) for _ in w])
            self.cue("Copy good actions", FadeIn(D), FadeIn(tx("weighted imitation (illustration)", 34, DIM, (0, 2.8))))
            self.cue("almost no weight", *[d.animate.scale(max(.12, 2.4 * np.sqrt(v))).set_opacity(max(.18, v)) for d, v in zip(D, w)], t=1.3)
            self.cue("the result was slow", FadeIn(tx("most of the data ignored, careful and slow", 36, RED, (0, -2.1))))
        with self.beat(3):
            self.cue("uses all of the data", FadeIn(tx("wanted: all the data, no probability", 38, GREEN, (0, -3.1))))


class S03(F):
    section, heading = 3, "One extra word"

    def construct(self):
        a, b = tx("fold the t-shirt.\\quad", 44, at=(-3, 2.2)), tx("Advantage: positive", 44, GREEN, (2.4, 2.2))
        c = tx("Advantage: negative", 44, RED, (2.4, 1.4))
        with self.beat(0):
            self.show(a)
            self.cue("Advantage: positive", FadeIn(b))
            self.cue("Advantage: negative", FadeIn(c))
        with self.beat(1):
            self.cue("with the ordinary loss", FadeIn(tx("ordinary imitation, ordinary loss", 34, DIM, (0, .5))))
            self.cue("you always write", FadeOut(c), Circumscribe(b, color=GREEN))
        with self.beat(2):
            self.cue("Decision Transformer", FadeIn(tx("Decision Transformer: one label for the whole attempt", 34, BLUE, (0, -.4))))
        with self.beat(3):
            col = "GGRGRRGGRR"
            S = VGroup(*[Line([-5.4 + 1.02 * i, -1.6, 0], [-4.42 + 1.02 * i, -1.6, 0], color=GREEN if k == "G" else RED, stroke_width=16) for i, k in enumerate(col)])
            self.cue("this particular second", LaggedStart(*[Create(s) for s in S], lag_ratio=.15), FadeIn(cross((5.6, -1.6))), t=1.6)
            self.cue("A brilliant move", GrowArrow(Arrow([-5.4 + 6.63 + .5, -2.9, 0], [-5.4 + 6.63 + .5, -1.8, 0], buff=0, color=GREEN)), FadeIn(tx("a good second in a failed attempt", 34, GREEN, (1.6, -3.25))))


class S04(F):
    section, heading = 4, "The judge"

    def construct(self):
        p = Plot((0, 10), (-1, 0), 6, 3.2, (-3.2, .5), "time (illustration)", r"value ($0$: done)", yt=(-1,))
        f = lambda x: -.9 + .11 * x if x < 5 else (-.35 - .3 * (x - 5) / .5 if x < 5.5 else -.65 + .13 * (x - 5.5))
        with self.beat(0):
            self.show(p)
        with self.beat(1):
            self.cue("Minus one for each", FadeIn(tx(r"$-1$ per step, $0$ if it worked,\\a large penalty if it didn't", 32, DIM, (-3.2, -2.35))))
            self.cue("minus the time", Create(p.fn(f, GREEN, 6)), t=1.8)
        b = Plot((-1, 0), (0, 1.1), 5, 3.2, (3.8, .5), "value", "201 boxes", xt=(-1, 0))
        xs = np.linspace(-1, 0, 51)

        def hist(g, c):
            w = 5 / 51
            return VGroup(*[Rectangle(width=w * .8, height=max(.01, 3.2 / 1.1 * g(x)), stroke_width=0, fill_color=c, fill_opacity=.9).move_to(b.p(x * .98 - .01, 0), aligned_edge=DOWN) for x in xs])
        h = hist(lambda x: np.exp(-(x + .4) ** 2 / .006), BLUE)
        with self.beat(2):
            self.cue("Two hundred and one", FadeIn(b, h))
            self.cue("a t-shirt that's just", FadeIn(p.dot(5.25, f(5.25), YELLOW, .15)), Transform(h, hist(lambda x: .75 * np.exp(-(x + .3) ** 2 / .003) + .6 * np.exp(-(x + .85) ** 2 / .003), YELLOW)), t=1.2)
            self.cue("either this or that", FadeIn(tx("fine", 30, GREEN).move_to(b.p(-.3, .95)), tx("fails", 30, RED).move_to(b.p(-.85, .8))))
        with self.beat(3):
            self.cue("Cross-entropy", FadeIn(tx("trained as a classifier: cross-entropy", 32, at=(3.6, -2.4))))
            self.cue("six hundred and seventy", FadeIn(tx("the judge: a vision-language model, 670 million parameters", 34, YELLOW, (0, -3.2))))


class S05(F):
    section, heading = 5, "The advantage, in numbers"

    def construct(self):
        with self.beat(0):
            self.show(eq(r"A=\sum_{t'=t}^{t+49}r_{t'}+V(o_{t+50})-V(o_t)", size=50, color=YELLOW, at=(0, 2.4)))
        with self.beat(1):
            self.cue("Thirty thousand steps", FadeIn(eq(r"10\ \text{min}\times50\ \text{Hz}=30{,}000\ \text{steps}", size=38, at=(-3.2, 1))))
            self.cue("So one second costs", FadeIn(eq(r"\text{1 s}=\tfrac{50}{30{,}000}=0.0017", size=38, at=(3.6, 1))))
        p = Plot((0, 1), (0, 2.2), 5, 3, (-3.2, -1.5), "one second", "rise of the value", yt=((1, "0.0017"),))
        with self.beat(2):
            self.show(p, t=.4)
            for sl, c, ph, s, y in ((1, DIM, "If the value rises", "$A=0$", -1.1), (2, GREEN, "If it came two", "$A=+0.0017$", -.2), (0, RED, "the value stays", "$A=-0.0017$", -2)):
                self.cue(ph, Create(p.fn(lambda x, k=sl: k * x, c, 7)), FadeIn(tx(s, 42, c if c != DIM else INK, (3.4, y))))
        with self.beat(3):
            self.cue("time gained", FadeIn(tx("advantage = time gained", 40, YELLOW, (3.4, -2.9))))
        with self.beat(4):
            self.wipe()
            q = Plot((-3, 3), (0, 1.1), 8, 3, (0, .4), "advantage (sketch)", "")
            f = lambda x: np.exp(-x * x / 1.6)
            self.show(q, q.fn(f, INK, 5))
            xs = np.linspace(.47, 3, 40)
            ar = q.area(xs, [f(x) for x in xs], GREEN, .45)
            self.cue("thirty percent of", FadeIn(ar, q.vline(.47, YELLOW), tx(r"``positive'': 30\%, later 40\%", 34, GREEN, (3.2, 2.3))))
            self.cue("Corrections by a person", FadeIn(tx("corrections by a person: always positive", 36, PURPLE, (0, -2.6))))


class S06(F):
    section, heading = 6, "Why conditioning is an improvement"

    def construct(self):
        with self.beat(0):
            pass
        e = eq(r"\pi(a\mid \text{positive})\ \propto\ ", r"\pi(a)", r"\cdot", r"p(\text{positive}\mid a)", size=48, at=(0, 2.5))
        e[1].set_color(BLUE), e[3].set_color(GREEN)
        with self.beat(1):
            self.cue("That's the old policy", Write(e), t=1.2)
        v = ValueTracker(0)

        def q():
            b = v.get_value()
            a, c = .8 * (.5 / .8) ** b, .2 * (.5 / .2) ** b
            return a / (a + c), c / (a + c)

        def bars():
            g = VGroup()
            for k, (x, c, n) in enumerate(((-3.6, BLUE, "grasp 1"), (-1.2, GREEN, "grasp 2, better"))):
                y = q()[k]
                r = Rectangle(width=1.5, height=max(.02, 3 * y), stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, -2.2, 0], aligned_edge=DOWN)
                g.add(r, Integer(round(100 * y), font_size=40, color=c).next_to(r, UP, buff=.15))
            return g
        with self.beat(2):
            self.cue("eighty percent of cases", FadeIn(always_redraw(bars), tx("grasp 1", 32, BLUE, (-3.6, -2.6)), tx("grasp 2,\\\\often better", 32, GREEN, (-1.2, -2.8))))
            self.cue("it's fifty-fifty", v.animate.set_value(1), t=1)
        with self.beat(3):
            sl = VGroup(Line([1.8, -.6, 0], [5.8, -.6, 0], color=DIM, stroke_width=6), *[tx(str(i), 32, DIM, (1.8 + 2 * i, -1.1)) for i in range(3)], tx(r"$\beta$", 42, YELLOW, (3.8, .1)))
            self.cue("raise it to a power", FadeIn(sl, always_redraw(lambda: Dot([1.8 + 2 * v.get_value(), -.6, 0], color=YELLOW, radius=.17))), FadeIn(eq(r"\hat\pi\propto\pi\Big(\frac{\pi_{\text{pos}}}{\pi}\Big)^{\beta}", size=44, color=YELLOW, at=(3.8, 1.2))))
            self.cue("for example two", v.animate.set_value(2), t=1.2)
            self.cue("classifier-free guidance", FadeIn(tx("classifier-free guidance", 34, PURPLE, (3.8, -1.9))))
            self.cue("If you push too", FadeIn(tx("too much: jerky", 34, RED, (3.8, -2.6))))


class S07(F):
    section, heading = 7, "Training it, with flow matching"

    def construct(self):
        o = np.array([-4.6, -2, 0])
        a, b = np.array([2.6, .3, 0]), np.array([1.7, 1.9, 0])
        with self.beat(0):
            A, B = Dot([3.4, -1.2, 0], color=BLUE, radius=.3), Dot([3.4, 2.4, 0], color=GREEN, radius=.3)
            self.show(Dot(o, color=INK, radius=.15), tx("noisy action", 30, DIM, (-4.6, -2.5)), A, B, tx("common mode", 30, BLUE, (5.3, -1.2)), tx("better mode", 30, GREEN, (5.3, 2.4)))
        with self.beat(1):
            self.cue("left out in thirty", FadeIn(tx(r"30\% of training: without the word", 32, DIM, (-3.4, 2.7))))
            self.cue("you ask it twice", GrowArrow(Arrow(o, o + a, buff=0, color=BLUE, stroke_width=8)), FadeIn(tx("without", 30, BLUE).move_to(o + a * .62 + [0, -.4, 0])))
            self.play(GrowArrow(Arrow(o, o + b, buff=0, color=GREEN, stroke_width=8)), FadeIn(tx("positive", 30, GREEN).move_to(o + b + [.85, .2, 0])), run_time=.6)
            self.cue("The difference between", GrowArrow(Arrow(o + a, o + a + 2 * (b - a), buff=0, color=YELLOW, stroke_width=6)))
            v = a + 2 * (b - a)
            self.cue("a bit more strongly", GrowArrow(Arrow(o, o + v, buff=0, color=YELLOW, stroke_width=10)), FadeIn(eq(r"v_\beta=v+\beta\,(v_{\text{pos}}-v)", size=44, color=YELLOW, at=(.3, 1))))
            self.play(Create(CubicBezier(o + v, o + v * 1.35, B.get_center() + [-2.4, .1, 0], B.get_center(), color=YELLOW, stroke_width=4)), run_time=.8)
        with self.beat(2):
            self.cue("one more line of text", FadeIn(tx("the loss is unchanged: one more line of text", 34, at=(1.6, -2.7))))
        with self.beat(3):
            self.cue("in the data preparation", FadeIn(tx("all the RL sits in the data preparation", 38, YELLOW, (1.6, -3.4))))


class S08(F):
    section, heading = 8, "The cycle in practice"

    def construct(self):
        with self.beat(0):
            N = ["run", "label", "judge", "advantages", "policy"]
            R = ring(N, (0, .2), 4, 2.1, 2.5, .85, [BLUE, PURPLE, RED, GREEN, YELLOW], 34)
            self.show(*R)
            self.cue("Once, twice", FadeIn(tx("1 or 2 rounds", 38, at=(0, .2))))
        with self.beat(1):
            self.wipe()
            for i, (n, ph, c) in enumerate(((r"successes per hour: more than $\times2$ (hard laundry, espresso)", "more than doubles", GREEN), ("errors: about half", "The error rate", BLUE), (r"success: over 90\%, except mixed laundry", "More than ninety", INK), ("espresso: 13 hours without a break", "ran for thirteen", YELLOW))):
                self.cue(ph, FadeIn(tx(n, 38, c, (0, 2.4 - .85 * i))))
        with self.beat(2):
            self.cue("ninety-seven percent", FadeIn(box(r"collar mistake: 2 rounds of 600 attempts, 97\% right", (0, -1.4), 10.5, 1, GREEN, 38)))
        with self.beat(3):
            self.cue("The corrections show", FadeIn(tx("corrections: out of the mess", 36, PURPLE, (-3.4, -2.8))))
            self.cue("The speed comes from", FadeIn(tx("own experience: speed", 36, YELLOW, (3.6, -2.8))))


class S09(F):
    section, heading = 9, "What's still human"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("success or failure: a person presses the button", "People press"), ("tidying up: people", "People tidy"), ("correcting: people", "People correct"), ("exploring: hardly", "hardly explores"))):
                self.cue(ph, FadeIn(tx(n, 38, RED if i == 3 else INK, (0, 2.3 - .8 * i))), t=.4)
        with self.beat(1):
            self.cue("It doesn't stitch", FadeIn(tx("the judge rates whole attempts: no stitching, unlike IQL", 36, RED, (0, -1.4))))
        with self.beat(2):
            self.wipe()
            K = np.array([0, -.2, 0])
            T = [("noise $\\to$ action", (-4.4, 2), BLUE, "The flow model from"), (r"advantage $\hat A$", (4.4, 2), GREEN, "The advantage from"), ("condition token", (-4.4, -2.2), YELLOW, "The conditioning from"), ("correcting hand", (4.4, -2.2), PURPLE, "The correcting hand")]
            for n, p, c, ph in T:
                self.cue(ph, FadeIn(box(n, p, 3.8, .95, c, 34)), Create(CubicBezier(np.array([p[0] * .56, p[1], 0]), np.array([p[0] * .2, p[1], 0]), K + [p[0] * .25, 0, 0], K, color=c, stroke_width=8)), t=.8)
            self.cue("That they fit together", FadeIn(Dot(K, color=INK, radius=.3)), FadeIn(tx("all in one model", 38, at=(0, -3.3))))
