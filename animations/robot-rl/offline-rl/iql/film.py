"""IQL: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/offline-rl/iql.md
Build:   python tools/build_film.py iql -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "iql"


def tangle(a, b, seed, color):
    """A lost driver: a wandering line from a to b."""
    rng = np.random.default_rng(seed)
    n = 9
    pts = [np.array(a) + (np.array(b) - np.array(a)) * t + (0 if k in (0, n - 1) else rng.normal(0, .75, 2)) for k, t in enumerate(np.linspace(0, 1, n))]
    m = VMobject(color=color, stroke_width=5)
    m.set_points_smoothly([np.array([*p, 0]) for p in pts])
    return m


def expectile(v, t):
    v = np.asarray(v, float)
    lo, hi = v.min(), v.max()
    for _ in range(60):
        m = (lo + hi) / 2
        g = np.sum(np.where(v > m, t, 1 - t) * (v - m))
        lo, hi = (m, hi) if g > 0 else (lo, m)
    return m


class S01(F):
    section, heading = 1, "Two half-journeys"

    def construct(self):
        A, B, C = (-5, -.4), (0, .6), (5, -.4)
        pins = VGroup(*[VGroup(Dot([*p, 0], radius=.16, color=INK), tx(n, 42).move_to([p[0], p[1] - .6, 0])) for p, n in ((A, "A"), (B, "B"), (C, "C"))])
        o = lambda q, d: (q[0], q[1] + d)
        g1, g2 = Line([*o(A, .1), 0], [*o(B, .1), 0], color=BLUE, stroke_width=7), tangle(o(B, .1), (4.4, 2.3), 4, BLUE)
        h1, h2 = tangle(o(A, -.1), o(B, -.1), 8, PURPLE), Line([*o(B, -.1), 0], [*o(C, -.1), 0], color=PURPLE, stroke_width=7)
        with self.beat(0):
            self.show(pins)
            self.cue("The first goes", Create(g1), t=1)
            self.play(Create(g2), run_time=1.3)
            self.until("The second gets lost")
            self.play(Create(h1), run_time=1.3)
            self.play(Create(h2), run_time=.8)
        with self.beat(1):
            self.cue("Nobody in the log", *[m.animate.set_stroke(opacity=.2) for m in (g1, g2, h1, h2)])
            self.cue("the first half of", g1.animate.set_stroke(GREEN, 10, 1))
            self.cue("the second half of", h2.animate.set_stroke(GREEN, 10, 1))
            self.cue("This is called stitching", FadeIn(tx("stitching", 50, GREEN, (0, -2.2))))
        with self.beat(2):
            self.cue("B is a good", Flash(pins[1][0], color=YELLOW), FadeIn(tx("$V(B)$ is high", 38, YELLOW, (0, 2.8))))
        with self.beat(3):
            self.cue("including ones that", FadeIn(tx("but don't ask about actions nobody took", 36, RED, (0, -3.1))))


class S02(F):
    section, heading = 2, "The safe way, and its limit"

    def construct(self):
        with self.beat(0):
            c = VGroup(*[box(n, (-4.8 + 2.4 * i, 1), 1.7, 1.1, col, 42) for i, (n, col) in enumerate((("$s$", BLUE), ("$a$", BLUE), ("$r$", BLUE), ("$s'$", BLUE), ("$a'$", GREEN)))])
            self.until("State, action, reward")
            self.play(LaggedStart(*[FadeIn(x) for x in c], lag_ratio=.4), run_time=2)
            self.cue("All five are", FadeIn(tx("all five from the log", 36, GREEN, (0, -.3))))
            self.cue("never asked", Write(eq(r"r+\gamma\,Q(s',a'_{\text{log}})", size=54, color=GREEN, at=(0, -1.8))))
        qs = (.25, .4, .55, .95)
        with self.beat(1):
            self.wipe()
            p = Plot((0, 5), (0, 1.2), 8, 4.2, (-1.2, -.2), "logged actions at B", "$Q$")
            ds = [p.dot(i + 1, q, BLUE, .15) for i, q in enumerate(qs)]
            self.show(p, *ds)
            av = VGroup(p.hline(np.mean(qs), DIM), tx("average: SARSA", 32, DIM).move_to(p.p(6.1, np.mean(qs))))
            self.cue("On average", FadeIn(av))
        with self.beat(2):
            self.cue("one step of improvement", FadeIn(tx("one step of improvement: fades quickly in a maze", 32, YELLOW, (0, 2.9))))
        with self.beat(3):
            self.cue("The best of what", FadeIn(p.hline(.95, GREEN), tx("what we want", 34, GREEN).move_to(p.p(6, .95))), ds[3].animate.set_color(GREEN).scale(1.4))
            fg = VGroup(*[DashedVMobject(Circle(.18, color=RED), num_dashes=10).move_to(p.p(x, y)) for x, y in ((.4, 1.15), (1.5, 1.1), (4.6, 1.12))])
            self.cue("But only from", FadeIn(fg), FadeIn(tx("not in the log", 28, RED).move_to(p.p(2.6, 1.13))))


class S03(F):
    section, heading = 3, "An average that leans"

    def construct(self):
        tau = ValueTracker(.5)
        nl = Line([-3.6, -2.4, 0], [-3.6, 2.4, 0], color=DIM)
        y = lambda v: -2 + 4 * v
        m = lambda: expectile([0, 0, 1], tau.get_value())
        pts = VGroup(Dot([-3.9, y(0), 0], color=BLUE, radius=.16), Dot([-3.3, y(0), 0], color=BLUE, radius=.16), Dot([-3.6, y(1), 0], color=BLUE, radius=.16))
        est = always_redraw(lambda: VGroup(Line([-4.7, y(m()), 0], [-2.5, y(m()), 0], color=YELLOW, stroke_width=7), tx(f"{m():.2f}", 42, YELLOW).move_to([-1.7, y(m()), 0])))
        up = always_redraw(lambda: Line([-3.6, y(m()), 0], [-3.6, y(1) - .16, 0], color=GREEN, stroke_width=2 + 14 * tau.get_value()))
        dn = always_redraw(lambda: Line([-3.6, y(m()), 0], [-3.6, y(0), 0], color=RED, stroke_width=2 + 14 * (1 - tau.get_value())))
        with self.beat(0):
            self.show(nl, up, dn, pts, est, tx("1", 32, BLUE, (-5.2, y(1))), tx("0, 0", 32, BLUE, (-4.6, y(0) - .35)))
        with self.beat(1):
            f = eq(r"L_2^\tau(u)=", r"|\tau-\mathbf 1(u<0)|", r"\,u^2", size=46, at=(3.2, 2.2))
            f[1].set_color(YELLOW)
            self.cue("Let errors on one side", Write(f), t=1)
            self.cue("multiply its squared", FadeIn(tx(r"above: $\times\,0.9$", 38, GREEN, (3.2, 1.1))))
            self.cue("by zero point one", FadeIn(tx(r"below: $\times\,0.1$", 38, RED, (3.2, .4))))
        with self.beat(2):
            self.cue("called an expectile", FadeIn(tx("expectile", 44, YELLOW, (3.2, -.5))))
            t = always_redraw(lambda: eq(rf"\tau={tau.get_value():.2f}", size=50).move_to([3.2, -1.6, 0]))
            self.show(t, t=.3)
            for ph, v in (("At zero point seven", .7), ("At zero point nine,", .9), ("At zero point nine nine", .99)):
                self.cue(ph, tau.animate.set_value(v), t=.9)
        with self.beat(3):
            self.cue("A maximum, obtained", FadeIn(tx("a maximum, by regression", 38, GREEN, (3.2, -2.7))))


class S04(F):
    section, heading = 4, "Two networks, for a subtle reason"

    def construct(self):
        v = eq(r"L_V=", r"L_2^\tau\big(", r"Q(s,a)-V(s)", r"\big)", size=48, at=(0, 2.4))
        v[1].set_color(YELLOW), v[3].set_color(YELLOW)
        q = eq(r"L_Q=\big(", r"r+\gamma V(s')", r"-Q(s,a)\big)^2", size=48, at=(0, 1.4))
        q[1].set_color(BLUE)
        with self.beat(0):
            self.until("Train a value")
            self.play(Write(v), run_time=1.5)
        with self.beat(1):
            self.play(Write(q), run_time=1.3)
            self.cue("All from the log", FadeIn(tx("$s,\\ a,\\ r,\\ s'$: all logged", 34, GREEN, (0, .4))))
        with self.beat(2):
            self.wipe(keep=(v, q))
            s = Dot([-5, -1.4, 0], radius=.2, color=INK)
            acts = [Dot([-1.2, yy, 0], radius=.17, color=YELLOW) for yy in (-.3, -2.5)]
            outs = [Dot([3, yy, 0], radius=.15, color=BLUE) for yy in (.3, -.8, -2, -3.1)]
            e1 = VGroup(*[Line(s.get_center(), a.get_center(), color=YELLOW, stroke_width=4) for a in acts])
            e2 = VGroup(*[Line(acts[i // 2].get_center(), o.get_center(), color=BLUE, stroke_width=4) for i, o in enumerate(outs)])
            self.show(e1, e2, s, *acts, *outs)
            self.cue("a jackpot", FadeIn(tx("jackpot, 1 in 100", 32, RED, (5, .3))), outs[0].animate.set_color(RED).scale(1.5))
            self.cue("a lucky outcome", FadeIn(tx("luck $\\neq$ skill", 40, RED, (5, -1.3))))
        with self.beat(3):
            self.cue("lean where you", FadeIn(tx("we choose: lean", 34, YELLOW, (-4.2, -3.1))))
            self.cue("average where you", FadeIn(tx("the world chooses: average", 34, BLUE, (1, -3.6))))


class S05(F):
    section, heading = 5, "The dial"

    def construct(self):
        x = lambda t: -4.5 + (t - .5) * 18
        nl = Line([x(.5), 1.8, 0], [x(1), 1.8, 0], color=DIM, stroke_width=5)
        k = ValueTracker(.5)
        kn = always_redraw(lambda: Dot([x(k.get_value()), 1.8, 0], color=YELLOW, radius=.2))
        n = 13
        cells = always_redraw(lambda: VGroup(*[Square(.62, stroke_width=1, stroke_color=FAINT, fill_color=YELLOW, fill_opacity=max(.03, (.55 + .43 * (k.get_value() - .5) * 2) ** (n - 1 - i))).move_to([-3.96 + .66 * i, -1.2, 0]) for i in range(n)]))
        with self.beat(0):
            self.show(nl, kn, eq(r"\tau", size=52, color=YELLOW, at=(-5.6, 1.8)))
            self.cue("At one half", FadeIn(tx("0.5: copy the drivers", 32, BLUE, (-4.2, 1.1))))
            self.cue("we get Q-learning", FadeIn(tx("1.0: Q-learning in the data", 32, GREEN, (3.9, 1.1))), k.animate.set_value(.97), t=1.4)
        with self.beat(1):
            self.show(cells, tx("start", 28, DIM, (-3.96, -2)), tx("goal", 28, GREEN, (3.96, -2)), tx("value along a corridor (schematic)", 28, DIM, (0, -.4)))
            self.play(k.animate.set_value(.5), run_time=1)
        with self.beat(2):
            self.play(k.animate.set_value(.99), run_time=1.2)
            self.cue("the single largest error", FadeIn(tx("too close to 1: listens to the largest error", 34, RED, (0, -3))))
        with self.beat(3):
            self.cue("zero point seven", k.animate.set_value(.7), FadeIn(tx("0.7 walking", 32, INK, (x(.7), 2.35))))
            self.cue("zero point nine", k.animate.set_value(.9), FadeIn(tx("0.9 mazes", 32, INK, (x(.9), 2.35))))


class S06(F):
    section, heading = 6, "Now we need a policy"

    def construct(self):
        with self.beat(0):
            self.show(tx("values, but nobody to act", 44, at=(0, 1)))
            self.cue("pushing the policy along", FadeIn(eq(r"\nabla_aQ(s,a)", size=60, color=RED, at=(0, -.6))))
            self.cue("leave the data", Create(cross((0, -.6), RED, 2.6)))
        p = Plot((-3, 3), (0, 1), 7, 3, (-3, -1), "action")
        xs, ad = np.array([-2.4, -1.7, -.9, .1, .9, 1.4, 1.9]), np.array([-.5, -.3, -.3, 0, .2, .3, .2])
        w = np.exp(3 * ad)
        ds = [p.dot(x, 0, BLUE, .1) for x in xs]
        with self.beat(1):
            self.wipe()
            f = eq(r"w=e^{\,\beta\,(", r"Q(s,a)-V(s)", r")}", size=54, at=(0, 2.4))
            f[1].set_color(YELLOW)
            mu = ValueTracker(xs.mean())
            sd = ValueTracker(1.45)
            g = always_redraw(lambda: p.fn(lambda x: 1.1 / (1 + sd.get_value()) * 1.3 * np.exp(-(x - mu.get_value()) ** 2 / (2 * sd.get_value() ** 2)), YELLOW, 5))
            self.show(p, *ds, g)
            self.until("e to the beta")
            self.play(Write(f), run_time=1.2)
        with self.beat(2):
            self.cue("zero point two better", FadeIn(eq(r"+0.2:\ w=1.8", size=42, color=GREEN, at=(4, .9))))
            self.cue("zero point three worse", FadeIn(eq(r"-0.3:\ w=0.4", size=42, color=RED, at=(4, .1))))
            self.play(*[d.animate.scale(np.sqrt(v) * 1.25).set_color(GREEN if v > 1 else BLUE if v == 1 else RED) for d, v in zip(ds, w)], run_time=.8)
            m = (w * xs).sum() / w.sum()
            self.cue("Good decisions are", mu.animate.set_value(m), sd.animate.set_value(np.sqrt((w * (xs - m) ** 2).sum() / w.sum())), t=1.3)
        with self.beat(3):
            self.wipe()
            t = table([("$\\nabla\\log\\pi(a|s)\\ \\times$", "weight"), ("cloning", "1"), ("PPO", "$\\hat A$, may be negative"), ("IQL", "$e^{\\beta A}$, always positive")], (0, .2), (5, 5.5), 1, 40)
            for r, ph in zip(t, ("The gradient of log", "In cloning", "In PPO", "Here it's an")):
                self.cue(ph, FadeIn(r))
            self.cue("We only learn", FadeIn(tx("only ``do this more''", 38, YELLOW, (0, -2.8))))


class S07(F):
    section, heading = 7, "The whole algorithm"

    def construct(self):
        V, Q, T, P = box("$V$", (-3.4, 1.2), 1.7, 1.2, GREEN, 48), box("$Q$", (.4, 1.2), 1.7, 1.2, BLUE, 48), box("slow $Q$", (.4, -1.2), 2.2, 1, DIM, 38), box(r"$\pi$", (-3.4, -1.7), 1.7, 1.2, YELLOW, 48)
        with self.beat(0):
            self.show(V, Q, P)
            self.cue("a slow copy", FadeIn(T))
            self.cue("two layers of", FadeIn(tx("each: 2 layers of 256", 32, DIM, (0, 2.7))))
        with self.beat(1):
            self.cue("Update V", FadeIn(arrow(T, V, GREEN)), Circumscribe(V, color=GREEN))
            self.cue("Update Q", FadeIn(arrow(V, Q, BLUE)), Circumscribe(Q, color=BLUE))
            self.cue("Move the slow", FadeIn(arrow(Q, T)))
            self.cue("Update the policy", FadeIn(arrow(V, P, YELLOW), arrow(T, P, YELLOW)), Circumscribe(P, color=YELLOW))
        with self.beat(2):
            self.cue("appears in none", FadeIn(tx("no arrow leaves $\\pi$", 38, YELLOW, (-3.4, -3))))
        with self.beat(3):
            self.cue("A million updates", FadeIn(tx(r"1M updates\\$<$ 20 min\\on a GTX 1080", 38, at=(4.7, 1))))
            self.cue("four times faster", FadeIn(tx(r"$\approx 4\times$ faster\\than CQL", 38, GREEN, (4.7, -1.4))))


class S08(F):
    section, heading = 8, "The evidence"

    def construct(self):
        with self.beat(0):
            b = VBars([("cloning", 466.7, DIM, "466.7"), ("best 10\\%", 666.2, BLUE, "666.2"), ("CQL", 698.5, PURPLE, "698.5"), ("IQL", 692.4, YELLOW, "692.4")], (0, -.4), 1.5, 4.2, 2.8, 760, 34)
            self.show(tx("walking tasks, total of 9 datasets", 34, DIM, (0, 2.9)), b.base, t=.4)
            self.cue("Six hundred and ninety-two", *b.grow(3))
            self.cue("six hundred and ninety-eight", *b.grow(2))
            self.cue("Even cloning the best", *b.grow(1))
            self.play(*b.grow(0), run_time=.5)
        with self.beat(1):
            self.wipe()
            b = VBars([("cloning", 100.2, DIM, "100.2"), ("Decision\\\\Transformer", 112.2, PURPLE, "112.2"), ("one-step", 125.3, BLUE, "125.3"), ("CQL", 303.6, GREEN, "303.6"), ("IQL", 378, YELLOW, "378.0")], (0, -.4), 1.4, 4.2, 2.5, 420, 32)
            self.show(tx("mazes, total of 6 datasets", 34, DIM, (0, 2.9)), b.base, t=.4)
            for ph, i in (("Decision Transformer", 1), ("One-step improvement", 2), ("CQL three hundred", 3), ("IQL three hundred", 4)):
                self.cue(ph, *b.grow(i), t=.5)
            self.play(*b.grow(0), run_time=.4)
        with self.beat(2):
            self.show(tx("scattered answers need values that flow", 34, YELLOW, (0, -3.5)))


class S09(F):
    section, heading = 9, "Then continue on the robot"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["logs", "offline training", "online\\\\1 update per step"], .6, 3.6, 1.2, .7, [BLUE, YELLOW, GREEN], 34)
            self.cue("start from the", FadeIn(bs[0], bs[1], ar[0]))
            self.cue("continue online", FadeIn(bs[2], ar[1]))
        with self.beat(1):
            self.wipe()
            self.show(tx("six mazes, after 1M online steps", 34, DIM, (0, 2.8)), t=.4)
            a = VGroup(tx("CQL", 44, PURPLE, (-3.6, 1.7)), *[cross((-5.6 + 2 * i, .2), RED, 1.5) for i in range(3)], tx("score fell to zero on 3 of 6", 34, RED, (-3.6, -1.1)))
            self.cue("On three of the six", FadeIn(a))
            b = VGroup(tx("IQL", 44, YELLOW, (3.6, 1.7)), *[Arrow([1.3 + .92 * i, -.3, 0], [1.3 + .92 * i, .9, 0], buff=0, color=GREEN, stroke_width=7) for i in range(6)], tx(r"370 $\to$ 474 in total", 40, GREEN, (3.6, -1.1)))
            self.cue("IQL went up", FadeIn(b))
        with self.beat(2):
            self.cue("Nothing has to be", FadeIn(tx("same three losses, nothing to switch off", 38, YELLOW, (0, -2.7))))


class S10(F):
    section, heading = 10, "What it can't do"

    def construct(self):
        with self.beat(0):
            p = Plot((-3, 3), (0, 1), 9, 3, (0, -.8), "action")
            ds = [p.dot(x, 0, BLUE, .14) for x in (-2, -1.7, -1.3, .8, 1.1, 1.5)]
            self.show(p, *ds)
            self.cue("can't discover an action", FadeIn(p.dot(2.6, 0, RED, .16), tx("never proposed", 32, RED).move_to(p.p(2.6, .25))))
        with self.beat(1):
            self.wipe()
            ob = Circle(.8, color=RED, fill_color=RED, fill_opacity=.4)
            rt = [poly([[-4.6, 0], [-1.6, s * 1.5], [1.6, s * 1.5], [4.6, 0]], BLUE, 6) for s in (1, -1)]
            self.cue("If the log contains", FadeIn(ob), *[Create(r) for r in rt])
            self.cue("the weighted copy lands", Create(Line([-4.6, 0, 0], [-.8, 0, 0], color=YELLOW, stroke_width=7)))
            self.play(Flash([-.8, 0, 0], color=RED), run_time=.5)
            self.cue("combined the two", FadeIn(tx("later: IQL values + a diffusion policy", 36, GREEN, (0, -2.7))))
        with self.beat(2):
            self.wipe()
            self.cue("use an average that", FadeIn(tx("Need a maximum, can't trust the model?", 44, at=(0, .7)), tx("Use an average that leans.", 50, YELLOW, (0, -.5))))
