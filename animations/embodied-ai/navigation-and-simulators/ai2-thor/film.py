"""AI2-THOR: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/navigation-and-simulators/ai2-thor.md
Build:   python tools/build_film.py ai2-thor -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "ai2-thor"
    domain = "embodied-ai"


def fridge(at, s=1.0, opened=False):
    g = VGroup(RoundedRectangle(width=1.7, height=3, corner_radius=.08, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1))
    if opened:
        g.add(*[Line([-.75, y, 0], [.75, y, 0], color=DIM, stroke_width=3) for y in (.6, -.3)], bottle((-.4, .9), .6), cup((.35, .8), .5), Circle(.18, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([.1, -.05, 0]))
        g.add(Polygon([.85, 1.5, 0], [1.6, 1.8, 0], [1.6, -1.2, 0], [.85, -1.5, 0], color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1))
    else:
        g.add(Line([-.85, .5, 0], [.85, .5, 0], color=INK, stroke_width=3), Line([-.6, .2, 0], [-.6, -.7, 0], color=YELLOW, stroke_width=7))
    return g.scale(s).move_to([*at, 0])


def house(rng, at, w=1.1, h=.8, c=DIM):
    """A random little floor plan."""
    x, y = rng.uniform(.35, .65) * w - w / 2, rng.uniform(.35, .65) * h - h / 2
    g = VGroup(Rectangle(width=w, height=h, color=c, stroke_width=2.5), Line([x, -h / 2, 0], [x, h / 2, 0], color=c, stroke_width=2), Line([x, y, 0], [w / 2, y, 0], color=c, stroke_width=2))
    for _ in range(3):
        g.add(Square(.09, stroke_width=0, fill_color=[BLUE, YELLOW, GREEN][rng.integers(3)], fill_opacity=.9).move_to([rng.uniform(-w / 2 + .1, w / 2 - .1), rng.uniform(-h / 2 + .1, h / 2 - .1), 0]))
    return g.move_to([*at, 0])


class S01(F):
    section, heading = 1, "The photograph that you can't open"

    def construct(self):
        fr = Rectangle(width=3.4, height=3.8, color=INK, stroke_width=4).move_to([-3.6, .7, 0])
        f = fridge((-3.6, .7))
        with self.beat(0):
            self.show(fr, f)
            bb = Rectangle(width=2, height=3.3, color=GREEN, stroke_width=4).move_to([-3.6, .7, 0])
            self.cue("says: fridge", FadeIn(bb, tx("fridge 0.97", 32, GREEN, (-3.6, 2.9))))
        with self.beat(1):
            self.cue("what's inside", FadeIn(tx("what's inside?", 42, YELLOW, (2.6, 2.2))))
            self.cue("walk over and open it", FadeIn(person((-.2, .1), 1.1)))
            h = Dot([-1.2, .6, 0], .14, color=YELLOW)
            self.play(FadeIn(h), run_time=.2)
            self.play(h.animate.move_to([-3.2, .5, 0]), run_time=.5)
            self.play(h.animate.move_to([-2.6, -1.6, 0]), run_time=.5)
        with self.beat(2):
            self.cue("Nothing you do", FadeOut(h), FadeIn(tx("nothing you do changes anything", 34, RED, (3.4, -.15))))
        with self.beat(3):
            for i, (s, ph) in enumerate((("where's the cup?", "Where's the cup"), ("is the stove hot?", "Is the stove"), ("is this drawer empty?", "Is this drawer"))):
                self.cue(ph, FadeIn(tx(s, 32, BLUE, (3.4, 1.5 - .5 * i))), t=.4)
            self.cue("by acting", FadeOut(f, fr, bb), FadeIn(fridge((-3.6, .7), 1, True)))
            self.cue("We need a house", FadeIn(tx("not a larger pile of photos: a house", 40, YELLOW, (0, -2.4))))


class S02(F):
    section, heading = 2, "What a simulator really is"

    def construct(self):
        with self.beat(0):
            self.show(tx("what does a learning agent need from a world?", 38, YELLOW, (0, 2.7)))
        with self.beat(1):
            for i, (s, ph) in enumerate((("reset()", "First, reset"), ("step(action)", "Second, step"), ("reward", "Third, somebody"))):
                self.cue(ph, FadeIn(box(s, (-4.2 + 4.2 * i, 1.7), 3.6, .9, (BLUE, GREEN, YELLOW)[i], 36)))
        with self.beat(2):
            self.cue("the transition function", FadeIn(eq(r"s_{t+1}=T(s_t,a_t),\qquad o_t=\mathrm{render}(s_t),\qquad \pi(a_t\mid o_{1:t})", size=42, at=(0, .6))))
        with self.beat(3):
            w = Line([0, -.1, 0], [0, -3.4, 0], color=DIM, stroke_width=10)
            t = VGroup(*[tx(s, 26).move_to([-6, -.7 - .5 * i, 0], aligned_edge=LEFT) for i, s in enumerate(("cup: (1.2, 0.8, 3.1)", "fridge: open", "mug: 60\\% full", "drawer 4: empty", "..."))])
            self.cue("The programme knows everything", FadeIn(w, t, tx("the simulator", 30, BLUE, (-3.8, -.2))))
            self.cue("The agent only gets", FadeIn(photo((3.4, -1.7), 2.6, 1.7, [cup((.4, -.2), .8)]), tx("the agent: one picture", 30, GREEN, (3.4, -.45))))
            self.cue("a partially observable", GrowArrow(Arrow([-1.2, -1.4, 0], [1.6, -1.4, 0], buff=0, color=GREEN)), GrowArrow(Arrow([1.6, -2.1, 0], [-1.2, -2.1, 0], buff=0, color=YELLOW)), FadeIn(tx("$o$", 32, GREEN, (.6, -1.1)), tx("$a$", 32, YELLOW, (.6, -2.45))))


class S03(F):
    section, heading = 3, "How big is an action?"

    def construct(self):
        with self.beat(0):
            self.show(tx("what should an action be?", 40, YELLOW, (0, 2.7)))
        X = (-4.4, 0, 4.4)
        with self.beat(1):
            self.cue("Seven joint angles", FadeIn(arm(at=(X[1] - .6, -.4), scale=.85), cup((X[1] + .9, -.05), .7), tx("joints", 32, at=(X[1], -1))))
            self.cue("several hundred decisions", FadeIn(tx("tens to hundreds of decisions", 26, DIM, (X[1], -1.5))))
        with self.beat(2):
            self.cue("Pick up", FadeIn(box("Pickup", (X[0], 1), 2.4, .9, GREEN, 36), tx("a button", 32, at=(X[0], -1))))
            self.cue("One decision", FadeIn(tx("1 decision", 26, DIM, (X[0], -1.5))))
            c = cup((X[0] + 1, -.2), .8)
            self.play(FadeIn(c), run_time=.2)
            self.cue("The cup jumps", c.animate.move_to([X[0], 2.05, 0]), t=.4)
        with self.beat(3):
            self.cue("plain forces", FadeIn(cup((X[2], .5), 1.2), Arrow([X[2] - 1.5, .5, 0], [X[2] - .6, .5, 0], buff=0, color=RED), Arrow([X[2] + 1.6, .5, 0], [X[2] + .8, .5, 0], buff=0, color=RED), tx("newtons", 32, at=(X[2], -1)), tx("the most decisions", 26, DIM, (X[2], -1.5))))
        with self.beat(4):
            self.cue("which question you can ask", FadeIn(tx("the level of abstraction decides which question you can ask", 36, YELLOW, (0, -2.6))))


class S04(F):
    section, heading = 4, "Things with a memory"

    def construct(self):
        with self.beat(0):
            self.show(tx("things have a state, and states affect each other", 36, YELLOW, (0, 2.7)))
        m = cup((-5, 1.4), 1.3, INK)
        with self.beat(1):
            self.show(m, tx("empty", 28, DIM, (-5, .6)))
            mc = VGroup(Rectangle(width=1.7, height=1.9, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1), Rectangle(width=1, height=.8, stroke_width=0, fill_color=BG, fill_opacity=1).shift(DOWN * .35), Dot([.5, .65, 0], .09, color=RED)).move_to([-1.6, 1.4, 0])
            self.cue("under the coffee machine", FadeIn(mc), GrowArrow(Arrow([-4.2, 1.4, 0], [-2.6, 1.4, 0], buff=0, color=DIM)))
            self.cue("switch the machine on", mc[2].animate.set_color(GREEN))
            self.cue("Now it's full", GrowArrow(Arrow([-.6, 1.4, 0], [1, 1.4, 0], buff=0, color=DIM)), FadeIn(cup((1.9, 1.4), 1.3, INK), Ellipse(width=.62, height=.16, stroke_width=0, fill_color="#7c4a21", fill_opacity=1).move_to([1.83, 1.85, 0]), tx("full", 28, GREEN, (1.9, .6))))
        with self.beat(2):
            L = "open, cook, break, slice, switch on, fill, use up, get dirty"
            self.cue("Open, cook", FadeIn(tx(L, 32, BLUE, (0, -.2))))
            t = table([("", "slice", "break", "switch on"), ("apple", ("yes", GREEN), "no", "no"), ("television", "no", ("yes", GREEN), ("yes", GREEN)), ("sofa", "no", "no", "no")], (-3, -1.9), (2, 1.5, 1.5, 1.8), .55, 28)
            self.cue("An apple can be sliced", FadeIn(t))
        with self.beat(3):
            a = Circle(.5, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([2.4, -1.6, 0])
            self.cue("unslice an apple", FadeIn(a), t=.4)
            self.play(FadeOut(a), FadeIn(*[Sector(radius=.5, angle=PI / 3, start_angle=k * PI / 3 + .1, stroke_width=0, fill_color=RED, fill_opacity=1).shift([5 + .12 * np.cos(k * PI / 3 + .6), -1.6 + .12 * np.sin(k * PI / 3 + .6), 0]) for k in range(6)]), GrowArrow(Arrow([3, -1.6, 0], [4.2, -1.6, 0], buff=0, color=INK)), run_time=.6)
            self.show(eq(r"\text{sliced}:0\to1\ \text{only}", size=36, color=RED, at=(3.7, -2.6)), t=.4)
            self.cue("the task has become impossible", FadeIn(tx("some mistakes can't be undone", 32, RED, (0, -3.4))))


class S05(F):
    section, heading = 5, "How many houses are enough?"

    def construct(self):
        rng = np.random.default_rng(12)
        with self.beat(0):
            G = VGroup(*[Square(.2, color=BLUE, stroke_width=1.5, fill_color=BLUE, fill_opacity=.4) for _ in range(120)]).arrange_in_grid(6, 20, buff=.07).move_to([-3.2, 1.7, 0])
            self.cue("a hundred and twenty rooms", FadeIn(G, tx("120 rooms, by hand", 30, BLUE, (-3.2, .6))))
            self.cue("by heart", FadeIn(tx("learned by heart", 34, RED, (2.6, 1.7))))
        with self.beat(1):
            self.cue("roll dice for the houses", FadeIn(tx("roll dice for the houses", 34, YELLOW, (2.6, 1))))
        with self.beat(2):
            H = VGroup(*[house(rng, (-5.6 + 1.25 * (i % 8), -.4 - .98 * (i // 8))) for i in range(24)])
            self.cue("a programme that builds", FadeIn(H[0]))
            self.cue("Draw a floor plan", LaggedStart(*[FadeIn(h) for h in H[1:]], lag_ratio=.12), t=2.6)
            self.cue("Ten thousand houses", FadeIn(tx("10,000 generated houses", 32, YELLOW, (-1.2, -3.2))))
        with self.beat(3):
            T_ = VGroup(*[house(rng, (4.9 + 1.25 * (i % 2), .3 - .0 - .62 * (i // 2)), .95, .52, GREEN) for i in range(10)]).shift(DOWN * .5)
            self.cue("ten houses built by", FadeIn(T_, Rectangle(width=2.6, height=3.4, color=GREEN, stroke_width=5).move_to([5.5, -1.42, 0])))
            self.cue("That's the exam", FadeIn(tx("test only", 32, GREEN, (5.5, -3.45))))


class S06(F):
    section, heading = 6, "The speed that counts"

    def construct(self):
        with self.beat(0):
            self.show(tx("everybody advertises with frames per second", 36, DIM, (0, 2.7)))
        def row(y, r):
            g, x = VGroup(), -5
            for w, c, s in ((r, BLUE, "rendering"), (3.5, PURPLE, "network"), (3.5, YELLOW, "loading")):
                b = Rectangle(width=w, height=.65, color=BG, stroke_width=2, fill_color=c, fill_opacity=.85).move_to([x, y, 0], aligned_edge=LEFT)
                g.add(b)
                if w > 1.5:
                    g.add(tx(s, 28, BG).move_to(b))
                x += w
            return g
        with self.beat(1):
            self.cue("Suppose a simulator", FadeIn(row(1.7, 3)))
            self.cue("brings nothing", FadeIn(row(.8, .12), tx("rendering 25 times as fast", 28, BLUE, (4.4, .8)), eq(r"\frac{1}{(1-f)+f/k}\ \to\ \frac{1}{1-f},\quad f=0.3:\ \text{at most }1.43", size=38, at=(0, -.3))))
        with self.beat(2):
            h = HBars([("AI2-THOR", 167.7, YELLOW, "168 images/s"), ("Habitat", 230.5, BLUE, "231 images/s")], (0, -1.9), 5, .5, .75, 230.5, 32)
            self.cue("about a hundred and seventy", *h.grow(0))
            self.cue("two hundred and thirty", *h.grow(1))
        with self.beat(3):
            self.cue("Amdahl's law", FadeIn(tx("Amdahl's law: always ask, measured doing what?", 36, GREEN, (0, -3.2))))


class S07(F):
    section, heading = 7, "The knowledge that you mustn't have"

    def construct(self):
        m = VGroup(Rectangle(width=4, height=2.3, color=BLUE, stroke_width=4, fill_color=PANEL, fill_opacity=1), *[tx(s, 28).shift(UP * (.65 - .62 * i)) for i, s in enumerate(("every position", "what's visible", "the shortest path"))]).move_to([-4.2, 1.2, 0])
        with self.beat(0):
            self.cue("called metadata", FadeIn(m, tx("metadata", 34, BLUE, (-4.2, 2.75))))
        with self.beat(1):
            for i, (s, ph) in enumerate((("reward", "For the reward"), ("expert", "For an expert"), ("check", "For checking"))):
                y = 2.3 - .8 * i
                self.cue(ph, FadeIn(box(s, (3, y), 2.6, .65, GREEN, 32), tick((4.9, y))), GrowArrow(Arrow([-2.1, 1.2, 0], [1.65, y, 0], buff=0, color=GREEN, stroke_width=5)))
        with self.beat(2):
            self.cue("poison in the wrong place", FadeIn(box("policy input", (3, -.8), 2.6, .75, RED, 32)), GrowArrow(Arrow([-2.1, .4, 0], [.6, -.45, 0], buff=0, color=RED)))
            self.cue("it's helpless", FadeIn(Line([.9, .1, 0], [.9, -1.3, 0], color=RED, stroke_width=14)), Create(cross((5, -.8), RED, 1.2)))
        with self.beat(3):
            self.cue("privileged information", FadeIn(tx("privileged information: the teacher sees the ground, the student doesn't", 32, at=(0, -2.1))))
            self.cue("Never into the eye", FadeIn(tx("into the grade, never into the eye", 40, YELLOW, (0, -3))))


class S08(F):
    section, heading = 8, "A first policy"

    def construct(self):
        with self.beat(0):
            self.show(tx("task: find the apple", 34, YELLOW, (-3.8, 2.75)))
            self.cue("a quarter of a metre", FadeIn(tx("forward 0.25 m, turn $30^\\circ$, look up, look down, done", 30, DIM, (2.4, 2.75))))
        with self.beat(1):
            bs, ar = flow(["image, ``apple''", "encoder", "memory", "softmax"], 1.6, 2.5, .85, .6, [BLUE, PURPLE, PURPLE, YELLOW], 30)
            self.cue("The policy gets the picture", FadeIn(bs[0], bs[1], bs[3], ar[0], ar[2]))
            g = VGroup(*[Rectangle(width=.3, height=h, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([3.95 + .4 * i, .1, 0], aligned_edge=DOWN) for i, h in enumerate((.9, .3, .5, .15, .1))])
            self.cue("one probability for each", FadeIn(g))
        with self.beat(2):
            self.cue("how much shorter", FadeIn(eq(r"r_t=(d_{t-1}-d_t)-0.01+10\cdot\mathbf 1[\text{success}]", size=40, at=(-2.6, .3))))
        with self.beat(3):
            fp = VGroup(Rectangle(width=6, height=2.4, color=DIM, stroke_width=4), Line([-1, 1.2, 0], [-1, .2, 0], color=DIM, stroke_width=4), Line([-1, -.6, 0], [-1, -1.2, 0], color=DIM, stroke_width=4), Line([1.2, 1.2, 0], [1.2, -.4, 0], color=DIM, stroke_width=4)).move_to([-2.8, -2, 0])
            self.show(fp, Circle(.12, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-.4, -1.2, 0]), t=.4)
            p = curve([(-5.4, -1.3), (-4.8, -2.3), (-3.6, -2.05), (-2.6, -1.4), (-2, -2.5), (-1.4, -2.9), (-.8, -2.3), (-.45, -1.4)], YELLOW, 5)
            self.cue("why does it need a memory", FadeIn(bs[2], ar[1]), Create(p), t=2.2)
            self.cue("the standard for the entire", FadeIn(lines("picture, memory,", "five actions:", "the standard here", size=32, color=GREEN, at=(4, -2), left=False)))


class S09(F):
    section, heading = 9, "What's left out"

    def construct(self):
        with self.beat(0):
            self.cue("bridge the gap", FadeIn(tx("still a gap to a real camera", 34, RED, (0, 2.7))))
            self.cue("nothing about fingers", FadeIn(tx("``pick up'' has learned nothing about fingers", 34, RED, (0, 2.1))))
        with self.beat(1):
            self.cue("More than a hundred and fifty", FadeIn(tx("more than 150 papers, ALFRED, generated worlds", 34, GREEN, (0, 1.2))))
        with self.beat(2):
            a, b = box("where do people keep cups?", (-3.5, -.3), 5.6, .9, YELLOW, 32), box("how do I grasp a cup?", (-3.5, -1.6), 5.6, .9, YELLOW, 32)
            self.cue("write down your question", FadeIn(a, b))
            self.cue("whether you need fingers", FadeIn(gripper((3.2, -1.6), .8)), GrowArrow(Arrow([-.6, -1.6, 0], [2.4, -1.6, 0], buff=0, color=DIM)))
            self.cue("only a button", FadeIn(box("Pickup", (3.2, -.3), 1.9, .8, GREEN, 32)), GrowArrow(Arrow([-.6, -.3, 0], [2.1, -.3, 0], buff=0, color=DIM)))
            self.play(FadeIn(tx("next: a building made of photos", 32, BLUE, (0, -2.9))), run_time=.5)
