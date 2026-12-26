"""Decision Transformer: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/offline-rl/decision-transformer.md
Build:   python tools/build_film.py decision-transformer -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "decision-transformer"


def tok(t, x, y, c, w=.95, size=34):
    return box(t, (x, y), w, .8, c, size)


def strip(y=0, n=3, x0=-5.6, dx=1.25, cs=(YELLOW, BLUE, GREEN)):
    """R, s, a tokens for n steps."""
    g = VGroup()
    for i in range(n):
        for j, k in enumerate((r"$\hat R_{%d}$", r"$s_{%d}$", r"$a_{%d}$")):
            g.add(tok(k % (i + 1), x0 + dx * (3 * i + j), y, cs[j]))
    return g


class S01(F):
    section, heading = 1, "Two worlds of machine learning"

    def construct(self):
        with self.beat(0):
            ws = VGroup(*[box(t, (-5.4 + 2.15 * i, 2), 1.95, .8, BLUE, 34) for i, t in enumerate(("the", "robot", "picks", "up", "the"))])
            self.play(LaggedStart(*[FadeIn(w) for w in ws], lag_ratio=.3), run_time=1.5)
            self.cue("it gets better", FadeIn(box("cup", (5.35, 2), 1.95, .8, YELLOW, 34)))
        with self.beat(1):
            N = [("actor", (-3, -.6), YELLOW), ("critic", (0, -.2), BLUE), ("slow copies", (3, -.7), DIM), ("pessimism", (.2, -2.4), RED)]
            bs = [box(n, at, 2.2, .85, c, 32) for n, at, c in N]
            E_ = VGroup(*[Line(bs[a].get_center(), bs[b].get_center(), color=FAINT, stroke_width=4).set_z_index(-1) for a, b in ((0, 1), (1, 2), (2, 0), (3, 1), (3, 0), (3, 2))])
            self.cue("two networks chasing", FadeIn(bs[0], bs[1], E_[0]))
            self.cue("slow copies to", FadeIn(bs[2], E_[1], E_[2]))
            self.cue("pessimism to stop", FadeIn(bs[3], E_[3:]))
        with self.beat(2):
            self.play(FadeOut(*bs, E_), run_time=.5)
            s = VGroup(*[tok(k, -4.8 + 1.2 * i, -.8, c) for i, (k, c) in enumerate([("$s_1$", BLUE), ("$a_1$", GREEN), ("$r_1$", YELLOW), ("$s_2$", BLUE), ("$a_2$", GREEN), ("$r_2$", YELLOW), ("$s_3$", BLUE)])])
            self.play(LaggedStart(*[FadeIn(x) for x in s], lag_ratio=.25), run_time=1.6)
            self.cue("why can't it continue", FadeIn(tok("?", 3.8, -.8, INK)))
        with self.beat(3):
            self.cue("No Bellman equation", FadeIn(tx("no Bellman equation, no critic, no discount", 36, DIM, (0, -2.2))))
            self.cue("One supervised loss", FadeIn(tx("one supervised loss", 40, YELLOW, (0, -3))))


class S02(F):
    section, heading = 2, "The obvious problem"

    def construct(self):
        rng = np.random.default_rng(3)
        R = np.sort(rng.beta(2, 3, 30))
        cs = [interpolate_color(ManimColor(RED), ManimColor(GREEN), r) for r in np.linspace(0, 1, 30)]
        T = VGroup(*[curve([[-6 + .42 * i, -1.6, 0]] + [[-6 + .42 * i + .1 * np.sin(3 * t + i), -1.6 + 3.2 * r * t + .25 * t, 0] for t in np.linspace(.1, 1, 9)], c, 6) for i, (r, c) in enumerate(zip(R, cs))])
        with self.beat(0):
            self.play(LaggedStart(*[Create(t) for t in T], lag_ratio=.04), run_time=2)
            self.show(tx("each line: one logged trip, its height is the return", 30, DIM, (0, -2.4)), t=.4)
        with self.beat(1):
            self.cue("Keep only the best", *[t.animate.set_stroke(opacity=.1) for t in T[:27]], FadeIn(tx(r"keep the best 10\%", 38, GREEN, (3.2, 2.6))))
        with self.beat(2):
            self.cue("wastes ninety", FadeIn(tx(r"90\% thrown away", 38, RED, (-3.6, 1.2))))
        with self.beat(3):
            self.wipe(keep=T)
            self.play(*[t.animate.set_stroke(opacity=1) for t in T], run_time=.6)
            self.cue("how well each one", *[FadeIn(tx(f"{100 * R[i]:.0f}", 28, cs[i]).next_to(T[i], UP, buff=.12)) for i in range(0, 30, 3)])
            self.cue("ask for a good", FadeIn(tx("label them, then ask for a good one", 38, YELLOW, (0, 2.8))))


class S03(F):
    section, heading = 3, "The token that changes everything"

    def construct(self):
        r = (0, 0, 1, 0, 2)
        g = np.cumsum(r[::-1])[::-1]
        X = [-3 + 1.7 * i for i in range(5)]
        with self.beat(0):
            row = VGroup(tx("reward", 34, DIM, (-5.4, 2)), *[tx(str(v), 46, INK, (x, 2)) for v, x in zip(r, X)])
            self.show(row, VGroup(*[tx(f"step {i + 1}", 26, DIM, (x, 2.7)) for i, x in enumerate(X)]))
            self.cue("Use the reward still", FadeIn(tx("return-to-go", 34, YELLOW, (-5.2, .9))))
        with self.beat(1):
            for i in range(4, -1, -1):
                self.play(FadeIn(tx(str(g[i]), 46, YELLOW, (X[i], .9)), shift=LEFT * .3), run_time=.45)
            self.cue("That's called hindsight", FadeIn(eq(r"\hat R_t=\sum_{t'\ge t}r_{t'}", size=44, color=YELLOW, at=(0, -.4))))
        with self.beat(2):
            s = strip(-2, 3)
            self.cue("Return-to-go, state", LaggedStart(*[FadeIn(t) for t in s], lag_ratio=.15), t=1.6)
            self.cue("predict the action", *[Circumscribe(s[i], color=GREEN) for i in (2, 5, 8)], t=1)
            self.cue("What did they do", FadeIn(tx("someone was here and then collected 80: what did they do?", 32, at=(0, -3.2))))
        with self.beat(3):
            self.wipe()
            self.cue("I'm in this state", FadeIn(tok("$s$", -1.2, .6, BLUE, 1.7, 48)))
            self.cue("collect eighty", FadeIn(tok(r"$\hat R=80$", -4, .6, YELLOW, 2.8, 48)))
            self.cue("What should I do", FadeIn(tok("$a=\\,?$", 2.2, .6, GREEN, 2.4, 48), Arrow([-.2, .6, 0], [.9, .6, 0], buff=0, color=DIM)))


class S04(F):
    section, heading = 4, "The machine"

    def construct(self):
        s = strip(-2.6, 3, -5)
        with self.beat(0):
            self.show(s)
            em = VGroup(*[Rectangle(width=.75, height=.35, stroke_width=0, fill_color=(YELLOW, BLUE, GREEN)[i % 3], fill_opacity=.7).move_to([-5 + 1.25 * i, -1.5, 0]) for i in range(9)])
            self.cue("its own linear layer", FadeIn(em, tx("3 linear\\\\layers", 28, DIM, (6.2, -1.5))))
        with self.beat(1):
            br = VGroup(*[VGroup(Line([-5.4 + 3.75 * i, -3.25, 0], [-2.1 + 3.75 * i, -3.25, 0], color=PURPLE, stroke_width=5), tx(f"time {i + 1}", 28, PURPLE, (-3.75 + 3.75 * i, -3.55))) for i in range(3)])
            self.cue("per time step", FadeIn(br))
        with self.beat(2):
            tr = box("small GPT, causal attention", (0, .1), 11.2, 1.5, INK, 40)
            self.cue("Causal attention", FadeIn(tr), *[GrowArrow(Arrow([x, -1.3, 0], [x, -.65, 0], buff=0, color=DIM, stroke_width=3)) for x in (-5, -2.5, 0, 2.5, 5)])
            o = tok(r"$\hat a_3$", 3.75, 2.2, GREEN, 1.3, 40)
            self.cue("at the position of", GrowArrow(Arrow([3.75, .85, 0], [3.75, 1.8, 0], buff=0, color=GREEN)), Circumscribe(s[7], color=BLUE))
            self.cue("Predict that", FadeIn(o), t=.4)
            self.cue("Cross-entropy for", FadeIn(tx("buttons: cross-entropy, torques: squared error", 30, DIM, (-2, 2.2))))
        with self.beat(3):
            self.wipe()
            self.cue("A conditional distribution", Write(eq(r"a_t\sim\pi_\theta(\,\cdot\mid", r"\hat R_{\dots t}", r",\ s_{\dots t},\ a_{\dots t-1})", size=54, at=(0, 1.6))), t=1.2)
            self.cue("it's just the mean", FadeIn(tx("continuous: one number per joint, no spread", 34, DIM, (0, .3))))
            t = table([("method", "weight on $\\nabla\\log\\pi$"), ("cloning", "1"), ("Decision Transformer", "1, but conditioned on $\\hat R$")], (0, -1.9), (5, 6), .85, 36)
            self.cue("The gradient is that", FadeIn(t))


class S05(F):
    section, heading = 5, "Running it"

    def construct(self):
        with self.beat(0):
            R = tx("3600", 84, YELLOW, (-4.4, 1.3))
            self.cue("three thousand six", FadeIn(R, tx("still to collect", 32, DIM, (-4.4, .4))))
        with self.beat(1):
            m, w = box("model", (0, 1.3), 2.4, 1.3, YELLOW, 40), box("simulator", (4.6, 1.3), 2.6, 1.3, BLUE, 40)
            self.show(m, arrow((-3, 1.3), m))
            self.cue("gives an action", FadeIn(w), GrowArrow(arrow(m, w, GREEN)), FadeIn(tx("action", 30, GREEN, (2.2, 1.75))))
            self.cue("answers with a reward", Create(CurvedArrow(w.get_bottom(), [-4.4, -.1, 0], angle=-.7, color=DIM)), FadeIn(tx("reward 3", 34, GREEN, (.4, -1.5))))
            self.cue("thirty-five hundred", Transform(R, tx("3597", 84, YELLOW, (-4.4, 1.3))))
        with self.beat(2):
            v = 3597
            for r in (3, 3, 3, 3):
                v -= r
                self.play(Transform(R, tx(str(v), 84, YELLOW, (-4.4, 1.3))), run_time=.6)
        with self.beat(3):
            self.wipe()
            b = VBars([("last 50 steps", 106.1, YELLOW, "106.1"), ("current step only", 2.5, DIM, "2.5")], (0, -.4), 1.8, 4.1, 4.2, 120, 34)
            self.show(tx("Atari Pong, 100 = human gamer", 32, DIM, (0, 2.8)), b.base, t=.4)
            self.cue("with the last fifty", *b.grow(0))
            self.cue("With only the current", *b.grow(1))


class S06(F):
    section, heading = 6, "Why it can beat the data"

    def construct(self):
        rng = np.random.default_rng(12)
        P = [np.array([-5.2 + 2.1 * c + rng.uniform(-.35, .35), 1.8 - 1.45 * r + rng.uniform(-.3, .3), 0]) for r in range(4) for c in range(5)]
        E_ = [(i, i + 1) for i in range(20) if i % 5 < 4] + [(i, i + 5) for i in range(15)]
        E_ = [e for i, e in enumerate(E_) if i not in (5, 13, 22)]
        G = VGroup(*[Line(P[a], P[b], color=FAINT, stroke_width=3) for a, b in E_], *[Dot(p, radius=.13, color=DIM) for p in P])
        path = lambda ns, c, w=8: poly([P[n] for n in ns], c, w)
        with self.beat(0):
            self.show(G)
            self.cue("a thousand random", FadeIn(tx("20 nodes\\\\1,000 random walks", 30, at=(5.4, 2))))
            self.cue("reach one node", FadeIn(Dot(P[19], radius=.24, color=GREEN), tx("goal", 32, GREEN).next_to(P[19], DR, buff=.15)))
        with self.beat(1):
            a = path([5, 6, 7, 2, 3, 8, 7, 12, 11], BLUE)
            b = path([0, 1, 2, 7, 8, 13, 14, 19], PURPLE)
            self.cue("Train on those", Create(a), Create(b), t=1.8)
            self.cue("shorter than anything", a.animate.set_stroke(opacity=.2), b.animate.set_stroke(opacity=.2), Create(path([5, 6, 7], GREEN, 11)), Create(path([7, 8, 13, 14, 19], GREEN, 11)), t=1.2)
        with self.beat(2):
            d = Dot(P[7], radius=.22, color=YELLOW)
            self.cue("at the middle node", FadeIn(d, scale=2), FadeIn(tx(r"$\hat R=-4$: short", 32, GREEN, (5.2, .1)), tx(r"$\hat R=-9$: long", 32, RED, (5.2, -.6))))
        with self.beat(3):
            self.cue("Nothing computes", FadeIn(tx("no Bellman check:\\\\it has to emerge", 34, YELLOW, (5.1, -2))))


class S07(F):
    section, heading = 7, "When luck looks like skill"

    def construct(self):
        C = VGroup(*[Circle(.3, color=YELLOW if i == 3 else DIM, fill_color=YELLOW if i == 3 else DIM, fill_opacity=.8 if i == 3 else .15).move_to([.6 + .62 * i, -.4, 0]) for i in range(10)])
        s = Dot([-5.4, .7, 0], radius=.2)
        a, b = Line([-5.4, .7, 0], [-2.6, 1.9, 0], color=GREEN, stroke_width=5), Line([-5.4, .7, 0], [-2.6, -.4, 0], color=RED, stroke_width=5)
        with self.beat(0):
            self.show(s)
            self.cue("The safe action", FadeIn(a, tx("safe: always 1", 38, GREEN, (-.8, 1.9))))
            self.cue("The gamble pays", FadeIn(b, tx("gamble", 38, RED, (-1.6, -.4)), C, tx("5", 32, YELLOW, (.6 + .62 * 3, .15))))
            self.cue("On average, a half", FadeIn(tx("average 0.5", 34, RED, (3.4, -1.1))))
        with self.beat(1):
            q = tx(r"$\hat R=5$: who got that?", 40, YELLOW, (0, -2))
            self.cue("Ask the model", FadeIn(q))
            self.cue("Only the gamblers", *[c.animate.set_opacity(.12) for i, c in enumerate(C) if i != 3], C[3].animate.scale(1.35))
            self.cue("It gets a half", FadeIn(tx("1,000 replays: 0.5 on average, 1.0 was available", 34, RED, (0, -2.9))))
        with self.beat(2):
            self.wipe()
            self.cue("what did people do", FadeIn(tx("answered: what did people do when it went well?", 38, DIM, (0, .8))))
            self.cue("what should I do", FadeIn(tx("wanted: what should I do so that it goes well?", 38, YELLOW, (0, -.4))))
        with self.beat(3):
            self.cue("Lean over actions", FadeIn(tx("IQL: lean over actions, average over the world", 34, GREEN, (0, -2))))


class S08(F):
    section, heading = 8, "The evidence"

    def panel(self, rows, x, vmax, cap, col):
        b = VBars(rows, (x, 0), 1.1, 3.6, 1.8, vmax, 30)
        b.shift(UP * (-1.8 - b.base.get_y()))
        return b, tx(cap, 32, col, (x, -2.9))

    def construct(self):
        a, ca = self.panel([("DT", 74.7, YELLOW, "74.7"), ("CQL", 63.9, BLUE, "63.9")], -4.6, 85, "good trips exist", DIM)
        b, cb = self.panel([("best 10\\%", 56.7, GREEN, "56.7"), ("DT", 56.1, YELLOW, "56.1")], 0, 85, "find them", DIM)
        c, cc = self.panel([("DT", 112.2, YELLOW, "112.2"), ("IQL", 378, PURPLE, "378.0")], 4.6, 430, "join pieces", DIM)
        with self.beat(0):
            self.show(a.base, tx("walking", 34, INK, (-4.6, 2.7)), ca, t=.4)
            self.play(*a.grow(0), run_time=.6)
            self.cue("sixty-three point nine", *a.grow(1))
        with self.beat(1):
            self.show(b.base, tx("+ one more robot", 34, INK, (0, 2.7)), t=.4)
            self.cue("fifty-six point seven", *b.grow(0))
            self.cue("fifty-six point one", *b.grow(1), FadeIn(cb))
        with self.beat(2):
            self.cue("two point five against", FadeIn(tx(r"Pong, scarce data: best 10\% gets 2.5, DT gets 106", 32, YELLOW, (0, -3.6))))
        with self.beat(3):
            self.show(c.base, tx("mazes, total", 34, INK, (4.6, 2.7)), t=.4)
            self.cue("a hundred and twelve", *c.grow(0))
            self.cue("three hundred and seventy-eight", *c.grow(1), FadeIn(cc))


class S09(F):
    section, heading = 9, "Where it shines"

    def construct(self):
        with self.beat(0):
            x = np.linspace(-5.6, 5.6, 45)
            y = .5 + .5 * np.abs(np.sin(np.arange(45) * 1.7))
            B = VGroup(*[Line([a, 1, 0], [a, 1 + h, 0], color=YELLOW, stroke_width=7) for a, h in zip(x, y)])
            self.show(B, Line([-6, 1, 0], [6, 1, 0], color=DIM), tx("reward per step", 30, DIM, (-4.6, 2.6)))
            self.until("told the total score")
            self.play(*[l.animate.put_start_and_end_on([a, 1, 0], [a, 1.02, 0]) for l, a in zip(B[:-1], x)], B[-1].animate.put_start_and_end_on([x[-1], 1, 0], [x[-1], 2.9, 0]), run_time=1.4)
            self.cue("from a hundred and eleven", FadeIn(tx(r"CQL: 111 $\to$ 9", 46, RED, (-3.4, -1))))
        with self.beat(1):
            self.cue("a hundred and seven", FadeIn(tx("Decision Transformer: 107", 46, GREEN, (3, -1))))
            self.cue("attention can look", FadeIn(tx("the same $\\hat R$ at every step until the end", 32, YELLOW, (0, -2.4))))
        with self.beat(2):
            self.wipe()
            rm = VGroup(*[Rectangle(width=3.4, height=2.2, color=DIM, stroke_width=4).move_to([-4.2 + 4.2 * i, .8, 0]) for i in range(3)])
            key = VGroup(Circle(.2, color=YELLOW, stroke_width=6), Line([.2, 0, 0], [.85, 0, 0], color=YELLOW, stroke_width=6), Line([.75, 0, 0], [.75, -.22, 0], color=YELLOW, stroke_width=6)).move_to([-4.2, .8, 0])
            dr = VGroup(Rectangle(width=.8, height=1.4, color=GREEN, stroke_width=5), Dot([.25, 0, 0], color=GREEN)).move_to([4.2, .5, 0])
            self.show(rm)
            self.cue("Pick up a key", FadeIn(key))
            self.cue("there's a door", FadeIn(dr))
            self.cue("the key decides", Create(CurvedArrow([4.2, 2, 0], [-4.2, 2, 0], angle=.6, color=YELLOW)), FadeIn(tx("attention", 28, YELLOW, (0, 2.25))))
            self.cue("seventy-two percent", FadeIn(tx(r"DT 72\%", 48, YELLOW, (-2.4, -1.8))))
            self.cue("CQL, thirteen", FadeIn(tx(r"CQL 13\%", 48, BLUE, (2.4, -1.8))))
            self.show(tx("1,000 random-walk trajectories", 30, DIM, (0, -2.8)), t=.4)


class S10(F):
    section, heading = 10, "What it started"

    def construct(self):
        with self.beat(0):
            self.show(tx("no trial, no error, no improvement step", 40, DIM, (0, 2.2)))
            sl = Line([-4.5, .2, 0], [4.5, .2, 0], color=DIM, stroke_width=5)
            cov = Line([-4.5, .2, 0], [1.4, .2, 0], color=GREEN, stroke_width=11)
            k = Dot([-1, .2, 0], color=YELLOW, radius=.24)
            self.cue("imitation with a volume", FadeIn(sl, cov, k, tx("returns seen in the data", 32, GREEN, (-1.6, -.6)), eq(r"\hat R", size=48, color=YELLOW, at=(-5.2, .2))))
            self.cue("Ask for ten times", k.animate.move_to([4.2, .2, 0]).set_color(RED), FadeIn(tx("don't expect it", 32, RED, (3.6, -.6))))
        with self.beat(1):
            self.wipe()
            s = strip(.6, 3, -5)
            self.show(s)
            self.cue("Why not add language", *[FadeOut(s[i]) for i in (0, 3, 6)], FadeIn(box("``put the apple in the bowl''", (0, 2.2), 7, 1, YELLOW, 38)))
            self.cue("R T one", FadeIn(tx("RT-1, Gato, Octo", 42, GREEN, (0, -1.4))))
        with self.beat(2):
            self.wipe()
            self.cue("What are you conditioning", FadeIn(tx("What are you conditioning on?", 48, YELLOW, (0, .7))))
            self.cue("a consequence of the", FadeIn(tx("A consequence of the decision, or of luck?", 42, at=(0, -.5))))
