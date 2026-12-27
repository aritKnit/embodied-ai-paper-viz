"""DD-PPO: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/navigation-and-simulators/dd-ppo.md
Build:   python tools/build_film.py dd-ppo -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "dd-ppo"
    domain = "embodied-ai"


def house(at, w=1.0, c=DIM):
    return VGroup(Rectangle(width=w, height=.7 * w, color=c, stroke_width=2.5), Line([.1 * w, .35 * w, 0], [.1 * w, -.1 * w, 0], color=c, stroke_width=2)).move_to([*at, 0])


def ringpos(n, r, at):
    return [np.array([at[0] + r * np.cos(PI / 2 - TAU * k / n), at[1] + r * np.sin(PI / 2 - TAU * k / n), 0]) for k in range(n)]


class S01(F):
    section, heading = 1, "Eighty years in three days"

    def construct(self):
        with self.beat(0):
            h = VGroup(Rectangle(width=6, height=2.2, color=DIM, stroke_width=4), Line([-1, 1.1, 0], [-1, -.3, 0], color=DIM, stroke_width=4), Line([1.2, -1.1, 0], [1.2, .3, 0], color=DIM, stroke_width=4)).move_to([-3.2, 1.3, 0])
            p = person((-5.6, 1.2), .45, YELLOW)
            self.show(h, p)
            for q in ((-4.6, .75), (-3.6, .8), (-2.4, 1.9), (-1.2, 1.4)):
                self.play(p.animate.move_to([*q, 0]), run_time=.5)
            self.cue("Let's give it eighty", FadeIn(big("80 years", "", YELLOW, (3.6, 1.6), 84)))
        with self.beat(1):
            self.cue("Two and a half billion", FadeIn(eq(r"\frac{2.5\cdot10^9\ \mathrm s}{3600\cdot24\cdot365}\approx79\ \text{years}", size=44, at=(3.6, .3))))
        with self.beat(2):
            G = VGroup(*[house((0, 0), .55, BLUE) for _ in range(64)]).arrange_in_grid(4, 16, buff=.1).move_to([-1.6, -1.4, 0])
            self.cue("in under three days", FadeIn(tx("2.75 days", 40, GREEN, (5, -1.1))))
            self.cue("On sixty-four", LaggedStart(*[FadeIn(g) for g in G], lag_ratio=.02), FadeIn(tx("64 GPUs", 34, BLUE, (5, -1.75))), t=1.3)
        with self.beat(3):
            self.cue("Ninety-eight percent", FadeIn(tx("98\\% success in unseen buildings", 34, GREEN, (0, -2.75))))
        with self.beat(4):
            self.cue("share out one life", FadeIn(tx("how do you share one life among 64 machines?", 34, YELLOW, (0, -3.35))))


class S02(F):
    section, heading = 2, "The boss as a bottleneck"

    def construct(self):
        C = (-3.2, .6)
        b = box("boss", C, 1.5, .9, RED, 34)
        def star(n):
            return VGroup(*[Line(q, [*C, 0], color=DIM, stroke_width=2) for q in ringpos(n, 2, C)], *[Circle(.2 if n < 20 else .13, color=BLUE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(q) for q in ringpos(n, 2, C)])
        with self.beat(0):
            s = star(4)
            self.cue("a boss and many workers", FadeIn(s, b))
            self.cue("send their experiences", *[ShowPassingFlash(Line(q, [*C, 0], color=YELLOW, stroke_width=8), time_width=.5) for q in ringpos(4, 2, C)], t=1.2)
            self.cue("sends the new network", *[ShowPassingFlash(Line([*C, 0], q, color=GREEN, stroke_width=8), time_width=.5) for q in ringpos(4, 2, C)], t=1.2)
        with self.beat(1):
            s2 = star(64)
            self.cue("With sixty-four", FadeOut(s), FadeIn(s2), b.animate.set_z_index(3))
            P = VGroup(*[Square(.2, color=YELLOW, stroke_width=1.5, fill_color=YELLOW, fill_opacity=.6) for _ in range(40)]).arrange_in_grid(8, 5, buff=.03).move_to([.1, .6, 0]).set_z_index(4)
            self.cue("Sixty-four streams", LaggedStart(*[FadeIn(q) for q in P], lag_ratio=.04), t=1.5)
            self.cue("the queue gets longer", FadeIn(tx("the workers wait", 32, RED, (-3.2, -1.9))))
        with self.beat(2):
            for i, v in enumerate((17, 16, 14)):
                self.cue(("They just carry on", "an old version", "asynchronous")[i], FadeIn(box(f"network v{v}", (3.8, 2.3 - .85 * i), 2.6, .7, (GREEN, YELLOW, RED)[i], 30)), t=.4)
            self.cue("P P O", FadeIn(tx("PPO is on-policy: only fresh data", 32, YELLOW, (3.6, -.4))))
            self.cue("A lot of it destroys", FadeIn(tx("too stale: learning breaks", 32, RED, (3.6, -1))))
        with self.beat(3):
            self.cue("no boss, and no old data", FadeIn(tx("no boss, and no old data: a third way?", 40, GREEN, (0, -2.9))))


class S03(F):
    section, heading = 3, "Everyone does everything"

    def construct(self):
        C, N = (-3.7, .3), 6
        pos = ringpos(N, 1.9, C)
        cols = [RED, YELLOW, GREEN, BLUE, PURPLE, INK]
        W = VGroup(*[Circle(.42, color=DIM, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to(q) for q in pos])
        with self.beat(0):
            b = box("boss", C, 1.4, .8, RED, 32)
            self.show(b, W)
            self.cue("Fire the boss", FadeOut(b, scale=.3))
        with self.beat(1):
            self.cue("a complete copy", FadeIn(*[tx("$\\theta$", 34).move_to(q) for q in pos]))
            self.cue("its own gradient", *[FadeIn(Square(.22, stroke_width=0, fill_color=c, fill_opacity=1).move_to(q + .55 * (q - np.array([*C, 0])) / 1.9)) for q, c in zip(pos, cols)])
            self.cue("images are large", FadeIn(tx("images: large", 32, RED, (3.6, 2.5)), Square(1.1, stroke_width=0, fill_color=RED, fill_opacity=.6).move_to([6, 2.2, 0])))
            self.cue("Gradients are comparatively", FadeIn(tx("gradients: comparatively small", 32, GREEN, (3.4, 1.2)), Square(.22, stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to([6.2, 1.2, 0])))
        with self.beat(2):
            self.cue("the average of all", FadeIn(eq(r"\theta_n\leftarrow\text{update}\big(\theta_n,\ \tfrac1N\sum_n\nabla_{\theta}J_n\big)", size=42, color=YELLOW, at=(3.5, .1))))
            self.cue("identical again", *[c.animate.set_stroke(GREEN, 5) for c in W])
        with self.beat(3):
            self.cue("The averaging is called", FadeIn(tx("AllReduce", 40, BLUE, (-3.7, .3))))
            A = [Arrow(pos[k], pos[(k + 1) % N], buff=.48, color=DIM, stroke_width=4) for k in range(N)]
            self.cue("passes a piece on", *[GrowArrow(a) for a in A])
            for _ in range(2):
                self.play(*[ShowPassingFlash(Line(pos[k], pos[(k + 1) % N], color=cols[k], stroke_width=12), time_width=.6) for k in range(N)], run_time=1)
            self.cue("The amount that each", FadeIn(eq(r"\text{sent per worker}=2\,\frac{N-1}{N}\,|\theta|\ <\ 2|\theta|", size=36, at=(3.5, -1.1)), tx("(ring version of AllReduce)", 26, DIM, (3.5, -1.75))))
        with self.beat(4):
            self.cue("with reinforcement learning", FadeIn(tx("known from image networks, new for reinforcement learning", 34, GREEN, (0, -2.9))))


class S04(F):
    section, heading = 4, "Is that still the same algorithm?"

    def construct(self):
        with self.beat(0):
            self.cue("is an average over data", FadeIn(eq(r"\frac1N\sum_{n=1}^{N}\frac1B\sum_{i\in\mathcal B_n}g_i\ =\ \frac1{NB}\sum_i g_i", size=50, at=(0, 2.2))))
            G = VGroup(*[Square(.17, stroke_width=0, fill_color=BLUE, fill_opacity=.8) for _ in range(64)]).arrange_in_grid(4, 16, buff=.08).move_to([-3.4, .6, 0])
            self.cue("sixty-four workers with a small", FadeIn(G))
            self.cue("one worker with a huge", FadeIn(eq("=", size=56, at=(0, .6))), TransformFromCopy(G, Rectangle(width=3.9, height=.95, stroke_width=0, fill_color=BLUE, fill_opacity=.8).move_to([3, .6, 0])))
        with self.beat(1):
            self.cue("Each has four houses", FadeIn(eq(r"4\cdot128=512", size=44, at=(-3.4, -.6))))
            self.cue("Times sixty-four", FadeIn(eq(r"64\cdot512=32{,}768\ \text{steps per round}", size=44, color=YELLOW, at=(2.4, -.6))))
        with self.beat(2):
            rng = np.random.default_rng(4)
            def fan(x, sd):
                return VGroup(*[Line([x, -2.4, 0], [x + 1.7 * np.cos(.2 + e), -2.4 + 1.7 * np.sin(.35 + e), 0], color=c, stroke_width=3, stroke_opacity=.7) for e, c in ((rng.normal(0, sd), RED if sd > .2 else GREEN) for _ in range(14))])
            self.cue("a quieter gradient", FadeIn(fan(-4.6, .36), tx("1 worker", 28, RED, (-3.8, -3.2))))
            self.cue("it's eight times smaller", FadeIn(fan(-.8, .045), tx("64 workers", 28, GREEN, (0, -3.2)), eq(r"\frac1{\sqrt{64}}=\frac18", size=44, color=YELLOW, at=(3.6, -1.7))))
        with self.beat(3):
            self.cue("They leave that out", FadeIn(tx("no advantage normalisation", 30, PURPLE, (4.2, -2.8))))


class S05(F):
    section, heading = 5, "The slowest one"

    def construct(self):
        rng = np.random.default_rng(8)
        sp = np.sort(rng.gamma(9, .11, 32))[::-1]
        rng.shuffle(sp)
        L0, y = -6, lambda i: 2.7 - .105 * i
        with self.beat(0):
            self.cue("a tiny flat", FadeIn(house((4.2, 2.3), .7, GREEN), tx("tiny flat", 28, GREEN, (5.8, 2.3))))
            self.cue("a palace", FadeIn(house((4.1, 1.2), 1.4, RED), tx("palace", 28, RED, (5.8, 1.2))))
        t = ValueTracker(0)
        cut = np.sort(5.6 / sp)[int(.6 * 32)]
        B = VGroup(*[always_redraw(lambda i=i: Line([L0, y(i), 0], [L0 + min(5.6, sp[i] * t.get_value()) + .01, y(i), 0], color=GREEN if sp[i] * t.get_value() >= 5.6 else YELLOW, stroke_width=6)) for i in range(32)])
        fin = DashedLine([L0 + 5.6, 2.8, 0], [L0 + 5.6, -.7, 0], color=INK)
        with self.beat(1):
            self.cue("waits for the slowest", FadeIn(fin, B, tx("workers in one round (illustration)", 26, DIM, (-3.2, -.95))))
            self.cue("nobody's held up", FadeIn(eq(r"0.95^{64}\approx0.04", size=48, color=RED, at=(3.9, 0))))
            self.cue("practically every round", FadeIn(tx("practically every round is slow", 30, RED, (3.9, -.7))))
        with self.beat(2):
            self.play(t.animate.set_value(cut), run_time=2.2, rate_func=linear)
            self.cue("As soon as sixty percent", FadeIn(tx("60\\% done: everybody stops", 36, YELLOW, (0, -1.8))))
            self.cue("An unfinished walk", FadeIn(eq(r"\hat A_T:\ \text{the missing end is estimated by }V(s_T)", size=40, color=BLUE, at=(0, -2.5))))
        with self.beat(3):
            self.cue("everybody else wins time", FadeIn(tx("the last ones lose a few steps, all win time", 32, GREEN, (0, -3.2))))


class S06(F):
    section, heading = 6, "How well does it scale?"

    def construct(self):
        pl = Plot((0, 260), (0, 260), 4.6, 4, (-3.7, .4), xt=(8, 128, 256), yt=(107, 196), x="GPUs", y="speed-up")
        with self.beat(0):
            self.show(pl, pl.fn(lambda x: x, DIM, 3))
            for n, s, ph in ((8, 7.3, "seven point three"), (128, 107, "a hundred and seven"), (256, 196, "a hundred and ninety")):
                self.cue(ph, FadeIn(pl.dot(n, s, GREEN, .12)))
        with self.beat(1):
            for i, (a, b_, r, ph) in enumerate((("7.3", 8, "0.91", "Ninety-one percent"), ("107", 128, "0.84", "eighty-four"), ("196", 256, "0.77", "seventy-seven"))):
                self.cue(ph, FadeIn(eq(rf"\frac{{{a}}}{{{b_}}}={r}", size=42, color=GREEN, at=(.6 + 2.4 * i, 2.1))), t=.4)
            self.cue("only there for the waiting", FadeIn(tx("256 cards: about 60 only wait", 30, DIM, (3, 1.2))))
        with self.beat(2):
            self.cue("Steps per second", FadeIn(tx("steps per second is not learning per second", 32, RED, (3.2, .5))))
        with self.beat(3):
            q = Plot((0, 2.42), (0, 1.05), 4.6, 1.8, (3.4, -1.3), y="of the final SPL (sketch)")
            c = q.fn(lambda x: 1 / (1 + np.exp(-(x - .55) * 5)) * .985 + .0, YELLOW, 5, .02)
            self.show(q, *[tx(s, 24, DIM, q.p(x, -.12)[:2]) for x, s in ((1, "100M"), (2.4, "2.5B"))], t=.4)
            self.cue("ninety percent of the", Create(c), FadeIn(q.dot(1, .89, RED, .1), tx("90\\%", 28, RED, q.p(1.25, .7)[:2])), t=1)
            self.cue("The remaining ten percent", FadeIn(tx("the last 10\\% cost 96\\% of the time (log axis)", 32, YELLOW, (0, -3.2))))


class S07(F):
    section, heading = 7, "What does ``solved'' mean?"

    def construct(self):
        h = HBars([("Habitat, depth", .79, DIM, "0.79"), ("DD-PPO, colour + depth", .948, GREEN, "0.95"), ("DD-PPO, colour only", .92, YELLOW, "0.92"), ("DD-PPO, blind", .676, RED, "0.68")], (-1.6, 1.3), 3.6, .46, .7, 1, 30)
        with self.beat(0):
            self.cue("zero point nine five", FadeIn(tx("SPL on the test", 32, YELLOW, (-1.4, 2.95))), *h.grow(1))
            self.cue("Habitat's best", *h.grow(0))
        with self.beat(1):
            f = VGroup(Rectangle(width=6.6, height=2.6, color=DIM, stroke_width=4), Line([-1.4, 1.3, 0], [-1.4, -.4, 0], color=DIM, stroke_width=4), Line([1.2, -1.3, 0], [1.2, .4, 0], color=DIM, stroke_width=4)).move_to([-3, -2.1, 0])
            pts = [(-5.9, -1.3), (-4.9, -2.3), (-4.3, -2.95), (-3.2, -2.4), (-1.9, -1.3), (-1.1, -1.6), (-.1, -3)]
            self.show(f, t=.4)
            self.cue("only about five percent", Create(curve(pts, GREEN, 5)), Create(curve([(a + (.12 if 0 < i < 6 else 0), b_ + (.14 if i % 2 and 0 < i < 6 else -.06 if 0 < i < 6 else 0)) for i, (a, b_) in enumerate(pts)], YELLOW, 5)), t=1.4)
            self.cue("it guesses right", FadeIn(lines("it guesses,", "and guesses right:", "it knows how people", "build flats", size=32, color=YELLOW, at=(3.7, -2.1), left=False)))
        with self.beat(2):
            self.cue("Zero point nine two", *h.grow(2))
        with self.beat(3):
            self.cue("Even the blind", *h.grow(3), FadeIn(tx("blind: arrives in 95\\% of cases", 28, RED, (4.4, .25))))


class S08(F):
    section, heading = 8, "Pull the plug on the compass"

    def construct(self):
        cp = VGroup(Circle(.8, color=YELLOW, stroke_width=5), Polygon([-.14, 0, 0], [.14, 0, 0], [0, .65, 0], stroke_width=0, fill_color=RED, fill_opacity=1), Polygon([-.14, 0, 0], [.14, 0, 0], [0, -.65, 0], stroke_width=0, fill_color=INK, fill_opacity=1)).move_to([-5, 1.5, 0])
        with self.beat(0):
            self.show(cp, tx("GPS + compass", 28, YELLOW, (-5, .4)))
            self.cue("take away its compass", FadeOut(cp[1:]), cp[0].animate.set_stroke(DIM), Create(cross((-5, 1.5), RED, 1.5)))
            self.cue("at the beginning", FadeIn(tx("the goal only once, at the start", 30, at=(-3.2, -.2))))
        h = VBars([("with, 2.5B", .92, GREEN, "0.92"), ("without, 100M", 0, RED, "0"), ("without, 2.5B", .15, RED, "0.15")], (3, 1.1), 1.1, 2.2, 2.4, .92, 28)
        with self.beat(1):
            self.cue("After a hundred million", *h.grow(1), *h.grow(0))
            self.cue("zero point one five", *h.grow(2), FadeIn(tx("SPL, colour camera", 26, DIM, (3, 2.85))))
        with self.beat(2):
            self.cue("Not", FadeIn(tx("solved: finding your way with a perfect sense of position", 32, YELLOW, (0, -1.3))))
            self.cue("where am I", FadeIn(tx("still open: where am I?", 36, RED, (0, -1.9))))
        with self.beat(3):
            self.cue("A task can be solved", FadeIn(tx("a task can be solved without the problem being solved", 34, GREEN, (0, -2.55))))
        with self.beat(4):
            self.cue("a learned odometry", FadeIn(tx("later: learned visual odometry (Zhao et al., 2021)", 28, BLUE, (0, -3.2))))


class S09(F):
    section, heading = 9, "What you take home"

    def construct(self):
        K = ("gradients, not images", "cut off the last ones", "log axis")
        with self.beat(0):
            self.show(tx("three things for your own code", 36, YELLOW, (0, 2.7)))
        for i, ph in enumerate(("Send gradients", "never wait", "logarithmic axis")):
            with self.beat(i + 1):
                self.cue(ph, FadeIn(box(K[i], (-4.4 + 4.4 * i, 1.4), 4, 1.1, (GREEN, YELLOW, BLUE)[i], 30)))
        with self.beat(4):
            a = VGroup(RoundedRectangle(width=1.1, height=1.3, corner_radius=.2, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), Dot([-.22, .2, 0], .09, color=BLUE), Dot([.22, .2, 0], .09, color=BLUE)).move_to([-4, -1.6, 0])
            self.cue("you can't talk to it", FadeIn(a))
            self.cue("go to the kitchen", FadeIn(bubble("go to the kitchen, and wait at the fridge", (1.6, -.7), YELLOW, 30)))
            self.cue("it's helpless", FadeIn(tx("?", 72, RED, (-4, -.4)), tx("it only understands: 5 m ahead, 3 to the left", 30, DIM, (1.6, -2))))
