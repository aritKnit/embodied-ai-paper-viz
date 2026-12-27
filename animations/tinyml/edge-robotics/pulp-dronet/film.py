"""PULP-DroNet: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/edge-robotics/pulp-dronet.md
Build:   python tools/build_film.py pulp-dronet -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "pulp-dronet"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Twenty-seven grams"

    def construct(self):
        with self.beat(0):
            sc = VGroup(Line([-6.2, .3, 0], [-1.4, .3, 0], color=INK, stroke_width=6), Line([-3.8, .3, 0], [-3.8, -.7, 0], color=INK, stroke_width=6), Line([-4.6, -.7, 0], [-3, -.7, 0], color=INK, stroke_width=6))
            d = drone((-5, .75), scale=1.1)
            env = VGroup(Rectangle(width=1.6, height=1, color=INK, stroke_width=4), poly([(-.8, .5), (0, -.05), (.8, .5)], INK, 4)).move_to([-2.4, .85, 0])
            self.show(sc, d, env, tx("27 g", 36, YELLOW, (-3.8, 2.4)))
        with self.beat(1):
            r, at = 1.35, (3.3, .9)
            self.cue("Its motors need seven", FadeIn(Circle(radius=r, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([*at, 0]), tx("motors: 7.3 W", 30, BLUE, (3.3, 2.65))))
            self.cue("five percent", FadeIn(Sector(radius=r, angle=TAU * .05, start_angle=-.05 * PI, stroke_width=0, fill_color=YELLOW, fill_opacity=1).shift([*at, 0]), tx("the rest: 5\\%", 28, YELLOW, (5.8, .9))))
        with self.beat(2):
            self.cue("Send the camera picture", FadeIn(tx("usual: by radio to a laptop, ``left'' comes back", 30, DIM, (0, -1.5))))
        with self.beat(3):
            self.cue("No radio. No external", FadeIn(tx("the dream: no radio, no external computer", 34, GREEN, (0, -2.3))))
            self.cue("a few dozen milliwatts", FadeIn(tx("2018: a real deep network for a few dozen milliwatts", 34, YELLOW, (0, -3.1))))


class S02(F):
    section, heading = 2, "Two questions to a picture"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            pic = photo((-5.2, 1.4), 2.2, 2.2, [poly([(-.9, -1), (-.15, 0)], INK, 4), poly([(.9, -1), (.15, 0)], INK, 4)])
            self.show(pic, box("DroNet", (-1.9, 1.4), 2.2, 1.2, TEAL, 36), arrow((-4.05, 1.4), (-3.05, 1.4)))
            w = VGroup(Circle(radius=.5, color=BLUE, stroke_width=6), Line([-.5, 0, 0], [.5, 0, 0], color=BLUE, stroke_width=6), Line(ORIGIN, [0, -.5, 0], color=BLUE, stroke_width=6)).move_to([2.2, 2.2, 0])
            self.cue("how should I steer", FadeIn(arrow((-.75, 1.7), (1.5, 2.2)), w, tx("steer: left to right", 30, BLUE, (4.7, 2.2))))
            self.cue("about to bump", FadeIn(arrow((-.75, 1.1), (1.5, .6)), VGroup(RoundedRectangle(width=.55, height=1.1, corner_radius=.12, color=INK, stroke_width=4), Dot([0, .28, 0], .16, color=RED), Dot([0, -.28, 0], .16, color=DIM)).move_to([2.2, .6, 0]), tx("collision: 0 to 1", 30, RED, (4.6, .6))))
        with self.beat(2):
            self.cue("Steering from cars", FadeIn(VGroup(poly([(-1, 0), (-1, .35), (-.6, .4), (-.35, .75), (.4, .75), (.7, .4), (1, .35), (1, 0), (-1, 0)], BLUE, 5), *[Circle(radius=.18, color=BLUE, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([a, 0, 0]) for a in (-.55, .55)]).move_to([-4.4, -1.1, 0]), tx("steering: from cars", 30, BLUE, (-1.8, -1.1))))
            self.cue("And collisions from a bicycle", FadeIn(VGroup(Circle(radius=.34, color=RED, stroke_width=4).move_to([-.5, 0, 0]), Circle(radius=.34, color=RED, stroke_width=4).move_to([.5, 0, 0]), poly([(-.5, 0), (-.2, .5), (.35, .5), (.5, 0)], RED, 5), poly([(.35, .5), (.3, .7), (.5, .7)], RED, 5)).move_to([1.9, -1.1, 0]), tx("collisions: from a bicycle", 30, RED, (4.8, -1.1))))
        with self.beat(3):
            self.cue("No drone ever flew", FadeIn(tx("no drone ever flew for this data", 36, YELLOW, (0, -2.1)), eq(r"\mathcal L=(\hat\theta-\theta)^2+\beta\cdot\text{BCE}(\hat p,c)", size=44, at=(0, -3))))


class S03(F):
    section, heading = 3, "From two numbers to a flight"

    def construct(self):
        with self.beat(0):
            self.cue("it's written by hand", FadeIn(tx("the policy is written by hand", 32, DIM, (0, 2.8))))
        with self.beat(1):
            self.cue("the more likely a collision", FadeIn(eq(r"v=v_{max}(1-p_k),\quad v=0\ \text{if}\ p_k>0.7", size=42, color=GREEN, at=(-3.2, 2))))
        with self.beat(2):
            self.cue("becomes a rotation", FadeIn(tx("steering angle $\\to$ rotation", 32, BLUE, (4.2, 2))))
        with self.beat(3):
            self.cue("thirty percent of the old", FadeIn(eq(r"p_k=0.3\,p_{k-1}+0.7\,c_k", size=48, color=YELLOW, at=(-3.2, 1.05))))
        with self.beat(4):
            p = Plot((0, 5), (0, 1.1), 6.6, 2.6, (-2.4, -1.4), x="picture", yt=(0, 1))
            self.show(p, p.hline(.7, RED), tx("stop above 0.7", 28, RED, (2.5, p.p(0, .7)[1])))
            raw, sm = [0, 0, 1, 1, 1], [0, 0, .7, .91, .973]
            pr = lambda k: p.p(k + .5, raw[k])[:2]
            for k in (0, 1):
                self.add(p.dot(k + .5, 0, DIM, .12), p.dot(k + .5, 0, YELLOW, .08))
            self.cue("The network says: one", FadeIn(p.dot(2.5, 1, DIM, .12)))
            self.cue("at zero point seven. Just", FadeIn(p.dot(2.5, .7, YELLOW, .12), p.line([.5, 1.5, 2.5], [0, 0, .7], YELLOW, 4), tx("0.7", 28, YELLOW, (p.p(2.5, 0)[0] + .45, p.p(0, .55)[1]))))
            self.cue("zero point nine one", FadeIn(p.dot(3.5, 1, DIM, .12), p.dot(3.5, .91, YELLOW, .12), p.line([2.5, 3.5], [.7, .91], YELLOW, 4), tx("0.91", 28, YELLOW, (p.p(3.5, 0)[0] + .2, p.p(0, .55)[1]))))
            self.play(FadeIn(tx("stop", 40, RED, (5.2, -.7))), run_time=.3)
        with self.beat(5):
            self.cue("Calm against speed", FadeIn(tx("one picture later,\\\\but no false stops", 30, INK, (5, -2.2))))


class S04(F):
    section, heading = 4, "How many pictures per second do you need?"

    def construct(self):
        X = lambda m: -5.6 + 2.6 * m
        wall = lambda y: Rectangle(width=.25, height=.9, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([X(4) + .15, y, 0])
        with self.beat(0):
            self.cue("How slow may it be", FadeIn(tx("how slow may the network be?", 32, YELLOW, (0, 2.8))))
        with self.beat(1):
            for y, f, ph, t, c in ((1.9, 6, "sixty-seven centimetres", "6 per second: 67 cm", RED), (.6, 18, "At eighteen", "18 per second: 22 cm", GREEN)):
                self.cue(ph, FadeIn(Line([X(0), y, 0], [X(4), y, 0], color=DIM, stroke_width=3), wall(y), *[Dot([X(k * 4 / f), y, 0], .1, color=c) for k in range(f + 1) if k * 4 / f < 3.95], tx(t, 28, c, (-3.6, y - .4))), t=.5)
        with self.beat(2):
            y, x = -1, X(0)
            for m, n, c, ph in ((4 / 3, "filter: 1.3 m", YELLOW, "one point three metres"), (.7, "brake: 0.7", BLUE, "Then braking")):
                self.cue(ph, FadeIn(Rectangle(width=2.6 * m, height=.6, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, y, 0], aligned_edge=LEFT), tx(n, 26, BG, (x + 1.3 * m, y))))
                x += 2.6 * m
            self.cue("That's just about", FadeIn(Rectangle(width=2.6 * 4, height=.6, color=INK, stroke_width=3).move_to([X(2), y, 0]), wall(y), tx("left for recognising it: 2 m", 28, INK, (X(3), y))))
        with self.beat(3):
            self.cue("weren't enough", FadeIn(tx("experiment: 5 per second fail, 10 are enough", 30, INK, (0, -1.8))))
        with self.beat(4):
            self.cue("distance to stop equals", FadeIn(eq(r"d_{\text{stop}}=v\Big(t_{\text{recognise}}+\frac{n_{\text{filter}}}{f}+t_{\text{net}}\Big)+d_{\text{brake}}", size=46, color=YELLOW, at=(0, -2.8))))


class S05(F):
    section, heading = 5, "Nine cores instead of one fast one"

    def construct(self):
        with self.beat(0):
            self.cue("the square of the voltage", FadeIn(eq(r"P\propto f\,V^2", size=52, color=YELLOW, at=(0, 2.4))))
            self.show(box("400 MHz", (-4.4, .9), 2.3, 1.7, RED, 34), tx("one fast core", 30, RED, (-4.4, -.3)))
        with self.beat(1):
            C = [box("", (1.9 + 1.0 * (i % 4), 1.35 - .95 * (i // 4)), .85, .8, GREEN) for i in range(8)]
            self.cue("eight slow ones", FadeIn(*C, tx("eight slow cores", 30, GREEN, (3.4, -.3))))
            self.cue("The ninth core's the boss", FadeIn(box("boss", (6.1, .9), 1, .8, YELLOW, 26)))
        with self.beat(2):
            self.cue("Four bits in front", FadeIn(*[Square(.36, color=BG, stroke_width=2, fill_color=BLUE if i < 4 else TEAL, fill_opacity=.9).move_to([-5.9 + .39 * i + (.15 if i >= 4 else 0), -1.2, 0]) for i in range(16)], tx("4 bits, then 12 behind the point", 26, DIM, (-2.9, -1.7))))
        with self.beat(3):
            h = HBars([("single core", 346, RED, "346 mW"), ("GAP8", 45, GREEN, "45 mW")], (0, -2.75), 6, .42, .62, 346, 30)
            self.cue("three hundred and forty-six", *h.grow(0), FadeIn(tx("both: about 280 million multiplications/s", 26, DIM, (3.6, -1.7))))
            self.cue("with forty-five", *h.grow(1))


class S06(F):
    section, heading = 6, "Three drawers"

    def construct(self):
        D = [("outside", "8 MB, slow", (-4.9, 1.2), 3.2, 2.6, RED), ("on the chip", "512 KB", (-.6, 1.2), 2.4, 1.9, YELLOW), ("desk", "64 KB", (3.6, 1.2), 1.9, 1.2, GREEN)]
        with self.beat(0):
            for (n, s, at, w, h, c), ph in zip(D, ("a large slow one", "a medium one", "a tiny fast one")):
                self.cue(ph, FadeIn(Rectangle(width=w, height=h, color=c, stroke_width=5).move_to([*at, 0]), tx(n, 28, c, (at[0], 2.85)), tx(s, 28, INK, (at[0], -.4))), t=.4)
        with self.beat(1):
            t = Square(.45, stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to([-4.9, 1.2, 0])
            self.cue("A tile of the picture", FadeIn(t), t=.3)
            self.play(t.animate.move_to([-.6, 1.2, 0]), run_time=.5)
            self.play(t.animate.move_to([3.6, 1.2, 0]), run_time=.5)
            self.cue("is calculated", t.animate.set_fill(GREEN), t=.3)
            self.play(t.animate.move_to([-.6, 1.2, 0]), run_time=.5)
        with self.beat(2):
            y1, y2 = -1.2, -1.85
            b = lambda x, y, w, n, c: VGroup(Rectangle(width=w - .06, height=.5, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, y, 0], aligned_edge=LEFT), tx(n, 24, BG, (x + w / 2, y)))
            self.cue("there are two sets of tiles", FadeIn(tx("compute", 26, GREEN, (-5.7, y1)), tx("fetch (DMA)", 26, BLUE, (-5.7, y2)), *[b(-4.4 + 2 * i, y1, 2, f"tile {i + 1}", GREEN) for i in range(4)], *[b(-4.4 + 2 * i, y2, 1.6, f"tile {i + 2}", BLUE) for i in range(4)]))
            self.cue("while the others think", FadeIn(eq(r"\max(t_c,\,t_f)", size=40, color=YELLOW, at=(5.4, -1.5))))
        with self.beat(3):
            h = HBars([("without a plan", 665, RED, "665 KB"), ("two sides", 370, GREEN, "370 KB")], (-.6, -2.95), 5.4, .4, .58, 665, 28)
            self.cue("Six hundred and sixty-five", *h.grow(0))
            self.cue("three hundred and seventy", *h.grow(1))
            self.play(FadeIn(tx("room: 512 KB", 28, YELLOW, (5, -2.95))), run_time=.2)


class S07(F):
    section, heading = 7, "What does thinking cost?"

    def construct(self):
        with self.beat(0):
            self.cue("six pictures a second", FadeIn(tx("6 per second", 32, GREEN, (-3.6, 2.7)), tx("45 mW (64 with the camera)", 28, INK, (-3.6, 2.15))))
            self.cue("eighteen pictures", FadeIn(tx("18 per second", 32, RED, (3.6, 2.7)), tx("272 mW", 28, INK, (3.6, 2.15))))
        with self.beat(1):
            self.cue("seven and a half millijoules", FadeIn(eq(r"\frac{45}{6}=7.5\ \text{mJ per picture}", size=42, color=GREEN, at=(-3.6, 1.2))))
            self.cue("The fast one: fifteen", FadeIn(eq(r"\frac{272}{18}\approx15.1\ \text{mJ per picture}", size=42, color=RED, at=(3.6, 1.2))))
        with self.beat(2):
            self.cue("Between one and four", FadeIn(tx("1 to 4\\% of the total power", 32, YELLOW, (0, .2))))
        with self.beat(3):
            h = HBars([("original", 440, DIM, "440 s"), ("board, off", 350, BLUE, "350 s"), ("board, on", 340, GREEN, "340 s")], (-.8, -1.2), 6.6, .45, .72, 440, 30)
            self.cue("four hundred and forty", *h.grow(0))
            self.cue("three hundred and fifty", *h.grow(1), FadeIn(tx("5 grams", 32, RED, (5.2, -.9))))
            self.cue("three hundred and forty", *h.grow(2), FadeIn(tx("thinking", 28, YELLOW, (5.2, -1.75))))
        with self.beat(4):
            self.cue("you optimise grams", FadeIn(tx("on a laptop, you optimise milliwatts. In the air, grams", 36, YELLOW, (0, -3))))


class S08(F):
    section, heading = 8, "How good is it, honestly?"

    def construct(self):
        ch = lambda at: VGroup(poly([(-.3, .5), (-.3, -.1), (.3, -.1), (.3, -.55)], INK, 5), Line([-.3, -.1, 0], [-.3, -.55, 0], color=INK, stroke_width=5)).move_to([*at, 0])
        with self.beat(0):
            self.show(photo((-4.4, 1.4), 2.6, 2, [ch((0, -.35))]))
            self.cue("just under ninety-eight", FadeIn(tx("97.7\\%", 44, GREEN, (-4.4, -.1)), tx("original data", 28, DIM, (-4.4, -.7))))
        with self.beat(1):
            rng = np.random.default_rng(6)
            ns = VGroup(*[Square(.2, stroke_width=0, fill_color=interpolate_color(ManimColor("#111111"), ManimColor("#aaaaaa"), float(v)), fill_opacity=.55).move_to([-1.2 + .2 * j, .5 + .2 * i, 0]) for (i, j), v in np.ndenumerate(rng.random((10, 13)))])
            self.show(photo((0, 1.4), 2.6, 2, [ch((0, -.35))]), ns)
            self.cue("falls to eighty-nine", FadeIn(tx("89.1\\%", 44, RED, (0, -.1)), tx("its own small camera", 28, DIM, (0, -.7))))
        with self.beat(2):
            self.cue("it lies between two cameras", FadeIn(tx("the reality gap, here between two cameras", 32, YELLOW, (0, -1.7))))
        with self.beat(3):
            self.show(drone((3.6, 1.2)), ch((5.7, .9)))
            self.cue("follow a lane, and stop", FadeIn(tx("stopped", 30, RED, (4.6, -.1))))
            self.cue("It's got no goal", FadeIn(bubble("and now?", (4.6, 2.5), INK, 28), tx("follow a lane, and stop. No goal, no way around", 32, INK, (0, -2.6))))


class S09(F):
    section, heading = 9, "The entire loop"

    def construct(self):
        with self.beat(0):
            self.show(eq(r"d_{\text{stop}}=v\Big(t_{\text{recognise}}+\frac{n_{\text{filter}}}{f}+t_{\text{net}}\Big)+d_{\text{brake}}", size=54, at=(0, 2.1)))
        with self.beat(1):
            self.cue("does it stop in time", FadeIn(tx("not: how many percent? But: does it stop in time?", 34, YELLOW, (0, .9))))
        with self.beat(2):
            for i, (ph, n, s, c) in enumerate((("The network determines", "network", "how early", BLUE), ("The chip determines", "chip", "how often", TEAL), ("The filter determines", "filter", "how sure", PURPLE), ("The mass determines", "mass", "how quickly", RED))):
                x = -5.1 + 3.4 * i
                self.cue(ph, FadeIn(box(n, (x, -.4), 2.8, .85, c, 34), tx(s, 28, DIM, (x, -1.15))), t=.4)
        with self.beat(3):
            d = drone((-3.4, -2.3), scale=1.2)
            self.show(d)
            self.cue("understand sentences", FadeIn(arrow((-1.6, -2.5), (.2, -2.5), YELLOW), arm(at=(1.6, -3.4), scale=.8), bubble("pick it up", (4.6, -2.4), YELLOW, 28)))
            self.cue("how small can it get", FadeIn(tx("how small can it get?", 32, YELLOW, (-3.4, -3.3))))
