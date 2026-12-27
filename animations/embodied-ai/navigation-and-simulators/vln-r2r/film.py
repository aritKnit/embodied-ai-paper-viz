"""Room-to-Room: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/navigation-and-simulators/vln-r2r.md
Build:   python tools/build_film.py vln-r2r -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "vln-r2r"
    domain = "embodied-ai"


NODES = [(-6, -.9), (-5, .1), (-5.2, 1.5), (-3.8, .9), (-3.4, -.5), (-2.4, 1.6), (-1.9, .3), (-2.1, -1), (-.7, .9), (-.5, -.6)]
EDGES = [(0, 1), (1, 2), (1, 3), (1, 4), (2, 3), (3, 5), (3, 6), (3, 4), (4, 7), (6, 7), (5, 8), (6, 8), (7, 9), (8, 9), (6, 9)]


def graph(d=(0, 0), hot=()):
    P = [np.array([x + d[0], y + d[1], 0]) for x, y in NODES]
    e = VGroup(*[Line(P[a], P[b], color=DIM, stroke_width=3) for a, b in EDGES])
    n = VGroup(*[Dot(p, .11, color=YELLOW if i in hot else BLUE) for i, p in enumerate(P)])
    return P, e, n


def piano(at, s=1.0):
    g = VGroup(Rectangle(width=1.7, height=1.1, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), Rectangle(width=1.7, height=.28, color=INK, stroke_width=2, fill_color=INK, fill_opacity=1).shift(DOWN * .1), *[Rectangle(width=.07, height=.17, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([-.72 + .18 * i, -.04, 0]) for i in range(9)])
    return g.scale(s).move_to([*at, 0])


class S01(F):
    section, heading = 1, "How people explain a way"

    def construct(self):
        W = VGroup(*[tx(s, 30) for s in ("up the stairs", "past the piano", "through the archway", "second door left", "stop before the mirror")]).arrange(RIGHT, buff=.45).move_to([0, 2.5, 0])
        st = VGroup(*[Rectangle(width=.4, height=.25 * (i + 1), stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-6 + .4 * i, -.6, 0], aligned_edge=DOWN) for i in range(4)])
        ar = VGroup(Line([-.6, -.6, 0], [-.6, .7, 0], color=INK, stroke_width=6), Line([.6, -.6, 0], [.6, .7, 0], color=INK, stroke_width=6), Arc(.6, 0, PI, color=INK, stroke_width=6).move_to([0, 1, 0]))
        do = VGroup(Rectangle(width=.9, height=1.8, color=DIM, stroke_width=4), Rectangle(width=.9, height=1.8, color=GREEN, stroke_width=5).shift(RIGHT * 1.15)).move_to([2.9, .3, 0])
        mi = Ellipse(width=.8, height=1.5, color=BLUE, stroke_width=5, fill_color=BLUE, fill_opacity=.15).move_to([5.8, .4, 0])
        P = [st, piano((-3.1, -.05)), ar, do, mi]
        with self.beat(0):
            for i, ph in enumerate(("up the stairs", "past the piano", "through the archway", "second door", "Stop before")):
                self.cue(ph, FadeIn(W[i].set_color(YELLOW), P[i]), t=.5)
        with self.beat(1):
            for i, (s, ph) in enumerate((("4 metres", "No metres"), ("90 degrees", "No degrees"), ("(3.2, 1.7)", "No coordinates"))):
                m = tx(s, 32, DIM, (-3.5 + 3.5 * i, -1.35))
                self.cue(ph, FadeIn(m), Create(Line(m.get_left(), m.get_right(), color=RED, stroke_width=5)), t=.4)
        with self.beat(2):
            for i, (s, ph) in enumerate((("understand words", "Understand the words"), ("recognise things", "Recognise the things"), ("keep your place", "keep track of"))):
                self.cue(ph, FadeIn(box(s, (-4.2 + 4.2 * i, -2.3), 3.8, .8, (BLUE, GREEN, PURPLE)[i], 30)), t=.4)
        with self.beat(3):
            self.cue("called grounding", FadeIn(tx("grounding: a word gets its meaning from the world", 34, YELLOW, (0, -3.2))))


class S02(F):
    section, heading = 2, "From one panorama to the next"

    def construct(self):
        P, e, n = graph((0, .7))
        with self.beat(0):
            self.cue("Ninety buildings", FadeIn(tx("Matterport: 90 buildings, 10,800 panoramas", 32, BLUE, (0, 2.85))))
            self.cue("every two metres", FadeIn(n), FadeIn(tx("one every 2.25 m", 28, DIM, (-3.3, -.95))))
        with self.beat(1):
            self.cue("So the world's a graph", Create(e))
            self.cue("each has four neighbours", FadeIn(tx("about 4 neighbours each", 28, DIM, (-3.3, -1.45))))
        with self.beat(2):
            r = Circle(.22, color=YELLOW, stroke_width=5).move_to(P[0])
            v = photo((3.5, 1.2), 3.6, 2.1, [piano((0, -.2), .8)])
            self.show(r, t=.3)
            self.cue("It jumps from photo", r.animate.move_to(P[1]), FadeIn(v), t=.4)
            self.play(r.animate.move_to(P[3]), run_time=.5)
        with self.beat(3):
            for i, (s, ph) in enumerate((("left", "turn left"), ("right", "turn right"), ("up", "look up"), ("down", "look down"), ("forward", "Forward"), ("stop", "And stop"))):
                self.cue(ph, FadeIn(box(s, (-5 + 2 * i, -2.3), 1.8, .8, RED if s == "stop" else GREEN, 32)), t=.35)
            self.cue("Six in all", FadeIn(tx("turns: $30^\\circ$ each", 28, DIM, (0, -3.05))))


class S03(F):
    section, heading = 3, "Twenty-one thousand walks"

    def construct(self):
        with self.beat(0):
            P, e, n = graph((.4, .6), (0, 1, 3, 6, 8))
            self.show(e, n, t=.4)
            self.cue("seven thousand paths", *[Create(Line(P[a], P[b], color=YELLOW, stroke_width=7)) for a, b in ((0, 1), (1, 3), (3, 6), (6, 8))], FadeIn(tx("7,189 paths, about 10 m, 4 to 6 edges", 30, YELLOW, (-3, 2.8))))
            self.cue("three people watch", FadeIn(*[person((1 + .8 * i, 2), .55, (BLUE, GREEN, PURPLE)[i]) for i in range(3)]))
        with self.beat(1):
            self.cue("Over four hundred people", FadeIn(tx("400+ people, 1,600 hours", 28, DIM, (5.1, 2.3))))
            self.cue("twenty-one and a half", FadeIn(tx("21,567 descriptions", 32, YELLOW, (5.1, 1.75))))
        with self.beat(2):
            self.cue("leave the bedroom", FadeIn(bubble("leave the bedroom, turn right", (3.7, .7), BLUE, 28)))
            self.cue("go past the bed", FadeIn(bubble("go past the bed towards the hallway", (3.7, -.5), GREEN, 28)))
        with self.beat(3):
            G = VGroup(*[Square(.3, color=DIM, stroke_width=2, fill_color=DIM, fill_opacity=.3) for _ in range(90)]).arrange_in_grid(3, 30, buff=.1).move_to([0, -2, 0])
            G.submobjects.sort(key=lambda m: (round(m.get_x(), 2), m.get_y()))
            self.show(G, t=.4)
            self.cue("Eighteen are only used", *[g.animate.set_color(RED) for g in G[72:]], FadeIn(tx("18 test", 28, RED, (4.8, -2.9))))
            self.cue("with new paths", *[g.animate.set_color(BLUE) for g in G[:61]], FadeIn(tx("61 training (and ``seen'' validation)", 28, BLUE, (-2, -2.9))))
            self.cue("one in unknown", *[g.animate.set_color(YELLOW) for g in G[61:72]], FadeIn(tx("11 ``unseen''", 28, YELLOW, (2.5, -2.9))))


class S04(F):
    section, heading = 4, "A translation"

    def construct(self):
        T_ = ["go", "past", "the", "piano", "through", "the", "archway", "and", "stop"]
        W = VGroup(*[box(s, (-5.4 + 1.3 * i, 2.5), 1.2, .6, BLUE, 26) for i, s in enumerate(T_)])
        with self.beat(0):
            self.cue("A sentence goes in", FadeIn(W))
            V = VGroup(*[tx(s, 28, GREEN).move_to([4.7, 1.2 - .55 * i, 0], aligned_edge=LEFT) for i, s in enumerate(("left", "right", "up", "down", "forward", "stop"))])
            self.cue("has six words", FadeIn(V))
        with self.beat(1):
            H = VGroup(*[RoundedRectangle(width=.9, height=.32, corner_radius=.06, color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=.3).move_to([-5.4 + 1.3 * i, 1.7, 0]) for i in range(9)])
            self.cue("writes a vector", FadeIn(H), t=.4)
            d = box("acting LSTM", (0, -.4), 3, .9, PURPLE, 32)
            self.cue("A second one acts", FadeIn(d))
            self.cue("the current picture", FadeIn(photo((-4.9, -.4), 1.9, 1.2, [piano((0, -.1), .45)])), GrowArrow(Arrow([-3.9, -.4, 0], [-1.6, -.4, 0], buff=0, color=DIM)))
            self.cue("its own last action", FadeIn(tx("last action", 28, DIM, (0, -1.5))), GrowArrow(Arrow([0, -1.3, 0], [0, -.9, 0], buff=0, color=DIM)))
        with self.beat(2):
            L = lambda i: Polygon([0, .1, 0], W[i].get_corner(DL) + DOWN * .05, W[i].get_corner(DR) + DOWN * .05, stroke_width=0, fill_color=YELLOW, fill_opacity=.3)
            l = L(3)
            self.cue("That's attention", FadeIn(l, eq(r"c_t=\sum_i\alpha_{ti}\bar h_i", size=36, color=YELLOW, at=(-4, .75))))
            self.cue("through the archway", Transform(l, L(6)), t=1)
            self.cue("its bookmark", FadeIn(tx("the attention is its bookmark", 30, YELLOW, (-3.7, -1.9))))
        with self.beat(3):
            bars = VGroup(*[Rectangle(width=2 * v, height=.3, stroke_width=0, fill_color=GREEN, fill_opacity=.6).move_to([4.5, 1.2 - .55 * i, 0], aligned_edge=RIGHT) for i, v in enumerate((.12, .1, .05, .05, .8, .08))])
            self.cue("six numbers", FadeIn(bars))
            self.cue("a policy as we know it", FadeIn(eq(r"\pi(a_t\mid x,\,o_{1:t},\,a_{1:t-1})=\text{softmax}(\tilde h_t)", size=44, at=(0, -2.8))))


class S05(F):
    section, heading = 5, "The teacher who holds your hand"

    def construct(self):
        P, e, n = graph((0, .9))
        path = [0, 1, 3, 6, 8]
        with self.beat(0):
            self.show(e, n, t=.4)
            self.cue("the shortest path", *[Create(Line(P[a], P[b], color=GREEN, stroke_width=9)) for a, b in zip(path, path[1:])])
            self.cue("So cross-entropy", FadeIn(eq(r"\mathcal L=-\sum_t\log\pi_\theta(a^*_t\mid x,\,o^*_{1:t})", size=44, at=(3.6, 2.4))))
        r = Circle(.24, color=YELLOW, stroke_width=6).move_to(P[0])
        with self.beat(1):
            self.cue("teacher forcing", FadeIn(tx("teacher forcing: always led along the path", 30, YELLOW, (3.6, 1.5)), r))
            for k in path[1:]:
                self.play(r.animate.move_to(P[k]), run_time=.6)
        with self.beat(2):
            self.cue("a trap", FadeIn(tx("it never stands in the wrong place", 30, RED, (3.6, .8))))
            self.cue("standing in the kitchen", r.animate.move_to(P[9]).set_color(RED), FadeIn(tx("never seen", 30, RED, (-.2, -.2))))
        with self.beat(3):
            self.cue("makes one mistake", FadeIn(tx("one mistake leads to the next", 30, RED, (3.6, .1))))
        with self.beat(4):
            self.cue("the covariate shift", FadeIn(tx("the covariate shift from imitation learning", 34, BLUE, (0, -1.4))))
            self.cue("seventy-four percent", FadeIn(eq(r"(1-0.05)^6\approx0.74", size=52, color=YELLOW, at=(0, -2.3)), tx("(5\\% error rate: our number)", 26, DIM, (0, -3))))


class S06(F):
    section, heading = 6, "Let the student walk"

    def construct(self):
        P, e, n = graph((0, .9))
        with self.beat(0):
            self.show(e, n, Dot(P[8], .2, color=GREEN), t=.4)
            r = Circle(.24, color=YELLOW, stroke_width=6).move_to(P[0])
            self.show(r, t=.2)
            for k in (1, 4, 7):
                self.play(r.animate.move_to(P[k]), run_time=.5)
            nxt = {0: 1, 1: 3, 2: 3, 3: 6, 4: 3, 5: 8, 6: 8, 7: 6, 9: 8}
            self.cue("there's a correct answer", *[GrowArrow(Arrow(P[a], P[a] + .75 * (P[b] - P[a]), buff=.12, color=GREEN, stroke_width=6, max_tip_length_to_length_ratio=.3)) for a, b in nxt.items()])
        with self.beat(1):
            self.cue("So it's allowed", FadeIn(tx("allowed to go wrong", 34, GREEN, (3.5, 2.4))))
            self.cue("that's called DAgger", FadeIn(tx("elsewhere: DAgger", 32, BLUE, (3.5, 1.6))))
            self.cue("student forcing", FadeIn(tx("here: student forcing", 32, YELLOW, (3.5, 1))))
        with self.beat(2):
            self.cue("An expert that you can", FadeIn(tx("needs an expert you can ask anywhere", 30, at=(3.5, .1))))
            self.cue("that's free", FadeIn(tx("in a graph: free", 30, GREEN, (3.5, -.4))))
        with self.beat(3):
            self.cue("Look closely", FadeIn(tx("teacher:", 34, DIM, (-5, -1.4)), tx("student:", 34, DIM, (-5, -2.2)), eq(r"o_{t+1}\sim T(o_t,\ a^*_t)", size=42, at=(-2.2, -1.4)), eq(r"o_{t+1}\sim T(o_t,\ a_t),\ a_t\sim\pi_\theta", size=42, at=(-1.4, -2.2)), eq(r"-\log\pi_\theta(a^*_t\mid\cdot)", size=42, at=(4.4, -1.8)), Brace(Line([2.2, -1.1, 0], [2.2, -2.5, 0]), RIGHT, color=DIM)))
            self.cue("who decides where", FadeIn(tx("the loss is the same, only who decides where you stand has changed", 32, YELLOW, (0, -3.1))))


class S07(F):
    section, heading = 7, "The numbers"

    def construct(self):
        with self.beat(0):
            self.cue("less than three metres", FadeIn(tx("success: stop within 3 m of the goal", 32, YELLOW, (0, 2.8))))
            u = 3.6 / 90
            y0 = -1.6
            ax = Line([-6, y0, 0], [6, y0, 0], color=DIM, stroke_width=3)
            self.cue("Chance alone", FadeIn(ax, DashedLine([-6, y0 + 16 * u, 0], [6, y0 + 16 * u, 0], color=RED), tx("chance 16", 26, RED, (-5.3, y0 + 16 * u + .25))))
            def bar(x, v, c, s, lab):
                return FadeIn(Rectangle(width=1.1, height=v * u, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, y0, 0], aligned_edge=DOWN), tx(s, 32, c, (x, y0 + v * u + .28)), tx(lab, 26, at=(x, y0 - .3)))
        with self.beat(1):
            self.cue("In known buildings", FadeIn(tx("known buildings", 30, BLUE, (-2.4, y0 - .85))))
            self.cue("twenty-seven percent", bar(-3.2, 27.1, BLUE, "27", "led"))
            self.cue("thirty-nine", bar(-1.7, 38.6, GREEN, "39", "walking"))
        with self.beat(2):
            self.cue("Twenty and twenty-two", bar(1.2, 19.6, BLUE, "20", "led"), bar(2.7, 21.8, GREEN, "22", "walking"), FadeIn(tx("unknown buildings", 30, YELLOW, (2, y0 - .85))))
        with self.beat(3):
            self.cue("It's the seeing", FadeIn(tx("this piano, not ``a piano'': overfitting", 32, RED, (0, 2.1))))
        with self.beat(4):
            self.cue("Eighty-six percent", bar(5, 86.4, INK, "86", "human"))
            self.cue("sixty-six points", FadeIn(tx("on the test: 20 against 86, a gap of 66 points", 32, YELLOW, (0, -3.2))))


class S08(F):
    section, heading = 8, "A look at the metric"

    def construct(self):
        g = Circle(.8, color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=.15).move_to([-3.6, 1.2, 0])
        with self.beat(0):
            self.show(g, Dot([-3.6, 1.2, 0], .1, color=GREEN))
            self.cue("did the agent get near", Create(curve([(-6.3, .1), (-5, .6), (-3.8, 1.5), (-2.6, 1.2), (-1.2, .1)], YELLOW, 6)), t=1.2)
            self.add(Dot([-1.2, .1, 0], .13, color=RED))
            self.cue("even if it walked past", FadeIn(tx("oracle", 30, at=(-5, -.6)), tick((-4, -.6)), tx("success", 30, at=(-2.8, -.6)), cross((-1.7, -.6))))
        with self.beat(1):
            h = HBars([("oracle", 52.9, YELLOW, "53\\%"), ("success", 38.6, GREEN, "39\\%")], (3.2, 1.6), 3, .55, .8, 52.9, 30)
            self.cue("fifty-three percent", *h.grow(0))
            self.cue("thirty-nine", *h.grow(1))
            self.cue("in every seventh walk", FadeIn(tx("every 7th walk: it was there, and didn't notice", 28, RED, (3.3, .3))))
        with self.beat(2):
            K = VGroup(*[Square(.5, color=BLUE, stroke_width=3, fill_color=PANEL, fill_opacity=1) for _ in range(12)], Square(.5, color=RED, stroke_width=5, fill_color=RED, fill_opacity=.5)).arrange(RIGHT, buff=.12).move_to([0, -1.5, 0])
            self.cue("it appears once per walk", FadeIn(K), FadeIn(tx("stop: once per walk, hardly practised", 30, RED, (0, -2.1))))
        with self.beat(3):
            self.cue("a completely different route", FadeIn(tx("a different route from the one described still counts", 30, YELLOW, (0, -2.75))))
            self.cue("Later work closed it", FadeIn(tx("later: path fidelity, e.g. CLS (Jain et al., 2019)", 28, BLUE, (0, -3.3))))


class S09(F):
    section, heading = 9, "What became of it"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("free language", "Language that nobody"), ("real buildings", "Real buildings"), ("a locked test", "A locked-away test"))):
                self.cue(ph, FadeIn(box(s, (-4.2 + 4.2 * i, 2.4), 3.8, .85, BLUE, 32)), t=.4)
        with self.beat(1):
            self.cue("the whole panorama", FadeIn(tx("whole panoramas, self-written descriptions, large pretrained models", 32, GREEN, (0, 1.4))))
        with self.beat(2):
            for i, (n_, s, ph) in enumerate((("BC-Z", "a thumb on a button", "a person with their thumb"), ("HIL-SERL", "a joystick", "a joystick"), ("here", "a shortest path", "it's a shortest path"))):
                self.cue(ph, FadeIn(VGroup(RoundedRectangle(width=3.9, height=1.4, corner_radius=.12, color=YELLOW, stroke_width=3, fill_color=PANEL, fill_opacity=1), tx(n_, 32, YELLOW).shift(UP * .3), tx(s, 28).shift(DOWN * .3)).move_to([-4.2 + 4.2 * i, .1, 0])), t=.4)
            self.cue("learn from the places", FadeIn(tx("learn from the places that your own mistakes take you to", 38, GREEN, (0, -1.4))))
        with self.beat(3):
            self.cue("Go to the kitchen", FadeIn(tx("``go to the kitchen''", 32, at=(-3.4, -2.6)), tick((-.9, -2.6))))
            self.cue("And heat up the soup", FadeIn(tx("``and heat up the soup''", 32, at=(2.8, -2.6)), cross((5.6, -2.6))))
