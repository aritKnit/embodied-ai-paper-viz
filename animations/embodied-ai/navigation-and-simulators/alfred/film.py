"""ALFRED: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/navigation-and-simulators/alfred.md
Build:   python tools/build_film.py alfred -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "alfred"
    domain = "embodied-ai"


def apple(at, r=.3, sliced=False):
    if sliced:
        g = VGroup(*[Sector(radius=r, angle=PI / 3 - .1, start_angle=k * PI / 3, stroke_width=0, fill_color=RED, fill_opacity=1).shift([.08 * np.cos(k * PI / 3 + .5), .08 * np.sin(k * PI / 3 + .5), 0]) for k in range(6)])
    else:
        g = VGroup(Circle(r, stroke_width=0, fill_color=RED, fill_opacity=1), Line([0, r * .9, 0], [r * .2, r * 1.4, 0], color=GREEN, stroke_width=4))
    return g.shift([*at, 0])


def knife(at):
    return VGroup(Line([-.4, 0, 0], [-.12, 0, 0], color=YELLOW, stroke_width=9), Polygon([-.1, .07, 0], [.42, .07, 0], [.3, -.07, 0], [-.1, -.07, 0], stroke_width=0, fill_color=INK, fill_opacity=1)).shift([*at, 0])


class S01(F):
    section, heading = 1, "A sentence with a tail"

    def construct(self):
        with self.beat(0):
            self.cue("Put a clean", FadeIn(tx("``Put a clean, sliced apple in the fridge.''", 42, YELLOW, (0, 2.6))))
        with self.beat(1):
            L = [("find the apple", "Find an apple"), ("find a knife", "Where's a knife"), ("pick up the knife", "Pick up the knife"), ("go to the apple", "Go to the apple"), ("slice it", "Slice it"), ("put the knife down", "Put the knife down"), ("take a slice", "Take a slice"), ("go to the sink", "To the sink"), ("put it in", "Put it in, tap"), ("tap on", "tap on"), ("tap off", "tap off"), ("take it out", "take it out"), ("go to the fridge", "To the fridge"), ("open it", "Open it"), ("put it in, close", "Close it")]
            for i, (s, ph) in enumerate(L):
                c, r = divmod(i, 5)
                self.cue(ph, FadeIn(VGroup(tx(str(i + 1), 26, DIM).move_to([-6.2 + 4.3 * c, 1.6 - .55 * r, 0]), tx(s, 30).move_to([-5.8 + 4.3 * c, 1.6 - .55 * r, 0], aligned_edge=LEFT))), t=.3)
        with self.beat(2):
            K = VGroup(*[Square(.19, color=BLUE, stroke_width=2, fill_color=BLUE, fill_opacity=.5) for _ in range(50)]).arrange(RIGHT, buff=.05).move_to([0, -1.5, 0])
            self.cue("fifty actions", LaggedStart(*[FadeIn(k) for k in K], lag_ratio=.03), FadeIn(tx("50 actions on average", 30, BLUE, (0, -2))), t=1.2)
            self.cue("everything that follows", *[k.animate.set_color(RED) for k in K[14:]])
        with self.beat(3):
            self.cue("zero point four percent", FadeIn(tx("the best model: 0.4\\%", 44, RED, (0, -2.9))))


class S02(F):
    section, heading = 2, "Seven kinds of housework"

    def construct(self):
        with self.beat(0):
            self.cue("Twenty-five thousand", FadeIn(tx("ALFRED: 25,743 descriptions, 8,055 demonstrations, 120 rooms", 32, YELLOW, (0, 2.75))))
        with self.beat(1):
            for i, (s, ph, c) in enumerate((("pick and place", "Pick something up", BLUE), ("stack", "Stack", BLUE), ("two of the same", "Two of the same", BLUE), ("look under the lamp", "Look at something", BLUE), ("wash", "wash it", GREEN), ("heat", "heat it", GREEN), ("cool", "cool it", GREEN))):
                x, y = ((-5.1 + 3.4 * i, 1.7) if i < 4 else (-3.4 + 3.4 * (i - 4), .7))
                self.cue(ph, FadeIn(box(s, (x, y), 3.1, .75, c, 28)), t=.35)
        with self.beat(2):
            self.cue("The goal, in one sentence", FadeIn(tx("goal: ``put a clean slice of apple in the fridge''", 32, YELLOW, (0, -.3))))
            f = VGroup(*[photo((-4.8 + 2.4 * i, -1.4), 2.1, 1.2, [(knife((0, -.2)), knife((0, -.2)), apple((0, -.2), .2, True), apple((0, -.2), .2, True), Rectangle(width=.4, height=.75, color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1))[i]]) for i in range(5)])
            self.cue("And the steps", FadeIn(f), *[FadeIn(tx(s, 24, DIM, (-4.8 + 2.4 * i, -2.25))) for i, s in enumerate(("turn left", "take the knife", "slice", "wash", "to the fridge"))])
        with self.beat(3):
            self.cue("A planner that knows", FadeIn(tx("shown by a planner with full knowledge; people wrote the sentences afterwards", 30, GREEN, (0, -3.1))))


class S03(F):
    section, heading = 3, "Not only which, but where"

    def construct(self):
        with self.beat(0):
            self.cue("pick up what", FadeIn(tx("pick up what?", 40, YELLOW, (0, 2.7))))
        v = VGroup(Rectangle(width=4.8, height=3.2, color=INK, stroke_width=4, fill_color=BG, fill_opacity=1), Rectangle(width=4.8, height=1.3, stroke_width=0, fill_color="#3a2f25", fill_opacity=1).shift(DOWN * .95)).move_to([-3.6, .5, 0])
        a = apple((-3.6, .1), .5)
        with self.beat(1):
            t = tx("pick up apple number 3", 32, RED, (3.4, 1.9))
            self.cue("apple number three", FadeIn(t))
            self.cue("the forbidden kind", Create(Line(t.get_left(), t.get_right(), color=RED, stroke_width=5)))
            self.cue("It gets a picture", FadeIn(v, a))
        with self.beat(2):
            m = Ellipse(width=1.3, height=1.05, stroke_width=0, fill_color=GREEN, fill_opacity=.55).move_to([-3.45, .08, 0])
            self.cue("It paints a mask", FadeIn(m))
            self.cue("which object fits best", FadeIn(eq(r"\arg\max_i\ \text{IoU}(m_t,M_i)=\frac{|m\cap M|}{|m\cup M|}", size=38, at=(3.5, .9))))
            self.cue("nothing happens", m.animate.shift(LEFT * 1.4 + DOWN * .5).set_fill(RED), t=.6)
            self.play(m.animate.shift(RIGHT * 1.4 + UP * .5).set_fill(GREEN), run_time=.5)
        with self.beat(3):
            self.cue("A word out of thirteen", FadeIn(VGroup(*[Square(.42, color=BLUE, stroke_width=3, fill_color=PANEL, fill_opacity=1) for _ in range(13)]).arrange(RIGHT, buff=.08).move_to([3.5, -.3, 0]), tx("13 types", 28, BLUE, (3.5, -.85))))
            self.cue("three hundred by three", FadeIn(eq(r"a_t=(\text{type},\ m_t),\qquad m_t\in\{0,1\}^{300\times300}", size=44, at=(0, -2))))
            self.cue("the pointing's real", FadeIn(tx("the fingers are a trick, the pointing is real", 34, GREEN, (0, -2.9))))


class S04(F):
    section, heading = 4, "The model"

    def construct(self):
        with self.beat(0):
            tb, ac = box("text, read both ways", (-4.2, 2.2), 4, .85, BLUE, 30), box("acting LSTM", (0, .8), 3, 1, PURPLE, 32)
            self.cue("One network reads", FadeIn(tb))
            self.cue("A second one acts", FadeIn(ac))
            self.cue("attention searches", GrowArrow(Arrow([-2.9, 1.75, 0], [-1.1, 1.3, 0], buff=0, color=YELLOW)), FadeIn(tx("attention", 28, YELLOW, (-3.3, 1.35))))
        with self.beat(1):
            self.cue("the picture, as features", FadeIn(tx("picture", 28).move_to([-4.6, .7, 0])), GrowArrow(Arrow([-3.9, .7, 0], [-1.55, .7, 0], buff=0, color=DIM)))
            self.cue("its own last action", FadeIn(tx("last action", 28).move_to([-4.6, .15, 0])), GrowArrow(Arrow([-3.6, .2, 0], [-1.55, .5, 0], buff=0, color=DIM)))
            self.cue("the action word", GrowArrow(Arrow([1.5, 1, 0], [3, 1.8, 0], buff=0, color=DIM)), FadeIn(*[Rectangle(width=.16, height=h, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([3.3 + .22 * i, 1.6, 0], aligned_edge=DOWN) for i, h in enumerate((.2, .1, .3, .9, .1, .15, .2, .1, .05, .1, .2, .1, .1))]))
            self.cue("the mask", GrowArrow(Arrow([1.5, .6, 0], [3, .2, 0], buff=0, color=DIM)), FadeIn(Square(1.2, color=INK, stroke_width=3, fill_color=BG, fill_opacity=1).move_to([4, .3, 0]), Ellipse(width=.5, height=.4, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([4.1, .2, 0])))
        with self.beat(2):
            self.cue("Cross-entropy for the word", FadeIn(eq(r"\mathcal L=\underbrace{-\log\pi(a^*_t)}_{\text{word}}+\underbrace{\text{BCE}(m_t,m^*_t)}_{\text{each pixel}}", size=40, at=(-2.8, -1.1))))
            self.cue("Teacher forcing", FadeIn(tx("teacher forcing", 32, YELLOW, (3.8, -1.1))))
        with self.beat(3):
            self.cue("a sliced tomato", FadeIn(apple((-3.4, -2.4), .3, True), cup((-2.3, -2.5), .7).rotate(PI / 2)))
            self.cue("a completely new way", FadeIn(tx("why not student forcing? the planner would have to clean up every mess", 28, RED, (1.3, -3.2))))


class S05(F):
    section, heading = 5, "How far am I?"

    def construct(self):
        mw = VGroup(Rectangle(width=2.2, height=1.3, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), Rectangle(width=1.4, height=.9, color=DIM, stroke_width=3, fill_color="#3a2f25", fill_opacity=1).shift(LEFT * .25), Dot([.75, .25, 0], .07, color=RED), Ellipse(width=.35, height=.48, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([-.25, -.1, 0])).move_to([-4.2, 1.4, 0])
        with self.beat(0):
            self.show(mw)
            lp = Arc(1.4, 1.2, -5.2, color=RED, stroke_width=6).add_tip(tip_length=.25).move_to([-4.2, 1.4, 0])
            self.cue("Then it heats the egg", Create(lp), t=1.2)
            self.cue("And then it heats", FadeIn(tx("heat the egg, heat the egg, heat the egg", 28, RED, (-3.6, -.6))))
        t = ValueTracker(.02)
        with self.beat(1):
            pb = Rectangle(width=4.6, height=.4, color=DIM, stroke_width=3).move_to([3.2, 2, 0])
            fl = always_redraw(lambda: Rectangle(width=4.6 * t.get_value(), height=.36, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([.9, 2, 0], aligned_edge=LEFT))
            self.cue("what fraction", FadeIn(pb, fl, tx("time: $t/T$", 28, GREEN, (3.2, 2.55))))
            self.play(t.animate.set_value(.6), run_time=.8)
            G = VGroup(*[Circle(.2, color=YELLOW, stroke_width=3, fill_color=YELLOW, fill_opacity=.8 if i < 4 else 0) for i in range(7)]).arrange(RIGHT, buff=.25).move_to([3.2, .8, 0])
            self.cue("how many of the sub-goals", FadeIn(G, tx("sub-goals done: $c^*/C$", 28, YELLOW, (3.2, 1.35))))
        with self.beat(2):
            self.cue("They aren't used", FadeIn(tx("nobody uses the answers", 30, DIM, (3.2, .1))))
            self.cue("a kind of clock", FadeIn(tx("but the memory has to keep a clock", 30, BLUE, (3.2, -.5))))
        with self.beat(3):
            self.cue("an auxiliary task", FadeIn(eq(r"\mathcal L=\mathcal L_{\text{action}}+\mathcal L_{\text{mask}}+0.1\,(\mathcal L_{\text{progress}}+\mathcal L_{\text{sub-goals}})", size=42, at=(0, -1.6))))
            self.cue("from two to four percent", FadeIn(tx("known rooms: 2.1\\% to 4.0\\%", 36, YELLOW, (0, -2.5))))
            self.cue("And still four", FadeIn(tx("doubled, and still four", 30, RED, (0, -3.1))))


class S06(F):
    section, heading = 6, "Why it collapses"

    def construct(self):
        D = VGroup(*[Rectangle(width=.4, height=1.4, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([-5.6 + .95 * i, 1.7, 0]) for i in range(7)], Rectangle(width=.4, height=.7, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([1.05, 1.35, 0]))
        with self.beat(0):
            self.show(tx("test, unknown rooms: 0.4\\%", 34, RED, (4.4, 2.6)))
        with self.beat(1):
            self.cue("forty-six percent", FadeIn(D[0], tx("46\\%", 26, YELLOW, (-5.6, .7))))
        with self.beat(2):
            self.cue("seven and a half such", FadeIn(D[1:], *[tx("46\\%", 26, YELLOW, (-5.6 + .95 * i, .7)) for i in range(1, 7)]))
            self.cue("to the power of", FadeIn(eq(r"0.46^{7.5}\approx0.003", size=48, color=RED, at=(4.4, 1.6))), LaggedStart(*[d.animate.rotate(-.5, about_point=d.get_corner(DR)) for d in D], lag_ratio=.1), t=1.2)
        with self.beat(3):
            self.cue("There's no mystery", FadeIn(tx("the chain explains it", 32, GREEN, (4.4, .8))))
            self.cue("sixty-eight percent", FadeIn(eq(r"\text{known rooms: }0.68^{7.5}\approx0.055,\quad\text{measured: }0.04", size=38, at=(0, -.1))))
        with self.beat(4):
            pl = Plot((.4, 1), (0, 1), 5, 1.9, (-3, -1.95), xt=(.46, .68, .91), yt=(.5, 1), x="success per piece", y="whole task")
            self.cue("How good would each", FadeIn(pl), Create(pl.fn(lambda p: p ** 7.5, BLUE, 6, .4)))
            self.cue("ninety-one percent", FadeIn(pl.dot(.912, .5, YELLOW, .11), eq(r"0.5^{1/7.5}\approx0.912", size=42, color=YELLOW, at=(3.6, -1.3))))
            self.cue("ninety-eight point six", FadeIn(pl.dot(.986, .9, GREEN, .11), eq(r"0.9^{1/7.5}\approx0.986", size=42, color=GREEN, at=(3.6, -2.1))))
            self.cue("practically never fail", FadeIn(tx("pieces that never fail, or notice failing", 28, at=(3.8, -2.9))))


class S07(F):
    section, heading = 7, "Take something away"

    def construct(self):
        N = ("complete", "blind", "no language")
        with self.beat(0):
            self.show(*[VGroup(person((-4 + 4 * i, 1.4), .8, (GREEN, YELLOW, BLUE)[i]), tx(N[i], 30, (GREEN, YELLOW, BLUE)[i], (-4 + 4 * i, .4))) for i in range(3)])
            self.cue("Take away the agent's", FadeIn(tx("tasks: 0.2\\%", 28, at=(4, -.1))))
            self.cue("Take away its eyes", FadeIn(tx("tasks: 0.2\\%", 28, at=(0, -.1))), FadeIn(Rectangle(width=.42, height=.1, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([0, 2.16, 0])))
        with self.beat(1):
            self.cue("Zero point four", FadeIn(tx("tasks: 0.4\\%", 28, at=(-4, -.1))))
            self.cue("six successes", FadeIn(tx("6 successes against 3, of 1,529 attempts", 32, RED, (0, 2.8))))
        with self.beat(2):
            h = HBars([("complete", 7, GREEN, "7.0"), ("blind", 6.6, YELLOW, "6.6"), ("no language", 6.6, BLUE, "6.6")], (0, -1.45), 5, .4, .56, 7, 28)
            self.cue("how many of the conditions", FadeIn(tx("conditions fulfilled, \\%", 26, DIM, (5.1, -1.45))))
            self.cue("gets seven percent", *h.grow(0))
            self.cue("six point six", *h.grow(1), *h.grow(2))
        with self.beat(3):
            self.cue("nearly as good", FadeIn(tx("a blind agent nearly as good as the seeing one: then it isn't seeing", 32, YELLOW, (0, -2.9))))


class S08(F):
    section, heading = 8, "And people?"

    def construct(self):
        h = HBars([("people", 91, GREEN, "91\\%"), ("best model", .4, RED, "0.4\\%")], (-.6, 2.1), 6, .5, .75, 91, 32)
        with self.beat(0):
            self.cue("Ninety-one percent", *h.grow(0))
        with self.beat(1):
            self.cue("ninety-one to zero", *h.grow(1))
        with self.beat(2):
            for i, (s, ph) in enumerate((("list of sub-goals", "a list of sub-goals"), ("map", "builds a map"), ("object detector", "recognises objects"), ("try again", "tries again"))):
                self.cue(ph, FadeIn(box(s, (-5.1 + 3.4 * i, .3), 3.1, .9, (BLUE, YELLOW, PURPLE, GREEN)[i], 30)), t=.4)
        with self.beat(3):
            self.cue("SayCan for the list", FadeIn(tx("SayCan", 28, BLUE, (-5.1, -.5))))
            self.cue("Inner Monologue", FadeIn(tx("Inner Monologue", 28, GREEN, (5.1, -.5))))
            self.cue("if you notice failures", FadeIn(eq(r"\frac{0.46}{1-0.54\cdot0.9}\approx0.895", size=46, at=(-3.2, -1.7))))
            self.cue("a zero point nine", FadeIn(eq(r"0.895^{7.5}\approx0.43", size=46, color=YELLOW, at=(3.2, -1.7)), tx("feedback turns 0.3\\% into 43\\% (our calculation)", 32, GREEN, (0, -2.8))))


class S09(F):
    section, heading = 9, "The end of the cluster"

    def construct(self):
        with self.beat(0):
            for i, (n_, s, ph) in enumerate((("AI2-THOR", "a house that reacts", "a house that reacts"), ("Habitat", "fast glances", "Habitat made"), ("DD-PPO", "80 years of walking", "walked for eighty"), ("R2R", "language", "brought in language"), ("ALFRED", "all of it", "put everything together"))):
                self.cue(ph, FadeIn(VGroup(Rectangle(width=2.5, height=1.7, color=(YELLOW, BLUE, GREEN, PURPLE, RED)[i], stroke_width=4, fill_color=PANEL, fill_opacity=1), tx(n_, 32).shift(UP * .35), tx(s, 24, DIM).shift(DOWN * .35)).move_to([-5.2 + 2.6 * i, 1.7, 0])), t=.5)
        with self.beat(1):
            self.cue("precisely what you're losing", FadeIn(tx("the best benchmarks say precisely what you're losing by", 34, YELLOW, (0, -.2))))
            self.cue("a power with an exponent", FadeIn(eq(r"p^{\,7.5}", size=90, color=RED, at=(0, -1.5))))
        with self.beat(2):
            self.cue("how many things", FadeIn(tx("80\\% at one thing? ask how many things the task has", 34, GREEN, (0, -2.9))))
