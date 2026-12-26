"""Hindsight Experience Replay: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/reward-design/her.md
Build:   python tools/build_film.py her -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "her"


def flag(x, y, c=GREEN, s=1.0):
    return VGroup(Line([x, y, 0], [x, y + .75 * s, 0], color=INK, stroke_width=4), Polygon([x, y + .75 * s, 0], [x + .5 * s, y + .58 * s, 0], [x, y + .4 * s, 0], color=c, fill_color=c, fill_opacity=.9, stroke_width=1))


def puck(x, y, c=BLUE, r=.2):
    return Circle(r, color=c, fill_color=c, fill_opacity=.8, stroke_width=2).move_to([x, y, 0])


def table_top(at=(-2, 0), w=8.6, h=4.6):
    return RoundedRectangle(width=w, height=h, corner_radius=.15, color=DIM, stroke_width=4).move_to([*at, 0])


def lamps(state, y, x0=-3, dx=1.1, r=.36):
    return VGroup(*[Circle(r, color=YELLOW if b else DIM, fill_color=YELLOW, fill_opacity=.9 if b else 0, stroke_width=4).move_to([x0 + dx * i, y, 0]) for i, b in enumerate(state)])


class S01(F):
    section, heading = 1, "A thousand failures, no information"

    def construct(self):
        M = (.9, 1.1)
        L = [(-2.9, -1.4), (1.4, -1.2), (-.6, 1.1), (-4.4, .6), (-1.6, -.4), (-5, -1.7), (-3.4, 1.7), (1.7, .2)]
        with self.beat(0):
            self.show(table_top(), puck(-5.6, 0, INK), Cross(scale_factor=.22, stroke_color=RED, stroke_width=7).move_to([*M, 0]))
            self.cue("minus one otherwise", FadeIn(tx("at the mark: 0", 34, GREEN, (4.9, 1.7)), tx("otherwise: $-1$", 34, RED, (4.9, 1.1))))
        ps = VGroup()
        with self.beat(1):
            for i, (x, y) in enumerate(L):
                p = puck(-5.6, 0)
                self.add(p)
                self.play(p.animate.move_to([x, y, 0]), run_time=.55)
                m = tx("$-1$", 30, RED, (4.2 + .7 * (i % 3), .1 - .6 * (i // 3)))
                self.play(FadeIn(m), run_time=.2)
                ps.add(p)
        with self.beat(2):
            self.cue("There's no slope", FadeIn(tx("every value the same:\\\\no slope", 32, DIM, (4.9, -2.3))))
        with self.beat(3):
            self.cue("On the third try", ps[2].animate.set_color(YELLOW).scale(1.4), *[p.animate.set_opacity(.25) for i, p in enumerate(ps) if i != 2])
            self.cue("twenty centimetres", FadeIn(DoubleArrow([-.4, 1.1, 0], [.8, 1.1, 0], buff=0, color=YELLOW, stroke_width=4, tip_length=.15), tx("20 cm", 28, YELLOW, (.2, 1.5))))
            self.cue("how to hit twenty", FadeIn(flag(-.6, 1.3)))


class S02(F):
    section, heading = 2, "How bad is it, exactly?"

    def construct(self):
        rng = np.random.default_rng(6)
        a, b = rng.integers(0, 2, 9), rng.integers(0, 2, 9)
        with self.beat(0):
            A, B = lamps(a, 1, -3.6, .95), lamps(b, 2.2, -3.6, .95)
            self.show(A, tx("state", 32, DIM, (-5.4, 1)), t=.5)
            self.cue("try to reach another", FadeIn(B, tx("goal", 32, YELLOW, (-5.4, 2.2))))
            for i in (2, 5):
                a[i] ^= 1
                self.play(Transform(A, lamps(a, 1, -3.6, .95)), run_time=.6)
        with self.beat(1):
            self.cue("With thirteen lamps", FadeIn(eq(r"2^{13}=8{,}192", size=54, at=(-3.4, -.7))))
            self.cue("once in six hundred", FadeIn(tx("random success: about 1 in 600", 32, DIM, (-3.4, -1.6))))
            self.cue("With forty lamps", FadeIn(eq(r"2^{40}\approx1.1\times10^{12}", size=54, color=RED, at=(3.4, -.7))))
            self.cue("Not once", FadeIn(tx("never", 40, RED, (3.4, -1.7))))
        with self.beat(2):
            self.wipe()
            p = Plot((1, 50), (0, 1.05), 9, 4, (0, -.2), "number of lamps", "success (sketch)", xt=(13, 25, 50), yt=(1,))
            self.show(p, t=.4)
            self.play(Create(p.fn(lambda x: 1 / (1 + np.exp(2.2 * (x - 14.5))), RED, 6)), run_time=1.6)
            self.cue("More training doesn't", FadeIn(tx("more training, bigger network: no change", 34, at=(1.4, 1))))


class S03(F):
    section, heading = 3, "The usual repair, and why it hurts"

    def construct(self):
        with self.beat(0):
            self.cue("reward shaping", FadeIn(eq(r"r=-\,\|\,\text{puck}-\text{goal}\,\|", size=52, color=YELLOW, at=(0, 2.2)), tx("reward shaping", 34, DIM, (0, 1.3))))
        with self.beat(1):
            T = [("distance", "Distance,"), ("squared distance", "squared distance"), ("change in distance", "the change in")]
            for i, (n, ph) in enumerate(T):
                x = -4.3 + 4.3 * i
                self.cue(ph, FadeIn(tx(n, 34, at=(x, .1))), t=.3)
            self.cue("None of them", *[Create(cross((-4.3 + 4.3 * i, -.7), RED, 1.2)) for i in range(3)])
        with self.beat(2):
            self.wipe()
            t = Line([-5, -1.9, 0], [5, -1.9, 0], color=DIM, stroke_width=5)
            ar = arm((2.2, -1.3, -1.2), (-3.4, -1.9), scale=1.5)
            pk = puck(.4, -1.7)
            self.cue("closer on average", FadeIn(tx("1. closer on average $\\neq$ there at the end", 36, at=(0, 2.6))))
            self.cue("a hint punishes", FadeIn(t, ar, pk, tx("2. a clumsy touch costs reward", 36, at=(0, 1.9))))
            self.cue("it moves away", pk.animate.shift(RIGHT * 2.4), FadeIn(tx("worse!", 34, RED, (2.8, -1))))
            self.cue("never to touch it", Rotate(VGroup(*ar[1:]), .5, about_point=np.array([-3.4, -1.9, 0])), FadeIn(tx("safest: don't touch", 38, RED, (0, -2.7))))
        with self.beat(3):
            self.wipe()
            self.show(eq(r"r\in\{-1,\,0\}", size=80, color=GREEN, at=(0, .7)))
            self.cue("It's just silent", FadeIn(tx("exactly what we want, just silent", 38, DIM, (0, -.8))))


class S04(F):
    section, heading = 4, "Change the question, not the reward"

    def construct(self):
        T = [(-5.6, -1), (-4, .2), (-2.3, .5), (-.6, 1.1)]
        self.add(table_top((-2, 0), 8.6, 4.4))
        with self.beat(0):
            gm = Cross(scale_factor=.22, stroke_color=RED, stroke_width=7).move_to([1.4, -1, 0])
            tr = poly([[*q, 0] for q in T], BLUE, 5)
            ds = VGroup(*[puck(*q, BLUE, .12) for q in T[:-1]], puck(*T[-1]))
            self.show(gm, tr, ds)
        rw = lambda v: VGroup(*[tx(s, 34, GREEN if s == "0" else RED, (3.4 + .85 * i, .4)) for i, s in enumerate(v)])
        with self.beat(1):
            r1, r2 = rw(("$-1$", "$-1$", "$-1$", "$-1$")), rw(("$-1$", "$-1$", "$-1$", "0"))
            self.show(r1, tx("rewards", 30, DIM, (4.7, 1.1)), t=.4)
            self.cue("Pretend that this", gm.animate.set_opacity(.15), FadeIn(flag(-.6, 1.25)))
            self.cue("a reward of zero", Transform(r1, r2))
        with self.beat(2):
            self.cue("State and goal in", FadeIn(eq(r"\pi(s,", "g", ")", size=52, at=(4.7, -.8)).set_color_by_tex("g", YELLOW)))
            self.cue("The critic too", FadeIn(eq(r"Q(s,a,", "g", ")", size=52, at=(4.7, -1.7))))
        with self.beat(3):
            rng = np.random.default_rng(1)
            F_ = [(rng.uniform(-5.6, 1.5), rng.uniform(-1.7, 1.2)) for _ in range(13)]
            hs = VGroup(*[Circle(.85, stroke_width=0, fill_color=GREEN, fill_opacity=.13).move_to([*f, 0]) for f in F_])
            self.cue("every failure is", *[FadeIn(flag(*f, GREEN, .7)) for f in F_])
            self.cue("the lessons spread", FadeIn(hs), gm.animate.set_opacity(1), t=1.2)


class S05(F):
    section, heading = 5, "By hand"

    def construct(self):
        S = [(0, 0, 0, 0), (1, 0, 0, 0), (1, 0, 1, 0), (0, 0, 1, 0)]
        Y = [1.6, .5, -.6, -1.7]
        mk = lambda s, y: lamps(s, y, -4.1, .8, .28)
        with self.beat(0):
            self.show(tx("goal", 30, YELLOW, (-5.8, 2.6)), t=.3)
            g = mk((1, 1, 1, 1), 2.6)
            self.cue("Goal: all on", FadeIn(g))
            self.show(mk(S[0], Y[0]), tx("start", 30, DIM, (-5.8, Y[0])), t=.4)
            h1 = tx("goal 1111", 32, RED, (1, 2.6))
            for i, ph in ((1, "flips the first lamp"), (2, "then the third"), (3, "then the first again")):
                self.cue(ph, FadeIn(mk(S[i], Y[i]), tx(f"flip {(0, 1, 3, 1)[i]}", 30, DIM, (-5.8, Y[i]))), t=.4)
            self.cue("Three rewards of", FadeIn(h1, *[tx("$-1$", 38, RED, (1, Y[i])) for i in (1, 2, 3)]))
        with self.beat(1):
            self.cue("only the third lamp", Transform(g, mk(S[3], 2.6)), FadeIn(tx("goal 0010", 32, GREEN, (3.6, 2.6))))
            for i, ph, v in ((1, "After the first flip", "$-1$"), (2, "After the second", "$-1$"), (3, "After the third", "0")):
                self.cue(ph, FadeIn(tx(v, 38 if i < 3 else 52, RED if i < 3 else GREEN, (3.6, Y[i]))), t=.4)
        with self.beat(2):
            self.show(tx("value", 32, YELLOW, (5.8, 2.6)), t=.3)
            self.cue("is worth zero", FadeIn(tx("0", 42, YELLOW, (5.8, Y[3]))))
            self.cue("it's worth minus one", FadeIn(tx("$-1$", 42, YELLOW, (5.8, Y[2]))))
            self.cue("count the distance", FadeIn(tx("$-2$", 42, YELLOW, (5.8, Y[1]))))
        with self.beat(3):
            self.cue("where state and goal differ", FadeIn(tx("rule: flip a lamp where state and goal differ", 36, GREEN, (-1.2, -2.7))))
            self.cue("solves fifty", FadeIn(tx("50 lamps: solved", 38, YELLOW, (4.6, -2.7))))


class S06(F):
    section, heading = 6, "Why this isn't cheating"

    def construct(self):
        c = box(r"$(s,\ a,\ s')$", (0, 1.4), 5, 1.4, BLUE, 60)
        with self.beat(0):
            self.show(c)
        with self.beat(1):
            self.cue("That's true, whatever", FadeIn(tx("a physical fact", 32, BLUE, (0, .4))))
            g = [box("$g$: red mark", (-2.2, -.7), 3.2, .9, RED, 34), box("$r=-1$", (1.9, -.7), 2.4, .9, RED, 34)]
            g2 = [box("$g$: where it stopped", (-2.2, -.7), 3.8, .9, GREEN, 32), box("$r=0$", (1.9, -.7), 2.4, .9, GREEN, 34)]
            self.play(FadeIn(*g), run_time=.4)
            self.cue("we can compute the", *[Transform(a, b) for a, b in zip(g, g2)])
        with self.beat(2):
            self.cue("For PPO", FadeIn(tx("PPO: not valid", 40, RED, (-3.4, -2.3))))
            self.cue("doesn't care who", FadeIn(tx("Q-learning (DDPG): valid", 40, GREEN, (3, -2.3))))
        with self.beat(3):
            self.wipe()
            self.show(tx("condition: the goal must not change the physics", 38, YELLOW, (0, 2.4)))
            d = [VGroup(Rectangle(width=1.5, height=2.4, color=c_, stroke_width=5), Dot([.5, 0, 0], color=c_)).move_to([x, -.2, 0]) for x, c_ in ((-2.2, GREEN), (2.2, DIM))]
            self.cue("leave through the left", FadeIn(*d))
            self.cue("only opens for", Create(cross((-2.2, -.2), RED, 2)), FadeIn(tx("then relabelling would lie", 34, RED, (0, -2.1))))
        with self.beat(4):
            self.cue("Lucky outcomes", FadeIn(tx("random world: lucky outcomes look too reachable", 34, DIM, (0, -2.9))))


class S07(F):
    section, heading = 7, "Which goals to pretend?"

    def construct(self):
        X = lambda t: -6 + 12 * t / 50
        with self.beat(0):
            self.show(Line([X(0), 1.4, 0], [X(50), 1.4, 0], color=DIM), VGroup(*[Dot([X(t), 1.4, 0], radius=.06, color=BLUE) for t in range(51)]), tx("one episode, 50 steps", 32, DIM, (0, 2.5)))
        with self.beat(1):
            self.cue("The final one", FadeIn(flag(X(50), 1.5, DIM)))
            d = Dot([X(12), 1.4, 0], color=YELLOW, radius=.17)
            T = (13, 21, 34, 47)
            self.cue("pick four random", FadeIn(d), *[FadeIn(flag(X(t), 1.5)) for t in T])
            self.cue("becomes the goal", *[Create(CurvedArrow([X(12), 1.2, 0], [X(t), 1.2, 0], angle=.7, color=GREEN, stroke_width=3, tip_length=.15)) for t in T], t=1)
        with self.beat(2):
            b = VGroup(*[Rectangle(width=1.5, height=.7, stroke_width=1, stroke_color=BLACK, fill_color=BLUE if i == 0 else GREEN, fill_opacity=.85).move_to([-5 + 1.5 * i, -1.6, 0]) for i in range(5)])
            self.cue("joined by four", FadeIn(b))
            self.cue("eighty percent", FadeIn(tx(r"80\% hindsight", 32, GREEN, (-1.2, -2.35))))
            self.cue("twenty percent", FadeIn(tx(r"20\% real", 32, BLUE, (-5, -2.35))))
            p = Plot((0, 16), (0, 1.1), 3.6, 1.7, (4.6, -1.7), "$k$ (sketch)", "score", xt=(4, 8, 16), size=24)
            self.cue("With more than eight", FadeIn(p, p.fn(lambda x: 1.0 * (1 - np.exp(-x / 1.3)) * (1 if x < 7 else np.exp(-(x - 7) / 14)), YELLOW, 5)))
        with self.beat(3):
            self.cue("random other episodes", FadeIn(tx("goals from other episodes: no help", 34, RED, (0, -3.55))))


class S08(F):
    section, heading = 8, "The policy that learns from it"

    def construct(self):
        with self.beat(0):
            I = [box(t, (-4.7, y), 3.9, .8, c, 30) for t, y, c in (("gripper", 1.6, BLUE), ("object $-$ gripper", .5, BLUE), ("goal $-$ object", -.6, YELLOW))]
            n = box("3 layers of 64", (0, .5), 3, 1.6, INK, 36)
            o = box("move $x,y,z$, fingers", (4.7, .5), 3.9, 1, GREEN, 32)
            for b, ph in zip(I, ("sees the gripper", "the object relative", "the target relative")):
                self.cue(ph, FadeIn(b, arrow(b, n)), t=.4)
            self.cue("outputs four", FadeIn(n, o, arrow(n, o)))
            self.cue("deterministic", FadeIn(tx(r"deterministic, no $\log\pi$", 32, DIM, (0, -1.7))))
        with self.beat(1):
            self.wipe()
            nl = Line([-5, .4, 0], [5, .4, 0], color=DIM, stroke_width=5)
            q = eq(r"Q\in\Big[-\frac{1}{1-0.98},\ 0\Big]", size=52, at=(0, 2.2))
            self.cue("Each step costs", Write(q), t=1)
            st = VGroup(Line([-5, 0, 0], [-5, .8, 0], color=RED, stroke_width=9), Line([5, 0, 0], [5, .8, 0], color=GREEN, stroke_width=9), tx("$-50$", 38, RED, (-5, -.5)), tx("0", 38, GREEN, (5, -.5)))
            self.cue("the worst possible", FadeIn(nl, st))
            d = Dot([0, .4, 0], color=YELLOW, radius=.2)
            self.play(FadeIn(d), run_time=.3)
            self.until("clip every target")
            self.play(d.animate.move_to([-4.8, .4, 0]), run_time=.6)
            self.play(d.animate.move_to([-4.2, .4, 0]), run_time=.3)
        with self.beat(2):
            self.cue("one time in five", FadeIn(tx(r"20\% random action", 38, PURPLE, (-3.2, -1.7))))
            self.cue("Otherwise the policy", FadeIn(tx(r"80\% policy + noise", 38, YELLOW, (3.2, -1.7))))
        with self.beat(3):
            self.wipe()
            rng = np.random.default_rng(5)
            v = rng.normal(0, 1, (110, 2))
            D = VGroup(*[Dot([*(p * .25), 0], radius=.06, color=GREEN) for p in v])
            self.show(D, tx("achieved goals (illustration)", 30, DIM, (0, -3.3)), Cross(scale_factor=.2, stroke_color=RED, stroke_width=7).move_to([4.4, 1.2, 0]))
            self.until("The curriculum creates")
            self.play(*[d.animate.move_to([*(p * [.9, .5]), 0]) for d, p in zip(D, v)], run_time=1.6)
            self.until("they get further")
            self.play(*[d.animate.move_to([*(p * [2.3, .95]), 0]) for d, p in zip(D, v)], run_time=1.8)


class S09(F):
    section, heading = 9, "The evidence"

    def construct(self):
        with self.beat(0):
            Ps = []
            for i, (n, ph, k) in enumerate((("push", "Push a box", .7), ("slide", "slide a puck", 2.4), ("pick up", "pick up a box", 1.2))):
                p = Plot((0, 10), (0, 1.1), 3.4, 2.6, (-4.6 + 4.6 * i, .4), "training", "success" if i == 0 else "", yt=(1,) if i == 0 else ())
                Ps.append((p, k))
                self.cue(ph, FadeIn(p, tx(n, 36, at=(-4.6 + 4.6 * i, 2.5))), t=.4)
            self.cue("Without hindsight", *[Create(p.fn(lambda x: .02, RED, 5)) for p, _ in Ps])
            self.cue("With it", *[Create(p.fn(lambda x, k=k: .97 / (1 + np.exp(-1.4 * (x - 1 - k * 1.4))), GREEN, 5)) for p, k in Ps], t=1.2)
            self.show(tx("curves: sketch", 28, DIM, (5.6, -1.8)), t=.3)
            self.cue("two and a half hours", FadeIn(tx("push and pick: about 2.5 h on 8 CPU cores", 34, at=(0, -2.6))))
        with self.beat(1):
            self.wipe()
            self.cue("Half of the training", FadeIn(tx("picking: half of the episodes start with the box in hand", 36, YELLOW, (0, .9))))
            self.cue("Hindsight can only teach", FadeIn(tx("hindsight teaches only what happens by accident", 36, at=(0, -.3))))
        with self.beat(2):
            self.wipe()
            mk = lambda n, y: VGroup(*[(tick if i < n else cross)((-1.6 + 1.5 * i, y)) for i in range(5)])
            self.cue("Two successes out", FadeIn(tx("real robot", 36, DIM, (-4.6, 1.3)), mk(2, 1.3)))
            self.cue("with a centimetre", FadeIn(tx("+ 1 cm noise\\\\in training", 36, YELLOW, (-4.6, -.8))))
            self.cue("five out of five", FadeIn(mk(5, -.8)))
            self.cue("A small sample", FadeIn(tx("only 5 trials each", 30, DIM, (0, -2.6))))


class S10(F):
    section, heading = 10, "Where it goes"

    def construct(self):
        with self.beat(0):
            self.cue("The box is here", FadeIn(tx("``the box is here'': easy to check", 38, GREEN, (0, 1))))
            self.cue("The kitchen is tidy", FadeIn(tx("``the kitchen is tidy'': hard", 38, RED, (0, -.2))))
        with self.beat(1):
            self.wipe()
            f = flag(-4.6, .5, GREEN, 1.8)
            self.show(f, tx("a place", 32, DIM, (-4.4, -.4)), t=.4)
            self.cue("Decision Transformer labels", FadeIn(eq(r"\hat R", size=90, color=YELLOW, at=(0, 1.1)), tx("a return", 32, DIM, (0, -.4))))
            self.cue("Instruction-following", FadeIn(tx("``pushed the sponge\\\\to the left''", 36, BLUE, (4.5, 1.1)), tx("a sentence", 32, DIM, (4.5, -.4))))
            self.cue("Ask what it succeeded", FadeIn(tx("What did it succeed at?", 50, GREEN, (0, -2.2))))
