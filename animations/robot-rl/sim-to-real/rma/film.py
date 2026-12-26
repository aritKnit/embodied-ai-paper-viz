"""RMA: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/rma.md
Build:   python tools/build_film.py rma -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "rma"


def bars(vals, at, color=PURPLE, w=.22, gap=.32, h=1.2, outline=False):
    """A row of small signed bars: the 8 extrinsics."""
    g = VGroup()
    for i, v in enumerate(vals):
        r = Rectangle(width=w, height=max(.03, abs(v) * h), stroke_width=2 if outline else 0, stroke_color=INK, fill_color=color, fill_opacity=0 if outline else .9)
        g.add(r.move_to([at[0] + gap * (i - (len(vals) - 1) / 2), at[1] + v * h / 2, 0]))
    return g


Z = (.7, -.4, .3, -.8, .5, .9, -.3, .4)


class S01(F):
    section, heading = 1, "Same command, different world"

    def construct(self):
        t = ValueTracker(0)
        with self.beat(0):
            q = always_redraw(lambda: quad((-3.6, .5), 5 * t.get_value(), 1.4))
            self.show(Line([-6.4, -.62, 0], [-.8, -.62, 0], color=DIM, stroke_width=5), q, tx("normal ground", 32, GREEN, (-3.6, -1.2)))
            self.play(t.animate.set_value(3), run_time=3, rate_func=linear)
        with self.beat(1):
            oil = VGroup(Line([.8, -.62, 0], [6.4, -.62, 0], color=DIM, stroke_width=5), Ellipse(width=3.6, height=.28, stroke_width=0, fill_color=PURPLE, fill_opacity=.8).move_to([3.6, -.66, 0]))
            w = always_redraw(lambda: quad((3.6 + .5 * np.sin(2.2 * t.get_value()), .42 + .06 * np.sin(9 * t.get_value())), 5 * t.get_value() + .6 * np.sin(4 * t.get_value()), 1.4, tilt=.16 * np.sin(3 * t.get_value())))
            self.cue("pour oil on", FadeIn(oil, w, tx("oil", 32, PURPLE, (3.6, -1.2))))
            self.cue("The controller sends", t.animate(rate_func=linear).set_value(7), t=4)
        with self.beat(2):
            self.cue("joint encoders", FadeIn(tx("measured: joints, orientation, foot contacts", 34, GREEN, (0, -2.2))))
            self.cue("no friction sensor", FadeIn(tx("not measured: friction, payload", 34, RED, (0, -3))))
        with self.beat(3):
            self.cue("a hidden variable", FadeIn(tx("a hidden variable: we only see its consequences", 38, YELLOW, (0, 2.5))))


class S02(F):
    section, heading = 2, "First attempt: be ready for everything"

    def construct(self):
        with self.beat(0):
            for i, (n, ph) in enumerate((("friction", "random friction"), ("payload", "payload, and"), ("motor strength", "motor strength"))):
                self.cue(ph, FadeIn(box(n + ": random", (-4.4 + 4.4 * i, 2.2), 4, .9, BLUE, 32)), t=.35, lead=.1)
        p = Plot((0, 10), (0, 1.1), 9, 3, (0, -.6), "how cautious the gait is", "success (sketch)")
        with self.beat(1):
            self.cue("One reaction, for", FadeIn(p, p.fn(lambda x: np.exp(-(x - 7.6) ** 2 / 3), BLUE, 6), p.fn(lambda x: np.exp(-(x - 2.2) ** 2 / 3), GREEN, 6), tx("rubber", 32, GREEN).move_to(p.p(2.2, 1.12)), tx("ice", 32, BLUE).move_to(p.p(7.6, 1.12))))
            self.cue("has to compromise", FadeIn(p.vline(4.9, YELLOW), p.dot(4.9, np.exp(-(2.7) ** 2 / 3), YELLOW, .17)))
        with self.beat(2):
            self.cue("sixty-two point four", FadeIn(tx(r"one policy for all worlds: 62.4\%", 42, YELLOW, (0, -3.2))))


class S03(F):
    section, heading = 3, "Second attempt: identify the physics"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["recent motion", "friction, mass,\\\\motor strength", "policy"], 1.8, 3.4, 1.2, 1, [BLUE, RED, YELLOW], 36)
            self.cue("Watch the recent", FadeIn(bs[0]))
            self.cue("regress the friction", FadeIn(bs[1], ar[0]))
            self.cue("give those numbers", FadeIn(bs[2], ar[1]))
        with self.beat(1):
            self.cue("It scores", FadeIn(tx(r"56.5\%: worse than not knowing (62.4\%)", 44, RED, (0, -.2))))
        with self.beat(2):
            self.wipe()
            e = eq(r"\ddot x=\frac{k}{m}\,u", size=60, at=(-4.2, 1.9))
            self.cue("The acceleration is", Write(e))
            s = ValueTracker(0)
            mk = lambda y, w, c, n: always_redraw(lambda: VGroup(Rectangle(width=w, height=w, color=c, fill_color=c, fill_opacity=.5).move_to([-5.6 + 4.2 * s.get_value(), y + w / 2, 0]), tx(n, 28).move_to([-5.6 + 4.2 * s.get_value(), y + w / 2, 0])))
            self.cue("Now double the", FadeIn(mk(-.6, 1.0, BLUE, "1, 1"), mk(-2.8, 1.4, YELLOW, "2, 2"), *[Line([-6.4, y, 0], [0, y, 0], color=DIM) for y in (-.6, -2.8)], tx("labels: $k$, $m$", 28, DIM, (-1.6, 1.9))))
            self.until("Every trajectory is")
            self.play(s.animate.set_value(1), run_time=1.8, rate_func=rate_functions.ease_in_quad)
        with self.beat(3):
            p = Plot((0, 4), (0, 4), 4.6, 4.4, (3.9, -.2), "mass $m$", "strength $k$", xt=(1, 2, 3), yt=(1, 2, 3))
            self.show(p, p.dot(1, 1, BLUE, .13), p.dot(2, 2, YELLOW, .13), t=.5)
            self.cue("the right command is", Create(p.fn(lambda x: x, GREEN, 7)), FadeIn(tx("one world to\\\\the controller", 28, GREEN).move_to(p.p(2.7, 1.1))))
            self.cue("All we need is", Circumscribe(e, color=GREEN))
        with self.beat(4):
            self.cue("Estimate what the physics", FadeIn(tx("estimate what the physics does to your control", 38, YELLOW, (0, -3.5))))


class S04(F):
    section, heading = 4, "Proving you can't tell them apart"

    def construct(self):
        a, b = eq(r"\frac{\partial\ddot x}{\partial k}=\frac{u}{m}", size=48, color=BLUE, at=(-3.6, 2)), eq(r"\frac{\partial\ddot x}{\partial m}=-\frac{k\,u}{m^2}", size=48, color=YELLOW, at=(3.6, 2))
        with self.beat(0):
            pass
        U = (1, -.6, .4, -1.2, .8)
        with self.beat(1):
            self.cue("For strength, k", Write(a))
            self.cue("For mass, m", Write(b))
            M = VGroup(*[tx(f"${u:g}$", 36, BLUE, (-4.6, .6 - .6 * i)) for i, u in enumerate(U)], *[tx(f"${-u * .5:g}$", 36, YELLOW, (-3, .6 - .6 * i)) for i, u in enumerate(U)])
            br = VGroup(*[poly([[x + d, .95, 0], [x, .95, 0], [x, -2.15, 0], [x + d, -2.15, 0]], INK, 4) for x, d in ((-5.4, .25), (-2.2, -.25))])
            self.cue("stack those two", FadeIn(br), LaggedStart(*[FadeIn(VGroup(M[i], M[i + 5])) for i in range(5)], lag_ratio=.25), FadeIn(tx("example: $k=1$, $m=2$ (both columns $\\times\\,m$)", 26, DIM, (-3.6, -2.6))), t=1.4)
        with self.beat(2):
            o = np.array([3, -.7, 0])
            d = np.array([.9, .55, 0])
            self.show(Line(o - 2.6 * d, o + 2.6 * d, color=FAINT, stroke_width=3), Arrow(o, o + 2.2 * d, buff=0, color=BLUE, stroke_width=8), Arrow(o, o - 1.1 * d, buff=0, color=YELLOW, stroke_width=8))
            self.cue("The matrix has rank", FadeIn(tx("rank 1, two unknowns", 40, RED, (3, -2.6))))
        with self.beat(3):
            self.cue("Scale k and m", Circumscribe(M, color=RED))
        with self.beat(4):
            self.cue("the pair is unobservable", FadeIn(tx("$(k,m)$: unobservable.\\quad $k/m$: observable", 40, GREEN, (0, -3.4))))


class S05(F):
    section, heading = 5, "Phase one: cheat in simulation"

    def construct(self):
        with self.beat(0):
            pass
        rng = np.random.default_rng(6)
        S = VGroup(*[VGroup(Line([-6.4, 2.6 - .3 * i, 0], [-4.9, 2.6 - .3 * i, 0], color=FAINT, stroke_width=4), Dot([-6.4 + 1.5 * rng.random(), 2.6 - .3 * i, 0], color=BLUE, radius=.08)) for i in range(17)])
        mu, pi_ = box(r"encoder $\mu$", (-2.9, .2), 2.2, 1.2, PURPLE, 34), box(r"policy $\pi$", (3, .2), 2.2, 1.2, YELLOW, 36)
        zb = bars(Z, (0, .2))
        with self.beat(1):
            self.cue("Collect the hidden", FadeIn(S, tx("$e$: 17 facts", 32, BLUE, (-5.6, -2.75))))
            self.cue("a small encoder", FadeIn(mu, arrow((-4.7, .2), mu)))
            self.cue("these eight numbers", FadeIn(zb, tx("$z$: 8 numbers", 32, PURPLE, (0, -1.1))))
        with self.beat(2):
            self.cue("The policy receives", FadeIn(pi_, arrow((1.35, .2), pi_)))
            rb = quad((5.7, .3), .8, .75)
            self.cue("twelve target", FadeIn(rb), GrowArrow(arrow(pi_, (4.95, .2))))
            self.cue("Nobody tells z", FadeIn(tx("shaped only by the reward", 32, GREEN, (.6, 1.6))))
        with self.beat(3):
            self.cue("The reward asks", FadeIn(tx("reward: speed up to 0.35 m/s, minus penalties", 34, at=(1.4, -2))))
            self.cue("the penalties begin small", FadeIn(tx("penalties start small, or it learns to stand still", 34, YELLOW, (1.4, -2.7))))
        with self.beat(4):
            self.cue("one point two billion", FadeIn(tx("1.2 billion steps, about 1 day on one GPU", 34, GREEN, (1.4, -3.4))))
        with self.beat(5):
            self.cue("On the real robot", S.animate.set_opacity(.12), zb.animate.set_opacity(.08), t=.8)
            self.play(rb.animate.rotate(-.35).shift(DOWN * .2), run_time=.6)


class S06(F):
    section, heading = 6, "The reinforcement learning underneath"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            I = [box(n, (-4.8, y), 3.2, .85, c, 32) for n, y, c in (("state: 30", 2.1, BLUE), ("last action: 12", 1.1, DIM), ("$z$: 8", .1, PURPLE))]
            n, o = box("128\\\\128", (-.8, 1.1), 2, 1.7, YELLOW, 40), box("12 means", (3, 1.1), 2.6, 1, GREEN, 36)
            for b, ph in zip(I, ("thirty for the state", "twelve for the previous", "eight for z")):
                self.cue(ph, FadeIn(b, arrow(b, n)), t=.35, lead=.1)
            self.cue("Two hidden layers", FadeIn(n))
            self.cue("then twelve means", FadeIn(o, arrow(n, o)))
            self.cue("twenty-five thousand", FadeIn(tx(r"$\approx$ 25,000 parameters", 32, DIM, (3, .1))))
        with self.beat(2):
            self.cue("twenty times the speed", FadeIn(eq(r"20\cdot\min(v_x,\ 0.35)\ \le\ 7", size=46, color=GREEN, at=(-3, -1.4))))
            self.cue("Everything else subtracts", FadeIn(tx("minus: sideways, energy, impact, jerk, slip", 32, RED, (3.2, -1.4))))
        with self.beat(3):
            self.cue("eighty thousand steps", FadeIn(eq(r"15{,}000\times80{,}000=1.2\times10^9", size=44, at=(0, -2.4))))
            self.cue("sixteen gradient steps", FadeIn(tx("PPO, clip 0.2: 16 gradient steps, then the data is gone", 32, DIM, (0, -3.2))))
        with self.beat(4):
            self.wipe()
            bs, ar = flow(["PPO loss", r"policy $\pi$", "$z$", r"encoder $\mu$"], 1.2, 2.5, 1.2, 1, [RED, YELLOW, PURPLE, BLUE], 38)
            self.show(bs, t=.4)
            self.until("The policy gradient flows")
            for a in ar:
                self.play(GrowArrow(a.set_color(RED)), run_time=.5)
            self.cue("what about this world", FadeIn(tx("what about this world would have changed my action?", 38, YELLOW, (0, -.6))))
        with self.beat(5):
            self.wipe()
            p = Plot((0, 2400), (0, 1.05), 9, 4, (0, -.3), "iteration", "penalty multiplier", xt=(500, 1000, 2000), yt=(1,))
            self.show(p, eq(r"k_{t+1}=k_t^{\,0.997},\quad k_0=0.03", size=42, color=YELLOW, at=(0, 2.8)))
            f = lambda t: .03 ** (.997 ** t)
            self.play(Create(p.fn(f, YELLOW, 6)), run_time=1.8)
            for ph, t in (("After five hundred", 500), ("After two thousand", 2000)):
                self.cue(ph, FadeIn(p.dot(t, f(t), GREEN, .14), tx(f"{f(t):.2f}", 34, GREEN).next_to(p.p(t, f(t)), DR, buff=.15)))


class S07(F):
    section, heading = 7, "Phase two: read the world from your own errors"

    def construct(self):
        with self.beat(0):
            pass
        p = Plot((0, 50), (-1.2, 1.2), 10.5, 2.6, (0, 1.2), "last 50 steps (0.5 s)", "joint angle")
        c, a = lambda x: np.sin(.32 * x), lambda x: .72 * np.sin(.32 * x - .45)
        with self.beat(1):
            self.show(p, t=.4)
            self.play(Create(p.fn(c, BLUE, 5)), run_time=.8)
            self.play(Create(p.fn(a, YELLOW, 5)), run_time=.8)
            self.show(tx("commanded", 28, BLUE, (4.6, 2.9)), tx("actual", 28, YELLOW, (2.6, 2.9)), t=.3)
            self.cue("five and a half", FadeIn(eq(r"55\times0.1\ \text{rad}=5.5\ \text{N}\cdot\text{m}", size=42, at=(0, -.9))))
        with self.beat(2):
            self.play(LaggedStart(*[Create(Line(p.p(x, c(x)), p.p(x, a(x)), color=RED, stroke_width=4)) for x in range(1, 50)], lag_ratio=.03), run_time=1.5)
            self.cue("The robot is its", FadeIn(tx("the gap measures the world", 38, RED, (0, -1.7))))
        with self.beat(3):
            n = box(r"adaptation module $\phi$", (-3, -2.8), 4.4, 1, YELLOW, 34)
            self.cue("the adaptation module", FadeIn(n))
            tr = bars(Z, (3.2, -2.8), h=.9, outline=True)
            k = ValueTracker(0)
            g = np.array([-.3, .5, .8, .2, -.6, .1, .5, -.7])
            es = always_redraw(lambda: bars(g + (np.array(Z) - g) * k.get_value(), (3.2, -2.8), YELLOW, h=.9))
            self.cue("predicts z", FadeIn(tr, es, arrow(n, (1.7, -2.8))))
            self.cue("plain regression", k.animate.set_value(1), FadeIn(tx(r"$\|\hat z-z\|^2$", 38, GREEN, (5.8, -2.8))), t=1.4)
        with self.beat(4):
            self.cue("a learned observer", FadeIn(tx("a learned observer over a sliding window", 32, DIM, (-3.4, -3.65))))


class S08(F):
    section, heading = 8, "The data has to include the stumbles"

    def construct(self):
        f = lambda x: .5 * np.sin(.6 * x)
        xs = np.linspace(-6, 6, 60)
        tube = lambda w, o: Polygon(*[[x, f(x) + w, 0] for x in xs], *[[x, f(x) - w, 0] for x in xs[::-1]], stroke_width=0, fill_color=GREEN, fill_opacity=o)
        with self.beat(0):
            T = tube(.35, .3)
            self.show(T, curve([[x, f(x), 0] for x in xs], GREEN, 5), tx("expert states", 32, GREEN, (-4.4, 1.2)))
        with self.beat(1):
            g = lambda x: f(x) - .0135 * (x + 6) ** 2 - .12 * np.sin(2 * x)
            dr = curve([[x, g(x), 0] for x in np.linspace(-6, 6, 60)], RED, 6)
            self.cue("the robot will wobble", Create(dr), t=1.8)
            self.cue("enter states no", FadeIn(tx("no recording here", 32, RED, (3.4, -2.7))))
        with self.beat(2):
            self.cue("let the module drive", FadeIn(tx("let the module drive", 38, YELLOW, (0, 2.6))))
            pts = VGroup(*[Dot([x, g(x), 0], color=YELLOW, radius=.1) for x in np.linspace(-3, 5.8, 16)])
            self.cue("label it with the", LaggedStart(*[FadeIn(d, scale=2) for d in pts], lag_ratio=.08), t=1.3)
            w = Polygon(*[[x, f(x) + .4, 0] for x in xs], *[[x, g(x) - .4, 0] for x in xs[::-1]], stroke_width=0, fill_color=GREEN, fill_opacity=.3)
            self.cue("Its mistakes generate", Transform(T, w), t=1.2)
            self.cue("DAgger", FadeIn(tx("DAgger", 38, DIM, (-4.4, -2.7))))


class S09(F):
    section, heading = 9, "Two clocks"

    def construct(self):
        X = lambda ms: -5.4 + 11 * ms / 400
        with self.beat(0):
            pass
        with self.beat(1):
            a = VGroup(Line([X(0), 1.4, 0], [X(400), 1.4, 0], color=DIM), *[Line([X(t), 1.25, 0], [X(t), 1.55, 0], color=YELLOW, stroke_width=4) for t in range(0, 401, 10)])
            b = VGroup(Line([X(0), -.4, 0], [X(400), -.4, 0], color=DIM), *[Line([X(t), -.65, 0], [X(t), -.15, 0], color=PURPLE, stroke_width=8) for t in range(0, 401, 100)])
            self.cue("a hundred hertz", FadeIn(a, tx(r"policy $\pi$: 100 Hz", 34, YELLOW, (-4, 2.1))))
            self.cue("runs at ten", FadeIn(b, tx(r"adaptation $\phi$: 10 Hz", 34, PURPLE, (4.9, .4))))
            self.cue("The policy simply reads", LaggedStart(*[GrowArrow(Arrow([X(t), -.1, 0], [X(t + 10), 1.2, 0], buff=0, color=PURPLE, stroke_width=3)) for t in range(0, 400, 100)], lag_ratio=.3), t=1.2)
        with self.beat(2):
            z = poly([p for i, v in enumerate((.3, .32, .75, .9)) for p in ([X(100 * i), -3 + 1.6 * v, 0], [X(100 * i + 100), -3 + 1.6 * v, 0])], PURPLE, 6)
            self.cue("the same one for ten", Create(z), FadeIn(tx(r"$\hat z$, held for 10 steps", 30, PURPLE, (-4, -3.2))), t=1)
            self.cue("Fast feedback handles", FadeIn(DashedLine([X(135), 1.8, 0], [X(135), -3, 0], color=RED), tx("a slip", 30, RED, (X(135) + .7, 2.1))))
            self.cue("The slow estimate", FadeIn(tx("fast: balance. slow: surface and load.", 32, at=(2.4, -3.4))))
        with self.beat(3):
            self.cue("put the latency", FadeIn(tx("put the latency where the signal is slow", 38, GREEN, (0, 2.9))))


class S10(F):
    section, heading = 10, "Does it work?"

    def construct(self):
        with self.beat(0):
            b = VBars([("no\\\\adaptation", 52.1, DIM, "52.1"), ("system\\\\identification", 56.5, RED, "56.5"), ("robust", 62.4, BLUE, "62.4"), ("RMA", 73.5, YELLOW, "73.5"), ("expert,\\\\true $z$", 76.2, GREEN, "76.2")], (0, -.4), 1.5, 4, 2.6, 85, 30)
            self.show(tx(r"success in simulation (\%)", 32, DIM, (0, 2.9)), b.base, t=.4)
            for i, ph in ((3, "seventy-three point five"), (4, "seventy-six point two"), (2, "sixty-two point four"), (0, "fifty-two point one")):
                self.cue(ph, *b.grow(i))
            self.play(*b.grow(1), run_time=.4)
        with self.beat(1):
            self.wipe()
            A, B = Plot((0, 6), (0, 1), 9.5, 1.7, (0, 1.6), "", "foot slip (sketch)"), Plot((0, 6), (0, 1), 9.5, 1.7, (0, -1.3), "seconds", "two parts of $\\hat z$ (sketch)")
            self.show(A, B)
            sl = lambda x: .05 + .8 * np.exp(-(x - 2.4) ** 2 / .12) + .3 * np.exp(-(x - 3.1) ** 2 / .1)
            sg = lambda x, o: 1 / (1 + np.exp(-5 * (x - o)))
            self.cue("As the robot starts", Create(A.fn(sl, RED, 6)), t=1.4)
            self.cue("two components of", Create(B.fn(lambda x: .25 + .5 * sg(x, 2.9), PURPLE, 6)), Create(B.fn(lambda x: .7 - .45 * sg(x, 3), BLUE, 6)), t=1.4)
            self.cue("ninety percent", FadeIn(tx(r"oil: 90\% of trials succeed", 38, GREEN, (0, -3.2))))
        with self.beat(2):
            self.wipe()
            for i, (n, ph, c) in enumerate((("12 kg on its back, trained only up to 6", "twelve kilograms", YELLOW), ("sand, mud, tall vegetation: no failure", "it walked through sand", GREEN), (r"stairs on a trail: 70\%, never seen in simulation", "it managed seventy", BLUE))):
                self.cue(ph, FadeIn(tx(n, 42, c, (0, 1.3 - 1.1 * i))))


class S11(F):
    section, heading = 11, "The limit of feeling"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["contact", "evidence", "adaptation"], 1.4, 2.9, 1.1, 1.1, [RED, BLUE, GREEN], 40)
            self.cue("stepping on it", FadeIn(bs[0]))
            self.cue("The evidence arrives", FadeIn(bs[1], ar[0]))
            self.cue("slip a little", FadeIn(bs[2], ar[1]))
            self.cue("For a missing stair", FadeIn(tx("a missing stair: the first evidence is the fall", 38, RED, (0, -.3))))
        with self.beat(1):
            self.wipe()
            self.show(poly([[-6, -1.6, 0], [1.6, -1.6, 0], [1.6, -3, 0], [6, -3, 0]], DIM, 6), quad((-2.6, -.52), .9, 1.35))
            self.cue("also need vision", FadeIn(Polygon([-1.1, -.3, 0], [5.4, -3, 0], [1.75, -2.6, 0], stroke_width=0, fill_color=YELLOW, fill_opacity=.35), tx("vision: know before you step", 38, YELLOW, (0, 1.4))))
        with self.beat(2):
            self.wipe()
            self.cue("Train with information", FadeIn(tx("Train with what you won't have,\\\\then learn to reconstruct it.", 42, YELLOW, (0, 1.1))))
            self.cue("check whether you", FadeIn(tx("Can't identify it? Maybe you only need its effect.", 42, GREEN, (0, -1))))
