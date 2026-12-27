"""BC-Z: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/bc-z.md
Build:   python tools/build_film.py bc-z -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "bc-z"
    domain = "embodied-ai"


class S01(F):
    section, heading = 1, "The hundred-and-first task"

    def construct(self):
        V, O = ["put in bowl", "push over", "wipe", "pick up", "place on tray"], ["sponge", "bottle", "cloth", "grape", "cup", "pepper"]
        x, y = lambda c: -2.6 + 1.5 * c, lambda r: 1.7 - .85 * r
        C = {(r, c): Square(.62, color=FAINT, stroke_width=2).move_to([x(c), y(r), 0]) for r in range(5) for c in range(6)}
        with self.beat(0):
            self.show(*[tx(v, 30, at=(-5.2, y(r))) for r, v in enumerate(V)], *[tx(o, 28, at=(x(c), 2.5)) for c, o in enumerate(O)], *C.values(), t=.5)
            fill = lambda k: C[k].animate.set_fill(GREEN, .75)
            self.cue("Put the sponge", fill((0, 0)), t=.4)
            self.cue("Push the bottle", fill((1, 1)), t=.4)
            self.cue("Wipe the tray", fill((2, 2)), t=.4)
            self.cue("For each of them", LaggedStart(*[fill(k) for k in C if k not in ((0, 0), (1, 1), (2, 2), (0, 3))], lag_ratio=.05), t=1.6)
        with self.beat(1):
            q = tx("?", 44, YELLOW, (x(3), y(0)))
            self.cue("put the grape", FadeIn(q), C[0, 3].animate.set_stroke(YELLOW, 5))
            self.cue("But this combination", Flash(q, color=YELLOW))
        with self.beat(2):
            self.cue("that's a new task", FadeIn(tx("classical system: a new task, new data", 34, RED, (0, -2.6))))
            self.cue("For a person", FadeIn(tx("person: not a task at all", 34, GREEN, (0, -3.2))))
        with self.beat(3):
            self.wipe()
            self.show(tx("does quantity alone lead to tasks nobody trained?", 42, at=(0, 1.2)))
            self.cue("a cautious yes", FadeIn(tx("a cautious yes", 60, GREEN, (0, -.3))))
            self.cue("unglamorous details", FadeIn(tx("much of it in the details", 34, DIM, (0, -1.5))))


class S02(F):
    section, heading = 2, "The most boring of all methods"

    def construct(self):
        with self.beat(0):
            p, im, n = person((-5.3, -.3), 1.1), photo((-1.9, .4), 2.4, 1.7, [cup((.3, -.2), .8)]), box("network", (1.8, .4), 2.4, 1.1, YELLOW, 34)
            self.show(tx("imitation", 44, at=(0, 2.6)))
            self.cue("A person controls", FadeIn(p))
            self.cue("The network gets", FadeIn(im, n), GrowArrow(arrow(im, n)))
            self.cue("predicts the person's", FadeIn(eq(r"\hat a", size=54, color=YELLOW, at=(4.4, .4))), GrowArrow(arrow(n, (4, .4))))
            self.cue("Difference, gradient", FadeIn(eq(r"\hat a-a_{\text{person}}", size=50, color=RED, at=(1.8, -1.4))))
        with self.beat(1):
            self.wipe()
            xs = np.linspace(-6, 6, 60)
            w = lambda x: .8 * np.sin(.6 * x)
            band = VMobject(stroke_width=0, fill_color=BLUE, fill_opacity=.2).set_points_as_corners([[x, w(x) + .5, 0] for x in xs] + [[x, w(x) - .5, 0] for x in xs[::-1]])
            self.show(band, tx("where demonstrations are", 30, BLUE, (-3.6, 1.6)))
            self.cue("makes a small mistake", Create(curve([[x, w(x) + .012 * max(0, x + 4) ** 2.4, 0] for x in np.linspace(-6, 4.4, 50)], RED, 6)), t=2.5)
            self.cue("this compounding", FadeIn(tx("small mistakes compound", 36, RED, (3.6, -1.9))))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 150), (0, 1), 9, 4, (0, 0), "decisions", "still on track", (50, 100), (.5, 1))
            self.show(p)
            self.cue("one time out of a hundred", Create(p.fn(lambda t: .99 ** t, YELLOW, 6)), t=1.5)
            self.cue("about a third", FadeIn(p.dot(100, .99 ** 100, RED, .14), p.vline(100), eq(r"0.99^{100}\approx0.37", size=52, color=RED, at=(4.3, 1.4))))
            self.show(tx("1\\% is our example", 26, DIM, (4.9, -3.4)), t=.3)
        with self.beat(3):
            self.cue("isn't in the network", FadeIn(tx("the answer: how the data is collected", 38, GREEN, (1.5, 2.8))))


class S03(F):
    section, heading = 3, "The hand on the switch"

    def construct(self):
        with self.beat(0):
            self.cue("eleven thousand", FadeIn(box("11,000 demonstrations", (-3.2, 2.5), 4.4, .9, BLUE, 34)))
            self.cue("A first policy", FadeIn(box("first policy", (2.4, 2.5), 3, .9, YELLOW, 34)), GrowArrow(Arrow([-.95, 2.5, 0], [.85, 2.5, 0], buff=0, color=DIM)))
        xs = np.linspace(-6, 6, 60)
        w = lambda x: .5 * np.sin(.6 * x) - .1
        band = VMobject(stroke_width=0, fill_color=BLUE, fill_opacity=.2).set_points_as_corners([[x, w(x) + .4, 0] for x in xs] + [[x, w(x) - .4, 0] for x in xs[::-1]])
        with self.beat(1):
            self.show(band, t=.4)
            off = lambda x: w(x) + .16 * max(0, x + 3) ** 2
            self.cue("Then this policy drives", Create(curve([[x, off(x), 0] for x in np.linspace(-6, -.2, 40)], YELLOW, 6)), t=2)
            self.cue("they take over", FadeIn(person((-1.7, 1.15), .6, GREEN)), t=.4)
            self.cue("bring the arm back", Create(curve([[-.2, off(-.2), 0], [.6, 1, 0], [1.4, .55, 0], [2.2, w(2.2), 0]], GREEN, 9)), t=1)
            self.play(Create(curve([[x, w(x), 0] for x in np.linspace(2.2, 6, 30)], YELLOW, 6)), run_time=.8)
            self.cue("the missing data", FadeIn(tx("the way back is the missing data", 34, GREEN, (3.4, 1.5))))
        with self.beat(2):
            self.cue("Sixteen rounds", FadeIn(tx("16 rounds, 14,700 more episodes", 38, YELLOW, (0, -1.4))))
        with self.beat(3):
            self.wipe()
            h = HBars([("all demonstrations", 27, DIM, "27\\%"), ("half corrections", 53, GREEN, "53\\%")], (-.3, 1), 6, .8, 1.4, 60, 38)
            self.show(tx("same amount of data, one task", 32, DIM, (0, 2.7)), t=.3)
            self.cue("All of it", *h.grow(0))
            self.cue("Half demonstrations", *h.grow(1))
        with self.beat(4):
            self.cue("How often the person", FadeIn(tx("interventions per episode = how good the policy is", 40, YELLOW, (0, -1.5))))
            self.cue("for free", FadeIn(tx("free evaluation, while collecting", 34, at=(0, -2.4))))


class S04(F):
    section, heading = 4, "Telling the network what to do"

    def construct(self):
        im = photo((-5, .9), 3, 2.2, [cup((-.95, -.35), .9), sponge((0, -.55), .9), bottle((.95, -.2), .9)])
        with self.beat(0):
            self.show(im)
            self.cue("What should it do", FadeIn(tx("what now?", 40, YELLOW, (-5, -.8))))
        z = VGroup(*[Square(.26, stroke_width=0, fill_color=PURPLE, fill_opacity=o) for o in (.9, .3, .6, .2, .8, .5, .3, .95)]).arrange(RIGHT, buff=.05).move_to([3.4, 2.5, 0])
        b = box("language model", (-.4, 2.5), 3, .9, PURPLE, 32)
        with self.beat(1):
            self.cue("ready-made language", FadeIn(b))
            self.cue("Out comes a vector", FadeIn(z, tx("$z$: 512 numbers", 30, PURPLE, (3.4, 2)), arrow(b, z)))
        B = [box(f"block {i + 1}", (-1.4 + 2.2 * i, .9), 1.7, .8, BLUE, 28) for i in range(4)]
        with self.beat(2):
            self.cue("You could simply glue", FadeIn(*B), *[FadeIn(arrow(a, c, buff=.04)) for a, c in zip(B[:-1], B[1:])])
            self.cue("For each channel", FadeIn(eq(r"\text{FiLM}(F_c)=\gamma_c(z)\,F_c+\beta_c(z)", size=46, color=YELLOW, at=(1.9, -3))))
        L = [[ValueTracker(.5) for _ in range(3)] for _ in range(4)]
        hx = ValueTracker(-5)
        ho = ValueTracker(0)
        with self.beat(3):
            for i in range(4):
                for j in range(3):
                    X = -1.9 + 2.2 * i + .5 * j
                    self.add(Line([X, -1.9, 0], [X, -.1, 0], color=DIM, stroke_width=4))
                    self.add(always_redraw(lambda X=X, t=L[i][j]: RoundedRectangle(width=.34, height=.2, corner_radius=.05, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([X, -1.9 + 1.8 * t.get_value(), 0])))
            self.add(always_redraw(lambda: Circle(.42, stroke_width=0, fill_color=YELLOW, fill_opacity=.35 * ho.get_value()).move_to([hx.get_value(), .4, 0])))
            lab = tx("``sponge''", 36, YELLOW, (-5, -1.7))
            r1, r2 = [[.9, .2, .7], [.3, .9, .4], [.8, .6, .1], [.2, .95, .5]], [[.2, .85, .3], [.9, .1, .8], [.3, .2, .9], [.8, .3, .1]]
            self.cue("is turned up", *[L[i][j].animate.set_value(r1[i][j]) for i in range(4) for j in range(3)], ho.animate.set_value(1), FadeIn(lab))
            self.cue("turned down if not", *[L[i][j].animate.set_value(r2[i][j]) for i in range(4) for j in range(3)], hx.animate.set_value(-4.05), FadeOut(lab), FadeIn(tx("``bottle''", 36, YELLOW, (-5, -1.7))), t=1)
            self.cue("This is called FiLM", FadeIn(tx("illustration", 24, DIM, (-5, -2.5))))


class S05(F):
    section, heading = 5, "Or simply show it"

    def construct(self):
        with self.beat(0):
            im = photo((-4.6, .8), 3, 2.2, [person((-.3, -.1), .8, arms=((.6, -.05), (-.4, .1))), sponge((.5, -.3), .6)])
            self.cue("You do it yourself", FadeIn(im))
            a = arm((2, -1.2, -1.1), (2.6, -.4), scale=1.2)
            self.cue("The robot watches", FadeIn(a), GrowArrow(Arrow([-2.8, .8, 0], [1.4, .8, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.wipe()
            sp = Circle(2.1, color=DIM, stroke_width=3).move_to([2.6, -.2, 0])
            c = np.array([2.6, -.2, 0])
            u = lambda th: c + 2.1 * np.array([np.cos(th), np.sin(th), 0])
            self.show(box("sentence", (-5, 1.4), 2.2, .9, BLUE, 32), box("video of a person", (-5, -1), 2.9, .9, GREEN, 32), sp)
            t = ValueTracker(2.2)
            self.show(Arrow(c, u(.9), buff=0, color=BLUE, stroke_width=6), arrow((-3.8, 1.4), (.6, .9)), t=.4)
            self.add(always_redraw(lambda: Arrow(c, u(t.get_value()), buff=0, color=GREEN, stroke_width=6)))
            self.play(FadeIn(arrow((-3.5, -1), (.6, -.6))), run_time=.3)
            self.cue("The training signal", FadeIn(tx("512 numbers each", 30, DIM, (2.6, -2.7)), eq(r"D_{\cos}(z_h,z_\ell)", size=46, color=YELLOW, at=(-1.8, -2.3))))
            self.cue("point in the same", t.animate.set_value(.95), t=1.4)
        with self.beat(2):
            self.cue("five to seven times", FadeIn(tx("5 to 7 times faster to record", 32, GREEN, (-3.8, 2.7))))
            self.cue("eighteen thousand", FadeIn(tx("18,000 videos", 32, GREEN, (.6, 2.7))))
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(1)
            G = VGroup(*[Dot([-3.6 + .55 * (i % 14), 1.9 - .5 * (i // 14), 0], color=BLUE, radius=.07) for i in range(98)])
            self.show(tx("a map of tasks (illustration)", 28, DIM, (0, 2.6)), G, t=.4)
            self.cue("For known tasks", LaggedStart(*[FadeIn(Circle(.13, color=GREEN, stroke_width=3).move_to(G[i])) for i in rng.choice(98, 26, False)], lag_ratio=.05), t=1)
            self.cue("four percent", FadeIn(tx("new tasks, shown by video: 4\\%", 40, RED, (0, -2.4))), FadeIn(Dot([5.6, -.9, 0], color=RED, radius=.13), tx("a new video", 28, RED, (5.4, -1.35))))
            self.cue("Language already brought", FadeIn(tx("language came with the order already in it", 34, BLUE, (0, -3.2))))


class S06(F):
    section, heading = 6, "What exactly should be predicted?"

    def construct(self):
        rng = np.random.default_rng(3)
        n = 60
        t = np.linspace(0, 1, n)
        P = np.stack([-5.5 + 11 * t, 1.1 + .9 * np.sin(3 * t) + rng.normal(0, .06, n)], 1)
        D = VGroup(*[Dot([*p, 0], radius=.045, color=BLUE) for p in P])
        with self.beat(0):
            self.show(D)
            self.cue("up to the next time step", FadeIn(tx("target: the movement in 0.1 s", 36, at=(0, 2.9))))
        with self.beat(1):
            S = VGroup(*[Line([*P[i], 0], [*(P[i] + (rng.normal(0, .16, 2))), 0], color=RED, stroke_width=5) for i in range(0, n - 1)])
            self.cue("A millimetre", FadeIn(S))
            self.cue("almost zero, plus noise", FadeIn(tx("almost zero, plus noise", 36, RED, (0, .2))))
            self.cue("stay where you are", FadeIn(tx("lesson learned: stay where you are", 36, RED, (0, -.5))))
        with self.beat(2):
            self.cue("Go forward in the", FadeOut(S), FadeIn(VGroup(*[Arrow([*P[i], 0], [*P[min(i + 12, n - 1)], 0], buff=0, color=GREEN, stroke_width=6, tip_length=.2) for i in range(0, n - 1, 12)])))
            self.cue("This difference is", FadeIn(tx("until something has clearly happened", 36, GREEN, (0, -1.2))))
        with self.beat(3):
            h = HBars([("next step", 3, RED, "3\\%"), ("adaptive", 52, GREEN, "52\\%")], (0, -2.6), 6, .55, .9, 60, 34)
            self.cue("three percent", *h.grow(0))
            self.cue("instead of fifty-two", *h.grow(1))


class S07(F):
    section, heading = 7, "The loss, and the shape of the policy"

    def construct(self):
        with self.beat(0):
            g = VGroup(tokens(3, color=BLUE, cell=.6, labels=["x", "y", "z"], size=32), tokens(3, color=PURPLE, cell=.6, labels=["r", "r", "r"], size=32), tokens(1, color=GREEN, cell=.6, labels=["g"], size=32)).arrange(RIGHT, buff=.4).move_to([-3.8, 2.4, 0])
            self.cue("three numbers for the", FadeIn(g))
            T = VGroup(*[tokens(7, color=GREEN if i == 0 else DIM, cell=.24, opacity=.9 if i == 0 else .5) for i in range(10)]).arrange(DOWN, buff=.06).move_to([4.2, 1.5, 0])
            self.cue("the next ten steps", FadeIn(T, tx("10 steps predicted, 1 carried out", 30, at=(3.9, 3.05))))
        with self.beat(1):
            p = Plot((-3, 3), (0, 4), 5.4, 2.8, (-3.8, -.4), "error", "", (-1, 1))
            hub = lambda e: .5 * e * e if abs(e) <= 1 else abs(e) - .5
            self.show(p, t=.4)
            self.cue("Small errors squared", Create(p.fn(hub, YELLOW, 7, -1, 1)))
            self.cue("large ones linear", Create(p.fn(hub, YELLOW, 7, 1, 3)), Create(p.fn(hub, YELLOW, 7, -3, -1)), Create(p.fn(lambda e: .5 * e * e, DIM, 3, -2.8, 2.8)))
            self.cue("can't bend", FadeIn(eq(r"\mathcal L=100\,H_1(\Delta xyz)+10\,H_1(\Delta\text{rot})+0.5\,\text{logloss}(g)", size=40, at=(0, -3.1))))
        with self.beat(2):
            q = Plot((-3, 3), (0, 1.1), 5, 1.6, (3.9, -1.3), "action")
            self.cue("exactly one answer", FadeIn(q, Line(q.p(.5, 0), q.p(.5, 1), color=GREEN, stroke_width=8)))
            self.cue("a fixed spread", Create(q.fn(lambda x: bell(x, .5, .6, 1), GREEN, 4)))
            self.cue("two options", FadeIn(tx("no way to say ``left or right''", 30, RED, (3.9, -.15))))
        with self.beat(3):
            self.wipe()
            self.cue("mixture version", FadeIn(tx("a mixture of Gaussians: tried, not better here", 38, DIM, (0, 1.6))))
            self.cue("with discrete tokens", FadeIn(box("discrete tokens", (-3, -.2), 3.6, 1.1, YELLOW, 38)))
            self.cue("or with diffusion", FadeIn(box("diffusion", (3, -.2), 3.6, 1.1, PURPLE, 38)))


class S08(F):
    section, heading = 8, "The hundred-and-first task, again"

    def construct(self):
        C = [Square(.72, color=FAINT, stroke_width=2).move_to([-5.4 + .85 * (i % 10) + (0 if i < 20 else .425), 1.9 - .85 * (i // 10), 0]) for i in range(29)]
        rng = np.random.default_rng(5)
        w = np.concatenate([rng.uniform(.25, .9, 24), np.zeros(5)])
        rng.shuffle(w)
        with self.beat(0):
            self.cue("Twenty-nine new", FadeIn(*C), FadeIn(tx("29 tasks", 40, at=(5, 1.9))))
            self.cue("twenty-four of them", *[c.animate.set_fill(GREEN, a) for c, a in zip(C, w)], FadeIn(tx("24 worked sometimes", 32, GREEN, (5, 1.1))), t=1)
            self.cue("thirty-two percent", FadeIn(tx("average: 32\\%", 40, YELLOW, (5, .2))))
        with self.beat(1):
            self.show(tx("brightness: illustration", 24, DIM, (-1.6, -.6)), t=.3)
            self.cue("forty-four percent", FadeIn(tx("44\\% = the average over the 24 that worked", 36, RED, (0, -1.5))))
            self.cue("say which one", FadeIn(tx("32\\% = the average over all 29", 36, GREEN, (0, -2.2))))
        with self.beat(2):
            self.wipe()
            h = HBars([("alone, 1,000 demos", 5, RED, "5\\%"), ("in the network with all", 52, GREEN, "52\\%")], (0, 1.2), 6, .8, 1.4, 60, 38)
            self.show(tx("one task", 34, DIM, (0, 2.8)), t=.3)
            self.cue("Success: five", *h.grow(0))
            self.cue("fifty-two", *h.grow(1))
            for i, a in enumerate(("Approaching", "grasping", "lifting")):
                self.cue(a, FadeIn(box(a.lower(), (-3.4 + 3.4 * i, -1.6), 2.8, .9, YELLOW, 34)), t=.35)


class S09(F):
    section, heading = 9, "The last centimetre"

    def construct(self):
        with self.beat(0):
            ob = cup((.4, -1.4), 1.6, YELLOW)
            g = gripper((-2.4, 1.2), 1.3, .85)
            tb = Line([-6, -1.9, 0], [6, -1.9, 0], color=DIM, stroke_width=4)
            self.show(tb, ob, bottle((-4, -1.15), 1.3), g)
            self.cue("goes to the right object", g.animate.move_to([1.15, .4, 0]), FadeIn(tx("the right object", 36, GREEN, (4.4, 1.6))), t=1.2)
            self.cue("a centimetre too far", g.animate.move_to([1.15, -.75, 0]), FadeIn(tx("1 cm too far", 36, RED, (4.4, .8))), t=1)
        with self.beat(1):
            self.wipe()
            self.show(Dot([0, 2.3, 0], color=INK, radius=.12), t=.3)
            self.cue("Understanding what's", FadeIn(box("what is meant?", (-3.6, .8), 4, 1.1, BLUE, 38), Line([0, 2.3, 0], [-3.6, 1.4, 0], color=BLUE, stroke_width=6)))
            self.cue("with more tasks", FadeIn(lines("more tasks", "larger models", size=32, at=(-3.6, -.5), left=False)))
            self.cue("the precision of the", FadeIn(box("how precisely?", (3.6, .8), 4, 1.1, GREEN, 38), Line([0, 2.3, 0], [3.6, 1.4, 0], color=GREEN, stroke_width=6)))
            self.cue("with better data", FadeIn(lines("better data", "a higher rate", "better actions", size=32, at=(3.6, -.75), left=False)))
        with self.beat(2):
            self.cue("R T one", FadeIn(tx("next: RT-1", 40, BLUE, (-3.6, -2.5))))
            self.cue("ALOHA works", FadeIn(tx("next: ALOHA", 40, GREEN, (3.6, -2.5))))
