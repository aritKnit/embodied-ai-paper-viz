"""QT-Opt: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/rl-algorithms/qt-opt.md
Build:   python tools/build_film.py qt-opt -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "qt-opt"


TOY = lambda a: .85 * np.exp(-(a - .6) ** 2 / .03) + .6 * np.exp(-(a + .5) ** 2 / .05) + .05


def bin_(at=(0, 0), w=4.4, h=1.7):
    x, y = at
    return poly([[x - w / 2, y + h], [x - w / 2 + .25, y], [x + w / 2 - .25, y], [x + w / 2, y + h]], DIM, 6)


def block(x, y, c, s=.55):
    return Square(s, color=c, fill_color=c, fill_opacity=.75, stroke_width=2).move_to([x, y, 0])


class S01(F):
    section, heading = 1, "The grasp that slips"

    def fingers(self, x, y, o=.42):
        return VGroup(limb((x - o, y + .5), (x + o, y + .5)), limb((x - o, y + .5), (x - o, y - .15)), limb((x + o, y + .5), (x + o, y - .15)), limb((x, y + .5), (x, y + 1.6)))

    def construct(self):
        self.show(bin_((0, -2.4)), t=.3)
        bl = VGroup(block(-.6, -2.1, BLUE), block(0, -2.1, YELLOW), block(.6, -2.1, BLUE))
        with self.beat(0):
            self.show(bl)
            f = self.fingers(0, 1)
            self.cue("moves there", FadeIn(f))
            self.play(f.animate.shift(DOWN * 2.2), run_time=1)
        with self.beat(1):
            self.cue("The fingers won't", Flash([0, -1.6, 0], color=RED), FadeIn(tx("no room", 34, RED, (3.6, -1.5))))
            self.until("push the neighbours")
            self.play(f.animate.shift(UP * .9), run_time=.4)
            self.play(bl[0].animate.shift(LEFT * .7), bl[2].animate.shift(RIGHT * .7), run_time=.9)
            self.play(f.animate.shift(DOWN * 1.5), run_time=.6)
            self.play(VGroup(f, bl[1]).animate.shift(UP * 2.2), run_time=.9)
        with self.beat(2):
            self.wipe()
            bs, ar = flow(["push", "look", "push", "look", "grasp", "lift"], .8, 1.7, 1, .45, [DIM] * 5 + [GREEN], 34)
            self.show(bs, ar)
            self.until("It's only valuable")
            for i in range(5, 0, -1):
                self.play(Create(CurvedArrow(bs[i].get_bottom(), bs[i - 1].get_bottom(), angle=-1.1, color=GREEN, stroke_width=5)), bs[i - 1][0].animate.set_stroke(GREEN), run_time=.45)
        with self.beat(3):
            self.show(tx("value flows back from what comes later: reinforcement learning", 36, YELLOW, (0, -1.8)))


class S02(F):
    section, heading = 2, "Writing it down as a decision problem"

    def construct(self):
        with self.beat(0):
            t = VGroup(*[tx(n, 38, c, (x, 2.6)) for n, c, x in (("state", BLUE, -4.6), ("action", YELLOW, 0), ("reward", GREEN, 4.6))])
            self.show(t[0])
            cam = Square(2.6, color=BLUE, stroke_width=3).move_to([-4.6, .7, 0])
            inn = VGroup(bin_((-4.6, -.2), 2, .8), block(-4.9, .1, RED, .3), block(-4.4, .1, PURPLE, .3), arm((2.3, -1.2, -1.3), (-5.6, .3), (.8, .7, .3), scale=.7))
            self.cue("One colour camera", FadeIn(cam, inn, tx(r"472 $\times$ 472", 28, DIM, (-4.6, -.95))))
            self.cue("is the gripper open", FadeIn(lines("gripper open?", "gripper height", size=32, at=(-4.6, -2))))
        with self.beat(1):
            self.show(t[1], t=.4)
            a = lines("move $x, y, z$", "rotate", "open / close", "stop", size=36, color=YELLOW, at=(0, .6), buff=.45)
            for ph, m in zip(("A displacement", "a rotation", "a command to open", "stop, I'm done"), a):
                self.cue(ph, FadeIn(m), t=.4)
            self.cue("At most twenty", FadeIn(tx("at most 20 moves", 32, DIM, (0, -1.6))))
        with self.beat(2):
            self.show(t[2], t=.4)
            self.cue("One, if an object", FadeIn(eq(r"r=1\ \text{or}\ 0", size=52, color=GREEN, at=(4.6, 1.6))))
            self.until("It drops the object")
            b, c = Square(1.2, color=DIM).move_to([3.7, .1, 0]), Square(1.2, color=DIM).move_to([5.4, .1, 0])
            self.show(b, c, tx("before", 26, DIM, (3.7, -.75)), tx("after", 26, DIM, (5.4, -.75)), block(5.5, .05, RED, .35), t=.5)
            self.cue("No human labels", FadeIn(tx("no human labels", 34, GREEN, (4.6, -1.6))))
        with self.beat(3):
            self.wipe()
            b = VBars([("image only", 53, DIM, r"53\%"), ("+ gripper open, height", 70, GREEN, r"70\%")], (0, -.2), 1.8, 4, 4.4, 80, 34)
            self.until("With the image")
            self.play(*b.grow(0), FadeIn(b.base), run_time=.8)
            self.cue("Add the gripper", *b.grow(1), t=.8)


class S03(F):
    section, heading = 3, "No actor"

    def construct(self):
        with self.beat(0):
            a, q = box("actor", (-5, .8), 1.9, 1, RED, 36), box("$Q$", (-2, .8), 1.9, 1, BLUE, 40)
            self.show(tx("DDPG", 36, DIM, (-3.5, 2.5)), a, q)
            self.play(Create(CurvedArrow(a.get_top(), q.get_top(), angle=-.9, color=DIM)), Create(CurvedArrow(q.get_bottom(), a.get_bottom(), angle=-.9, color=DIM)), run_time=.7)
            self.cue("a specialist", FadeIn(tx("hunts for the critic's errors", 30, RED, (-3.5, -1))))
        with self.beat(1):
            self.show(Line([0, 2.7, 0], [0, -3, 0], color=FAINT), tx("QT-Opt", 36, YELLOW, (3.5, 2.5)), t=.4)
            Q = box("$Q$", (5.3, .2), 1.5, 1.5, BLUE, 44)
            rng = np.random.default_rng(2)
            c = VGroup(*[Dot([*(np.array([2, .2]) + rng.normal(0, .55, 2)), 0], radius=.08, color=DIM) for _ in range(28)])
            self.until("sample some")
            self.play(LaggedStart(*[FadeIn(d) for d in c], lag_ratio=.02), run_time=.8)
            self.cue("ask Q", FadeIn(Q), GrowArrow(arrow((3.4, .2), (4.5, .2))))
            self.cue("keep the best", c[7].animate.set_color(YELLOW).scale(2.2))
            self.cue("The policy is not", Write(eq(r"\pi(s)=\arg\max_aQ(s,a)", size=42, color=YELLOW, at=(3.6, -2.2))))
        with self.beat(2):
            self.wipe()
            p = Plot((-1, 1), (0, 1), 9, 3.6, (0, -.5), "action")
            self.play(FadeIn(p), Create(p.fn(lambda x: .8 * np.exp(-(x + .55) ** 2 / .03) + .85 * np.exp(-(x - .55) ** 2 / .03), BLUE, 5)), run_time=1)
            self.cue("Grasp the left", FadeIn(tx("left handle", 34).move_to(p.p(-.55, .95))), t=.4)
            self.cue("or the right", FadeIn(tx("right handle", 34).move_to(p.p(.55, 1))), t=.4)
        with self.beat(3):
            self.show(tx("paid at run time, so it must be cheap", 36, YELLOW, (0, -3.4)))


class S04(F):
    section, heading = 4, "The cross-entropy method"

    def construct(self):
        p = Plot((-1.3, 1.3), (0, 1), 9.5, 3.4, (0, .1), "action (toy $Q$)", xt=((-.5, "-0.5"), (.6, "0.6")))
        rng = np.random.default_rng(11)
        with self.beat(0):
            fr, c = code("a = normal(mu, sigma, 64)", "best = top6(a, by=Q)", "mu, sigma = fit(best)", size=30, at=(0, .3), buff=.45)
            self.show(fr, t=.3)
            for ph, l in zip(("Draw sixty-four", "keep the best six", "Fit a new"), c):
                self.cue(ph, FadeIn(l), t=.4)
            self.cue("Repeat once", FadeIn(tx("repeat once, take the mean", 34, YELLOW, (0, -1.9))))
        with self.beat(1):
            self.wipe()
            self.play(FadeIn(p), Create(p.fn(TOY, BLUE, 5)), run_time=.8)
            a = np.clip(rng.normal(0, .6, 64), -1.28, 1.28)
            # keep a draw whose best six sit on both hills, as in the script
            for sd in range(400):
                r = np.random.default_rng(sd)
                a = np.clip(r.normal(0, .6, 64), -1.28, 1.28)
                e = a[np.argsort(-TOY(a))[:6]]
                a2 = np.clip(r.normal(e.mean(), e.std(), 64), -1.28, 1.28)
                e2 = a2[np.argsort(-TOY(a2))[:6]]
                if abs(e.mean() - .35) < .05 and abs(e2.mean() - .62) < .02:
                    break
            gy = -2.9

            def cloud(v, best):
                return VGroup(*[Dot([p.p(x, 0)[0], gy, 0], radius=.11 if x in best else .06, color=YELLOW if x in best else DIM) for x in v])

            def fit(m, s, c):
                return poly([[p.p(x, 0)[0], gy + .15 + .5 * np.exp(-(x - m) ** 2 / (2 * s * s)), 0] for x in np.linspace(-1.28, 1.28, 200)], c, 4)
            g0, c1 = fit(0, .6, DIM), cloud(a, e)
            self.cue("The first Gaussian", FadeIn(g0, c1), t=.8)
            lab = tx(f"round 1: mean {e.mean():.2f}", 34, YELLOW, (0, 2.6))
            self.cue("So their mean is", Transform(g0, fit(e.mean(), e.std(), YELLOW)), FadeIn(lab), t=1)
            self.until("The second round")
            c2 = cloud(a2, e2)
            self.play(FadeOut(c1), FadeIn(c2), run_time=.8)
            lab2 = tx(f"round 2: mean {e2.mean():.2f}", 34, GREEN, (0, 2.6))
            self.cue("Mean: zero", Transform(g0, fit(e2.mean(), max(e2.std(), .02), GREEN)), FadeOut(lab), FadeIn(lab2), t=1)
        with self.beat(2):
            self.show(tx(r"taller peak in 97\% of 2,000 runs", 34, at=(0, -3.6)))
        with self.beat(3):
            self.wipe()
            t = tx("best value found with 128 tries, six dimensions", 34, DIM, (0, 2.6))
            b = VBars([("random", 69, DIM, r"69\%"), ("cross-entropy", 94, YELLOW, r"94\%")], (0, -.4), 1.8, 4, 4.2, 100, 34)
            self.cue("In six dimensions", FadeIn(t, b.base), *b.grow(0))
            self.cue("this reaches", *b.grow(1))


class S05(F):
    section, heading = 5, "The learning rule"

    def construct(self):
        with self.beat(0):
            e = eq(r"Q_T=r+\gamma\,", r"V(s')", size=56, at=(0, 2.4))
            e[1].set_color(YELLOW)
            self.until("The label for")
            self.play(Write(e), run_time=1.2)
            bs, ar = flow(["next image $s'$", "search (CEM)", "best $a'$", "$V(s')$"], .4, 2.6, 1, .7, [BLUE, YELLOW, INK, GREEN], 34)
            self.cue("So the search", FadeIn(bs, ar))
        with self.beat(1):
            p = Plot((-5, 5), (0, 1), 4.6, 2, (-3.6, -2.2), "", "sigmoid", yt=(1,))
            self.play(FadeIn(p), Create(p.fn(lambda x: 1 / (1 + np.exp(-x)), GREEN, 5)), run_time=1)
            self.cue("a probability of success", FadeIn(tx("$Q$ reads like a chance of success", 32, GREEN, (2.9, -1.6))))
            self.cue("they use cross-entropy", FadeIn(tx("loss: cross-entropy", 32, at=(2.9, -2.4))))
        with self.beat(2):
            self.wipe()
            a, b = box("slow average of the weights", (-3.5, 1.5), 5, 1.1, BLUE, 34), box("weights from $\\sim$6,000 steps ago", (3.5, 1.5), 5, 1.1, PURPLE, 34)
            self.cue("One is a slow", FadeIn(a))
            self.cue("The other is", FadeIn(b))
            m = box("take the lower vote", (0, -.4), 4.4, 1, YELLOW, 36)
            self.cue("take the lower", FadeIn(m), GrowArrow(arrow(a, m)), GrowArrow(arrow(b, m)))
            self.cue("moved success", FadeIn(eq(r"63\%\ \to\ 81\%", size=64, color=GREEN, at=(0, -2.2))))
        with self.beat(3):
            self.wipe()
            self.show(lines(("no policy gradient", DIM), (r"no $\log\pi$", DIM), ("the policy's only parameters are the critic's", YELLOW), size=42, at=(0, 0), buff=.6, left=False))


class S06(F):
    section, heading = 6, "The price of time"

    def construct(self):
        p = Plot((1, 16), (-.15, 1), 9, 4.6, (-1.2, -.3), "success at step", "worth", xt=(5, 10), yt=((.5, "0.5"), 1))
        n = np.arange(1, 17)
        A = .9 ** (n - 1)
        B = A - .05 * np.array([sum(.9 ** k for k in range(m - 1)) for m in n])
        with self.beat(0):
            self.show(p)
            self.play(Create(p.line(n, A, BLUE, 4)), run_time=1.5)
            self.cue("a success at step ten", FadeIn(p.dot(10, A[9], BLUE), tx("0.39", 32, BLUE).next_to(p.p(10, A[9]), UR, buff=.12)))
        with self.beat(1):
            self.cue("Subtract zero point", Create(p.line(n, B, YELLOW, 5)), FadeIn(tx("$-0.05$ per step", 34, YELLOW, (5.2, 1.6))), t=1.4)
            for ph, k, s in (("A grasp that ends", 5, "0.48"), ("At step ten: zero", 10, "0.08"), ("At step twelve", 12, "-0.03")):
                self.cue(ph, FadeIn(p.dot(k, B[k - 1], YELLOW, .12), tx(f"${s}$", 32, YELLOW).next_to(p.p(k, B[k - 1]), DL if k < 12 else UR, buff=.15)), t=.4)
            self.cue("a reason to stop", FadeIn(tx("better to stop", 32, RED, (5.2, -1.2))))
        with self.beat(2):
            self.wipe()
            b = VBars([("no penalty", 53, DIM, r"53\%"), ("$-0.05$ per step", 63, YELLOW, r"63\%"), ("lower discount", 28, RED, r"28\%")], (0, -.2), 1.8, 4.2, 3.6, 70, 34)
            for i, ph in enumerate(("fifty-three percent", "sixty-three with", "And a lower")):
                self.cue(ph, *b.grow(i))
        with self.beat(3):
            self.wipe()
            q = Plot((0, 12), (-.3, 1), 9, 3.8, (0, -.3), "steps into the future", "how much a success still counts")
            m = np.arange(13)
            self.show(q, t=.4)
            self.cue("A low discount", Create(q.line(m, .7 ** m, RED, 5)), FadeIn(tx("low discount: far success vanishes", 32, RED).move_to(q.p(6.2, -.17))), t=1)
            self.cue("The penalty charges", Create(q.line(m, .9 ** m, YELLOW, 5)), FadeIn(tx("penalty: stays visible", 32, YELLOW).move_to(q.p(8.6, .72))), t=1)
            self.cue("That's our reading", FadeIn(tx("our reading, not the paper's", 28, DIM, (0, -3.5))), t=.4)


class S07(F):
    section, heading = 7, "Seven arms, four months"

    def construct(self):
        with self.beat(0):
            ar = VGroup(*[arm((2.1, -1.1, -1.2), (-5.7 + 1.9 * i, -.6), (.8, .75, .3), scale=.95) for i in range(7)])
            self.play(LaggedStart(*[FadeIn(a) for a in ar], lag_ratio=.1), run_time=1)
            t = VGroup(tx("800 robot-hours", 42, BLUE, (-3.6, -2.2)), tx("580,000 grasps", 42, YELLOW, (3.4, -2.2)))
            self.cue("about eight hundred", FadeIn(t[0]))
            self.cue("Five hundred and eighty", FadeIn(t[1]))
        with self.beat(1):
            self.wipe()
            p = Plot((0, 10), (0, 100), 9, 4.2, (0, -.4), "collection", r"success \% (schematic)", yt=(15, 30, 50))
            f = lambda x: 22 + 30 / (1 + np.exp(-1.4 * (x - 4))) if x < 5.6 else 50 + 30 * (1 - np.exp(-.5 * (x - 5.5)))
            self.show(p)
            self.cue("So they began", Create(p.line([0, 5.5], [22, 22], BLUE, 6)), FadeIn(tx("script", 34, BLUE).move_to(p.p(1.2, 38))), t=1)
            self.cue("When the learned", Create(p.fn(f, YELLOW, 6, 5.6, 10)), FadeIn(tx("learned policy", 34, YELLOW).move_to(p.p(8.4, 90))), t=1.4)
        with self.beat(2):
            self.wipe()
            b = VBars([("script only", 20, BLUE, r"20\%"), ("policy only", 37, YELLOW, r"37\%"), ("half and half", 86, GREEN, r"86\%")], (0, -.4), 1.8, 4.2, 3.4, 95, 34)
            self.show(tx("same amount of data, in simulation", 32, DIM, (0, 2.8)), t=.4)
            for i, ph in enumerate(("scripted grasps alone", "Exploration by", "Half and half")):
                self.cue(ph, *b.grow(i))
        with self.beat(3):
            self.show(tx("off-policy: every grasp stays useful", 34, YELLOW, (0, -3.5)))


class S08(F):
    section, heading = 8, "The factory behind it"

    def construct(self):
        N = [("robots", (-5.2, 1.6), GREEN), ("log, 4 TB", (-1.7, 1.6), DIM), ("replay memory", (1.9, 1.6), BLUE), ("1,000 label\\\\makers", (5.3, 1.6), YELLOW), ("labelled buffer", (5.3, -1.4), BLUE), ("10 GPUs", (0, -1.4), PURPLE)]
        bs = [box(n, at, 2.6, 1.15, c, 32) for n, at, c in N]
        with self.beat(0):
            self.show(bs[0], bs[1], arrow(bs[0], bs[1]))
        with self.beat(1):
            self.cue("Some machines hold", FadeIn(bs[2], arrow(bs[1], bs[2])))
            self.cue("About a thousand", FadeIn(bs[3], arrow(bs[2], bs[3])))
            self.cue("Ten GPUs", FadeIn(bs[4], arrow(bs[3], bs[4]), bs[5], arrow(bs[4], bs[5])), FadeIn(tx("40 steps/s", 30, PURPLE, (0, -2.4))))
            self.cue("The robots receive", FadeIn(arrow(bs[5], bs[0]), tx("new weights every 10 min", 30, GREEN, (-4.6, -.6))))
        with self.beat(2):
            self.cue("just another slow", FadeIn(tx("old weights: just another slow target network", 34, YELLOW, (0, -3.3))))
        with self.beat(3):
            self.wipe()
            a, b = box("image\\\\7 convolutions", (-3.4, .6), 3.4, 1.5, BLUE, 34), box("9 convolutions", (2.6, .6), 3.4, 1.5, YELLOW, 34)
            ac = tx("candidate action", 32, YELLOW, (-.2, 2.3))
            self.cue("seven convolutions", FadeIn(a), t=.5)
            self.cue("then the action", FadeIn(ac, arrow(ac, (.7, 1.2), YELLOW)), GrowArrow(arrow(a, b)), t=.5)
            self.cue("then nine more", FadeIn(b), t=.5)
            self.cue("the first part runs", FadeIn(tx("once per image", 36, BLUE, (-3.4, -.9))))
            self.cue("only the rest", FadeIn(tx(r"64$\times$ per round", 36, YELLOW, (2.6, -.9))))


class S09(F):
    section, heading = 9, "What came out"

    def construct(self):
        with self.beat(0):
            b = VBars([("single-grasp\\\\prediction", 78, DIM, r"78\%"), ("QT-Opt,\\\\stored data", 87, BLUE, r"87\%"), ("+ 28,000\\\\own attempts", 96, GREEN, r"96\%")], (0, -.4), 1.9, 4, 3.8, 100, 32)
            self.until("From the stored")
            self.play(FadeIn(b.base), *b.grow(1), run_time=.8)
            self.cue("After twenty-eight", *b.grow(2))
            self.cue("The previous system", *b.grow(0))
        with self.beat(1):
            self.wipe()
            h = HBars([("stored data", 580, BLUE, "580,000"), ("own attempts", 28, GREEN, r"28,000 (+5\%)")], (0, .8), 7, .7, 1.3, 580, 34)
            self.play(*h.grow(0), run_time=.6)
            self.cue("only five percent", *h.grow(1))
            self.cue("exactly where the", FadeIn(tx("collected exactly where the critic was too optimistic", 36, YELLOW, (0, -1.7))))
        with self.beat(2):
            self.wipe()
            P = [(-4.6, "pushes blocks apart", "It pushes"), (0, "grasps again", "It grasps again"), (4.6, "chases the object", "When somebody")]
            G = [VGroup(block(-5.3, -.4, BLUE), block(-4, -.4, BLUE), Line([-4.95, -.4, 0], [-4.35, -.4, 0], color=YELLOW, stroke_width=6)),
                 VGroup(block(0, -.4, RED), S01.fingers(self, 0, -.1)), VGroup(DashedLine([3.7, -.4, 0], [5.2, -.4, 0], color=DIM), block(5.5, -.4, RED), S01.fingers(self, 3.8, -.1))]
            for (x, n, ph), g in zip(P, G):
                self.cue(ph, FadeIn(g, tx(n, 34, YELLOW, (x, -1.6))))
            self.cue("Nobody rewarded", FadeIn(tx("none of these was rewarded", 36, at=(0, -2.9))))


class S10(F):
    section, heading = 10, "The limits"

    def construct(self):
        with self.beat(0):
            l = lines("one skill, one dedicated lab", "no memory: trouble when something is hidden", "repeats a failing grasp in heavy clutter", size=38, at=(0, .2), buff=.65)
            for ph, m in zip(("This is one skill", "it has no memory", "it can repeat"), l):
                self.cue(ph, FadeIn(m, shift=RIGHT * .3))
        with self.beat(1):
            self.wipe()
            rng = np.random.default_rng(7)
            self.show(bin_((0, -2.6), 6.4, 1.9), VGroup(*[block(x, -2.3 + .25 * (i % 2), c, .55) for i, (x, c) in enumerate(zip(np.linspace(-2.3, 2.3, 7), (RED, BLUE, YELLOW, GREEN, PURPLE, BLUE, RED)))]),
                      VGroup(*[Dot([*(rng.normal(0, 1, 2) * [1.6, .45] + [0, -.2]), 0], radius=.06, color=DIM) for _ in range(40)]))
            self.cue("bring me the sponge", FadeIn(tx("``bring me the sponge''", 44, YELLOW, (0, 1.9))))
            self.cue("arrived at", FadeIn(tx("next in this group: RT-1", 32, DIM, (0, 1.1))))
        with self.beat(2):
            self.wipe()
            self.cue("search is a policy", FadeIn(tx("Search is a policy.", 50, YELLOW, (0, .7))))
            self.cue("choose the algorithm", FadeIn(tx("Never throw data away.", 50, BLUE, (0, -.5))))
