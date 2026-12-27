"""DreamZero: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/world-models/dreamzero.md
Build:   python tools/build_film.py dreamzero -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "dreamzero"
    domain = "embodied-ai"


def mannequin(at, s=1.0, hat=0.0):
    g = VGroup(Ellipse(width=.75, height=.95, color=INK, stroke_width=4, fill_color=PANEL, fill_opacity=1), Line([0, -.48, 0], [0, -.85, 0], color=INK, stroke_width=8), Line([-.45, -.9, 0], [.45, -.9, 0], color=INK, stroke_width=8))
    h = VGroup(Rectangle(width=1.15, height=.1, stroke_width=0, fill_color=YELLOW, fill_opacity=1), Rectangle(width=.65, height=.42, stroke_width=0, fill_color=YELLOW, fill_opacity=1).shift(UP * .24)).move_to([.35 * hat, .55 + .7 * hat, 0])
    return VGroup(g, h).scale(s).move_to([*at, 0], aligned_edge=ORIGIN)


def shot(at, c=INK, solid=True, w=1.2, x=0.0, fog=0.0):
    r = Rectangle(width=w, height=.72 * w, color=c, stroke_width=4, fill_color=PANEL, fill_opacity=1)
    if not solid:
        r = VGroup(Rectangle(width=w, height=.72 * w, stroke_width=0, fill_color=PANEL, fill_opacity=1), DashedVMobject(Rectangle(width=w, height=.72 * w, color=c, stroke_width=4), num_dashes=24))
    return VGroup(r, cup((x, 0), .45, c)).move_to([*at, 0])


class S01(F):
    section, heading = 1, "Take the hat off the mannequin"

    def construct(self):
        with self.beat(0):
            m = mannequin((-4.6, 1.2), 1.1)
            self.cue("in front of a mannequin", FadeIn(m, arm((1.9, .2, -.4), (-2.4, .2), scale=.75)))
            self.cue("take off the hat", FadeIn(tx("``take off the hat''", 34, YELLOW, (-4.1, 2.75))))
            self.cue("there's no hat", FadeIn(tx("500 hours of data: no hat, no mannequin", 28, DIM, (-3.9, -.55))))
        with self.beat(1):
            self.cue("A vision-language-action", FadeIn(box("language model: knows the word", (3.4, 2.1), 5.4, .85, BLUE, 30)))
            self.cue("it reaches for the table", FadeIn(tx("does what it knows: reaches for the table", 28, RED, (3.4, 1.35))))
        with self.beat(2):
            self.cue("a feeling for how things move", FadeIn(tx("no caption says how a hat comes off", 28, DIM, (3.4, .75))))
        with self.beat(3):
            f = VGroup(*[VGroup(Rectangle(width=1.5, height=1.5, color=GREEN, stroke_width=3, fill_color=PANEL, fill_opacity=1), mannequin((0, -.05), .5, h)).move_to([1.5 + 1.65 * i, -.6, 0]) for i, h in enumerate((0, .5, 1))])
            self.cue("it's in videos", FadeIn(f, tx("video model", 28, GREEN, (3.2, -1.65))))
            self.cue("dreaming is a better", FadeIn(tx("for new movements, dreaming prepares better than reading", 34, YELLOW, (0, -2.4))))
            self.cue("eighty-six percent", FadeIn(tx("the hat: 86\\% of the possible points", 32, GREEN, (0, -3.1))))


class S02(F):
    section, heading = 2, "A joint film of world and hand"

    def construct(self):
        with self.beat(0):
            self.cue("a world action model", FadeIn(tx("world action model, 14 billion parameters", 34, YELLOW, (0, 2.75))))
        with self.beat(1):
            self.cue("One network, one loss", FadeIn(box("one network", (0, 1), 2.6, 2.3, PURPLE, 32)))
        rng = np.random.default_rng(1)
        with self.beat(2):
            def noise(at):
                return VGroup(*[Square(.13, stroke_width=0, fill_color=INK, fill_opacity=rng.uniform(.05, .7)).move_to([at[0] - .5 + .14 * i, at[1] - .35 + .14 * j, 0]) for i in range(8) for j in range(6)])
            self.cue("A straight line from noise", FadeIn(noise((-5, 1.6)), noise((-5, .4))), *[GrowArrow(Arrow([-4.2, y, 0], [-1.4, y, 0], buff=0, color=c)) for y, c in ((1.6, GREEN), (.4, YELLOW))])
            self.cue("film and action", FadeIn(shot((5, 1.6), GREEN), curve([(4.4, .1), (4.8, .7), (5.6, .5)], YELLOW, 6)), *[GrowArrow(Arrow([1.4, y, 0], [4.2, y, 0], buff=0, color=c)) for y, c in ((1.6, GREEN), (.4, YELLOW))])
            self.cue("predicts the velocity", FadeIn(eq(r"\mathcal L=\mathbb E\,w(t)\,\big\|u_\theta([z,a]^{t};\,o,\ell)-\big([z^1,a^1]-[z^0,a^0]\big)\big\|^2", size=42, at=(0, -1.2))))
        with self.beat(3):
            self.cue("can't invent a movement", FadeIn(tx("no movement that doesn't fit the film", 30, YELLOW, (0, -2.2))))
            self.cue("has to show what", FadeIn(tx("no film that doesn't show what the movement does", 30, GREEN, (0, -2.8))))


class S03(F):
    section, heading = 3, "Dreaming in pieces"

    def construct(self):
        X = [-5.4 + 1.8 * i for i in range(6)]
        with self.beat(0):
            self.cue("one point six seconds", FadeIn(tx("one piece: 1.6 s = 2 latent images and 48 movement steps", 32, YELLOW, (0, 2.8))))
        dr = [0, .1, .28, .55, .9, 1.35]
        with self.beat(1):
            self.show(DashedLine([-6.2, 1.8, 0], [5, 1.8, 0], color=DIM), t=.3)
            self.cue("autoregressive", LaggedStart(*[FadeIn(shot((x, 1.8 - .75 * d), RED, False, x=.1 * d)) for x, d in zip(X, dr)], lag_ratio=.35), t=2)
            self.cue("further off", FadeIn(tx("drift", 34, RED, (5.2, 1.6))))
        with self.beat(2):
            self.cue("You have the truth", FadeIn(camera((-6.4, -.5)), tx("after 1.6 s the camera shows what really happened", 30, BLUE, (1, -.3))))
        with self.beat(3):
            self.show(DashedLine([-5.9, -1.4, 0], [5, -1.4, 0], color=DIM), t=.2)
            self.cue("put the real ones", LaggedStart(*[AnimationGroup(FadeIn(shot((x, -1.5), RED, False, .95)), run_time=.5) if i % 2 else FadeIn(shot((x, -1.4), BLUE, True, .95)) for i, x in enumerate(X)], lag_ratio=.3), t=1.8)
            self.cue("The drift is gone", FadeIn(tx("dream, real, dream, real: the drift is gone", 34, GREEN, (0, -2.5))))
            self.cue("no reality to look at", FadeIn(tx("a film generator has no reality to look at", 30, DIM, (0, -3.1))))


class S04(F):
    section, heading = 4, "How the memory is swapped"

    def construct(self):
        with self.beat(0):
            sh = VGroup(*[Rectangle(width=2, height=1.6, color=DIM, stroke_width=4) for _ in range(5)]).arrange(RIGHT, buff=0).move_to([0, 1.6, 0])
            self.cue("in the KV cache", FadeIn(sh, tx("KV cache: keys and values of past images", 32, YELLOW, (0, 2.8))))
        S = [shot((-4 + 2 * i, 1.6), BLUE, True, 1.5) for i in range(4)]
        d = shot((4, 1.6), RED, False, 1.5)
        with self.beat(1):
            self.show(*S, t=.4)
            self.cue("the entries of the dream", FadeIn(d), t=.4)
            self.play(FadeOut(d, shift=DOWN), run_time=.5)
            self.cue("The real images run", FadeIn(shot((4, 1.6), GREEN, True, 1.5)))
        with self.beat(2):
            self.cue("teacher forcing", FadeIn(tx("teacher forcing", 38, YELLOW, (0, .1))))
            self.cue("In language models", FadeIn(tx("language model: later it builds on its own words", 30, RED, (0, -.7))))
            self.cue("there's a teacher", FadeIn(tx("robot: in operation there's a teacher too, the camera", 30, GREEN, (0, -1.3))))
        with self.beat(3):
            self.cue("six point six seconds", FadeIn(tx("memory: 6.6 s", 36, BLUE, (0, -2.2))), FadeOut(S[0], shift=LEFT))
            self.cue("Whoever put the keys", FadeIn(tx("the keys you put in the drawer 10 s ago are gone", 30, DIM, (0, -2.9))))


class S05(F):
    section, heading = 5, "From 5.7 seconds to 150 milliseconds"

    def construct(self):
        u = 11 / 5700
        def bar(ms, y, c, s, dx=.2):
            return VGroup(Rectangle(width=max(.03, ms * u), height=.45, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([-6, y, 0], aligned_edge=LEFT), tx(s, 28, c).move_to([-6 + ms * u + dx, y, 0], aligned_edge=LEFT))
        with self.beat(0):
            b = bar(5700, 2.4, RED, "")
            self.cue("five point seven seconds", FadeIn(b[0], tx("naive: 5,700 ms", 28, BG, (-.5, 2.4))))
            self.cue("one point six seconds", FadeIn(bar(1600, 1.8, BLUE, "movement: 1,600 ms")))
        with self.beat(1):
            for i, (s, ph) in enumerate((("guidance on two cards at once", "Do that on two cards"), ("reuse the output: 16 steps become 4", "So reuse it"), ("faster kernels, smaller numbers", "faster kernels"))):
                self.cue(ph, FadeIn(tx(s, 30).move_to([-5.6, .9 - .55 * i, 0], aligned_edge=LEFT)), t=.4)
        with self.beat(2):
            self.cue("Three hundred and fifty", FadeIn(bar(350, -1, YELLOW, "350 ms")))
            self.cue("a hundred and fifty", FadeIn(bar(150, -1.6, GREEN, "150 ms, with a single step")))
            self.cue("Thirty-eight times", FadeIn(eq(r"\frac{5.7\ \mathrm s}{0.15\ \mathrm s}=38,\qquad \frac{1}{0.15\ \mathrm s}\approx6.7\ \text{Hz}", size=42, color=GREEN, at=(3.3, -.5))))
        with self.beat(3):
            G = VGroup(*[Rectangle(width=2.6, height=.4, color=BG, stroke_width=3, fill_color=BLUE, fill_opacity=.85).move_to([-4.4 + 2.65 * i, -2.5, 0]) for i in range(4)], *[Rectangle(width=2.6 * 150 / 1600, height=.3, stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to([-3.1 + 2.65 * i, -2.95, 0], aligned_edge=RIGHT) for i in range(3)])
            self.cue("there's no gap", FadeIn(G, tx("it thinks while the last piece is still being carried out: no gap", 28, YELLOW, (0, -3.4))))


class S06(F):
    section, heading = 6, "A sharp action from a blurred film"

    def construct(self):
        h = VBars([("4 steps", 83, BLUE, "83\\%"), ("1 step", 52, RED, "52\\%"), ("1 step, new training", 74, GREEN, "74\\%")], (3.5, 1.2), 1, 2.1, 2.1, 100, 26)
        with self.beat(0):
            self.cue("from eighty-three", *h.grow(0), *h.grow(1))
        pl = Plot((0, 1), (0, 1), 3.2, 3, (-4, 1.1), xt=(0, 1), yt=(0, 1), x="film: noise to clear", y="action")
        rng = np.random.default_rng(3)
        t1 = rng.uniform(0, 1, 220)
        D = VGroup(*[Dot(pl.p(t, t), .035, color=YELLOW) for t in t1])
        with self.beat(1):
            self.show(pl, t=.3)
            self.cue("always equally noisy", FadeIn(D))
            self.cue("never had to deliver", FadeIn(tx("never: blurred film, sharp action", 26, RED, (.1, 2.85))))
        with self.beat(2):
            tv, ta = 1 - rng.beta(7, 1, 220), rng.uniform(0, 1, 220)
            self.cue("So change the training", *[d.animate.move_to(pl.p(a, b)) for d, a, b in zip(D, tv, ta)], t=1.4)
            self.cue("only an eighth", FadeIn(eq(r"t_{video}=1-\eta,\ \eta\sim\text{Beta}(7,1):\ \ \mathbb E[t_{video}]=\tfrac18,\qquad t_{action}\sim U(0,1)", size=38, color=YELLOW, at=(0, -1.95))))
        with self.beat(3):
            self.cue("seventy-four percent", *h.grow(2))
            self.cue("You don't have to see", FadeIn(tx("you don't have to see the film to the end to know what to do", 32, GREEN, (0, -2.9))))


class S07(F):
    section, heading = 7, "Better in unknown territory?"

    def construct(self):
        h = HBars([("new surroundings", 62, GREEN, "62"), ("best VLA", 27, DIM, "27"), ("new tasks", 40, GREEN, "40"), ("best VLA", 16, DIM, "16")], (-3.2, 1.7), 2.9, .4, .6, 70, 26)
        g = HBars([("other robot", 49, GREEN, "49"), ("best VLA", 33, DIM, "33"), ("only full successes", 22.5, YELLOW, "22.5"), ("best VLA", 12.5, DIM, "12.5")], (3.9, 1.7), 2.6, .4, .6, 70, 26)
        with self.beat(0):
            self.show(tx("task progress, \\%", 26, DIM, (0, 3)), t=.3)
            self.cue("sixty-two percent", *h.grow(0), *h.grow(1))
            self.cue("forty to sixteen", *h.grow(2), *h.grow(3))
        with self.beat(1):
            self.cue("forty-nine against", *g.grow(0), *g.grow(1))
            self.cue("twenty-two and a half", *g.grow(2), *g.grow(3))
            self.cue("keep both numbers", FadeIn(tx("``task progress'' sounds better than ``done''", 30, YELLOW, (0, .1))))
        with self.beat(2):
            self.cue("it's mostly the film", FadeIn(tx("when it fails, mostly the film is wrong, and the action follows faithfully", 30, RED, (0, -.7))))
        with self.beat(3):
            self.cue("twenty-one percent", FadeIn(tx("size: 5 billion 21\\%, 14 billion 50\\%", 32, BLUE, (0, -1.8))))
            self.cue("fifty against thirty", FadeIn(tx("data: varied 50\\%, repeated 33\\%", 32, GREEN, (0, -2.6))))


class S08(F):
    section, heading = 8, "Learning by watching"

    def construct(self):
        with self.beat(0):
            n = VGroup(RoundedRectangle(width=3, height=1, corner_radius=.1, color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=.2).shift(UP * .55), RoundedRectangle(width=3, height=1, corner_radius=.1, color=DIM, stroke_width=4, fill_color=PANEL, fill_opacity=1).shift(DOWN * .55), tx("film part", 30, GREEN).shift(UP * .55), tx("action part: closed", 28, DIM).shift(DOWN * .55)).move_to([-2, 1.4, 0])
            self.cue("films without actions", FadeIn(n))
        pl = Plot((0, 3), (0, 70), 4.4, 3, (3.9, 1.1), yt=(0, 25, 50))
        def pt(x, v, e, c, lab):
            return FadeIn(Rectangle(width=.75, height=3 * v / 70, stroke_width=0, fill_color=c, fill_opacity=.85).move_to(pl.p(x, 0), aligned_edge=DOWN), Line(pl.p(x, v - e), pl.p(x, v + e), color=INK, stroke_width=5), tx(f"{v:.0f}", 28, c, pl.p(x - .37, v + 5)[:2]), tx(lab, 24, at=(pl.p(x, 0)[0], -.7)))
        with self.beat(1):
            self.cue("Twelve minutes of film", FadeIn(person((-5.6, 1.9), .7), tx("12 min", 28, YELLOW, (-5.6, .85))), GrowArrow(Arrow([-4.9, 1.95, 0], [-3.55, 1.95, 0], buff=0, color=YELLOW)))
            self.cue("from thirty-eight", FadeIn(pl), pt(.5, 38.3, 7.6, DIM, "before"), pt(1.5, 54.3, 10.4, GREEN, "person"))
            self.cue("Twenty minutes", pt(2.5, 55.4, 9.5, BLUE, "robot"))
        with self.beat(2):
            self.cue("The error bars", FadeIn(tx("$\\pm10$: don't get too excited. But twelve minutes!", 32, YELLOW, (0, -1.5))))
        with self.beat(3):
            self.cue("half an hour of practice", FadeIn(tx("a new robot: only 30 minutes of practice", 32, GREEN, (0, -2.4))))
            self.cue("from film to joints", FadeIn(tx("only the last part changes, from film to joints", 30, at=(0, -3))))


class S09(F):
    section, heading = 9, "The state of the debate"

    def construct(self):
        with self.beat(0):
            for i, (s, ph) in enumerate((("two of the fastest computers", "two of the fastest"), ("too imprecise below 1 cm", "less than a centimetre"), ("no long-term memory", "no long-term memory"))):
                self.cue(ph, FadeIn(tx(s, 28, RED, (-4.5 + 4.6 * i, 2.7))), t=.4)
        with self.beat(1):
            ax = Line([-6, .9, 0], [6, .9, 0], color=DIM, stroke_width=4)
            self.show(ax, t=.3)
            for i, (n, s, ph, c) in enumerate((("World Models", "867 numbers in a dream", "eight hundred and sixty-seven", BLUE), ("Dreamer", "gradients through it", "Then gradients", GREEN), ("UniSim, Genie", "the world's videos", "the world's videos", PURPLE), ("DreamZero", "the dream is the policy", "the dream itself", YELLOW))):
                x = -4.8 + 3.2 * i
                self.cue(ph, FadeIn(Dot([x, .9, 0], .14, color=c), tx(n, 30, c, (x, 1.5)), tx(s, 24, at=(x, .35))), t=.5)
        with self.beat(2):
            self.cue("is once more a flow", FadeIn(tx("a flow: you can sample, but there's no log probability", 30, at=(0, -.6))))
            self.cue("still to come", FadeIn(tx("learning from rewards: still to come", 30, DIM, (0, -1.15))))
        with self.beat(3):
            for i, (s, ph, c) in enumerate((("pixels", "predict pixels", GREEN), ("features", "or features", BLUE), ("nothing", "or nothing at all", DIM))):
                self.cue(ph, FadeIn(box(s, (-4 + 4 * i, -2.1), 3, .85, c, 34)), t=.4)
            self.cue("one of these three", FadeIn(tx("in five years, one of these will look obvious", 36, YELLOW, (0, -3.1))))
