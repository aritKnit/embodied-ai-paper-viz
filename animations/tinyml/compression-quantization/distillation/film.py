"""Knowledge distillation: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/compression-quantization/distillation.md
Build:   python tools/build_film.py distillation -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "distillation"
    domain = "tinyml"


def soft(z, T):
    e = np.exp(np.array(z) / T)
    return e / e.sum()


def net(at, n, h, w, color, r=.11):
    g, L = VGroup(), []
    for i, k in enumerate(n):
        L.append([np.array([at[0] + w * (i / (len(n) - 1) - .5), at[1] + h * ((j + .5) / k - .5), 0]) for j in range(k)])
    for a, b in zip(L, L[1:]):
        g.add(*[Line(p, q, color=color, stroke_width=1.2, stroke_opacity=.35) for p in a for q in b])
    return g.add(*[Dot(p, r, color=color) for l in L for p in l])


class S01(F):
    section, heading = 1, "Caterpillar and butterfly"

    def construct(self):
        cat = VGroup(*[Circle(radius=.42, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([-5.6 + .55 * i, 1.6 + .12 * (i % 2), 0]) for i in range(6)], Dot([-2.95, 1.85, 0], .06, color=BG), *[Line([-2.85 + .2 * k, 2.1, 0], [-2.75 + .3 * k, 2.5, 0], color=GREEN, stroke_width=4) for k in (0, 1)])
        wing = lambda s: VGroup(Ellipse(width=1.1, height=1.4, stroke_width=0, fill_color=PURPLE, fill_opacity=.85).rotate(-s * .5).move_to([4.4 + s * .6, 1.95, 0]), Ellipse(width=.8, height=.9, stroke_width=0, fill_color=PURPLE, fill_opacity=.6).rotate(s * .5).move_to([4.4 + s * .5, 1.05, 0]))
        with self.beat(0):
            self.show(cat, tx("eat", 34, GREEN, (-4.2, .5)))
            self.cue("A butterfly has another", FadeIn(wing(-1), wing(1), Line([4.4, .8, 0], [4.4, 2.2, 0], color=INK, stroke_width=8), tx("fly", 34, PURPLE, (4.4, .1))))
        with self.beat(1):
            self.cue("you want something large", FadeIn(net((-4.2, -1.3), [7, 9, 9, 5], 2.2, 3, GREEN, .08), tx("learning", 30, GREEN, (-4.2, -2.8))))
            self.cue("something small", FadeIn(net((4.4, -1.3), [3, 4, 3], 1.1, 1.4, PURPLE, .08), tx("application", 30, PURPLE, (4.4, -2.8))))
        with self.beat(2):
            self.cue("pour it into a small body", FadeIn(arrow((-1.8, 1.4), (2.8, 1.4), YELLOW)))
        with self.beat(3):
            self.cue("what do you pour", FadeIn(tx("what do you pour?", 42, YELLOW, (.3, -.6))))
            self.cue("The weights don't fit", FadeIn(tx("the weights don't fit", 30, RED, (.3, -1.4))))


class S02(F):
    section, heading = 2, "What the label doesn't say"

    def construct(self):
        a = curve([(-.55, .5), (-.2, .95), (.35, .85), (.45, .35), (.05, -.1), (-.5, -.75), (.1, -.7), (.65, -.75)], INK, 9)
        b = curve([(-.55, .75), (0, .85), (.55, .8), (.35, .3), (-.05, -.3), (-.4, -.8), (.1, -.78), (.55, -.8)], INK, 9)
        def bars(x, up):
            g = VGroup()
            for d in range(10):
                h = 1.9 if d == 2 else .035
                g.add(Rectangle(width=.36, height=h, stroke_width=0, fill_color=TEAL if d == 2 else DIM, fill_opacity=.9).move_to([x + .46 * (d - 4.5), -1.3, 0], aligned_edge=DOWN), tx(str(d), 26, YELLOW if d == up else DIM, (x + .46 * (d - 4.5), -1.6)))
            return g
        with self.beat(0):
            self.show(a.move_to([-4, 2, 0]), bars(-3.6, 3))
        with self.beat(1):
            m = VGroup(Circle(radius=.62, color=YELLOW, stroke_width=5), Rectangle(width=.3, height=.75, stroke_width=0, fill_color=YELLOW, fill_opacity=.9), Line([.45, -.45, 0], [.95, -.95, 0], color=YELLOW, stroke_width=9))
            self.cue("a thousand times more likely", FadeIn(m.copy().move_to([-3.6 + .46 * (-1.5) + .16, -1.05, 0]), tx("a bit like a 3", 32, YELLOW, (-3.6, -2.4))))
            self.cue("it's the other way round", FadeIn(b.move_to([3.2, 2, 0]), bars(3.6, 7)))
            self.cue("a bit like a seven", FadeIn(m.copy().move_to([3.6 + .46 * 2.5 + .16, -1.05, 0]), tx("a bit like a 7", 32, YELLOW, (3.6, -2.4))))
        with self.beat(2):
            self.cue("The label says", FadeIn(tx("label: ``2'', everything else equally wrong", 30, DIM, (0, -3))))
        with self.beat(3):
            self.cue("dark knowledge", FadeIn(tx("dark knowledge", 40, YELLOW, (0, .9))))


class S03(F):
    section, heading = 3, "Turn up the heat"

    def construct(self):
        z, T = [10, 6, 1], ValueTracker(1)
        X = [-4.4, -2.2, 0]
        nm = ["dog", "cat", "lorry"]
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("Ten for dog", FadeIn(*[tx(f"{n}: {v}", 32, INK, (x, 2.6)) for n, v, x in zip(nm, z, X)]))
            br = VGroup(*[always_redraw(lambda i=i: Rectangle(width=1.3, height=max(.02, 3.4 * soft(z, T.get_value())[i]), stroke_width=0, fill_color=[TEAL, BLUE, YELLOW][i], fill_opacity=.9).move_to([X[i], -1.6, 0], aligned_edge=DOWN)) for i in range(3)])
            ln = Line([-5.4, -1.6, 0], [1, -1.6, 0], color=DIM, stroke_width=3)
            def pc(t, digits):
                return VGroup(*[tx(d + "\\%", 32, INK, (x, -2.05)) for d, x in zip(digits, X)])
            P = pc(1, ("98.2", "1.8", "0.01"))
            self.cue("Ninety-eight percent", FadeIn(br, ln, P))
        with self.beat(2):
            f = eq(r"q_i=\frac{\exp(z_i/T)}{\sum_j\exp(z_j/T)}", size=48, at=(4.4, 2))
            lab = tx("$T=1$", 44, RED, (4.4, .3))
            self.cue("divide the scores", FadeIn(f, lab))
            P2, P3 = pc(4, ("68", "25", "7")), pc(20, ("41", "33", "26"))
            self.cue("With T equal to four", T.animate.set_value(4), FadeOut(P, lab), t=1)
            lab2, lab3 = tx("$T=4$", 44, RED, (4.4, .3)), tx("$T=20$", 44, RED, (4.4, .3))
            self.play(FadeIn(P2, lab2), run_time=.3)
            self.cue("With T equal to twenty", T.animate.set_value(20), FadeOut(P2, lab2), t=1)
            self.play(FadeIn(P3, lab3), run_time=.3)
        with self.beat(3):
            self.cue("The order never changes", FadeIn(tx("the order never changes", 34, GREEN, (4.4, -.7))))
            self.cue("zero point one three bits", FadeIn(tx("entropy: 0.13 bits at $T=1$,\\\\1.15 bits at $T=4$", 30, YELLOW, (4.4, -1.8))))
            self.show(tx("(scores: ours)", 24, DIM, (-2.2, -2.8)))


class S04(F):
    section, heading = 4, "The loss"

    def construct(self):
        with self.beat(0):
            self.show(photo((-6, .6), 1.5, 1.2, [cup((0, -.1), 1.1)]))
            self.show(net((-3, 1.9), [6, 8, 8, 4], 1.7, 2.6, TEAL, .07), net((-3, -.7), [3, 4, 3], .9, 1.5, YELLOW, .08), tx("teacher", 28, TEAL, (-3, 3)), tx("student", 28, YELLOW, (-3, -1.4)), arrow((-5.2, .9), (-4.5, 1.6)), arrow((-5.2, .3), (-4, -.5)))
            bar = lambda x, y, q, c: VGroup(*[Rectangle(width=.4, height=1.3 * v, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x + .5 * i, y, 0], aligned_edge=DOWN) for i, v in enumerate(q)])
            self.cue("Both calculate with the high", FadeIn(bar(-.6, 1.5, (.68, .25, .07), TEAL), bar(-.6, -1.1, (.5, .3, .2), YELLOW), tx("$T$", 34, RED, (1, 1.9)), tx("$T$", 34, RED, (1, -.7))))
            self.cue("hit the teacher's distribution", FadeIn(DoubleArrow([-.1, 1.35, 0], [-.1, -.35, 0], color=GREEN, buff=0, stroke_width=5, tip_length=.2), tx("soft loss", 30, GREEN, (.9, .5))))
        with self.beat(1):
            self.cue("If you've got real labels", FadeIn(arrow((1.4, -.7), (3.1, -.7)), box("$T=1$", (3.8, -.7), 1.2, .8, YELLOW, 28), arrow((4.45, -.7), (5.2, -.7)), box("label", (5.95, -.7), 1.3, .8, INK, 28), tx("small weight $\\lambda$", 28, DIM, (4.7, .1))))
            self.cue("With clearly less weight", FadeIn(eq(r"\mathcal L={{T^2}}\cdot\text{CE}\big(p^{T}_{\text{teacher}},\,q^{T}_{\text{student}}\big)+\lambda\cdot\text{CE}\big(y,\,q^{1}_{\text{student}}\big)", size=44, at=(0, -2.3))))
        with self.beat(2):
            self.cue("turned back to one", FadeIn(tx("in operation: $T=1$, a normal small network", 30, DIM, (3.6, 2.6))))
        with self.beat(3):
            self.cue("And then there's a T squared", Create(Circle(radius=.42, color=RED, stroke_width=5).move_to([-3.85, -2.25, 0])), FadeIn(tx("why?", 34, RED, (-4.6, -3))))


class S05(F):
    section, heading = 5, "Where does T squared come from?"

    def construct(self):
        with self.beat(0):
            self.cue("what I said, minus", FadeIn(eq(r"\frac{\partial C}{\partial z_i}=\frac1T\,(q_i-p_i)", size=48, at=(-3.6, 2.2))))
        with self.beat(1):
            self.cue("Now make T large", FadeIn(eq(r"e^{z/T}\approx1+\frac zT", size=48, color=BLUE, at=(3.4, 2.2))))
            self.cue("The gradient becomes", FadeIn(eq(r"\frac{\partial C}{\partial z_i}\approx\frac{1}{N\,T^2}\,(z_i-v_i)", size=54, color=YELLOW, at=(-3, .5)), tx("student's score $z$, teacher's $v$\\\\(both with mean zero)", 26, DIM, (3.6, .5))))
        with self.beat(2):
            self.cue("gets smaller by T squared", FadeIn(tx("so multiply by $T^2$: the balance no longer depends on $T$", 32, GREEN, (0, -.75))))
        with self.beat(3):
            Z, V = [.9, .3, .6, .2], [1.2, .6, .25, .45]
            g = VGroup()
            for i, (a, b) in enumerate(zip(Z, V)):
                x = -5 + 1.1 * i
                g.add(Line([x - .35, -2.9 + a, 0], [x + .35, -2.9 + a, 0], color=YELLOW, stroke_width=7), Line([x - .35, -2.9 + b, 0], [x + .35, -2.9 + b, 0], color=TEAL, stroke_width=7), poly([(x + (.07 if k % 2 else -.07), -2.9 + a + (b - a) * k / 6) for k in range(7)], GREEN, 3))
            self.cue("a squared error between", FadeIn(g, eq(r"\tfrac12(z-v)^2", size=44, color=GREEN, at=(.2, -2.3))))
            self.cue("A low one says", FadeIn(tx("low $T$: get the top right", 30, at=(4.4, -1.9))))
            self.cue("A high one says", FadeIn(tx("high $T$: get everything right", 30, at=(4.4, -2.7))))


class S06(F):
    section, heading = 6, "The student that had never seen a three"

    def construct(self):
        h = HBars([("large network", 67, TEAL, "67 mistakes"), ("small, normal", 146, RED, "146"), ("small, with teacher", 74, GREEN, "74")], (-2.4, 2), 4, .42, .65, 146, 28)
        with self.beat(0):
            self.cue("sixty-seven mistakes", *h.grow(0))
            self.cue("a hundred and forty-six", *h.grow(1))
            self.cue("seventy-four", *h.grow(2))
        rng = np.random.default_rng(12)
        ds = [int(d) for d in rng.permutation([0, 1, 2, 3, 4, 5, 6, 7, 8, 9] * 3)]
        T = [tx(str(d), 36, YELLOW if d == 3 else INK, (-6 + .6 * (i % 10), .3 - .65 * (i // 10))) for i, d in enumerate(ds)]
        with self.beat(1):
            self.show(*T)
            self.cue("take all the threes out", *[t.animate.shift(UP * .4 + RIGHT * .3).set_opacity(0) for t, d in zip(T, ds) if d == 3], t=.9)
            self.cue("Not one", FadeIn(tx("no 3 in the training pile", 30, RED, (-3.3, -1.7))))
        with self.beat(2):
            self.cue("ninety-eight point six", FadeIn(big("98.6\\%", "of the threes recognised", GREEN, (4, .2), 66)))
        with self.beat(3):
            self.cue("This two looks a bit", FadeIn(net((1, -2.3), [5, 6, 5], 1.2, 1.6, TEAL, .06), bubble("a bit like a 3", (3.7, -1.9), TEAL, 32)))
            self.cue("like a horse, with stripes", FadeIn(tx("never seen a zebra: ``like a horse, with stripes''", 30, YELLOW, (-3, -3.2))))
        with self.beat(4):
            self.cue("the bias", FadeIn(tx("corrected: one number, the bias", 28, DIM, (4.2, -3.2))))


class S07(F):
    section, heading = 7, "Ten heads in one"

    def construct(self):
        with self.beat(0):
            H = [Dot([-6 + .55 * (i % 5), 2.3 - .55 * (i // 5), 0], .2, color=TEAL) for i in range(10)]
            self.show(tx("85 million parameters each", 26, DIM, (-4.6, 2.9)), H[0])
            self.cue("fifty-eight point nine", FadeIn(tx("one: 58.9\\%", 32, at=(-4.9, 1))))
            self.cue("sixty-one point one", FadeIn(*H[1:], tx("ten, voting: 61.1\\%", 32, TEAL, (-4.5, .4))))
        with self.beat(1):
            o = Dot([.6, 2, 0], .45, color=GREEN)
            self.cue("A single one that learns", *[ReplacementTransform(d.copy(), o.copy()) for d in H], t=.9)
            self.add(o)
            self.play(FadeIn(tx("60.8\\%", 40, GREEN, (.6, 1.1)), tx("one body", 28, DIM, (.6, .5))), run_time=.3)
            self.cue("over eighty percent", FadeIn(eq(r"\frac{60.8-58.9}{61.1-58.9}\approx0.86", size=42, color=YELLOW, at=(4.5, 1.8))))
        with self.beat(2):
            h = HBars([("all data, hard", 58.9, DIM, "58.9"), ("3\\% data, hard", 44.5, RED, "44.5"), ("3\\% data, soft", 57, GREEN, "57.0")], (-1.9, -1.2), 4.4, .45, .68, 58.9, 30)
            self.cue("Take only three percent", *h.grow(0))
            self.cue("collapses to forty-four", *h.grow(1))
            self.cue("With soft ones", *h.grow(2))
        with self.beat(3):
            self.cue("a sentence that explains why", FadeIn(tx("hard: ``wrong''. Soft: a sentence that explains why", 34, YELLOW, (0, -2.9))))


class S08(F):
    section, heading = 8, "From the classifier to the policy"

    def construct(self):
        with self.beat(0):
            self.cue("A policy is a distribution", FadeIn(eq(r"\min_\theta\ \mathbb E_{s\sim d^{\pi_\theta}}\Big[D_{KL}\big(\pi_T(\cdot\mid s)\,\|\,\pi_\theta(\cdot\mid s)\big)\Big]", size=46, color=YELLOW, at=(0, 2.3))))
        with self.beat(1):
            self.cue("a teacher that knows the ground", FadeIn(tx("teacher: knows the ground. Student: feels its joints", 30, at=(0, 1.3))))
        with self.beat(2):
            t = curve([(-6.4, -2.2), (-4.6, -1.4), (-2.6, -1.3), (-.6, -.9)], TEAL, 5)
            s = curve([(-6.4, -2.2), (-4.8, -1.8), (-2.8, -2.4), (-.6, -2.9)], YELLOW, 5)
            self.cue("lands in situations", Create(t), Create(s), FadeIn(tx("teacher", 28, TEAL, (-1.2, -.4)), tx("student", 28, YELLOW, (-1, -3.3))))
            self.cue("ask the teacher at every place", *[FadeIn(tx("?", 30, YELLOW, (x, y - .35)), arrow((x, y), (x + .5, y + .55), TEAL)) for x, y in ((-4.8, -1.8), (-3.7, -2.1), (-2.5, -2.45), (-1.6, -2.7))])
            self.cue("DAgger", FadeIn(tx("DAgger", 36, GREEN, (-4.9, -.3))))
        with self.beat(3):
            def ob(x, n):
                return VGroup(Dot([x, -2.4, 0], .16, color=INK), Square(.7, stroke_width=0, fill_color=DIM, fill_opacity=.9).move_to([x, -.9, 0]), tx(n, 28, DIM, (x, -3.1)))
            self.cue("A recorded demonstration says", FadeIn(ob(2, "demonstration"), arrow((1.9, -2.2), (1.1, -.8), BLUE)))
            self.cue("A teacher policy says", FadeIn(ob(5.2, "teacher"), arrow((5.1, -2.2), (4.3, -.8), GREEN), arrow((5.3, -2.2), (6.1, -.8), GREEN), tx("70\\%", 28, GREEN, (4.3, -.4)), tx("30\\%", 28, GREEN, (6.1, -.4)), cross((5.2, -1.65), RED, .6)))


class S09(F):
    section, heading = 9, "The knowledge of a network"

    def construct(self):
        with self.beat(0):
            self.show(net((-5, 1.4), [6, 9, 9, 5], 2.2, 2.6, TEAL, .07), net((5, 1.4), [3, 4, 3], 1.1, 1.5, YELLOW, .08))
        with self.beat(1):
            q = [.68, .25, .07]
            g = VGroup(*[Rectangle(width=.8, height=2 * v, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-1 + i, .5, 0], aligned_edge=DOWN) for i, (v, c) in enumerate(zip(q, (TEAL, BLUE, YELLOW)))], *[tx(n, 26, DIM, (-1 + i, .2)) for i, n in enumerate(("dog", "cat", "lorry"))])
            self.cue("the knowledge is the mapping", FadeIn(g, arrow((-3.5, 1.4), (-1.8, 1.4)), arrow((4.1, 1.4), (1.8, 1.4)), tx("same answers, same knowledge", 32, GREEN, (0, -.5))))
        with self.beat(2):
            self.cue("There are limits", FadeIn(tx("limits: a student that's too small; $T$ found by trying, 1 to 20", 30, DIM, (0, -1.4))))
        with self.beat(3):
            self.cue("Ask what they almost", Create(Ellipse(width=1.3, height=1.3, color=RED, stroke_width=5).move_to([0, .65, 0])), FadeIn(tx("don't just ask for the solution.\\\\Ask what they almost would have said", 38, YELLOW, (0, -2.7))))
