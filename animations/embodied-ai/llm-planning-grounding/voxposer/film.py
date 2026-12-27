"""VoxPoser: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/llm-planning-grounding/voxposer.md
Build:   python tools/build_film.py voxposer -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "voxposer"
    domain = "embodied-ai"


def vase(at, s=1.0, c=PURPLE):
    p = VMobject(color=c, fill_color=c, fill_opacity=.85, stroke_width=2).set_points_smoothly([[-.12, .5, 0], [-.1, .3, 0], [-.3, -.05, 0], [-.16, -.45, 0], [.16, -.45, 0], [.3, -.05, 0], [.1, .3, 0], [.12, .5, 0]])
    return p.scale(s).move_to([*at, 0])


def drawer(at, s=1.0):
    g = VGroup(Rectangle(width=1.5, height=2.2, color=DIM, fill_color=PANEL, fill_opacity=1, stroke_width=4))
    for i in range(3):
        g.add(Rectangle(width=1.3, height=.6, color=DIM, stroke_width=3).move_to([0, .68 - .68 * i, 0]), Line([-.2, .68 - .68 * i, 0], [.2, .68 - .68 * i, 0], color=GREEN if i == 0 else DIM, stroke_width=9))
    return g.scale(s, about_point=ORIGIN).shift([*at, 0])


GOAL, AVOID = np.array([7.6, 2.2]), np.array([4.4, 2.6])


def cost(x, y, avoid=AVOID, k=5.2):
    """Our toy map: distance to the goal plus a bell-shaped hill at the vase."""
    return np.hypot(x - GOAL[0], y - GOAL[1]) + k * np.exp(-((x - avoid[0]) ** 2 + (y - avoid[1]) ** 2) / 1.6)


def descend(p, avoid=AVOID, k=5.2, step=.12, n=120):
    """Greedy path: always to the best neighbour."""
    out = [np.array(p, float)]
    A = np.linspace(0, TAU, 32, endpoint=False)
    for _ in range(n):
        c = [out[-1] + step * np.array([np.cos(a), np.sin(a)]) for a in A]
        q = min(c, key=lambda v: cost(*v, avoid, k))
        if cost(*q, avoid, k) >= cost(*out[-1], avoid, k):
            break
        out.append(q)
    return np.array(out)


class S01(F):
    section, heading = 1, "``Open the drawer, but watch the vase''"

    def construct(self):
        d, v = drawer((-4.2, .9), 1.3), vase((-2, .4), 1.3)
        with self.beat(0):
            self.show(d, t=.4)
            self.cue("In front of it", FadeIn(v))
        with self.beat(1):
            self.cue("SayCan would look", FadeIn(box("SayCan: open drawer", (3, 2.2), 5, .9, BLUE, 34)))
            self.cue("Watch out for the vase", FadeIn(tx("``watch the vase'': not on the list", 30, RED, (3, 1.45))))
            self.cue("Code as Policies would", FadeIn(box("Code as Policies: open\\_drawer()", (3, .5), 5.6, .9, YELLOW, 34)))
            self.cue("a parameter for vases", FadeIn(tx("a parameter for vases? no", 30, RED, (3, -.25))))
        with self.beat(2):
            self.cue("It's a change to the", FadeIn(tx("not another movement: a change to the movement, everywhere", 36, YELLOW, (0, -1.9))))
        with self.beat(3):
            self.cue("You describe a landscape", FadeIn(tx("don't describe the path, describe a landscape", 40, GREEN, (0, -2.7))))
            self.cue("let the path flow", Create(curve([[-.4, -1.3], [-.9, -.8], [-1.3, .3], [-1.9, 1.7], [-3.6, 1.8]], GREEN, 6)), t=1.2)


class S02(F):
    section, heading = 2, "The optimisation problem behind it"

    def construct(self):
        e = eq(r"\min_\tau\ \{\ ", r"\mathcal F_{\text{task}}", r"+", r"\mathcal F_{\text{control}}", r"\ \}\quad\text{s.t.}\quad", r"\mathcal C", size=64, at=(0, 1.8))
        with self.beat(0):
            self.cue("minimise the task cost", FadeIn(e))
        with self.beat(1):
            self.cue("well known", FadeIn(tick((e[3].get_x(), .9)), tick((e[5].get_x(), .9)), tx("smooth, joint limits: solved", 30, GREEN, (2.6, .2))))
        with self.beat(2):
            self.cue("The first part", e[1].animate.set_color(YELLOW), FadeIn(tx("?", 60, YELLOW, (e[1].get_x(), .8)), vase((e[1].get_x(), -.4), 1.2)))
            self.cue("people wrote those", FadeIn(tx("ANYmal: people wrote it", 32, at=(1.6, -.7))))
            self.cue("In Eureka", FadeIn(tx("Eureka: a language model, then 1,000 hours of simulation", 32, at=(2.7, -1.45))))
        with self.beat(3):
            self.cue("It paints a map", FadeIn(tx("here: a language model paints a map of the space", 40, GREEN, (0, -2.7))))


class S03(F):
    section, heading = 3, "Painting in cubes"

    def cubes(self, at, n=7, s=.42):
        """Isometric glass cube."""
        ex, ey, ez = np.array([.87, -.5, 0]) * s, np.array([-.87, -.5, 0]) * s, np.array([0, 1, 0]) * s
        o = np.array([*at, 0.0])
        g = VGroup()
        for i in range(n + 1):
            for a, b, c in ((ex, ey, ez), (ey, ez, ex), (ez, ex, ey)):
                g.add(Line(o + i * a, o + i * a + n * b, color=FAINT, stroke_width=1.5), Line(o + i * a, o + i * a + n * c, color=FAINT, stroke_width=1.5))
        return g, lambda x, y, z: o + x * ex + y * ey + z * ez

    def construct(self):
        g, P = self.cubes((-3.9, .1))
        with self.beat(0):
            self.show(g)
            self.cue("That's a million", FadeIn(eq(r"100^3=1{,}000{,}000", size=50, color=YELLOW, at=(3.2, 2.6))))
            self.cue("an edge of a centimetre", FadeIn(tx("1 m workspace: 1 cm each", 30, DIM, (3.2, 1.9))))
        with self.beat(1):
            p, c = code("handle = detect('handle')", "V[handle] = 1", "vase = detect('vase')", "V[ball(vase, 0.10)] = -1", size=24, at=(3.2, .2))
            self.show(p, t=.3)
            self.cue("find the handle", FadeIn(c[0]))
            self.cue("Set the cubes there", FadeIn(c[1]), FadeIn(Dot(P(6, 1, 5), color=GREEN, radius=.16)))
            self.cue("find the vase", FadeIn(c[2]))
            self.cue("Set all the cubes", FadeIn(c[3]), FadeIn(Circle(.75, stroke_width=0, fill_color=RED, fill_opacity=.45).move_to(P(4, 3, 2.5))))
        with self.beat(2):
            self.cue("an image model", FadeIn(tx("the place: from an image model", 30, BLUE, (3.2, -1.4))))
        with self.beat(3):
            for i, (a, b, c_, ph) in enumerate((("language model", "the meaning", PURPLE, "supplies the meaning"), ("image model", "the place", BLUE, "the image model"), ("planner", "the path", GREEN, "the planner the"))):
                self.cue(ph, FadeIn(tx(f"{a}: {b}", 34, c_, (3.2, -2.1 - .6 * i))), t=.4)


class S04(F):
    section, heading = 4, "From points to a landscape"

    def field(self, f, color, cell=.42, W=20, H=10, vmax=None):
        X = [[f(c * .5 + .25, 4.75 - r * .5) for c in range(W)] for r in range(H)]
        return heat(np.array(X), cell, (0, .55), color, .02, vmax)

    def pt(self, x, y):
        return np.array([(x / .5 - 10) * .42, .55 + (y / .5 - 5) * .42, 0])

    def construct(self):
        flat = self.field(lambda x, y: 0, GREEN, vmax=1)
        g = Dot(self.pt(*GOAL), color=INK, fill_color=GREEN, radius=.17, stroke_width=4)
        h = Dot(self.pt(.8, 1.2), color=INK, radius=.13)
        with self.beat(0):
            hl = tx("hand", 28, at=(-4.9, -.75))
            self.show(flat, g, h, hl)
            self.cue("Where should it go", FadeIn(tx("everything is zero: where to?", 36, RED, (0, -2.2))))
            txt = self.mobjects[-1]
        with self.beat(1):
            far = self.field(lambda x, y: max(0, 1 - np.hypot(x - GOAL[0], y - GOAL[1]) / 8), GREEN, vmax=1.15)
            self.cue("a distance map", FadeOut(txt), FadeOut(flat), FadeIn(far), t=1)
            self.bring_to_front(g, h)
            hill = self.field(lambda x, y: np.exp(-((x - AVOID[0]) ** 2 + (y - AVOID[1]) ** 2) / 1.6), RED, vmax=1.1)
            self.cue("smeared with a bell", FadeIn(hill), t=1)
            self.bring_to_front(g, h)
        with self.beat(2):
            self.cue("Target with weight two", FadeIn(eq(r"\text{cost}=-(2\,\bar V_{\text{target}}+1\,\bar V_{\text{avoid}})", size=44, at=(0, -2.3))))
            path = descend((.8, 1.2))
            tr = curve([self.pt(*q) for q in path[::4]] + [self.pt(*path[-1])], YELLOW, 6)
            self.cue("Always go to the best", Create(tr), MoveAlongPath(h, tr.copy()), t=2.4)
        with self.beat(3):
            self.cue("Can it get stuck", FadeIn(tx("a hollow between two hills: stuck", 32, RED, (-3.4, -3.1))))
            self.cue("five times a second", FadeIn(tx("plan anew, 5 times a second", 32, GREEN, (3.4, -3.1))))


class S05(F):
    section, heading = 5, "Not only where, but how"

    def layer(self, y, col, kind):
        ex, ey = np.array([.62, 0, 0]), np.array([.3, .26, 0])
        o = np.array([-6.2, y, 0])
        g = VGroup(Polygon(o, o + 6 * ex, o + 6 * ex + 4 * ey, o + 4 * ey, color=col, stroke_width=3, fill_color=PANEL, fill_opacity=.95))
        for i in range(6):
            for j in range(4):
                c = o + (i + .5) * ex + (j + .5) * ey
                if kind == "rot":
                    a = .4 * i - .5 * j
                    g.add(Line(c, c + .22 * np.array([np.cos(a), np.sin(a), 0]), color=col, stroke_width=4))
                elif kind == "grip":
                    g.add(Dot(c, radius=.07, color=col, fill_opacity=1 if i > 3 else .2))
                else:
                    g.add(Dot(c, radius=.09, color=col, fill_opacity=float(np.clip(1 - .3 * np.hypot(i - 3, j - 1.5), .1, 1))))
        return g

    def construct(self):
        Y = [1.5, .2, -1.1, -2.4]
        N = [("where", GREEN, "", ), ("rotation", BLUE, "rot"), ("speed", YELLOW, ""), ("gripper", PURPLE, "grip")]
        L = [self.layer(y, c, k) for y, (_, c, k) in zip(Y, N)]
        nm = [tx(n, 32, c, (-.3, y + .5)) for y, (n, c, _) in zip(Y, N)]
        with self.beat(0):
            self.show(L[0], nm[0])
        with self.beat(1):
            for i, ph, s in ((1, "Near the handle", "``face the drawer''"), (2, "Near the vase", "``near the vase, slowly''"), (3, "In the third", "``open or closed''")):
                self.cue(ph, FadeIn(L[i], nm[i], tx(s, 32, at=(3.6, Y[i] + .5))))
        with self.beat(2):
            self.cue("halves the numbers", *[d.animate.set_opacity(d.get_fill_opacity() * .5) for d in L[2][1:]], FadeIn(tx("``do it slowly'': half the numbers", 32, YELLOW, (3.6, Y[0] + .5))))
        with self.beat(3):
            self.cue("Three maps", FadeIn(tx("three wishes: three maps on top of each other", 36, GREEN, (0, -3.2))))


class S06(F):
    section, heading = 6, "What kind of policy is that?"

    def construct(self):
        with self.beat(0):
            self.cue("The policy is the planner", FadeIn(tx("the policy is the planner, 5 times a second", 40, at=(0, 2.7))))
        W = lambda x: Rectangle(width=.25, height=2, stroke_width=0, fill_color=DIM, fill_opacity=.9).move_to([x, .2, 0])
        with self.beat(1):
            self.cue("a value function that", FadeIn(tx("learned", 36, BLUE, (-3.6, 1.8)), tx("painted", 36, YELLOW, (3.6, 1.8))))
        with self.beat(2):
            G = lambda x: Dot([x, .2, 0], color=GREEN, radius=.15)
            S = lambda x: Dot([x, .2, 0], color=INK, radius=.12)
            self.show(W(-3.6), W(3.6), G(-1.8), G(5.4), S(-5.6), S(1.6), t=.4)
            self.cue("takes the future", Create(curve([[-5.6, .2], [-4.6, -.6], [-3.6, -1.15], [-2.6, -.6], [-1.8, .2]], BLUE, 6)), t=1)
            self.cue("only knows the distance", GrowArrow(Arrow([1.7, .2, 0], [3.45, .2, 0], buff=0, color=YELLOW, stroke_width=6)))
            self.play(FadeIn(tx("around the wall", 30, BLUE, (-3.6, -1.6)), tx("straight at the wall", 30, YELLOW, (3.6, -1.6))), run_time=.4)
        with self.beat(3):
            self.cue("If somebody moves", FadeIn(tx("no training, no demonstrations: move the vase, and the hill moves", 34, GREEN, (0, -2.8))))


class S07(F):
    section, heading = 7, "Does it work?"

    def construct(self):
        G = [VBars([("", a, GREEN, f"{a}\\%"), ("", b, RED, f"{b}\\%")], (x, .4), 1.2, 3, 1.6, 100, 32) for x, a, b in ((-3.2, 88, 70), (3.2, 24, 0))]
        for g in G:
            g.shift(UP * (-1.2 - g.base.get_y()))
        with self.beat(0):
            self.show(tx("a real arm, 5 tasks", 30, DIM, (0, 2.95)), tx("undisturbed", 30, GREEN, (-1.3, 2.4)), tx("disturbed", 30, RED, (1.3, 2.4)), t=.3)
            self.cue("eighty-eight percent", *G[0].grow(0), FadeIn(G[0].base, tx("VoxPoser", 34, at=(-3.2, -1.7))))
            self.cue("seventy", *G[0].grow(1))
        with self.beat(1):
            self.cue("Twenty-four percent", *G[1].grow(0), FadeIn(G[1].base, tx("finished movements", 34, at=(3.2, -1.7))))
            self.cue("zero. A finished", *G[1].grow(1))
        with self.beat(2):
            self.cue("sixty-five to seventy-seven", FadeIn(tx("simulation, new instructions and objects: 65 to 77\\%", 32, GREEN, (0, -2.5))))
            self.cue("falls to zero there", FadeIn(tx("a network trained on examples: 0\\%", 32, RED, (0, -3.1))))
        with self.beat(3):
            self.wipe()
            self.show(tx("where are the errors?", 40, at=(0, 2.3)), t=.3)
            self.cue("The language model is", FadeIn(box("planning: hardly ever", (-3.4, .5), 5, 1.1, GREEN, 36)))
            self.cue("it's the eye", FadeIn(box("perception: mostly", (3.4, .5), 5, 1.1, RED, 36)))
            self.cue("no longer the bottleneck", FadeIn(tx("the planning is no longer the bottleneck", 38, YELLOW, (0, -1.4))))


class S08(F):
    section, heading = 8, "When knowledge meets practice"

    def construct(self):
        with self.beat(0):
            D = VGroup(Rectangle(width=2, height=3.4, color=DIM, fill_color=PANEL, fill_opacity=1, stroke_width=4), Line([.3, 0, 0], [.85, 0, 0], color=YELLOW, stroke_width=11)).move_to([-4.6, .3, 0])
            self.show(D)
            self.cue("pressed down before", Rotate(D[1], -.6, about_point=D[1].get_end()), FadeIn(tx("how far, how hard? try it", 32, at=(-4.6, -1.9))))
        R = Rectangle(width=7, height=3.4, color=FAINT, stroke_width=3).move_to([2.6, .3, 0])
        f = lambda t: np.array([-.4 + 5.6 * t, -.9 + 2 * t + .5 * np.sin(4 * t), 0])
        with self.beat(1):
            self.cue("The path from the map", FadeIn(R, tx("all movements (sketch)", 26, DIM, (2.6, -1.75))), Create(curve([f(t) for t in np.linspace(0, 1, 20)], GREEN, 7)))
            self.cue("vary it slightly", *[Create(curve([f(t) + UP * o * np.sin(PI * t) for t in np.linspace(0, 1, 20)], YELLOW, 2.5)) for o in (-.35, -.2, .2, .35)])
        with self.beat(2):
            self.cue("two and a half minutes", FadeIn(tx("with the map: 2.4 minutes, 88\\%", 36, GREEN, (0, -2.6))))
            rng = np.random.default_rng(5)
            self.cue("exploration at random", FadeIn(VGroup(*[Dot([2.6 + rng.uniform(-3.3, 3.3), .3 + rng.uniform(-1.5, 1.5), 0], radius=.035, color=RED) for _ in range(160)])))
            self.cue("not finished after", FadeIn(tx("at random: not finished after 12 hours", 36, RED, (0, -3.3))))
        with self.beat(3):
            self.wipe()
            self.show(tx("don't show the solution, show the right room", 44, YELLOW, (0, .6)))


class S09(F):
    section, heading = 9, "The end of the cluster"

    def construct(self):
        with self.beat(0):
            self.show(lines("only the hand is planned", "nothing soft", "everything depends on the eye", size=38, color=RED, at=(0, 1)))
        with self.beat(1):
            self.wipe()
            for i, (n, w, ph) in enumerate((("SayCan", "chooses", "SayCan lets"), ("Inner Monologue", "is told", "Inner Monologue tells"), ("Code as Policies", "writes", "Code as Policies lets"), ("Voyager", "collects", "Voyager lets"), ("PaLM-E", "sees", "PaLM-E gives"), ("VoxPoser", "paints", "And VoxPoser"))):
                x, y = -4.5 + 4.5 * (i % 3), 2 - 1.6 * (i // 3)
                self.cue(ph, FadeIn(box(n, (x, y), 4, .8, PURPLE, 34), tx(w, 32, YELLOW, (x, y - .65))), t=.4)
        with self.beat(2):
            self.cue("They've overtaken", FadeIn(box("language and movement in one network", (0, -2.9), 8.5, .9, BLUE, 36)))
            self.cue("a thinking layer on top", FadeIn(tx("these ideas return as the thinking layer on top", 34, GREEN, (0, -1.8))))
