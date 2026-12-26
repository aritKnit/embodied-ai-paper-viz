"""CQL: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/offline-rl/cql.md
Build:   python tools/build_film.py cql -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "cql"


TRUE = lambda x: .75 * np.exp(-(x + 1.6) ** 2 / 2.2) + .12
WILD = lambda x: TRUE(x) + 1.25 / (1 + np.exp(-3 * (x - 1.7)))
SHEET = lambda x: TRUE(x) * np.exp(-max(0, abs(x + 1.45) - 1.1) ** 2 * .9)   # nailed at the data, sinking elsewhere
DATA = (-2.5, -2.1, -1.8, -1.5, -1.2, -.8, -.4)


class S01(F):
    section, heading = 1, "A log file and no robot"

    def construct(self):
        with self.beat(0):
            c = VGroup(box("10,000 h of driving logs", (-3.4, .9), 5, 1.2, BLUE, 34), box("1 year of factory data", (3.4, .9), 5, 1.2, BLUE, 34))
            self.show(c[0])
            self.cue("Or a year of", FadeIn(c[1]))
            self.cue("you're not allowed", FadeIn(tx("no new data, only the file", 44, RED, (0, -1.6))))
        with self.beat(1):
            self.wipe()
            bs, ar = flow(["robot", "replay buffer", "SAC"], .8, 2.7, 1.1, 1.2, [GREEN, BLUE, YELLOW], 38)
            self.show(bs, ar)
            self.cue("switch off data", Create(cross(ar[0].get_center()[:2], RED, 1.5)), bs[0].animate.set_opacity(.25))
            self.cue("and train", Circumscribe(bs[2], color=YELLOW))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 10), (0, 14), 6.6, 5, (-2.6, -.2), "training", r"predicted return ($\log_{10}$)", yt=((3, "$10^3$"), (6, "$10^6$"), (13, "$10^{13}$")))
            f = lambda top: (lambda x: 2.6 + (top - 2.6) * (1 - np.exp(-.5 * x)) / (1 - np.exp(-5)))
            self.show(p, tx("curves: sketch, end values: paper", 26, DIM, (4.3, -3.2)), p.hline(3.3, GREEN), tx("true scores: low thousands", 30, GREEN, (4.3, -1.6)))
            self.cue("With an ensemble of two", Create(p.fn(f(13.41), RED, 6)), FadeIn(tx(r"2 critics: $2.6\times10^{13}$", 34, RED, (4.3, 1.9))), t=1.3)
            self.cue("With twenty critics", Create(p.fn(f(5.5), YELLOW, 6)), FadeIn(tx("20 critics: hundreds of thousands", 30, YELLOW, (4.3, -.3))), t=1)
        with self.beat(3):
            pass


class S02(F):
    section, heading = 2, "The question nobody can answer"

    def construct(self):
        with self.beat(0):
            e = eq(r"y=r+\gamma\,Q(s',", r"a'", r"),\quad a'\sim\pi", size=56, at=(0, 2.3))
            e[1].set_color(RED)
            self.play(Write(e), run_time=1.5)
            self.cue("the action that our", Circumscribe(e[1:], color=RED))
        p = Plot((-3, 3), (0, 1.5), 9.5, 3.6, (0, -1.2), "action")
        with self.beat(1):
            self.show(p, *[p.dot(x, TRUE(x), BLUE, .1) for x in DATA])
            self.show(tx("logged actions", 30, BLUE).move_to(p.p(-1.6, 1.25)), t=.4)
            self.cue("It extrapolates", Create(p.fn(WILD, RED, 5)), t=1.3)
            self.cue("Sometimes too low", FadeIn(tx("no data here", 30, RED).move_to(p.p(1, 1.25))))
        with self.beat(2):
            v = ValueTracker(-1.6)
            d = always_redraw(lambda: p.dot(v.get_value(), WILD(v.get_value()), YELLOW, .17))
            self.show(d)
            self.until("Too high is a magnet")
            self.play(v.animate.set_value(2.8), run_time=1.8)
            self.until("Then the inflated")
            self.wipe(keep=(e,))
            b = VGroup(*[Rectangle(width=1, height=h, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([x, -2.6, 0], aligned_edge=DOWN) for x, h in zip((4.8, 2.4, 0, -2.4, -4.8), (3.4, 3.1, 2.8, 2.5, 2.2))])
            a = VGroup(*[arrow((x - .6, -2.3), (x - 1.8, -2.3), YELLOW, .05) for x in (4.8, 2.4, 0, -2.4)])
            self.show(tx("later state", 28, DIM, (4.8, -3.1)), tx("earlier states", 28, DIM, (-3.6, -3.1)), t=.3)
            for i in range(5):
                self.play(GrowFromEdge(b[i], DOWN), *([GrowArrow(a[i - 1])] if i else []), run_time=.4)
        with self.beat(3):
            self.wipe()
            on, of = flow(["wrong value", "try it", "disappointed", "corrected"], 1.3, 2.7, 1, .7, [RED, BLUE, DIM, GREEN], 34), flow(["wrong value", "try it", "disappointed", "corrected"], -1.7, 2.7, 1, .7, [RED, BLUE, DIM, GREEN], 34)
            self.show(tx("online", 34, GREEN, (0, 2.5)), *on)
            self.cue("Offline, nobody", FadeIn(tx("offline", 34, RED, (0, -.5)), of[0][0], of[0][1], of[1][0]), Create(cross(of[1][0].get_center()[:2], RED, 1.5)))


class S03(F):
    section, heading = 3, "How a small error becomes a huge one"

    def construct(self):
        z = np.array([-.6, .4, -1.3, .9, -.2, 1.54, .1, -.9, .6, -.4])
        with self.beat(0):
            ln = Line([-5.6, -.6, 0], [5.6, -.6, 0], color=GREEN, stroke_width=4)
            ds = VGroup(*[Dot([-5 + 1.11 * i, -.6 + 1.3 * v, 0], color=BLUE, radius=.13) for i, v in enumerate(z)])
            st = VGroup(*[Line([d.get_x(), -.6, 0], d.get_center(), color=FAINT) for d in ds])
            self.show(ln, tx("truth: 0", 32, GREEN, (6.3, -.6)))
            self.cue("carry a little noise", Create(st), FadeIn(ds), t=1)
            self.cue("Take the maximum", ds[5].animate.set_color(RED).scale(1.7))
            self.cue("one point five four", FadeIn(tx("average maximum: 1.54", 44, RED, (0, 2.5))))
        with self.beat(1):
            self.wipe()
            p = Plot((0, 400), (0, 170), 9.5, 4.6, (0, -.3), "steps back in time", "imagined value", xt=(100, 200, 400), yt=(50, 100, 152))
            self.show(p)
            n = np.arange(0, 401)
            self.play(Create(p.line(n, 1.54 * .99 * (1 - .99 ** n) / .01, RED, 6)), run_time=3.5)
            self.cue("about a hundred and fifty", FadeIn(tx(r"$\approx 152$, in a world worth 0", 40, RED, (1.2, -.4))))
        with self.beat(2):
            self.cue("searches for the largest", FadeIn(tx("a real network is worse: the policy hunts for the error", 32, YELLOW, (0, 2.85))))
        with self.beat(3):
            self.wipe()
            self.show(tx("Repair 1: stay close to the data", 46, YELLOW, (0, 1.7)), t=.5)
            self.cue("But you must first", FadeIn(tx("needs a model of the operators", 38, DIM, (0, .3))))
            self.cue("if you hold on", FadeIn(tx("too tight: just a copy", 38, RED, (0, -.8))))


class S04(F):
    section, heading = 4, "Repair the critic instead"

    def construct(self):
        e = eq(r"\min_Q\ ", r"\alpha\Big(", r"\mathbb E_{\mu}[Q]", r"-", r"\mathbb E_{\mathcal D}[Q]", r"\Big)", r"+\tfrac12\,\mathbb E_{\mathcal D}\big[(Q-\hat{\mathcal B}\hat Q)^2\big]", size=46, at=(0, 2.4))
        e[2].set_color(RED), e[4].set_color(BLUE), e[6].set_color(DIM)
        p = Plot((-3, 3), (0, 1.5), 9.5, 3.4, (0, -1.4), "action")
        k = ValueTracker(0)
        f = lambda x: (1 - k.get_value()) * WILD(x) + k.get_value() * SHEET(x)
        with self.beat(0):
            c = always_redraw(lambda: p.fn(lambda x: max(0, f(x)), YELLOW, 6))
            self.show(p, c)
        with self.beat(1):
            self.cue("Add a term", Write(e[6]), Write(e[0]), t=.8)
            self.cue("Push down the values", Write(e[1:3]), t=.8)
            ws = VGroup(*[VGroup(Line(p.p(x, WILD(x)), p.p(x, WILD(x)) + DOWN * .5, color=RED), Square(.28, color=RED, fill_color=RED, fill_opacity=.8).move_to(p.p(x, WILD(x)) + DOWN * .6)) for x in (1.3, 1.9, 2.5)])
            self.play(FadeIn(ws), run_time=.4)
            self.until("nothing holds it up")
            self.play(k.animate.set_value(1), ws.animate.shift(DOWN * 1.6).set_opacity(0), run_time=1.6)
        with self.beat(2):
            self.cue("Pull up the values", Write(e[3:6]), *[GrowFromCenter(p.dot(x, TRUE(x), BLUE, .12)) for x in DATA], t=.9)
        with self.beat(3):
            self.cue("nails it at", FadeIn(tx("data = nails", 32, BLUE).move_to(p.p(-1.6, 1.25))))
            self.cue("a weight pulls it", FadeIn(tx("no data = sinks", 32, RED).move_to(p.p(1.6, .55))))
            self.cue("the maximum is", FadeIn(p.dot(-1.6, TRUE(-1.6), YELLOW, .2)))


class S05(F):
    section, heading = 5, "Which actions to push down?"

    def construct(self):
        with self.beat(0):
            self.show(eq(r"\max_\mu\ \mathbb E_{a\sim\mu}[Q(s,a)]+\mathcal H(\mu)", size=52, at=(0, 2.2)))
        with self.beat(1):
            self.cue("e to the Q", FadeIn(eq(r"\mu^*(a)\ \propto\ e^{Q(s,a)}", size=52, color=YELLOW, at=(0, .6))))
            self.cue("the logarithm of the sum", FadeIn(eq(r"\log\sum_a e^{Q(s,a)}", size=56, color=RED, at=(0, -1.2))))
            self.cue("A soft maximum", FadeIn(tx("a soft maximum", 32, DIM, (0, -2.4))))
        with self.beat(2):
            self.wipe()
            a = eq(r"\log\sum_a e^{Q(s,a)}", r"\ -\ ", r"Q(s,a_{\text{log}})", size=60, at=(0, 1.7))
            a[0].set_color(RED), a[2].set_color(BLUE)
            self.play(Write(a), run_time=1.4)
            b = eq(r"\text{CE}\ =\ ", r"-\,z_y", r"\ +\ ", r"\log\sum_k e^{z_k}", size=60, at=(0, -.7))
            b[1].set_color(BLUE), b[3].set_color(RED)
            self.until("Negative Q of")
            self.play(TransformFromCopy(a[2], b[1]), TransformFromCopy(a[0], b[3]), FadeIn(b[2]), run_time=1.3)
            self.cue("It's cross-entropy", FadeIn(b[0]))
            self.cue("with Q as the logits", FadeIn(tx("logits = $Q$, class = the logged action", 34, YELLOW, (0, -2.3))))
        with self.beat(3):
            self.wipe()
            self.cue("The normal Bellman", FadeIn(box("Bellman term: how good is it?", (0, .9), 7.5, 1.1, DIM, 38)))
            self.cue("The new term says", FadeIn(box("new term: do we have evidence?", (0, -.7), 7.5, 1.1, YELLOW, 38)))


class S06(F):
    section, heading = 6, "The gradient, by hand"

    def construct(self):
        q0 = np.array([1, 1.2, 3.])
        pi, tgt = np.array([.5, .5, 0]), np.array([1, 1.2, 0])
        H = [q0]
        for _ in range(1000):
            q = H[-1]
            s = np.exp(q) / np.exp(q).sum()
            H.append(q - .1 * (s - pi + pi * (q - tgt)))
        H = np.array(H)
        k = ValueTracker(0)
        at = lambda i: H[int(round(k.get_value()))][i]
        X, y0, u = (-5, -2.8, -.6), -1, .85
        with self.beat(0):
            base = Line([-6, y0, 0], [.4, y0, 0], color=DIM)
            bars = [always_redraw(lambda i=i: VGroup(Rectangle(width=1.3, height=max(.02, abs(at(i)) * u), stroke_width=0, fill_color=RED if i == 2 else BLUE, fill_opacity=.85).move_to([X[i], y0, 0], aligned_edge=DOWN if at(i) >= 0 else UP),
                                                     tx(f"${at(i):.2f}$", 34).move_to([X[i], y0 + at(i) * u + (.3 if at(i) >= 0 else -.3), 0]))) for i in range(3)]
            self.show(base, *bars)
            self.cue("The log contains", FadeIn(tx("in the log, half and half", 30, BLUE, (-3.9, 1.0))))
            self.cue("The third was", FadeIn(tx("never tried", 30, RED, (-.6, 2.4))))
        with self.beat(1):
            R = [("softmax", ("0.10", "0.13", "0.77"), INK), ("$-$ data", ("0.50", "0.50", "0"), BLUE), ("gradient", ("$-0.40$", "$-0.37$", "$+0.77$"), YELLOW)]
            for (n, v, c), ph, y in zip(R, ("The softmax is", "Subtract a half", "So we get"), (2, 1.2, .3)):
                self.cue(ph, FadeIn(VGroup(tx(n, 34, c, (2.2, y)), *[tx(t, 34, c, (3.8 + 1.15 * j, y)) for j, t in enumerate(v)])))
            self.cue("Gradient descent lifts", *[GrowArrow(Arrow([X[i] + .85, y0 + .3, 0], [X[i] + .85, y0 + .3 + d, 0], buff=0, color=YELLOW)) for i, d in ((0, .5), (1, .45), (2, -.95))])
        with self.beat(2):
            st = always_redraw(lambda: tx(f"step {k.get_value():.0f}", 40, YELLOW).move_to([4.4, -1.2, 0]))
            self.show(st, t=.3)
            self.until("After a hundred")
            self.play(k.animate.set_value(100), run_time=1.6)
            self.until("After a thousand")
            self.play(k.animate.set_value(1000), run_time=2)
            self.cue("with the right order", FadeIn(tx("best action: the second", 34, GREEN, (4.4, -2.1))))
        with self.beat(3):
            self.cue("the third keeps falling", FadeIn(tx("no data holds it", 32, RED, (4.4, -2.9))))


class S07(F):
    section, heading = 7, "What is guaranteed"

    def construct(self):
        with self.beat(0):
            self.cue("a lower bound", Write(eq(r"\hat V^\pi(s)\ \le\ V^\pi(s)", size=68, color=GREEN, at=(0, 1.6))), t=1)
            self.cue("If the critic says", FadeIn(tx("critic says 100: you get at least 100", 38, at=(0, 0))))
        with self.beat(1):
            self.cue("not on every single", FadeIn(tx("a bound on the policy, not on every action", 36, YELLOW, (0, -1.3))))
        with self.beat(2):
            self.wipe()
            nl = Line([-6, 0, 0], [6, 0, 0], color=DIM)
            z = 1.6
            self.show(tx("predicted $-$ true return, hopper-medium", 34, DIM, (0, 2.6)), nl, Line([z, -.2, 0], [z, .2, 0], color=GREEN), tx("0", 32, GREEN, (z, -.5)))
            br = VGroup(*[Line([x, -.25, 0], [x + .2, .25, 0], color=DIM, stroke_width=5) for x in (4, 4.2)])
            self.cue("the plain critic", FadeIn(br, Dot([5.5, 0, 0], color=RED, radius=.16), tx(r"$2.6\times10^{13}$", 34, RED, (5.5, .6)), tx("2 critics", 30, RED, (5.5, -.6))))
            x = lambda v: z + v / 157 * 6.6
            self.cue("This one predicts", FadeIn(Dot([x(-7.5), 0, 0], color=YELLOW, radius=.16), tx(r"$-7.5$", 38, YELLOW, (x(-7.5) - .3, .65)), tx("CQL", 32, YELLOW, (x(-7.5) - .5, -.6))))
            self.cue("Without the pull-up", FadeIn(Dot([x(-157), 0, 0], color=BLUE, radius=.16), tx(r"$-157$", 38, BLUE, (x(-157), .65)), tx("no pull-up", 30, BLUE, (x(-157) + .2, -.6))))
        with self.beat(3):
            self.cue("evidence, not a", FadeIn(tx("deep networks: evidence, not a guarantee", 36, at=(0, -2.3))))


class S08(F):
    section, heading = 8, "In code"

    def construct(self):
        with self.beat(0):
            fr, c = code("a1 = uniform(10)", "a2 = policy(s, 10)", "lse = logsumexp([Q(s,a1) - log_u,", "                 Q(s,a2) - log_pi])", "loss = bellman + alpha * (lse - Q(s, a_log))", size=28, at=(0, .3), buff=.32)
            self.show(fr, t=.3)
            for ph, ls in (("Draw ten actions", c[:1]), ("ten from the current", c[1:2]), ("Weight each", c[2:4])):
                self.cue(ph, FadeIn(ls))
            self.cue("Twenty extra", FadeIn(tx("20 extra evaluations per state", 32, DIM, (0, -2.6))))
        with self.beat(1):
            self.show(c[4], t=.6)
            self.cue("All of the conservatism", c[4].animate.set_color(YELLOW))
            self.cue("about twenty added", FadeIn(tx(r"$\approx$ 20 lines on top of SAC", 36, YELLOW, (0, 2.7))))
        with self.beat(2):
            self.wipe()
            ar = Arc(radius=2.2, start_angle=PI, angle=-PI, color=DIM, stroke_width=5).move_to([0, .8, 0])
            o = np.array([0, -.3, 0])
            v = ValueTracker(.5)
            nd = always_redraw(lambda: Line(o, o + 1.9 * np.array([-np.cos(PI * v.get_value()), np.sin(PI * v.get_value()), 0]), color=YELLOW, stroke_width=7))
            self.show(ar, nd, eq(r"\alpha", size=60, color=YELLOW, at=(0, -.8)))
            self.until("Too small")
            self.play(v.animate.set_value(.05), FadeIn(tx("fantasy", 36, RED, (-3.6, -.2))), run_time=.6)
            self.until("Too large")
            self.play(v.animate.set_value(.95), FadeIn(tx("copy", 36, BLUE, (3.3, -.2))), run_time=.6)
            self.cue("adjust it automatically", v.animate.set_value(.5))
            self.cue("Choose a threshold", FadeIn(tx("threshold: 10 for walking, 5 for manipulation", 34, at=(0, -2))))
        with self.beat(3):
            self.cue("How do you choose", FadeIn(tx("choosing them without the robot: open question", 34, RED, (0, -3))))


class S09(F):
    section, heading = 9, "The evidence"

    def construct(self):
        with self.beat(0):
            W = VGroup(Rectangle(width=5.6, height=4.6, color=DIM, stroke_width=5), Line([-2.8, .75, 0], [1.2, .75, 0], color=DIM, stroke_width=5), Line([-1.2, -.85, 0], [2.8, -.85, 0], color=DIM, stroke_width=5)).move_to([-3.6, -.3, 0])
            self.show(W)
            c = np.array([-3.6, -.3, 0])
            P = [[-2.4, 1.5], [2, 1.5], [2, 0], [-2, 0], [-2, -1.6], [2.3, -1.6]]
            seg = [poly([c + [*q, 0] for q in P[a:b]], col, 7) for a, b, col in ((0, 3, BLUE), (2, 5, PURPLE), (4, 6, YELLOW))]
            self.cue("never contain a complete", *[Create(s) for s in seg], t=1)
            self.cue("join pieces", *[s.animate.set_color(GREEN) for s in seg], FadeIn(Dot(c + [2.3, -1.6, 0], color=GREEN, radius=.2)))
            b = VBars([("copying", 0, DIM, "0"), ("CQL,\\\\medium", 61.2, YELLOW, "61.2"), ("CQL,\\\\large", 15.8, YELLOW, "15.8")], (3.4, -.3), 1.2, 3.6, 1.9, 70, 30)
            for i, ph in enumerate(("cloning scores zero", "CQL reaches", "In the large maze")):
                self.cue(ph, *b.grow(i), *([FadeIn(b.base)] if not i else []))
        with self.beat(1):
            self.wipe()
            b = VBars([("cloning", 111.9, BLUE, "111.9"), ("CQL", 111, YELLOW, "111.0")], (0, -.4), 1.8, 4, 4, 130, 36)
            self.show(tx("hopper, medium-expert data", 34, DIM, (0, 2.8)), t=.4)
            self.cue("a hundred and twelve", FadeIn(b.base), *b.grow(0), *b.grow(1), t=1)
            self.cue("With excellent data", FadeIn(tx("excellent data: cloning may be enough", 34, GREEN, (0, -3.5))))
        with self.beat(2):
            self.wipe()
            self.show(hand((0, -.4), .4, 1.6), tx("few demonstrations, many joints: low for every method", 36, RED, (0, -3)))


class S10(F):
    section, heading = 10, "Pessimism as a principle"

    def construct(self):
        with self.beat(0):
            self.show(box("online: be optimistic\\\\the world corrects you", (-3.4, .5), 5.4, 1.9, GREEN, 38))
            self.cue("Offline, be", FadeIn(box("offline: be pessimistic\\\\nobody will", (3.4, .5), 5.4, 1.9, YELLOW, 38)))
        with self.beat(1):
            self.wipe()
            p = Plot((-3, 3), (0, 1.5), 9.5, 3.8, (0, -.4), "action")
            lo = p.fn(SHEET, YELLOW, 6)
            self.show(p, lo, *[p.dot(x, TRUE(x), BLUE, .11) for x in DATA])
            t = tx("asks, then punishes the answer", 34, RED).move_to(p.p(1.4, .8))
            self.cue("then punishes", FadeIn(t))
        with self.beat(2):
            fog = Rectangle(width=p.p(3, 0)[0] - p.p(-.2, 0)[0] + .4, height=3.9, color=FAINT, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([(p.p(3, 0)[0] + p.p(-.2, 0)[0]) / 2 + .2, -.33, 0])
            self.until("a way never to ask")
            self.play(FadeOut(lo, t), FadeIn(fog), run_time=1)
            self.cue("an unusual kind", FadeIn(tx("a maximum, from an unusual average", 38, at=(0, 2.7))))
            self.cue("That's IQL", FadeIn(tx("next: IQL", 38, YELLOW, (2.8, 0))))
