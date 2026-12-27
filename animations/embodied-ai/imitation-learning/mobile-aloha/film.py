"""Mobile ALOHA: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/mobile-aloha.md
Build:   python tools/build_film.py mobile-aloha -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mobile-aloha"
    domain = "embodied-ai"


def cart(at=(0, 0), s=1.0, q=(1.9, -1.0, -.8), color=INK):
    """Mobile robot from the side."""
    g = VGroup(arm(q, (.25, 0), scale=.8), RoundedRectangle(width=1.7, height=.55, corner_radius=.1, color=color, fill_color=PANEL, fill_opacity=1).move_to([0, -.4, 0]),
               *[Circle(.18, color=color, fill_color=DIM, fill_opacity=1).move_to([x, -.75, 0]) for x in (-.55, .55)])
    return g.scale(s, about_point=ORIGIN).shift([*at, 0])


class S01(F):
    section, heading = 1, "The table isn't the world"

    def construct(self):
        with self.beat(0):
            for i, (ph, w) in enumerate((("Frying shrimp", "fry shrimp"), ("Putting a heavy", "put a pot away"), ("Calling the lift", "call the lift"), ("Pushing chairs", "push chairs in"))):
                self.cue(ph, FadeIn(box(w, (-4.95 + 3.3 * i, 2.4), 3, .9, BLUE, 34)), t=.5)
        with self.beat(1):
            o, d = ValueTracker(0), ValueTracker(0)
            cab = Rectangle(width=4, height=.9, color=DIM, fill_color=PANEL, fill_opacity=1, stroke_width=4).move_to([-2.4, .9, 0])

            def doors():
                a = o.get_value()
                L, R = np.array([-4.4, .45, 0]), np.array([-.4, .45, 0])
                return VGroup(Line(L, L + 1.95 * np.array([np.cos(a), -np.sin(a), 0]), color=YELLOW, stroke_width=8), Line(R, R + 1.95 * np.array([-np.cos(a), -np.sin(a), 0]), color=YELLOW, stroke_width=8))

            def rob():
                D = doors()
                y = -1.75 - 1.1 * d.get_value()
                b = RoundedRectangle(width=1.7, height=1.1, corner_radius=.15, color=INK, fill_color=PANEL, fill_opacity=1).move_to([-2.4, y, 0])
                hs = [D[0].get_end(), D[1].get_end()]
                return VGroup(D, b, *[limb((-2.4 + s * .6, y + .55), h[:2], BLUE, 9) for s, h in zip((-1, 1), hs)])
            self.show(cab, always_redraw(rob), tx("cupboard, from above", 28, DIM, (-2.4, 1.65)))
            self.cue("drive backwards", o.animate.set_value(1.15), d.animate.set_value(1), t=2)
            self.cue("The arms are the hooks", FadeIn(tx("the wheels do the work", 34, GREEN, (3.6, .9))))
        with self.beat(2):
            self.cue("fourteen numbers", FadeIn(tokens(14, (3.3, -.2), BLUE, .32), tx("arms: 14", 30, BLUE, (3.3, -.7))))
            self.cue("forward speed", FadeIn(tokens(2, (3.3, -1.4), YELLOW, .32), tx("base: $v$, $\\omega$", 30, YELLOW, (3.3, -1.9))))
            self.cue("Sixteen", FadeIn(tx("$14+2=16$", 46, GREEN, (3.3, -2.7))))
        with self.beat(3):
            self.wipe()
            p = person((0, -.4), 1.7, arms=((-.8, .35), (.8, .35)))
            self.show(p, tx("left arm", 34, at=(-2.8, .3)), tx("right arm", 34, at=(2.8, .3)))
            self.cue("a third one", FadeIn(tx("and the joystick?", 42, RED, (0, 2.6))))


class S02(F):
    section, heading = 2, "Tied on at the waist"

    def construct(self):
        x = ValueTracker(0)

        def pair():
            a = -4 + x.get_value()
            w = .28 * np.sin(5 * x.get_value())
            p = VGroup(Circle(radius=.2, color=YELLOW, stroke_width=5).move_to([a - 2.3, 1.5, 0]), limb((a - 2.3, .2), (a - 2.3, 1.28), YELLOW, 9), limb((a - 2.3, .2), (a - 2.3 + w, -1.05), YELLOW, 9), limb((a - 2.3, .2), (a - 2.3 - w, -1.05), YELLOW, 9),
                       limb((a - 2.3, 1.05), (a - 1.1, .75), YELLOW, 7))
            return VGroup(p, Line([a - 2.3, .25, 0], [a - .85, -.1, 0], color=RED, stroke_width=9), cart((a, 0), 1.35))
        with self.beat(0):
            self.show(always_redraw(pair), Line([-6.9, -1.27, 0], [6.9, -1.27, 0], color=DIM), t=.5)
            self.cue("tied to the robot", FadeIn(tx("a belt", 32, RED, (-5, 2.5))))
            self.cue("you push the robot", x.animate.set_value(6), t=4)
            self.cue("Those are the recorded", FadeIn(eq(r"v,\ \omega\ \text{from the wheels}", size=46, color=GREEN, at=(0, 2.6))))
        with self.beat(1):
            self.cue("the hands are free", FadeIn(tx("hands: the two small arms. Hips: the steering.", 36, YELLOW, (0, -2))))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 1), (0, 80), 6.5, 3.6, (0, -.2), "attempt", "seconds", ((0, "first"), (1, "fifth")), (28, 36, 46, 75))
            self.show(p, t=.4)
            self.cue("After five", Create(p.line([0, 1], [75, 36], BLUE, 7)), Create(p.line([0, 1], [46, 28], YELLOW, 7)), *[FadeIn(p.dot(a, b, c, .11)) for a, b, c in ((0, 75, BLUE), (1, 36, BLUE), (0, 46, YELLOW), (1, 28, YELLOW))], t=1)
            self.show(tx("two tasks, 8 new users", 28, DIM, (0, 2.8)), t=.3)
        with self.beat(3):
            self.wipe()
            for i, (v, l, ph) in enumerate((("\\$32,000", "with battery and computer", "thirty-two thousand"), ("75 kg", "", "seventy-five"), ("walking pace", "", "as fast as a person"))):
                self.cue(ph, FadeIn(big(v, l, (YELLOW, INK, GREEN)[i], (0, 2 - 1.8 * i), 64, 30)))


class S03(F):
    section, heading = 3, "Fifty demonstrations aren't enough"

    def construct(self):
        with self.beat(0):
            h = HBars([("wipe up wine", 50, YELLOW, "50\\%"), ("call the lift", 0, RED, "0\\%"), ("push in 5 chairs", 0, RED, "0\\%")], (0, .6), 6, .7, 1.2, 100, 36)
            self.show(tx("ACT, 50 demonstrations", 34, DIM, (0, 2.8)), t=.3)
            for i, ph in enumerate(("Fifty demonstrations of", "Calling the lift", "Pushing in")):
                self.cue(ph, *h.grow(i))
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(6)
            self.show(Rectangle(width=6, height=.3, stroke_width=0, fill_color=DIM, fill_opacity=.6).move_to([-2, 2.2, 0]), Dot([-2, 1.95, 0], color=RED, radius=.13), tx("lift button", 28, RED, (.1, 1.75)))
            R = []
            for _ in range(20):
                b = VGroup(RoundedRectangle(width=1.0, height=1.3, corner_radius=.12, color=BLUE, stroke_width=2, stroke_opacity=.7), Line([0, .65, 0], [0, 1, 0], color=BLUE, stroke_width=4))
                R.append(b.rotate(rng.normal(0, .12)).move_to([-2 + rng.normal(0, .35), -.4 + rng.normal(0, .2), 0]))
            self.cue("stops a bit differently", LaggedStart(*[FadeIn(r) for r in R], lag_ratio=.12), t=2)
            self.cue("Five centimetres here", FadeIn(tx("5 cm here, 3 degrees there\\\\(our example)", 32, at=(3.8, .2))))
        with self.beat(2):
            self.cue("five hundred demonstrations", FadeIn(tx("500 demonstrations? a minute or more each", 34, RED, (0, -2.2))))
        with self.beat(3):
            self.wipe()
            B = VGroup(Rectangle(width=5.6, height=2.6, color="#a16207", fill_color="#3a2f25", fill_opacity=1, stroke_width=5), tx("825 episodes, table", 40, at=(0, .3)), tx("two arms, no base", 30, DIM, (0, -.45))).move_to([0, .6, 0])
            self.cue("Eight hundred and", FadeIn(B))
            self.cue("Zip bags", FadeIn(tx("zip bags, tape, a coffee machine", 32, at=(0, -1.3))))
            self.cue("Could that help", FadeIn(tx("could that help?", 44, YELLOW, (0, -2.5))))


class S04(F):
    section, heading = 4, "Just mix them"

    def construct(self):
        with self.beat(0):
            a, b = box("new task\\\\50 episodes", (-5, 1.9), 2.6, 1.2, YELLOW, 30), box("archive\\\\825 episodes", (-5, -.1), 2.6, 1.2, DIM, 30)
            self.show(a, b)
            B = VGroup(*[Square(.4, stroke_width=0, fill_color=YELLOW if i < 8 else DIM, fill_opacity=.9).move_to([-1 + .46 * (i % 4), 1.6 - .46 * (i // 4), 0]) for i in range(16)])
            self.cue("half of the examples", LaggedStart(*[FadeIn(q) for q in B], lag_ratio=.05), FadeIn(arrow(a, (-1.3, 1.5)), arrow(b, (-1.3, .4)), tx("batch: half, half", 30, at=(-.3, 2.3))), t=1.2)
            n = box("one network\\\\one loss", (3.8, .9), 2.8, 1.3, GREEN, 32)
            self.cue("The same network", FadeIn(n, Arrow([.9, .9, 0], [2.3, .9, 0], buff=0, color=DIM)))
        with self.beat(1):
            self.cue("filled with zero", FadeIn(tokens(14, (-3.2, -1.7), DIM, .36), tokens(2, (-.1, -1.7), RED, .5, labels=["0", "0"], size=30), tx("the base stands still", 30, RED, (2, -1.7))))
            self.cue("a fourth camera", FadeIn(*[camera((-5.3 + .9 * i, -2.7), 0, .8) for i in range(4)], cross((-2.6, -2.7))))
        with self.beat(2):
            self.wipe()
            p = Plot((-3, 3), (0, 1.1), 8, 2.8, (-1.6, .5), "base speed (sketch)")
            self.show(p, p.fn(lambda x: bell(x, 0, 1, .75), YELLOW, 6), t=.5)
            self.cue("They take those of", FadeIn(tx("mean and spread: new task only", 34, YELLOW, (0, 2.8))))
            self.cue("the many zeros", Create(p.fn(lambda x: bell(x, 0, .3, 1.05), RED, 5, n=300)))
            self.cue("would shrink the spread", FadeIn(tx("mixed: the zeros\\\\shrink the spread", 30, RED, (4.4, 1))))
            self.cue("blown up", FadeIn(eq(r"\frac{v-\mu}{\sigma_{\text{small}}}\ \text{is huge}", size=46, color=RED, at=(0, -2.5))))
        with self.beat(3):
            self.wipe()
            self.cue("this is what it looks like", FadeIn(gripper((0, -.2), 1.8, .9), cup((0, -.55), 1.4), tx("what the archive knows: closing at the right moment", 38, GREEN, (0, -2))))


class S05(F):
    section, heading = 5, "What it brings"

    def construct(self):
        R = [("wine", 50, 95), ("lift", 0, 95), ("chairs", 0, 80), ("rinse pan", 0, 80), ("cupboard", 85, 85), ("high five", 85, 85)]
        G = [VBars([("", a, DIM, f"{a}"), ("", b, GREEN, f"{b}")], (-5.6 + 2.24 * i, .5), .7, 3, .85, 100, 28) for i, (_, a, b) in enumerate(R)]
        for g in G:
            g.shift(UP * (-1 - g.base.get_y()))
        nm = [tx(r[0], 30, at=(-5.6 + 2.24 * i, -1.4)) for i, r in enumerate(R)]
        go = lambda i, ph: self.cue(ph, *G[i].grow(0)[1:], *G[i].grow(1)[1:], FadeIn(G[i].base, nm[i]))
        with self.beat(0):
            self.show(tx("success in \\%: without and with the archive", 30, DIM, (0, 2.95)), t=.3)
            for i, ph in enumerate(("The wine", "The lift", "The chairs", "Rinsing the pan")):
                go(i, ph)
        with self.beat(1):
            self.cue("Many of the tasks", FadeIn(tx("press the button, drive in, turn round: a chain", 34, YELLOW, (0, -2.7))))
            self.cue("two centimetres wide", FadeIn(tx("the button is 2 cm wide", 34, RED, (0, -3.35))))
        with self.beat(2):
            go(4, "The cupboard")
            self.cue("The high five", FadeIn(nm[5], tx("the same", 34, DIM, (-5.6 + 2.24 * 5, 0))))
            self.show(*[tx("fine grasp", 26, GREEN, (-5.6 + 2.24 * i, -1.95)) for i in range(4)], *[tx("no", 26, DIM, (-5.6 + 2.24 * i, -1.95)) for i in (4, 5)], t=.5)
        with self.beat(3):
            self.wipe()
            self.show(tx("the archive doesn't teach the task", 46, DIM, (0, .7)), t=.4)
            self.cue("It teaches the hand", FadeIn(tx("it teaches the hand", 60, GREEN, (0, -.6))))


class S06(F):
    section, heading = 6, "Why mix, and not one after the other?"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["archive", "then the new task"], 2.4, 3.6, 1, 1.2, [DIM, YELLOW], 34)
            self.show(tx("pretrain, then fine-tune", 30, DIM, (0, 1.6)))
            self.cue("First train on", FadeIn(bs, ar))
        with self.beat(1):
            h = HBars([("no archive", 50, DIM, "50\\%"), ("one after the other", 40, RED, "40\\%"), ("mixed", 95, GREEN, "95\\%")], (0, -.6), 6, .65, 1.1, 100, 36)
            self.cue("Forty percent", *h.grow(1))
            self.cue("fifty. Mixed", *h.grow(0))
            self.cue("ninety-five", *h.grow(2))
        with self.beat(2):
            self.wipe()
            A = Ellipse(width=5, height=3, color=BLUE, fill_color=BLUE, fill_opacity=.15).move_to([-2.4, .4, 0])
            B = Ellipse(width=5, height=3, color=YELLOW, fill_color=YELLOW, fill_opacity=.15).move_to([1.2, .4, 0])
            self.show(A, B, tx("good on the archive", 28, BLUE, (-3.6, 2.4)), tx("good on 50 demos", 28, YELLOW, (2.4, 2.4)), tx("weight space (sketch)", 26, DIM, (4.9, -3.3)), t=.5)
            p = curve([[-6.2, -2.4], [-4.6, -.8], [-3.4, .2], [-1, .9], [1.4, .6], [3, -.1]], RED, 6)
            self.cue("nothing reminds the network", Create(p), t=2)
            self.cue("learns them by heart", FadeIn(Dot([3, -.1, 0], color=RED, radius=.13), tx("forgotten the rest", 30, RED, (4.9, -.8))))
        with self.beat(3):
            q = curve([[-6.2, -2.4], [-4, -1.4], [-2, -.7], [-.7, .2]], GREEN, 6)
            self.cue("the archive stays there", Create(q), t=1.2)
            self.play(FadeIn(Dot([-.7, .2, 0], color=GREEN, radius=.13), tx("mixed: good on both", 30, GREEN, (-.6, -1.6))), run_time=.4)
            self.cue("a regulariser", FadeIn(tx("a regulariser", 38, YELLOW, (0, -2.7))))
        with self.beat(4):
            self.wipe()
            v = VBars([("30\\%", 95, GREEN, "95"), ("50\\%", 95, GREEN, "95"), ("70\\%", 90, GREEN, "90")], (0, .2), 1.3, 3.2, 2.4, 100, 34)
            self.show(tx("share in the batch, success in \\%", 30, DIM, (0, 2.9)), v)


class S07(F):
    section, heading = 7, "The base is late"

    def construct(self):
        p = Plot((0, 10), (0, 1.25), 9.5, 2.6, (0, 1.2), "time (sketch)")
        with self.beat(0):
            self.show(p, p.fn(lambda t: 0 if t < 2 else 1, DIM, 4, n=900), t=.5)
            self.cue("the arm follows", Create(p.fn(lambda t: 0 if t < 2 else 1 - np.exp(-(t - 2) * 5), BLUE, 6, n=400)), FadeIn(tx("arm", 30, BLUE).move_to(p.p(1.2, .8))))
            self.cue("it takes a while", Create(p.fn(lambda t: 0 if t < 3 else 1 - np.exp(-(t - 3) * 1), YELLOW, 6)), FadeIn(tx("base", 30, YELLOW).move_to(p.p(5.4, .6))))
        n, d = 11, 3
        C = .56
        x = lambda i: -3.6 + C * i
        arms_ = VGroup(*[VGroup(Square(C - .06, stroke_width=0, fill_color=BLUE, fill_opacity=.8), tx(str(i), 22, BG)).move_to([x(i), -1.4, 0]) for i in range(n)])
        base = VGroup(*[VGroup(Square(C - .06, stroke_width=0, fill_color=YELLOW, fill_opacity=.9), tx(str(i), 22, BG)).move_to([x(i), -2.1, 0]) for i in range(n)])
        with self.beat(1):
            self.cue("forty-five steps", FadeIn(arms_, base, tx("arms", 30, BLUE, (-4.9, -1.4)), tx("base", 30, YELLOW, (-4.9, -2.1))))
            self.cue("the command that's meant", base.animate.shift(LEFT * d * C), t=1.2)
            self.play(*[FadeOut(b) for b in base[:d]], run_time=.4)
        with self.beat(2):
            self.cue("missing d entries", *[FadeIn(cross((x(i), -1.4), s=1)) for i in range(n - d, n)])
            self.cue("the first k minus d", FadeIn(eq(r"\big(a_{\text{arms}}[i],\ a_{\text{base}}[i+d]\big),\quad i<k-d", size=44, color=GREEN, at=(0, -3.1))))
        with self.beat(3):
            self.cue("The chunk already contains", FadeIn(tx("the chunk already contains the future", 34, YELLOW, (0, 3))))


class S08(F):
    section, heading = 8, "Which learner?"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("ACT", "ACT"), ("Diffusion Policy", "Diffusion Policy"), ("nearest neighbours", "looks up the nearest"))):
                self.cue(ph, FadeIn(box(n, (-4.4 + 4.4 * i, 2.4), 3.8, 1, BLUE, 34)), t=.5)
            self.cue("chunks are necessary", FadeIn(tx("chunks: needed by all. Archive: helps almost all.", 34, YELLOW, (0, 1.4))))
        with self.beat(1):
            t = table([["with the archive", "wine", "chairs"], ["ACT", ("95", GREEN), ("100", GREEN)], ["Diffusion Policy", ("65", YELLOW), ("100", GREEN)]], (0, -.3), (4.2, 2, 2), .8, 38)
            self.cue("For the wine", FadeIn(t[0], t[1][0], t[2][0], t[1][1], t[2][1]))
            self.cue("more than two hundred", FadeIn(tx("usually 200+ demonstrations, here 50", 32, DIM, (0, -2))))
            self.cue("both achieve", FadeIn(t[1][2], t[2][2]))
        with self.beat(2):
            self.cue("With little data", FadeIn(tx("little data: the simpler model. More data: often the other way.", 34, GREEN, (0, -2.8))))
        with self.beat(3):
            self.wipe()
            self.show(eq(r"\hat a\in\mathbb R^{45\times16},\qquad \mathcal L=\|\hat a-a\|_1", size=54, at=(0, 1.2)))
            self.cue("Nothing in the learning", FadeIn(tx("the learning rule: unchanged", 38, DIM, (0, -.2))))
            self.cue("New is what", FadeIn(tx("new: what it is fed with", 42, YELLOW, (0, -1.2))))


class S09(F):
    section, heading = 9, "The larger thought"

    def construct(self):
        with self.beat(0):
            c = cart((-3.4, .6), 1.4)
            self.show(c)
            self.cue("adjust its height", FadeIn(lines("fixed height", "wide", "one network per task", size=36, color=RED, at=(2.4, .6))))
        B = lambda x, y, s=.62: VGroup(Rectangle(width=1.1 * s, height=.7 * s, color="#a16207", fill_color="#3a2f25", fill_opacity=1, stroke_width=3)).move_to([x, y, 0])
        with self.beat(1):
            self.cue("Data from another robot", FadeIn(tx("another robot, another room, another task: worth something", 36, YELLOW, (0, -1.9))))
            self.cue("fill in zeros", FadeIn(tx("fill in zeros, and mix", 34, GREEN, (0, -2.7))))
        with self.beat(2):
            self.wipe()
            b0 = B(0, .4, 1.6)
            self.show(b0, tx("800 demonstrations, one laboratory", 34, at=(0, 2.7)))
            W = [B(-5.6 + .8 * i, 1.6 - .55 * j) for i in range(15) for j in range(6)]
            self.cue("with a million", FadeOut(b0), LaggedStart(*[FadeIn(w) for w in W], lag_ratio=.01), t=1.5)
            self.cue("Open X-Embodiment", FadeIn(tx("a million, from twenty laboratories: Open X-Embodiment", 38, YELLOW, (0, -2.4))))
