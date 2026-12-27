"""PaLM-E: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/palm-e.md
Build:   python tools/build_film.py palm-e -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "palm-e"
    domain = "embodied-ai"


def cards(rows, y=0.0, h=.9, size=30, gap=.12):
    """The multimodal sentence. rows = (text, colour, width)."""
    g = VGroup(*[VGroup(RoundedRectangle(width=w, height=h, corner_radius=.08, color=c, fill_color=c, fill_opacity=.25, stroke_width=3), tx(s, size)) for s, c, w in rows])
    return g.arrange(RIGHT, buff=gap).move_to([0, y, 0])


def blocks(s=1.0):
    return [Square(.32 * s, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x * s, y * s, 0]) for c, x, y in ((RED, -.6, -.1), (BLUE, .1, -.45), (YELLOW, .6, -.05))]


class S01(F):
    section, heading = 1, "A blind planner"

    def construct(self):
        with self.beat(0):
            b = box("language model", (-4, 1.5), 3.6, 1.3, PURPLE, 36)
            blind = Rectangle(width=3.7, height=.35, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([-4, 2.35, 0])
            self.show(b)
            self.cue("But it was blind", FadeIn(blind))
            self.cue("this skill works", FadeIn(tx("values: works / doesn't work", 32, DIM, (-4, .4))))
        with self.beat(1):
            self.cue("sort the blocks", FadeIn(bubble("sort the blocks into the corners by colour", (1.6, 2.5), BLUE, 32)))
            im = photo((3, .4), 3.6, 2.4, [*blocks(1.7), Square(.55, stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to([1.2, -.2, 0])])
            self.cue("which blocks are lying", FadeIn(im))
        with self.beat(2):
            self.cue("There's a red block", FadeIn(tx("``There's a red block at the top left, and next to it,\\\\slightly behind the yellow one, ...''", 32, YELLOW, (0, -1.7))))
        with self.beat(3):
            self.cue("Let the model look", FadeOut(blind), GrowArrow(Arrow([1.1, .9, 0], [-2.1, 1.4, 0], buff=0, color=GREEN, stroke_width=6)))
            self.cue("how do you get an image", FadeIn(tx("how do you get an image into something that reads words?", 38, YELLOW, (0, -2.9))))


class S02(F):
    section, heading = 2, "What a word is, for a model"

    def construct(self):
        rng = np.random.default_rng(3)
        V = lambda at, c: heat(rng.random((1, 14)), .3, at, c)
        with self.beat(0):
            w = box("apple", (-4.6, 2.2), 2, .8, BLUE, 34)
            v = V((2.4, 2.2), BLUE)
            self.show(w)
            self.cue("It looks up a vector", GrowArrow(Arrow([-3.5, 2.2, 0], [0, 2.2, 0], buff=0, color=DIM)), FadeIn(v), FadeIn(tx("table", 28, DIM, (-1.7, 2.5))))
            self.cue("A few thousand", FadeIn(tx("a few thousand numbers", 28, DIM, (2.4, 1.75))))
        with self.beat(1):
            self.cue("doesn't know where", FadeIn(tx("the transformer only sees vectors", 34, YELLOW, (0, 1.05))))
        with self.beat(2):
            im = photo((-5.4, -.4), 2, 1.5, blocks(.9))
            n, m = box("vision\\\\network", (-2.9, -.4), 1.9, 1.1, GREEN, 28), box("$\\psi$", (-.7, -.4), .9, 1.1, YELLOW, 40)
            self.cue("So take an image", FadeIn(im))
            self.cue("Send it through", FadeIn(n, arrow(im, n)))
            self.cue("So a matrix that", FadeIn(m, arrow(n, m)))
            self.cue("they look like words", FadeIn(V((2.4, -.1), GREEN), V((2.4, -.45), GREEN), V((2.4, -.8), GREEN), Arrow([-.2, -.4, 0], [.2, -.4, 0], buff=0, color=DIM)))
        with self.beat(3):
            C = cards([("What", BLUE, 1), ("happened", BLUE, 1.7), ("between", BLUE, 1.5), ("image $\\times$ 256", GREEN, 2.6), ("and", BLUE, .9), ("image $\\times$ 256", GREEN, 2.6), ("?", BLUE, .6)], -2.2)
            self.cue("What's happened between", LaggedStart(*[FadeIn(c) for c in C], lag_ratio=.35), t=3)
            self.cue("a multimodal sentence", FadeIn(tx("a multimodal sentence", 34, YELLOW, (0, -3.1))))


class S03(F):
    section, heading = 3, "Anything can be a word"

    def construct(self):
        with self.beat(0):
            self.cue("a list of joint angles", FadeIn(arm((2, -1.1, -.9), (-5, .9), scale=.8), tx("joint angles", 30, at=(-3, 1.4))))
            self.cue("Another word", GrowArrow(Arrow([-1.7, 1.4, 0], [-.2, 1.4, 0], buff=0, color=DIM)), FadeIn(cards([("state", YELLOW, 1.4)]).move_to([.8, 1.4, 0]), tx("one more word", 32, YELLOW, (3.6, 1.4))))
        X = [-4.4, 0, 4.4]
        with self.beat(1):
            self.wipe()
            A = photo((X[0], 1), 3, 2.1, blocks(1.3))
            self.cue("A large, pretrained", FadeIn(A, grid(6, 9, .33, (X[0], 1), YELLOW), tx("large, pretrained", 30, at=(X[0], -.5))))
            self.cue("A smaller one", FadeIn(photo((X[1], 1), 3, 2.1, blocks(1.3)), grid(6, 9, .33, (X[1], 1), YELLOW), tx("smaller, from scratch", 30, at=(X[1], -.5))))
            self.cue("divides the scene into objects by", FadeIn(photo((X[2], 1), 3, 2.1, blocks(1.3)), *[Square(.62, color=INK, stroke_width=4).move_to([X[2] + x * 1.3, 1 + y * 1.3, 0]) for x, y in ((-.6, -.1), (.1, -.45), (.6, -.05))], tx("objects, by itself", 30, at=(X[2], -.5))))
        with self.beat(2):
            self.cue("the last one wins", FadeIn(tx("3 words", 42, GREEN, (X[2], -1.3))))
            self.cue("Not two hundred", FadeIn(tx("256 tiles", 42, RED, (X[0], -1.3)), tx("tiles", 42, RED, (X[1], -1.3))))
        with self.beat(3):
            self.cue("How you cut up", FadeIn(tx("how you cut up the world decides what's easy to think about", 38, YELLOW, (0, -2.7))))


class S04(F):
    section, heading = 4, "One loss for everything"

    def construct(self):
        with self.beat(0):
            C = cards([("image", DIM, 1.5), ("state", DIM, 1.4), ("How do I ...?", DIM, 2.4), ("push", GREEN, 1.2), ("the", GREEN, .9), ("yellow", GREEN, 1.5), ("block", GREEN, 1.3)], 2.2)
            self.show(*C[:3])
            self.cue("It has to continue", LaggedStart(*[FadeIn(c) for c in C[3:]], lag_ratio=.4), t=1.4)
            self.cue("Cross-entropy", FadeIn(eq(r"-\log p_\theta(w_i\mid x_{<i})", size=42, color=GREEN, at=(3.6, 1.2))))
            self.cue("For the images, no", FadeIn(tx("no loss: read, don't predict", 30, DIM, (-3.2, 1.2))))
        with self.beat(1):
            a, b, w = box("PaLM-E\\\\1 Hz", (-4, -.9), 2.8, 1.3, PURPLE, 34), box("small policy\\\\5 Hz", (.2, -.9), 2.8, 1.3, GREEN, 34), box("the table", (4.2, -.9), 2.4, 1.3, BLUE, 34)
            self.cue("the answer is a plan", FadeIn(a))
            self.cue("A low-level policy", FadeIn(b, w, arrow(a, b), arrow(b, w), tx("a sentence", 26, DIM, (-1.9, -.45))))
            self.cue("looks at the new picture", FadeIn(poly([[4.2, -1.6], [4.2, -2.3], [-4, -2.3]], YELLOW, 5), Arrow([-4, -2.3, 0], [-4, -1.55, 0], buff=0, color=YELLOW), tx("the new picture", 30, YELLOW, (.2, -2.65))))
        with self.beat(2):
            self.cue("two-storeyed", FadeIn(tx("two storeys: $\\log p$ for each word, below it a trained hand", 32, at=(0, .25))))
        with self.beat(3):
            self.cue("The value function has gone", FadeIn(tx("no value function: more elegant, less certain", 36, RED, (0, -3.3))))


class S05(F):
    section, heading = 5, "The menu"

    def construct(self):
        c = np.array([-3.8, .6, 0])
        with self.beat(0):
            s = TAU * .089
            self.show(Sector(radius=1.9, angle=TAU - s, start_angle=PI / 2 + s, color=BLUE, fill_opacity=.6, arc_center=c), t=.4)
            self.cue("Images with captions", FadeIn(tx("captions, questions, texts", 34, BLUE, (-3.8, -1.7))))
            self.cue("eight point nine", FadeIn(Sector(radius=2.1, angle=s, start_angle=PI / 2, color=YELLOW, fill_opacity=1, arc_center=c), tx("robots: 8.9\\%", 36, YELLOW, (-3.8, 3))))
        with self.beat(1):
            self.cue("two point four", FadeIn(tx("$\\pi_{0.5}$: 2.4\\%", 32, DIM, (3.4, 2.7))))
            self.cue("what a robot does", FadeIn(tx("robot data: what a robot does", 32, YELLOW, (3.4, 2))))
            self.cue("what the world is", FadeIn(tx("the rest: what the world is", 32, BLUE, (3.4, 1.4))))
        with self.beat(2):
            h = HBars([("robot data only", 30.6, RED, "30.6"), ("with the web", 74.1, GREEN, "74.1")], (2.9, -.2), 3.4, .5, .8, 100, 30)
            self.cue("three hundred and twenty", FadeIn(tx("320 examples per task", 26, DIM, (3.4, .82))))
            self.cue("makes a mess", *h.grow(0))
            self.cue("If images and questions", *h.grow(1))
        with self.beat(3):
            k = HBars([("SayCan, perfect values", 38.7, DIM, "38.7"), ("PaLM-E", 82.5, GREEN, "82.5")], (1.3, -2.7), 5, .5, .8, 100, 32)
            self.cue("thirty-nine percent", *k.grow(0))
            self.cue("eighty-three", *k.grow(1))


class S06(F):
    section, heading = 6, "The larger, the less it forgets"

    def construct(self):
        with self.beat(0):
            self.show(tx("learn something new", 38, GREEN, (-3.2, 2.4)), tx("lose the old", 38, RED, (3.2, 2.4)))
            self.cue("catastrophic forgetting", FadeIn(tx("catastrophic forgetting", 42, RED, (0, 1.5))))
        with self.beat(1):
            h = HBars([("12 billion", 87.3, RED, "87.3\\% lost"), ("562 billion", 3.9, GREEN, "3.9\\% lost")], (-.2, -.2), 5.6, .7, 1.2, 100, 36)
            self.cue("The small model", *h.grow(0))
            self.cue("The large one", *h.grow(1))
        with self.beat(2):
            self.cue("Only the size", FadeIn(tx("the same training, the same data", 34, DIM, (0, -2))))
        with self.beat(3):
            self.wipe()
            R1, R2 = Rectangle(width=2.6, height=2.6, color=RED, stroke_width=4).move_to([-4.6, 0, 0]), Rectangle(width=7, height=4.4, color=GREEN, stroke_width=4).move_to([2.6, .1, 0])
            rng = np.random.default_rng(4)
            F1 = VGroup(*[Rectangle(width=.55, height=.55, color=DIM, fill_color=PANEL, fill_opacity=1).move_to([-5.4 + .8 * (i % 3), .8 - .8 * (i // 3), 0]) for i in range(9)])
            F2 = VGroup(*[Rectangle(width=.55, height=.55, color=DIM, fill_color=PANEL, fill_opacity=1).move_to([-.2 + .8 * (i % 3), 1.7 - .8 * (i // 3), 0]) for i in range(9)])
            self.show(R1, R2, F1, F2, tx("an intuition, not a proof", 28, DIM, (0, -3.2)), t=.5)
            n1, n2 = [Square(.8, stroke_width=0, fill_color=YELLOW, fill_opacity=.95) for _ in range(2)]
            self.cue("The new things only", FadeIn(n2.move_to([4.4, -.9, 0])))
            self.cue("Whatever you move", FadeIn(n1.move_to([-4.6, 0, 0])), *[f.animate.rotate(rng.uniform(-1, 1)).shift([rng.uniform(-.25, .25), rng.uniform(-.25, .25), 0]) for f in F1])


class S07(F):
    section, heading = 7, "Or simply freeze it"

    def construct(self):
        with self.beat(0):
            L = box("language model", (2.6, 1), 4.6, 2, DIM, 40)
            K = VGroup(RoundedRectangle(width=.6, height=.48, corner_radius=.06, stroke_width=0, fill_color=YELLOW, fill_opacity=1), Arc(.2, 0, PI, color=YELLOW, stroke_width=7).shift(UP * .24)).move_to([4.5, 1.7, 0])
            e, m = box("eye", (-5, 1), 1.7, 1.1, GREEN, 36), box("$\\psi$", (-1.9, 1), 1.1, 1.1, GREEN, 40)
            self.show(L)
            self.cue("Don't touch", FadeIn(K))
            self.cue("Only train the eye", FadeIn(e, m, arrow(e, m), arrow(m, L)))
            self.play(GrowArrow(Arrow([.1, -.5, 0], [-5, -.5, 0], buff=0, color=RED, stroke_width=5)), FadeIn(tx("the gradient only changes these two", 30, RED, (-2.6, -.9))), run_time=.7)
        with self.beat(1):
            self.cue("questions about images", FadeIn(tx("12 billion, frozen: 70.3 on questions about images", 34, GREEN, (0, -1.8))))
        with self.beat(2):
            self.cue("it's sometimes not enough", FadeIn(tx("for robot tasks: sometimes not enough", 34, YELLOW, (0, -2.4))))
        with self.beat(3):
            self.cue("this is the first thing", FadeIn(tx("try this first: cheap, and it can't break anything", 36, at=(0, -3.2))))


class S08(F):
    section, heading = 8, "On the robot"

    def construct(self):
        with self.beat(0):
            self.show(bubble("bring me the bag of rice crisps from the drawer", (-1.6, 2.5), BLUE, 32))
            N = ["1. go to the drawers", "2. open the drawer", "3. take the bag", "3. take the bag, again"]
            B = [box(n, (-3.6, 1.2 - .85 * i), 5, .7, INK if i < 3 else YELLOW, 32) for i, n in enumerate(N)]
            self.cue("writes the steps", LaggedStart(*[FadeIn(b) for b in B[:3]], lag_ratio=.5), t=1.6)
            self.cue("R T one", FadeIn(tx("carried out by RT-1", 32, GREEN, (3.4, 1.2))))
            self.cue("A person takes", FadeIn(person((3, -.9), 1, RED), tx("the person puts it back", 32, RED, (3.4, -2.1))))
            self.cue("takes it into account", FadeIn(B[3]))
            self.cue("without anybody having", FadeIn(tx("no success detector: it's in the image", 36, YELLOW, (0, -2.9))))
        with self.beat(1):
            self.wipe()
            self.show(bubble("push everything that's red to the cup", (0, 2.4), BLUE, 34), cup((3.4, .6), 1.6), *[Square(.5, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([x, y, 0]) for x, y in ((-3, .9), (-1.4, .2))])
            t = VGroup(Ellipse(width=1, height=.6, stroke_width=0, fill_color=GREEN, fill_opacity=.9), Circle(.16, stroke_width=0, fill_color=GREEN, fill_opacity=.9).shift(RIGHT * .6), *[Circle(.1, stroke_width=0, fill_color=GREEN, fill_opacity=.9).shift([x, -.3, 0]) for x in (-.3, .3)]).move_to([-4.6, -.7, 0])
            self.cue("A toy turtle", FadeIn(t, tx("not in the training", 30, GREEN, (-4.4, -1.4))))
        with self.beat(2):
            self.cue("these are demonstrations", FadeIn(tx("mostly demonstrations", 36, RED, (0, -2))))
            self.cue("in two of three", FadeIn(tx("with numbers: larger is better in 2 of 3 tasks", 34, YELLOW, (0, -2.8))))


class S09(F):
    section, heading = 9, "The bridge"

    def construct(self):
        with self.beat(0):
            for i, (w, c, ph) in enumerate((("sees", GREEN, "can see"), ("talks", GREEN, "talk and"), ("plans", GREEN, "plan. But"), ("moves", RED, "it can't move"))):
                self.cue(ph, FadeIn(box(w, (-4.5 + 3 * i, 2.2), 2.5, .9, c, 36)), t=.35)
        C = cards([("text", BLUE, 1.6), ("image", GREEN, 1.6), ("image", GREEN, 1.6), ("sensor", YELLOW, 1.6), ("text", BLUE, 1.6)], .3)
        with self.beat(1):
            self.show(C, t=.4)
            o = cards([("1 128 91 241 \\dots", RED, 3.2)], .3).next_to(C, RIGHT, buff=.12)
            self.cue("Not at the entrance", FadeIn(o), VGroup(C, o).animate.move_to([0, .3, 0]))
            self.cue("R T two", FadeIn(tx("RT-2: movements as words", 38, RED, (0, -.9))))
        with self.beat(2):
            self.cue("the row of cards", FadeIn(tx("the row of cards: the plan of nearly every multimodal model", 38, YELLOW, (0, -2.4))))
