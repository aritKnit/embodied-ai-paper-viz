"""HIL-SERL: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/real-world-rl/hil-serl.md
Build:   python tools/build_film.py hil-serl -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "hil-serl"


def slot(at, th=0.0, dy=0.0):
    """A memory module (yellow) over its slot (grey); th in radians."""
    x, y = at
    s = VGroup(*[Rectangle(width=.5, height=.9, stroke_width=0, fill_color=DIM, fill_opacity=.8).move_to([x + d * 1.85, y - .45, 0]) for d in (-1, 1)], Rectangle(width=4.2, height=.3, stroke_width=0, fill_color=DIM, fill_opacity=.8).move_to([x, y - .95, 0]))
    m = VGroup(Rectangle(width=3.05, height=1.2, stroke_width=0, fill_color=GREEN, fill_opacity=.75), *[Square(.38, stroke_width=0, fill_color=BG, fill_opacity=.9).shift(RIGHT * (i - 2) * .56 + UP * .1) for i in range(5)], Rectangle(width=2.9, height=.14, stroke_width=0, fill_color=YELLOW, fill_opacity=1).shift(DOWN * .55)).rotate(th).move_to([x, y + .35 + dy, 0])
    return s, m


class S01(F):
    section, heading = 1, "Stuck, four hundred times"

    def construct(self):
        s, m = slot((-2.6, 0), .12, .55)
        with self.beat(0):
            m.shift(UP * 1.6)
            self.show(s, m)
            self.play(m.animate.shift(DOWN * 1.6), run_time=1.2)
            self.cue("It presses", m.animate.shift(DOWN * .07), t=.3)
            self.play(m.animate.shift(UP * .07), run_time=.3)
        n = ValueTracker(0)
        c = always_redraw(lambda: tx(f"attempt {int(n.get_value())}", 40, RED, (-2.6, -2.2)))
        with self.beat(1):
            self.add(c)
            self.cue("for four hundred", n.animate(rate_func=linear).set_value(400), Succession(*[AnimationGroup(m.animate(rate_func=there_and_back).shift(DOWN * .07), run_time=.4) for _ in range(5)]), t=2)
            self.show(tx("(illustration)", 26, DIM, (-2.6, -2.75)), t=.2)
        with self.beat(2):
            self.cue("Tilt it back a bit", FadeIn(tx("``Tilt it back a bit,\\\\then press.''", 38, PURPLE, (3.6, 1.2))))
            self.cue("you're only the audience", FadeIn(tx("but you're only the audience", 32, DIM, (3.6, 0))))
        with self.beat(3):
            j = VGroup(Rectangle(width=1.5, height=.4, stroke_width=0, fill_color=PURPLE, fill_opacity=.6), Line([0, .2, 0], [.35, 1.1, 0], color=PURPLE, stroke_width=10), Dot([.35, 1.15, 0], color=PURPLE, radius=.2)).move_to([3.6, -1.6, 0])
            self.cue("You get a joystick", FadeIn(j, scale=.6))
            self.play(m.animate.rotate(-.12).shift(DOWN * .55), run_time=1)


class S02(F):
    section, heading = 2, "Take over, and let go"

    def construct(self):
        X = [(-5.6, -3.2, GREEN), (-3.2, -1.9, PURPLE), (-1.9, 1.2, GREEN), (1.2, 2.3, PURPLE), (2.3, 5.6, GREEN)]
        S = [Line([a, 2, 0], [b, 2, 0], color=c, stroke_width=14) for a, b, c in X]
        with self.beat(0):
            for l, ph in zip(S, ("The policy drives", "you take over", "Then you let go", "Several times", None)):
                if ph:
                    self.cue(ph, Create(l), t=.5)
                else:
                    self.play(Create(l), run_time=.5)
            self.show(tx("policy", 30, GREEN, (-4.4, 2.6)), tx("you", 30, PURPLE, (-2.55, 2.6)), t=.3)
        D, O = Rectangle(width=3.6, height=1.6, color=YELLOW, stroke_width=4).move_to([-3, -.7, 0]), Rectangle(width=3.6, height=1.6, color=BLUE, stroke_width=4).move_to([3, -.7, 0])
        with self.beat(1):
            self.show(D, O, tx("demonstrations", 32, YELLOW, (-3, -1.85)), tx("own experience", 32, BLUE, (3, -1.85)))
            self.cue("into the memory for", *[TransformFromCopy(S[i], Line([-4.1 + 1.2 * k, -.7, 0], [-3.3 + 1.2 * k, -.7, 0], color=PURPLE, stroke_width=14)) for k, i in enumerate((1, 3))])
            self.cue("And also into", *[TransformFromCopy(S[i], Line([2.2 + .9 * k, -.35, 0], [2.8 + .9 * k, -.35, 0], color=PURPLE, stroke_width=14)) for k, i in enumerate((1, 3))])
            self.cue("goes only into the second", *[TransformFromCopy(S[i], Line([1.6 + 1.0 * k, -.95, 0], [2.4 + 1.0 * k, -.95, 0], color=GREEN, stroke_width=14)) for k, i in enumerate((0, 2, 4))])
        with self.beat(2):
            self.cue("half from each", FadeIn(tx("each batch: half and half", 34, at=(0, -2.6))))
        with self.beat(3):
            self.cue("a transition like any", FadeIn(eq(r"(s,\,a,\,r,\,s')", size=46, color=PURPLE, at=(-3, -3.3))))
            self.cue("The critic checks", FadeIn(tx("the critic decides what it was worth", 34, GREEN, (2.6, -3.3))))


class S03(F):
    section, heading = 3, "Why the same thing fails with imitation"

    def construct(self):
        with self.beat(0):
            b = VBars([("DAgger:\\\\copy it", 29, RED, r"29\%"), ("reinforcement\\\\learning", 100, GREEN, r"100\%")], (0, -.4), 1.8, 4, 4, 100, 36)
            self.show(b.base, tx("memory module, same human help", 34, DIM, (0, 2.9)))
            self.cue("twenty-nine percent", *b.grow(0))
            self.cue("A hundred with", *b.grow(1))
        with self.beat(1):
            self.wipe()
            o = np.array([-1.6, 1.4, 0])
            self.cue("Two people correct", GrowArrow(Arrow(o, o + [-1.8, -2.4, 0], buff=0, color=PURPLE)), GrowArrow(Arrow(o, o + [1.8, -2.4, 0], buff=0, color=PURPLE)), FadeIn(Rectangle(width=1.4, height=1, stroke_width=0, fill_color=DIM, fill_opacity=.7).move_to([-1.6, -1.2, 0])))
            self.cue("takes the average", GrowArrow(Arrow(o, o + [0, -2.05, 0], buff=0, color=RED, stroke_width=8)), FadeIn(tx("average: wrong", 34, RED, (-1.6, -2.1))))
        with self.beat(2):
            self.cue("has a judge", FadeIn(tx("a judge:\\\\did it go in?", 38, GREEN, (4, .4))))
        with self.beat(3):
            self.wipe()
            W = lambda *p: poly([[*q, 0] for q in p], INK, 6)
            self.show(W((-5.5, -2.6), (-5.5, 2.2), (0, 2.2), (0, .5)), W((0, -.6), (0, -2.6), (-5.5, -2.6)), W((0, 2.2), (5.5, 2.2), (5.5, -2.6), (0, -2.6)))
            rng = np.random.default_rng(4)
            q = [np.zeros(2)]
            for _ in range(60):
                q.append(q[-1] * .93 + rng.normal(0, .55, 2))
            q = np.clip(q, [-2.2, -1.9], [2.2, 1.9]) + [-2.8, -.2]
            self.play(Create(poly([[*a, 0] for a in q], GREEN, 4)), run_time=1.8)
            self.cue("take the robot by", Create(CurvedArrow([*q[-1], 0], [1.8, -.4, 0], angle=.3, color=PURPLE, stroke_width=9)))
            lt = VGroup(Circle(.35, color=YELLOW, fill_color=YELLOW, fill_opacity=.9), Circle(.9, stroke_width=0, fill_color=YELLOW, fill_opacity=.25)).move_to([3.9, 1, 0])
            self.cue("finds the light switch", FadeIn(lt), Create(poly([[1.8, -.4, 0], [2.6, -1.2, 0], [3.2, -.2, 0], [3.6, .8, 0]], GREEN, 5)))
            self.show(tx("your help is exploration, not the solution", 36, PURPLE, (0, -3.3)), t=.4)


class S04(F):
    section, heading = 4, "The help must fade"

    def construct(self):
        p = Plot((0, 10), (0, 1), 8.5, 3.6, (0, 0), "training time (sketch)", "share of steps a person takes over")
        with self.beat(0):
            self.show(p)
            self.cue("It falls towards zero", Create(p.fn(lambda x: .62 * np.exp(-x / 2.6) * (1 + .12 * np.sin(4 * x)), PURPLE, 6)), t=1.8)
            self.cue("how much you're still", FadeIn(tx("how much you're still needed", 36, YELLOW, (1.5, .8))))
        with self.beat(1):
            self.wipe()
            g = Circle(.4, color=GREEN, stroke_width=7).move_to([4.6, .8, 0])
            d = Dot([0, .8, 0], color=INK, radius=.17)
            self.show(Line([-5.4, .8, 0], [-.2, .8, 0], color=GREEN, stroke_width=10), d, g)
            self.cue("lead it in", GrowArrow(Arrow([.2, .8, 0], [4.1, .8, 0], buff=0, color=PURPLE, stroke_width=11)))
            self.cue("The value is high", FadeIn(tx("critic: 0.95", 46, GREEN, (0, 1.8))))
            self.cue("thanks to you", FadeIn(tx("without you: 0.3", 46, RED, (0, -.2)), tx("our example values", 28, DIM, (0, -.85))))
        with self.beat(2):
            self.cue("So short nudges", FadeIn(tx("short nudges, then let go, and let it fail sometimes", 38, YELLOW, (0, -2.2))))


class S05(F):
    section, heading = 5, "Two kinds of action"

    def construct(self):
        s = box("state", (-5.4, .3), 1.8, 1, BLUE, 38)
        a, g = box("arm:\\\\6 numbers", (-1.9, 1.7), 2.8, 1.3, YELLOW, 34), box("gripper:\\\\3 options", (-1.9, -1.3), 2.8, 1.3, PURPLE, 34)
        with self.beat(0):
            self.show(s)
            self.cue("Six numbers, a Gaussian", FadeIn(a, arrow(s, a)))
            self.cue("only three options", FadeIn(g, arrow(s, g)))
        with self.beat(1):
            p = Plot((-3, 3), (0, 1.1), 3.2, 1.5, (1.9, 1.7), "", "")
            self.cue("For the arm", FadeIn(p, p.fn(lambda x: np.exp(-x * x / 1.2), YELLOW, 6)))
            b = VBars([("open", .35, DIM, ""), ("close", .9, PURPLE, ""), ("stay", .5, DIM, "")], (1.9, -1.2), .7, 1.4, 1.1, 1, 28)
            self.cue("a second critic", FadeIn(b.base), *b.grow(0), *b.grow(1), *b.grow(2))
            self.cue("there are nine", FadeIn(tx(r"two arms: $3\times3=9$", 32, DIM, (-1.9, -2.5))))
        with self.beat(2):
            o = box("$(a^c,\\,a^d)$", (5.4, .3), 2, 1, GREEN, 42)
            self.cue("the two are put", FadeIn(o, arrow((3.6, 1.5), o), arrow((3.7, -1), o)))
        with self.beat(3):
            self.cue("half of this policy", FadeIn(tx("a distribution: log probability, entropy", 32, YELLOW, (0, 3))))
            self.cue("a maximum over a table", FadeIn(tx("a table: take the maximum", 32, PURPLE, (0, -3.3))))


class S06(F):
    section, heading = 6, "What it can do"

    def construct(self):
        N = [("memory module", "Insert a memory"), ("drive", "Mount a drive"), ("USB stick", "Pick up a"), ("cable clip", "Clip a cable"), ("shelf, 2 arms", "Assemble a shelf"), ("dashboard", "Fit a car"), ("timing belt, 6 h", "Put a timing"), ("pan flip", "Flip an object"), ("Jenga whip", "And whip a")]
        P = [(-4.4 + 4.4 * (i % 3), 2.3 - 1.25 * (i // 3)) for i in range(9)]
        with self.beat(0):
            for (n, ph), p in list(zip(N, P))[:7]:
                self.cue(ph, FadeIn(box(n, p, 4, 1, YELLOW if "belt" in n else BLUE, 34)), t=.35, lead=.1)
        with self.beat(1):
            for (n, ph), p in list(zip(N, P))[7:]:
                self.cue(ph, FadeIn(box(n, p, 4, 1, GREEN, 34)), t=.35)
        with self.beat(2):
            self.cue("A hundred out of", FadeIn(tx("100 / 100 for almost every task", 42, GREEN, (0, -1.6))))
            self.cue("fifty percent on average", FadeIn(tx(r"imitation with the same help: 50\% on average", 36, RED, (0, -2.4))))
            self.cue("five point four seconds", FadeIn(tx("5.4 s instead of 9.6 s", 36, YELLOW, (0, -3.2))))


class S07(F):
    section, heading = 7, "Two very different skills"

    def construct(self):
        A, B = Plot((0, 10), (0, .8), 5, 3, (-3.4, .2), "time (sketch)", r"spread $\sigma$", yt=(.6,)), Plot((0, 10), (0, .8), 5, 3, (3.6, .2), "time (sketch)", r"spread $\sigma$", yt=(.6,))
        with self.beat(0):
            self.show(A, B)
        with self.beat(1):
            self.show(tx("memory module", 36, BLUE, (-3.4, 2.8)), t=.3)
            self.cue("the spread is large", Create(A.fn(lambda x: .07 + .53 / (1 + np.exp(1.1 * (x - 5.5))), BLUE, 6)), t=2)
            self.cue("a policy that looks", FadeIn(tx("feedback: look, react", 36, BLUE, (-3.4, -2.5))))
        with self.beat(2):
            self.show(tx("Jenga whip", 36, YELLOW, (3.6, 2.8)), t=.3)
            self.cue("almost zero", Create(B.fn(lambda x: .03, YELLOW, 6)), t=1)
            self.cue("one precise movement", FadeIn(tx("feedforward: by heart", 36, YELLOW, (3.6, -2.5))))
        with self.beat(3):
            self.cue("Nobody told it", FadeIn(tx("the same algorithm found both", 38, GREEN, (0, -3.3))))


class S08(F):
    section, heading = 8, "Which part does the work?"

    def construct(self):
        C, R = [-.6, 2.2, 5], [1.6, .4, -.8]

        def cell(i, j, v):
            return VGroup(Rectangle(width=2.6, height=1.05, stroke_width=0, fill_color=GREEN, fill_opacity=.08 + .8 * v / 100).move_to([C[j], R[i], 0]), tx(str(v), 42, BG if v == 100 else INK, (C[j], R[i])))
        self_rows = ("nothing", "demonstrations", "demonstrations\\\\+ corrections")
        with self.beat(0):
            self.show(*[tx(n, 32, DIM, (x, 2.6)) for n, x in zip(("memory", "dashboard", "pan flip"), C)], *[tx(n, 32, at=(-4.2, y)) for n, y in zip(self_rows, R)])
            self.cue("zero, on all three", *[FadeIn(cell(0, j, 0)) for j in range(3)])
            self.cue("forty-eight percent", FadeIn(cell(1, 0, 48)))
            self.cue("zero for the dashboard", FadeIn(cell(1, 1, 0)))
            self.cue("a hundred, everywhere", *[FadeIn(cell(2, j, 100)) for j in range(3)])
        with self.beat(1):
            self.cue("the demonstrations are enough", FadeIn(cell(1, 2, 100)))
            self.cue("several stages", FadeIn(tx("corrections matter when there are several stages", 36, PURPLE, (0, -2.2))))
        with self.beat(2):
            self.cue("If the foundation is", FadeIn(tx("improving a clone: nothing to improve if it starts at zero", 34, DIM, (0, -3))))


class S09(F):
    section, heading = 9, "The bill"

    def construct(self):
        with self.beat(0):
            self.cue("One person, one to", FadeIn(tx("one person, 1 to 2 hours, one graphics card", 42, GREEN, (0, 1.4))))
        with self.beat(1):
            self.cue("each task starts from", FadeIn(tx("each task starts from zero", 42, RED, (0, .2))))
            self.cue("a strange kitchen", FadeIn(tx("a strange kitchen: not tested", 42, RED, (0, -1))))
        with self.beat(2):
            self.wipe()
            p = Plot((0, 10), (0, 10), 7, 4.6, (0, 0), "number of tasks", "reliability (sketch)")
            self.show(p)
            self.cue("one skill, perfect", FadeIn(p.dot(1, 9.3, YELLOW, .2), tx("HIL-SERL", 36, YELLOW).move_to(p.p(2.8, 9.3))))
            self.cue("the large models that", FadeIn(p.dot(8.8, 4.6, BLUE, .2), tx("large models", 36, BLUE).move_to(p.p(8.6, 3.6))))
            self.cue("Take a large model", GrowArrow(Arrow(p.p(8.8, 5), p.p(8.8, 9.3), buff=0, color=GREEN, stroke_width=9)), FadeIn(tx("next: $\\pi^*_{0.6}$", 36, GREEN).move_to(p.p(6.9, 7.4))))
