"""Eureka: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/reward-design/eureka.md
Build:   python tools/build_film.py eureka -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "eureka"


class S01(F):
    section, heading = 1, "The number twenty"

    def construct(self):
        p = Plot((0, 3.14), (0, 1.05), 7.2, 4, (-2.6, -.4), "angle error (rad)", "reward", xt=(.1, .5, 1, (3.14, r"$\pi$")), yt=(1,))
        with self.beat(0):
            self.show(eq(r"r=e^{-k\,\theta}", size=64, color=YELLOW, at=(4.4, 2.3)), cube3((4.4, .3), 1.3, (BLUE, YELLOW, RED), 1, "E"))
        with self.beat(1):
            self.show(p, t=.3)
            self.cue("Try twenty", Create(p.fn(lambda x: np.exp(-20 * x), RED, 6, n=500)), FadeIn(tx("$k=20$", 38, RED).move_to(p.p(.75, .75))), t=1)
            nums = VGroup()
            for ph, x, s, y in (("At a tenth", .1, "0.14", .28), ("At half a radian", .5, r"$5\times10^{-5}$", .09), ("At one radian", 1, r"$2\times10^{-9}$", .09)):
                nums.add(tx(s, 26, RED).move_to(p.p(x + (.25 if x < .4 else .06), y)))
                self.cue(ph, FadeIn(p.dot(x, np.exp(-20 * x), RED), nums[-1]), t=.4)
            self.cue("a flat plain", FadeIn(tx("flat: nothing to learn", 32, RED).move_to(p.p(2.3, .14))))
        with self.beat(2):
            self.cue("Try two", FadeOut(nums), Create(p.fn(lambda x: np.exp(-2 * x), GREEN, 6)), FadeIn(tx("$k=2$", 38, GREEN).move_to(p.p(1.9, .3))), t=1)
            self.cue("a slope to follow", FadeIn(p.dot(1, np.exp(-2), GREEN, .15)))
        with self.beat(3):
            self.cue("ten such terms", FadeIn(tx("10 terms,\\\\10 numbers:\\\\one normal week", 34, YELLOW, (4.6, -2.2))))


class S02(F):
    section, heading = 2, "Two different things called reward"

    def construct(self):
        a = box("fitness $F$", (-3.5, 1.6), 4.4, 1.1, GREEN, 44)
        b = box("reward $R$", (3.5, 1.6), 4.4, 1.1, YELLOW, 44)
        with self.beat(0):
            pass
        with self.beat(1):
            self.show(a)
            self.cue("easy to write", FadeIn(tx("what we want\\\\easy to write, hard to learn from", 32, at=(-3.5, .2))))
        with self.beat(2):
            self.show(b)
            self.cue("gives credit", FadeIn(tx("a teaching device\\\\its own value doesn't matter", 32, at=(3.5, .2))))
        with self.beat(3):
            self.wipe()
            out, inn = RoundedRectangle(width=10.5, height=4.6, corner_radius=.3, color=YELLOW, stroke_width=4).move_to([0, .1, 0]), RoundedRectangle(width=5.6, height=2.2, corner_radius=.3, color=BLUE, stroke_width=4).move_to([1.6, -.1, 0])
            self.show(inn, tx("inner: train $\\pi$ on $R$ (hours)", 34, BLUE, (1.6, -.1)), out, tx("outer: edit $R$, judge by $F(\\pi_R^*)$", 36, YELLOW, (0, 1.75)))
            self.cue("No gradient", FadeIn(tx("no gradient", 34, RED, (-3.3, -.1))))
            self.cue("a tired graduate", FadeIn(tx("usual search algorithm: a tired graduate student", 34, at=(0, -2.9))))


class S03(F):
    section, heading = 3, "First attempt: just ask"

    def construct(self):
        with self.beat(0):
            self.show(box("``Write a reward function that\\\\makes the hand turn the cube.''", (-3, 2), 7, 1.3, BLUE, 34))
        with self.beat(1):
            fr, c = code("def compute_reward(object_rot, goal_rot):", "    err = rot_dist(cube_quat, target)", "    return exp(-20 * err)", size=30, at=(0, -.4), buff=.35)
            self.show(fr, c, t=.5)
            err = tx("NameError", 36, RED, (5.2, 1.3))
            self.cue("The code doesn't run", c[1].animate.set_color(RED), FadeIn(err))
        with self.beat(2):
            self.cue("Paste in the source", FadeIn(box("environment source code", (4.4, 2), 4.6, 1.1, GREEN, 32)))
            c2 = code("def compute_reward(object_rot, goal_rot):", "    err = rot_dist(object_rot, goal_rot)", "    return exp(-20 * err)", size=30, at=(0, -.4), buff=.35)[1]
            c2[1].set_color(GREEN)
            self.cue("Now the model sees", Transform(c[1], c2[1]), FadeOut(err))
        with self.beat(3):
            self.cue("the k is wrong", c[2].animate.set_color(YELLOW), FadeIn(tx("runs, but learns nothing", 34, YELLOW, (0, -2.1))))
            self.cue("It's in the physics", FadeIn(tx("the right number isn't in the text", 36, at=(0, -2.9))))


class S04(F):
    section, heading = 4, "Sample many"

    def construct(self):
        rng = np.random.default_rng(4)
        bad = {2, 5, 11, 14}
        X = lambda i: (-5.25 + 1.5 * (i % 8), 1.7 - 2.3 * (i // 8))
        with self.beat(0):
            B = VGroup(*[Rectangle(width=1.25, height=1.5, color=DIM, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([*X(i), 0]) for i in range(16)])
            self.cue("Ask sixteen times", LaggedStart(*[FadeIn(b) for b in B], lag_ratio=.06), t=1.3)
            self.cue("Some crash", *[Create(cross(X(i), RED, 1.2)) for i in bad])
        with self.beat(1):
            self.cue("If half of the", FadeIn(eq(r"0.5^{16}=1.5\times10^{-5}", size=46, color=GREEN, at=(0, -2.5)), tx("1 in 65,000, if samples are independent", 28, DIM, (0, -3.3))))
        with self.beat(2):
            cs = VGroup()
            top = {}
            for i in set(range(16)) - bad:
                e = .25 + .5 * rng.random() if i != 9 else 1.15
                x, y = X(i)
                top[i] = e
                cs.add(poly([[x - .5 + t, y - .6 + e * t ** 1.5, 0] for t in np.linspace(0, 1, 20)], YELLOW if i == 9 else BLUE, 4))
            self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=.05), run_time=1.6)
            self.cue("Keep the best", B[9].animate.set_stroke(YELLOW, 7))
        with self.beat(3):
            self.wipe()
            g = lambda x, y, n, c: VGroup(*[Square(.36, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([x + .45 * (i % 8), y - .45 * (i // 8), 0]) for i in range(n)])
            self.show(tx("same budget: 32 trained policies", 36, DIM, (0, 2.7)), t=.4)
            self.cue("Thirty-two samples", FadeIn(g(-5.4, 1.2, 32, DIM), tx("1 round of 32: worse", 36, DIM, (-3.8, -1.2))))
            self.cue("two rounds of sixteen", FadeIn(g(1.6, 1.4, 16, YELLOW), g(1.6, .1, 16, GREEN), tx("2 rounds of 16: better", 36, GREEN, (3.2, -1.2))))
            self.cue("the second look", FadeIn(tx("a second look beats more lottery tickets", 38, YELLOW, (0, -2.6))))


class S05(F):
    section, heading = 5, "Show it what happened"

    def construct(self):
        with self.beat(0):
            self.show(box("``0.3. Do better.''", (0, .6), 5.5, 1.3, DIM, 48))
        with self.beat(1):
            self.wipe()
            R = [("rotation_reward", "0.00  0.00  0.00", lambda t: 0, RED), ("ang_vel_penalty", "-3.1  -2.8  -2.9", lambda t: -.55 + .12 * np.sin(9 * t), BLUE), ("success", " 0.02  0.03  0.02", lambda t: .05 + .03 * np.sin(12 * t), GREEN)]
            rows = VGroup()
            for i, (n, v, f, c) in enumerate(R):
                y = 2 - 1.25 * i
                rows.add(VGroup(Text(n, font="JetBrains Mono", font_size=26, color=c).move_to([-4.4, y, 0]), Text(v, font="JetBrains Mono", font_size=26, color=INK).move_to([.3, y, 0]), Line([3, y, 0], [6, y, 0], color=FAINT), poly([[3 + 3 * t, y + f(t), 0] for t in np.linspace(0, 1, 60)], c, 5)))
            self.cue("record each part", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=.4), t=1.5)
            self.show(tx("illustrative numbers", 26, DIM, (4.5, 2.9)), t=.3)
        with self.beat(2):
            self.cue("The rotation term stays", Create(SurroundingRectangle(rows[0], color=YELLOW, buff=.2)), FadeIn(tx(r"isn't teaching: temperature $20\to2$", 34, YELLOW, (0, -1.7))))
            self.cue("a hundred times larger", FadeIn(tx("dominates: scale it down", 34, BLUE, (0, -2.4))))
        with self.beat(3):
            self.cue("reward reflection", FadeIn(tx(r"reward reflection. Without it: $-28.6\%$", 40, GREEN, (0, -3.2))))


class S06(F):
    section, heading = 6, "The loop, complete"

    def construct(self):
        with self.beat(0):
            bs, ar = ring(["task + code", "16 rewards", "16 policies", "best by fitness", "reflection"], (0, -.2), 4.4, 2.3, 3.1, .95, [BLUE, YELLOW, PURPLE, GREEN, INK], 32)
            for i, ph in enumerate(("Prompt the model", "Draw sixteen", "Train sixteen", "Pick the best", "Write the reflection")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])), t=.4, lead=.1)
            self.cue("into the next prompt", FadeIn(ar[4]))
            self.cue("Five rounds", FadeIn(tx("5 rounds", 44, YELLOW, (0, -.2))))
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(8)
            par = np.array([-6, 0, 0])
            G = VGroup()
            for g in range(5):
                ys = np.linspace(-2.2, 2.2, 8)
                w = rng.integers(1, 7)
                x = -3.8 + 2.3 * g
                lay = VGroup(*[Line(par, [x, y, 0], color=YELLOW if i == w else FAINT, stroke_width=5 if i == w else 2) for i, y in enumerate(ys)], *[Dot([x, y, 0], radius=.14 if i == w else .08, color=YELLOW if i == w else DIM) for i, y in enumerate(ys)])
                G.add(lay)
                par = np.array([x, ys[w], 0])
            self.play(LaggedStart(*[Create(l) for l in G], lag_ratio=.5), run_time=3)
            self.cue("Here, it has read", FadeIn(tx("mutation that has read the experiment's log", 36, YELLOW, (0, -3))))
        with self.beat(2):
            self.wipe()
            self.cue("eighty trained", FadeIn(eq(r"5\times16=80", size=80, color=YELLOW, at=(0, 1.3)), tx("trained policies", 36, DIM, (0, .3))))
            self.cue("eight large graphics", FadeIn(tx("8 A100 GPUs, less than a day", 38, GREEN, (0, -.8))))
            self.cue("For a real robot", FadeIn(tx("on a real robot: out of the question", 38, RED, (0, -1.8))))


class S07(F):
    section, heading = 7, "The policy underneath"

    def construct(self):
        e = eq(r"\nabla_\theta J=\mathbb E\big[\nabla_\theta\log\pi_\theta(a\mid s)\ ", r"\hat A(s,a)", r"\big]", size=54, at=(0, 2.4))
        with self.beat(0):
            self.cue("PPO, with a", FadeIn(tx("PPO, Gaussian policy, default settings", 38, DIM, (0, .5))))
        with self.beat(1):
            self.wipe()
            self.play(Write(e), run_time=1.4)
            self.cue("only through the", e[1].animate.set_color(YELLOW), Circumscribe(e[1], color=YELLOW))
        with self.beat(2):
            f = eq(r"R\to R+c", r"\ \Rightarrow\ V\to V+\tfrac{c}{1-\gamma}", r"\ \Rightarrow\ A\to A", size=48, at=(0, .7))
            f[2].set_color(GREEN)
            self.cue("Add a constant", Write(f), t=1.6)
            self.cue("But change the relative", FadeIn(tx("ratios between terms matter, the offset mostly doesn't", 36, YELLOW, (0, -.6))))
        with self.beat(3):
            a, b = Plot((0, 1), (0, 1), 4, 1.3, (-3.4, -2.3), "", ""), Plot((0, 1), (0, 1), 4, 1.3, (3.4, -2.3), "", "")
            self.show(a, a.fn(lambda x: .5, RED, 5), tx("flat term: advantage 0", 30, RED, (-3.4, -3.4)))
            self.show(b, b.fn(lambda x: x ** 1.5, GREEN, 5), tx("steep term: teaches", 30, GREEN, (3.4, -3.4)))


class S08(F):
    section, heading = 8, "The evidence"

    def construct(self):
        with self.beat(0):
            g = VGroup(*[Dot([-5.6 + .4 * i, 1, 0], radius=.15, color=BLUE if i < 9 else PURPLE) for i in range(29)])
            self.show(g)
            self.cue("Nine classic ones", FadeIn(tx("9 classic", 34, BLUE, (-4, .3))))
            self.cue("twenty that involve", FadeIn(tx("20 with two dexterous hands", 34, PURPLE, (2, .3))))
        with self.beat(1):
            self.cue("eighty-three percent", FadeIn(tx(r"beats the human reward on 83\% of tasks", 42, GREEN, (0, -.9))))
            self.cue("fifty-two percent", FadeIn(tx(r"+52\% on average", 42, YELLOW, (0, -1.8))))
            self.cue("in fifteen of twenty", FadeIn(tx("classic: 9 of 9 at least as good, hands: 15 of 20", 34, DIM, (0, -2.8))))
        with self.beat(2):
            self.wipe()
            p = Plot((-1, 1), (0, 2), 8, 4.6, (-.8, -.2), "correlation with the human reward", "score (human = 1)", xt=(-1, (-.26, "-0.26"), 1), yt=(1,))
            self.show(p, p.hline(1, DIM))
            self.cue("a correlation of minus", FadeIn(p.dot(-.26, 1.45, YELLOW, .18), tx("hand turning a cube: 1.45", 34, YELLOW).move_to(p.p(-.26, 1.72) + LEFT * 2.7)))
        with self.beat(3):
            self.show(tx("the human reward was one possible teacher", 36, at=(0, -3.55)))


class S09(F):
    section, heading = 9, "Pens, and people"

    def construct(self):
        with self.beat(0):
            th = ValueTracker(0)
            h = hand((-3.6, -1.4), .3, 1.3)
            pen = always_redraw(lambda: Line([-1.2, 0, 0], [1.2, 0, 0], color=YELLOW, stroke_width=12).rotate(th.get_value()).move_to([-3.6, 1.2, 0]))
            self.show(h, pen)
            R = [("a good reward alone", RED), ("random orientations only", RED), ("pre-train, then fine-tune", GREEN)]
            for i, ((n, c), ph) in enumerate(zip(R, ("Directly, it doesn't", "they learn to turn", "Only the combination"))):
                self.cue(ph, FadeIn(tx(n, 36, c, (2.9, 1.6 - 1.1 * i))), t=.4)
                self.play(FadeIn(tick((6, 1.6 - 1.1 * i)) if c == GREEN else cross((6, 1.6 - 1.1 * i))), run_time=.2)
            self.play(th.animate.set_value(2 * TAU), run_time=2.4, rate_func=linear)
        with self.beat(1):
            self.wipe()
            self.cue("better than either", FadeIn(tx("mediocre human reward + Eureka: better than either alone", 36, GREEN, (0, 2.6))))
            k = ValueTracker(0)
            a = always_redraw(lambda: walker((-3.4, -.1), 7 * k.get_value(), 1.3))
            b = always_redraw(lambda: walker((3.4, -.1), 5 * k.get_value(), 1.3, YELLOW))
            self.until("For a running humanoid")
            self.show(a, b, Line([-5.6, -1.5, 0], [-1.2, -1.5, 0], color=DIM), Line([1.2, -1.5, 0], [5.6, -1.5, 0], color=DIM))
            self.play(k.animate.set_value(5), FadeIn(tx("7.5 m/s", 40, at=(-3.4, -2)), tx("5.6 m/s, asked for a natural gait", 34, YELLOW, (3.4, -2))), run_time=5, rate_func=linear)
            self.cue("fifteen of twenty", FadeIn(tx("preferred by 15 of 20 viewers", 36, GREEN, (3.4, -2.8))))
        with self.beat(2):
            self.cue("exactly what you wrote", FadeIn(tx("the search optimises exactly what you wrote down", 34, at=(0, -3.55))))


class S10(F):
    section, heading = 10, "When is it worth it?"

    def construct(self):
        with self.beat(0):
            l = lines("a fast simulator", "a fitness you can compute", "a lot of compute", size=44, at=(0, .8), buff=.5)
            for ph, m in zip(("A fast simulator", "A fitness you can", "a lot of compute"), l):
                self.cue(ph, FadeIn(m), t=.4)
            self.cue("If your fitness is", FadeIn(tx("wrong fitness: an excellent solution to the wrong problem", 36, RED, (0, -1.9))))
        with self.beat(1):
            self.wipe()
            self.show(tx("everything here stays in simulation", 40, RED, (0, .8)))
            self.cue("Follow-up work", FadeIn(tx("follow-up: DrEureka also proposes the randomisation", 36, DIM, (0, -.4))))
        with self.beat(2):
            self.wipe()
            a, b = box("propose\\\\language model", (-3.4, .5), 4, 1.8, YELLOW, 42), box("measure\\\\simulator", (3.4, .5), 4, 1.8, GREEN, 42)
            self.cue("a proposal generator", FadeIn(a))
            self.cue("an honest measurement", FadeIn(b))
            self.play(Create(CurvedArrow(a.get_top(), b.get_top(), angle=-.7, color=YELLOW)), Create(CurvedArrow(b.get_bottom(), a.get_bottom(), angle=-.7, color=GREEN)), FadeIn(tx("a table of numbers", 32, GREEN, (0, -2))), run_time=.8)
