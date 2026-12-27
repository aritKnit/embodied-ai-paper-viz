"""Code as Policies: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/code-as-policies.md
Build:   python tools/build_film.py code-as-policies -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "code-as-policies"
    domain = "embodied-ai"


class S01(F):
    section, heading = 1, "``A bit further to the left''"

    def construct(self):
        with self.beat(0):
            self.show(tx("551 skills", 36, DIM, (-4.6, 2.6)))
            b, q = Circle(.6, color=GREEN, stroke_width=6).move_to([3.4, 1, 0]), Square(.6, stroke_width=0, fill_color=BLUE, fill_opacity=.95).move_to([1.6, 1, 0])
            self.cue("five centimetres", FadeIn(b, q, DoubleArrow([1.9, .2, 0], [2.8, .2, 0], buff=0, color=YELLOW, tip_length=.15), tx("5 cm", 30, YELLOW, (2.35, -.15))))
            L = ["5 cm left", "6 cm left", "7 cm left", "between the two bowls", "in a circle around", "..."]
            for i, (s, ph) in enumerate(zip(L, ("another one for five", "And for six", "And for \"between", "And for \"between", "in a circle around", "in a circle around"))):
                self.cue(ph, FadeIn(tx(s, 32, RED).move_to([-6, 1.8 - .62 * i, 0], aligned_edge=LEFT)), t=.25, lead=.1)
        with self.beat(1):
            self.cue("Words are infinite", FadeIn(tx("words are infinite, a list isn't", 38, RED, (0, -2.6))))
        with self.beat(2):
            self.wipe()
            p, c = code("put(block, pos(bowl) + [-0.05, 0])", size=30, at=(0, 1))
            self.cue("Code.", FadeIn(p, c))
        with self.beat(3):
            self.cue("Let it write", FadeIn(tx("don't let it choose, let it write", 46, YELLOW, (0, -1))))


class S02(F):
    section, heading = 2, "What code can do that a sentence can't"

    def construct(self):
        with self.beat(0):
            self.show(tx("a program can do three things", 38, at=(0, 2.7)))
        with self.beat(1):
            p, c = code("mid = (a + b) / 2", size=24, at=(-2.8, 1.75))
            self.cue("First, arithmetic", FadeIn(p, c))
            self.play(FadeIn(Dot([2, 1.75, 0], color=BLUE, radius=.13), Dot([4.6, 1.75, 0], color=BLUE, radius=.13), Line([2, 1.75, 0], [4.6, 1.75, 0], color=DIM), Dot([3.3, 1.75, 0], color=YELLOW, radius=.13)), run_time=.5)
        with self.beat(2):
            p, c = code("if sees('orange'): go_back()", "while not sees('apple'): drive()", size=24, at=(-2.8, .3))
            self.cue("Second, logic", FadeIn(p, c))
            self.cue("with the camera in it", FadeIn(camera((3, .3), 0, 1.1, YELLOW, 1.8)))
        with self.beat(3):
            p, c = code("stack(a, b)  # calls put()", size=24, at=(-2.8, -1.2))
            self.cue("Third, composition", FadeIn(p, c))
            self.play(FadeIn(box("stack", (2.6, -1.2), 1.5, .7, GREEN, 28), box("put", (5, -1.2), 1.5, .7, GREEN, 28), Arrow([3.4, -1.2, 0], [4.2, -1.2, 0], buff=0, color=DIM)), run_time=.5)
        with self.beat(4):
            self.cue("It's a policy", FadeIn(eq(r"\pi(o)=\texttt{program}(o)", size=54, color=YELLOW, at=(0, -2.6))))
            self.cue("nobody ever said", FadeIn(tx("nobody said that a policy has to be a network", 32, DIM, (0, -3.4))))


class S03(F):
    section, heading = 3, "The prompt: a manual in disguise"

    def construct(self):
        p, c = code("from robot_utils import get_obj_pos, put_first_on_second", "", "# put the blue block on the green bowl", "put_first_on_second('blue block', 'green bowl')", "", "# put the red block next to the cup", "pos = get_obj_pos('cup') + [0.1, 0]", "put_first_on_second('red block', pos)", size=21, at=(-1.2, .5))
        for i in (1, 4):
            c[i].set_opacity(0)
        c[0].set_color(BLUE)
        for i in (2, 5):
            c[i].set_color(GREEN)
        side = lambda s, y, col: tx(s, 32, col, (5.6, y))
        with self.beat(0):
            self.show(p)
            self.cue("As import lines", FadeIn(c[0]), FadeIn(side("imports", c[0].get_y(), BLUE)))
        with self.beat(1):
            self.cue("A comment with", FadeIn(c[2]), FadeIn(side("examples", c[2].get_y(), GREEN)))
            self.cue("the two lines", FadeIn(c[3]))
            self.cue("the new instruction", FadeIn(c[5]), FadeIn(side("new", c[5].get_y(), YELLOW)))
            self.cue("carries on writing", AddTextLetterByLetter(c[6].set_color(YELLOW), time_per_char=.03))
            self.play(AddTextLetterByLetter(c[7].set_color(YELLOW), time_per_char=.03))
        with self.beat(2):
            self.cue("get object position", FadeIn(tx("get\\_obj\\_pos: clear", 34, GREEN, (-3, -2.3))))
            self.cue("f seventeen", FadeIn(tx("f17: not", 34, RED, (3, -2.3))))
        with self.beat(3):
            self.cue("Whoever writes clean", FadeIn(tx("clean code gives a better robot", 40, YELLOW, (0, -3.2))))


class S04(F):
    section, heading = 4, "When a function is missing"

    def construct(self):
        N = {"if": (0, 2.4), "area(blue)": (-3.2, 1), "area(red)": (3.2, 1), "get_bbox": (-4.8, -.9), "w * h": (-1.6, -.9)}
        nd = lambda k, col, w=2.6: VGroup(RoundedRectangle(width=w, height=.75, corner_radius=.12, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=4), Text(k, font=CODE, font_size=22, color=INK)).move_to([*N[k], 0])
        B = {k: nd(k, INK if k == "if" else GREEN) for k in N}
        un = tx("unknown", 34, RED, (0, 1))
        e = lambda a, b: Line(B[a].get_bottom(), B[b].get_top(), color=DIM, stroke_width=4)
        with self.beat(0):
            self.cue("if the area of the", FadeIn(B["if"]))
            r1, r2 = nd("area(blue)", RED), nd("area(red)", RED)
            self.cue("get object bounding", FadeIn(r1, r2, e("if", "area(blue)"), e("if", "area(red)")))
            self.cue("That doesn't exist", FadeIn(un))
        with self.beat(1):
            self.cue("it's taken as a request", FadeIn(tx("not a crash, a request", 34, YELLOW, (4.2, 2.4))))
            self.cue("please write this function", FadeIn(bubble("please write this function", (3.6, -.6), PURPLE, 32, RIGHT)))
        with self.beat(2):
            self.cue("take the bounding box", FadeIn(B["get_bbox"], B["w * h"], e("area(blue)", "get_bbox"), e("area(blue)", "w * h")))
            self.cue("That exists. Done", FadeIn(B["area(blue)"], B["area(red)"]), FadeOut(r1, r2, un))
        with self.beat(3):
            self.cue("First write down what", FadeIn(tx("first write what you need, as if it existed", 38, at=(0, -2.3))))
            self.cue("fill in the gaps", FadeIn(tx("then fill in the gaps, top to bottom", 38, GREEN, (0, -3.1))))


class S05(F):
    section, heading = 5, "Does the tree bring anything?"

    def construct(self):
        with self.beat(0):
            h = HBars([("flat", 81, DIM, "81\\%"), ("as a tree", 95, GREEN, "95\\%")], (0, 1.7), 6, .65, 1, 100, 36)
            self.show(tx("37 robotics tasks", 30, DIM, (0, 2.95)), t=.3)
            self.cue("eighty-one percent", *h.grow(0))
            self.cue("As a tree", *h.grow(1))
        with self.beat(1):
            k = HBars([("best before", 36, DIM, "36\\%"), ("as a tree", 39.8, GREEN, "39.8\\%")], (0, -1.3), 6, .65, 1, 100, 36)
            self.show(tx("a general programming test, 164 tasks, first attempt", 30, DIM, (0, -.1)), t=.3)
            self.cue("thirty-six percent", *k.grow(0))
            self.cue("thirty-nine point eight", *k.grow(1))
        with self.beat(2):
            self.wipe()
            self.cue("fifty-four to fifty-seven", FadeIn(tx("smaller model: 54 $\\to$ 57", 38, RED, (0, 2.5))))
            sq = lambda y, c: VGroup(*[Square(.8, color=c, fill_color=c, fill_opacity=.4) for _ in range(4)]).arrange(RIGHT, buff=.3).move_to([-3, y, 0])
            a, b = sq(1, RED), sq(-.7, GREEN)
            self.cue("eighty percent probability", FadeIn(a, *[tx("0.8", 30).move_to(q) for q in a]))
            self.cue("forty-one percent", FadeIn(eq(r"0.8^4\approx0.41", size=54, color=RED, at=(3.2, 1))))
            self.cue("nearly always right", FadeIn(b, *[tx("0.98", 30).move_to(q) for q in b], eq(r"0.98^4\approx0.92", size=54, color=GREEN, at=(3.2, -.7))))
        with self.beat(3):
            self.cue("Break it down only", FadeIn(tx("break it down only as far as each piece becomes reliable", 38, YELLOW, (0, -2.4))))


class S06(F):
    section, heading = 6, "Foreign code on your robot"

    def construct(self):
        with self.beat(0):
            c, a = box("unread code", (-4, 1.6), 3, 1.1, PURPLE, 36), arm((2, -1.1, -.9), (4, .1), scale=1.2)
            self.cue("write a program", FadeIn(c))
            self.cue("execute it on a machine", FadeIn(a), GrowArrow(Arrow([-2.4, 1.6, 0], [3, 1.6, 0], buff=0, color=RED, stroke_width=6)))
        G1 = Rectangle(width=.25, height=2, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-1.2, 1.6, 0])
        G2 = Rectangle(width=.25, height=2, stroke_width=0, fill_color=GREEN, fill_opacity=.9).move_to([1.6, 1.6, 0])
        with self.beat(1):
            self.cue("The code is checked", FadeIn(G1))
            self.cue("No import", FadeIn(lines("no import", "no double underscores", "no nested exec", size=30, color=YELLOW, at=(-1.2, -.4), left=False)))
        with self.beat(2):
            self.cue("into the table", FadeIn(tx("$z=-0.2$ m", 36, RED, (.2, 2.95))))
            self.cue("in the functions themselves", FadeIn(G2), FadeIn(tx("$z=0.01$ m", 36, GREEN, (3, 2.95))))
            self.cue("Limits for space", FadeIn(lines("limits for space,", "speed, force", size=30, color=GREEN, at=(2, -.3), left=False)), FadeIn(tx("(our advice)", 26, DIM, (2, -1.05))))
        with self.beat(3):
            self.cue("a layer that doesn't", FadeIn(tx("the layer above the motors believes nobody", 40, YELLOW, (0, -2.4))))


class S07(F):
    section, heading = 7, "The policy, looked at soberly"

    def construct(self):
        t = table([["policy", "sample", "$\\log\\pi$", "trainable", "readable"], ["network", ("yes", GREEN), ("yes", GREEN), ("yes", GREEN), ("no", RED)], ["program", ("yes", GREEN), ("unused", DIM), ("no", RED), ("yes", GREEN)]], (0, 1.8), (2.8, 2.2, 2.2, 2.4, 2.4), .9, 38)
        with self.beat(0):
            self.show(t[0], t[1], t[2][0], t[2][1])
            self.cue("nobody uses it", FadeIn(t[2][2]))
        with self.beat(1):
            self.cue("It isn't trained", FadeIn(t[2][3]))
        with self.beat(2):
            self.cue("there's no gradient", FadeIn(tx("no gradient: improve the prompt or the functions", 36, RED, (0, -.1))))
            self.cue("read the error message", FadeIn(tx("later: let the model read the error message", 34, BLUE, (0, -.8))))
        with self.beat(3):
            self.cue("you can read this policy", FadeIn(t[2][4]))
            p, c = code("3  pos = get_obj_pos('bowl')", "4  pos = pos + [0.05, 0]", "5  put(block, pos)", size=24, at=(-.5, -2.5))
            self.cue("Here, it says so", FadeIn(p, c))
            self.cue("Line four", c[1].animate.set_color(RED), FadeIn(Arrow([4.6, c[1].get_y(), 0], [3.1, c[1].get_y(), 0], buff=0, color=YELLOW)))


class S08(F):
    section, heading = 8, "Against the learned ones"

    def construct(self):
        # Table III: CLIPort (30k demonstrations) and the code, in per cent
        with self.beat(0):
            self.show(tx("CLIPort: 30,000 demonstrations", 34, BLUE, (-3.4, 2.7)), tx("code: a prompt", 34, YELLOW, (3.6, 2.7)))
            h = HBars([("CLIPort", 97, BLUE), ("code", 89, YELLOW)], (0, .8), 6, .6, .95, 100, 34)
            self.cue("In geometric tasks", FadeIn(tx("geometric tasks, everything known", 30, DIM, (0, 1.9))))
            self.cue("ninety-seven to", *h.grow(0), *h.grow(1))
        with self.beat(1):
            self.wipe()
            G = [VBars([("", a, BLUE, f"{a}\\%"), ("", b, YELLOW, f"{b}\\%")], (x, .5), 1.2, 3, 1.6, 100, 32) for x, a, b in ((-3, 37, 98), (3, 0, 80))]
            for g in G:
                g.shift(UP * (-1 - g.base.get_y()))
            self.show(tx("CLIPort", 32, BLUE, (-1, 2.9)), tx("code", 32, YELLOW, (1.2, 2.9)), t=.3)
            self.cue("thirty-seven percent", *G[0].grow(0), FadeIn(G[0].base, tx("new colours, long tasks", 32, at=(-3, -1.5))))
            self.cue("ninety-eight", *G[0].grow(1))
            self.cue("CLIPort: zero", *G[1].grow(0), FadeIn(G[1].base, tx("new instructions, too", 32, at=(3, -1.5))))
            self.cue("The code: eighty", *G[1].grow(1))
        with self.beat(2):
            self.cue("just a different string", FadeIn(tx("``purple block'': just another string", 36, GREEN, (0, -2.4))))
        with self.beat(3):
            self.cue("as a finished list", FadeIn(tx("but the positions are given: seeing is done elsewhere", 36, RED, (0, -3.2))))


class S09(F):
    section, heading = 9, "Where it ends"

    def construct(self):
        with self.beat(0):
            self.cue("Build a house", FadeIn(bubble("build a house out of the blocks", (-3, 2.3), BLUE, 34)))
            self.cue("It never says", FadeIn(tx("it never says: I can't", 36, RED, (3.6, 2.3))))
        with self.beat(1):
            for i, w in enumerate(("cloth", "dough", "cables")):
                self.cue(w.capitalize() if i == 0 else w, FadeIn(box(w, (-3 + 3 * i, .9), 2.5, .9, DIM, 34)), t=.35)
        with self.beat(2):
            B = VGroup(*[Rectangle(width=.28, height=.9 + .12 * (i % 3), stroke_width=0, fill_color=[BLUE, GREEN, YELLOW][i % 3], fill_opacity=.85).move_to([-4.3 + .34 * i, -1.2 + .06 * (i % 3), 0]) for i in range(6)])
            self.cue("That's Voyager", FadeIn(B, tx("collect your own functions: Voyager", 32, at=(-3.4, -2.1))))
            Y, X = np.mgrid[0:5, 0:9]
            self.cue("That's VoxPoser", FadeIn(heat(np.exp(-((X - 6) ** 2 + (Y - 1.5) ** 2) / 5), .26, (3.4, -1.2), RED), tx("paint a map: VoxPoser", 32, at=(3.4, -2.1))))
        with self.beat(3):
            self.cue("a policy doesn't have", FadeIn(tx("clear relations: ten lines of code beat 30,000 demonstrations", 38, YELLOW, (0, -3.2))))
