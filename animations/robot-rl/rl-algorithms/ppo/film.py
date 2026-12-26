"""PPO: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/rl-algorithms/ppo.md
Build:   python tools/build_film.py ppo -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "ppo"


class S01(F):
    section, heading = 1, "One update for all that data"

    def construct(self):
        with self.beat(0):
            bar = Rectangle(width=5, height=.8, color=BLUE, fill_color=BLUE, fill_opacity=.35).move_to([-3.4, 1.2, 0])
            n = tx("2,048 steps", 32, BLUE).move_to(bar)
            pi = box(r"policy $\pi_\theta$", (4.3, 1.2), 2.6, 1.1, YELLOW)
            bin_ = VGroup(poly([[-4.6, -1.4], [-4.3, -2.9], [-2.5, -2.9], [-2.2, -1.4]], DIM), tx("thrown away", 28, DIM, (-3.4, -3.3)))
            self.play(GrowFromEdge(bar, LEFT), FadeIn(n, pi), run_time=1.4)
            self.until("We compute a gradient")
            a = arrow(bar, pi, YELLOW, width=6)
            one = tx("one step", 30, YELLOW).next_to(a, UP, buff=.12)
            self.play(GrowArrow(a), FadeIn(one), run_time=.8)
            self.play(Indicate(pi, color=YELLOW), run_time=.7)
            self.until("throw all of it")
            self.show(bin_, t=.4)
            self.play(VGroup(bar, n).animate.scale(.3).move_to([-3.4, -2.3, 0]).set_opacity(.35), FadeOut(a, one), run_time=1)
        with self.beat(1):
            loop = VGroup(tx("supervised learning", 32, GREEN, (3.9, -.6)), *[Rectangle(width=.42, height=.7, color=GREEN, fill_opacity=.4).move_to([2 + .5 * i, -1.5, 0]) for i in range(8)],
                          tx("same data, many epochs", 28, DIM, (3.9, -2.35)))
            self.cue("In supervised", LaggedStart(*[FadeIn(m) for m in loop], lag_ratio=.1), t=1.6)
        with self.beat(2):
            self.play(FadeOut(loop), run_time=.3)
            p = Plot((-4, 4), (0, .45), 6, 2.6, (3.4, -1.5))
            old = p.fn(lambda x: bell(x, -1.2, .9), BLUE)
            lab = tx("policy that made the data", 26, BLUE).next_to(p, DOWN, buff=.1)
            self.play(FadeIn(p, lab), Create(old), run_time=1)
            self.until("After one update")
            new = old.copy().set_color(YELLOW)
            self.play(Transform(new, p.fn(lambda x: bell(x, -.8, .85), YELLOW)), run_time=.8)
            self.until("After ten updates")
            self.play(Transform(new, p.fn(lambda x: bell(x, 1.9, .6, .44), YELLOW)), run_time=1.6)
        with self.beat(3):
            self.wipe()
            l = box("TRPO: 1 careful step", (-3.4, 1.4), 4.6, 1, BLUE, 32)
            self.show(l)
            self.until("the machinery")
            g = VGroup(tx("conjugate gradient", 28, DIM), tx("line search", 28, DIM)).arrange(DOWN, buff=.2).next_to(l, DOWN, buff=.35)
            self.show(g)
            self.until("hundreds of cheap")
            r = box("wanted: hundreds of cheap ones", (3.3, 1.4), 5.4, 1, YELLOW, 32)
            many = VGroup(*[arrow((.9 + .4 * (i % 13), .3 - .55 * (i // 13)), (1.2 + .4 * (i % 13), .3 - .55 * (i // 13)), YELLOW, 0, 4) for i in range(78)])
            self.play(FadeIn(r), LaggedStart(*[FadeIn(m) for m in many], lag_ratio=.02), run_time=2)


class S02(F):
    section, heading = 2, "Attempt one: just keep going"

    def construct(self):
        with self.beat(0):
            f = eq("r", "=", r"\frac{\pi_\theta(a\mid s)}{\pi_{\text{old}}(a\mid s)}", size=52, at=(0, 2.2))
            f[0].set_color(YELLOW)
            p = Plot((-3, 3), (0, .55), 8, 3, (0, -1.1), "action $a$")
            old, new = p.fn(lambda x: bell(x, -.4, 1), BLUE), p.fn(lambda x: bell(x, .5, .85), YELLOW)
            self.play(FadeIn(p), Create(old), run_time=1)
            tag = VGroup(tx("old", 28, BLUE).move_to(p.p(-1.9, .24)), tx("new", 28, YELLOW).move_to(p.p(1.7, .35)))
            self.cue("we want to evaluate", Create(new), FadeIn(tag), t=1)
            self.cue("So weight every", Write(f), t=1.5)
            rng = np.random.default_rng(0)
            xs = rng.normal(-.4, 1, 26)
            dots = VGroup(*[Dot(p.p(np.clip(x, -2.9, 2.9), 0), radius=.07, color=BLUE) for x in xs])
            self.play(FadeIn(dots), run_time=.5)
            self.until("If the new policy")
            self.play(*[d.animate.scale(np.clip(np.sqrt(bell(x, .5, .85) / bell(x, -.4, 1)), .25, 2)).set_color(YELLOW) for d, x in zip(dots, xs)], run_time=1.3)
        with self.beat(1):
            self.wipe(keep=(f,))
            o = eq(r"L=\hat{\mathbb E}_t\big[\,r_t(\theta)\,\hat A_t\,\big]", size=48, at=(0, .6))
            self.play(Write(o), run_time=1.2)
            self.until("run many epochs")
            q = Plot((0, 4), (0, 1), 9, 2.2, (0, -1.9), "ratio $r$", xt=(1, 2, 3))
            s = ValueTracker(.04)
            h = always_redraw(lambda: q.fn(lambda x: .92 * np.exp(-(np.log(max(x, 1e-3))) ** 2 / (2 * s.get_value() ** 2)) * (.12 / max(.12, s.get_value())) ** .5, YELLOW, 5, .02, 4, 400))
            self.play(FadeIn(q, h), run_time=.5)
            self.play(s.animate.set_value(.7), run_time=2.5)
        with self.beat(2):
            self.wipe()
            b = Plot((0, 4), (-.6, 1), 5, 5, (-2.6, -.3), yt=((0, "random"),))
            self.show(b, t=.5)
            r = Rectangle(width=1.6, height=5 / 1.6 * .39, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to(b.p(2, 0), aligned_edge=UP)
            v = eq("-0.39", size=60, color=RED).next_to(r, RIGHT, buff=.35)
            self.until("It got")
            self.play(GrowFromEdge(r, UP), FadeIn(v), run_time=1)
            self.cue("Worse than random", FadeIn(tx("no clipping, no penalty", 32, at=(3.4, 1.2)), tx("Table 1", 26, DIM, (3.4, .6))))
        with self.beat(3):
            self.wipe()
            self.show(Dot([0, .3, 0], color=GREEN, radius=.2), tx("one sample", 44, GREEN, (0, -.6)))


class S03(F):
    section, heading = 3, "One good sample, too much faith"

    def construct(self):
        mu, sg = ValueTracker(0.0), ValueTracker(1.0)
        p = Plot((-3, 3), (0, 1.6), 7.2, 4.4, (-2.8, -.5), "action", xt=(-2, 0, 1, 2))
        ratio = lambda: float(bell(1, mu.get_value(), sg.get_value()) / bell(1, 0, 1))
        with self.beat(0):
            old = DashedVMobject(p.fn(lambda x: bell(x), DIM, 3), num_dashes=60)
            c = always_redraw(lambda: p.fn(lambda x: min(1.6, bell(x, mu.get_value(), sg.get_value())), BLUE, 5, n=300))
            self.play(FadeIn(p, old, c), run_time=.8)
            st = Dot(p.p(1, 0), color=GREEN, radius=.13)
            sv = DashedLine(p.p(1, 0), p.p(1, 1.6), color=GREEN, stroke_width=2)
            self.cue("We sampled an action", FadeIn(st, sv, scale=1.5))
            self.cue("Advantage", FadeIn(eq(r"\hat A=+1", size=40, color=GREEN).move_to([3.6, 2.4, 0])))
        with self.beat(1):
            v = always_redraw(lambda: eq(rf"r={ratio():.2f}", size=64, color=YELLOW).move_to([4.2, 1.1, 0]))
            m = always_redraw(lambda: eq(rf"\mu={mu.get_value():.2f}\quad\sigma={sg.get_value():.2f}", size=34, color=BLUE).move_to([4.2, .2, 0]))
            self.play(FadeIn(v, m), run_time=.5)
            self.until("Slide the mean")
            self.play(mu.animate.set_value(1), run_time=3.2)
            cap = eq(r"\max_\mu r=e^{1/2}\approx1.65", size=36, at=(4.2, -1))
            self.cue("one point six five", FadeIn(cap))
            self.until("But if the standard")
            self.play(sg.animate.set_value(.25), FadeOut(cap), run_time=4.5)
        with self.beat(2):
            t = tx("one noisy sample,\\\\treated as a fact", 36, RED, (4.2, -1.3))
            self.cue("single lucky", FadeIn(t))
            self.cue("exactly what we asked", Circumscribe(v, color=RED), t=1.2)
        with self.beat(3):
            self.play(FadeOut(t), sg.animate.set_value(.95), mu.animate.set_value(.2), run_time=1.2)
            self.cue("thank you", FadeIn(tx("``Thank you, that's enough.''", 36, YELLOW, (4.0, -1.3))), t=.5)


class S04(F):
    section, heading = 4, "Attempt two: charge for it"

    def construct(self):
        with self.beat(0):
            f = eq(r"L=\hat{\mathbb E}_t\big[", r"r_t\hat A_t", "-", r"\beta", r"\,KL", r"\big]", size=54, at=(0, 2.2))
            f[3].set_color(YELLOW), f[4].set_color(RED)
            self.play(Write(f[:2]), run_time=1)
            self.cue("Subtract the KL", Write(f[2:]), t=1.2)
        with self.beat(1):
            q = tx(r"which $\beta$?", 40, YELLOW, (0, .9))
            self.show(q)
            nl = NumberLine([-1, 2, 1], length=8, color=DIM, include_ticks=False).move_to([0, -1, 0])
            pts = VGroup(*[VGroup(Dot(nl.n2p(np.log10(b)), color=YELLOW, radius=.12), tx(f"{b:g}", 32).next_to(nl.n2p(np.log10(b)), DOWN, buff=.25)) for b in (.3, 1, 3, 10)])
            self.cue("from zero point three", FadeIn(nl), LaggedStart(*[FadeIn(x) for x in pts], lag_ratio=.3), t=1.4)
            self.cue("none of them is best", FadeIn(tx("all learn, none is right for every task", 32, DIM, (0, -2.5))))
        with self.beat(2):
            self.wipe(keep=(f,))
            p = Plot((0, 20), (0, 2.5), 7.5, 3.8, (-2.7, -1), "round", "KL")
            band = Rectangle(width=7.5, height=3.8 / 2.5 * (1.5 - 1 / 1.5), stroke_width=0, fill_color=GREEN, fill_opacity=.2).move_to(p.p(10, (1.5 + 1 / 1.5) / 2))
            tl = tx("target", 28, GREEN).next_to(band, RIGHT, buff=.15)
            self.play(FadeIn(p, band, tl), run_time=.6)
            kl, beta, k, b = [], [], .35, 1.0
            rng = np.random.default_rng(6)
            for i in range(21):
                k = (1.05 + .055 * i) / b ** .9 * (1 + .18 * rng.normal())
                kl.append(np.clip(k, .1, 2.45))
                if k < 1 / 1.5:
                    b /= 2
                elif k > 1.5:
                    b *= 2
                beta.append(b)
            tr = p.line(range(21), kl, YELLOW, 4)
            r1 = eq(r"d<d_{\text{targ}}/1.5:\ \beta\leftarrow\beta/2", size=34, at=(4.6, .6))
            r2 = eq(r"d>1.5\,d_{\text{targ}}:\ \beta\leftarrow2\beta", size=34, at=(4.6, -.3))
            self.cue("If it's well below", FadeIn(r1))
            self.cue("If it's well above", FadeIn(r2))
            self.until("crude thermostat")
            self.play(Create(tr), run_time=2.2, rate_func=linear)
            s = VGroup(tx("adaptive", 30), eq("0.74", size=40, color=GREEN), tx("best fixed", 30), eq("0.72", size=40, color=DIM)).arrange_in_grid(2, 2, buff=(.4, .25)).move_to([4.7, -2.3, 0])
            self.cue("Its best score", FadeIn(s))
        with self.beat(3):
            pass


class S05(F):
    section, heading = 5, "The clip"

    def construct(self):
        with self.beat(0):
            self.show(tx("Don't charge for going too far.", 44, DIM, (0, .5)))
            self.cue("stop paying", FadeIn(tx("Stop paying for it.", 52, YELLOW, (0, -.5))))
        self.wipe()
        d = 1 - np.sqrt(1 - 2 * np.log(1.2))
        rr = lambda m: np.exp(m - m * m / 2)
        with self.beat(1):
            f = eq(r"L=\min\big(r\hat A,\ \text{clip}(r,\,0.8,\,1.2)\,\hat A\big)", size=46, at=(0, 2.5))
            self.play(Write(f), run_time=1.6)
            p = Plot((0, 1), (.9, 1.75), 5.6, 3.6, (3.2, -.9), r"mean $\mu$", "objective", xt=((d, "0.20"), 1), yt=(1, 1.2, 1.65), fmt="{:g}")
            g = Plot((-3, 3), (0, .45), 5.4, 3, (-3.6, -1.1), "action", xt=(0, 1))
            mu = ValueTracker(0)
            c = always_redraw(lambda: g.fn(lambda x: bell(x, mu.get_value()), BLUE, 5))
            gh = DashedVMobject(p.fn(rr, DIM, 3), num_dashes=40)
            star = Dot(g.p(1, 0), color=GREEN, radius=.12)
            self.until("go back to our lucky")
            self.play(FadeIn(p, g, c, star), run_time=.7)
            dot = always_redraw(lambda: Dot(p.p(mu.get_value(), min(1.2, rr(mu.get_value()))), color=YELLOW, radius=.12))
            tr = TracedPath(dot.get_center, stroke_color=YELLOW, stroke_width=6)
            self.add(tr, dot)
            self.until("the objective rises")
            self.play(mu.animate.set_value(d), run_time=2.6)
            self.until("After that")
            flat = Line(p.p(d, 1.2), p.p(1, 1.2), color=YELLOW, stroke_width=6)
            self.play(Create(flat), FadeIn(gh), run_time=1.2)
            self.cue("No slope", FadeIn(tx("no gradient", 32, YELLOW).next_to(flat, DOWN, buff=.25)))
        with self.beat(2):
            c.clear_updaters()
            g2 = Plot((-.3, .3), (0, 4.5), 5.4, 3, (-3.6, -1.1), "action", xt=(0, .1))
            n2 = eq(r"\sigma=0.1:\ \text{stops at }\mu=0.02", size=36, color=BLUE, at=(-3.6, 1.35))
            self.until("If the standard deviation had")
            self.play(FadeOut(g, c, star), FadeIn(g2), Create(g2.fn(lambda x: bell(x, .02, .1), BLUE, 5)), FadeIn(n2), FadeIn(Dot(g2.p(.1, 0), color=GREEN, radius=.12)), run_time=1)
            self.until("The limit is set in")
            self.play(FadeIn(tx("a limit on probabilities, not on weights", 34, YELLOW, (0, -3.55))), VGroup(p, g2).animate.shift(UP * 0), run_time=.6)
        with self.beat(3):
            self.wipe(keep=(f,))
            k = eq(r"KL=\tfrac12\Big(\frac{\Delta\mu}{\sigma}\Big)^2=\tfrac12\cdot0.203^2\approx0.02", size=50, at=(0, .5))
            self.play(Write(k), run_time=1.5)
            self.cue("So a clip", FadeIn(tx("a trust region in disguise, one sample at a time", 38, YELLOW, (0, -1.4))))


class S06(F):
    section, heading = 6, "Four cases, and one surprise"

    def construct(self):
        ps, live, flat = [], [], []
        for y, A in ((1.2, 1), (-2.1, -1)):
            p = Plot((0, 2), (0, 2) if A > 0 else (-2, 0), 5.2, 2.2, (-.6, y), xt=((.8, "0.8"), (1.2, "1.2")) if A > 0 else ())
            ps.append(p)
            L = (lambda r: min(r, np.clip(r, .8, 1.2))) if A > 0 else (lambda r: min(-r, -np.clip(r, .8, 1.2)))
            rng = ((0, 1.2), (1.2, 2)) if A > 0 else ((.8, 2), (0, .8))
            live.append(p.fn(L, GREEN, 6, *rng[0]))
            flat.append(p.fn(L, DIM, 6, *rng[1]))
        names = VGroup(tx(r"good action, $\hat A>0$", 32, GREEN, (-5.2, 1.4)), tx(r"bad action, $\hat A<0$", 32, RED, (-5.2, -1.8)))
        xl = tx("ratio $r$", 28, DIM, (3.0, .1))
        with self.beat(0):
            self.play(FadeIn(*ps, names, xl), run_time=1)
            self.play(*[Create(m) for m in (*live, *flat)], run_time=2)
        with self.beat(1):
            a = tx("rewarded enough", 30, DIM, (4.4, 1.75))
            b = tx("avoided enough", 30, DIM, (4.4, -1.35))
            self.play(Indicate(flat[0], color=YELLOW, scale_factor=1), FadeIn(a), run_time=1)
            self.until("Bad action")
            self.play(Indicate(flat[1], color=YELLOW, scale_factor=1), FadeIn(b), run_time=1)
        with self.beat(2):
            self.until("the gradient stays")
            self.play(*[Indicate(m, color=YELLOW, scale_factor=1) for m in live], run_time=1.2)
            self.cue("more pessimistic", FadeIn(tx("the minimum keeps\\\\mistakes visible", 32, GREEN, (4.7, -2.6))))
        with self.beat(3):
            self.wipe()
            p = Plot((.4, 1.8), (.3, 1.4), 8.5, 3.6, (-.6, -.3), "ratio $r$", xt=((.8, "0.8"), 1, (1.2, "1.2"), 1.5))
            c = VGroup(p.fn(lambda r: r, GREEN, 6, .4, 1.2), p.fn(lambda r: 1.2, DIM, 6, 1.2, 1.8))
            d = Dot(p.p(1, 1), color=YELLOW, radius=.15)
            self.play(FadeIn(p, c, d), run_time=.7)
            self.cue("removes the reward", FadeIn(tx("no wall here, only no more reward", 32, YELLOW).move_to(p.p(1.35, 1.5))))
            self.until("One large minibatch")
            self.play(d.animate(path_arc=-.8).move_to(p.p(1.5, 1.2)), run_time=1.2)
            self.cue("nothing in this term", FadeIn(tx("nothing pulls it back", 32, RED).next_to(d, DOWN, buff=.35)))
            self.cue("watch the KL", FadeIn(tx("in practice: watch the KL, stop the epochs early", 34, at=(0, -3.4))))


class S07(F):
    section, heading = 7, "The whole policy, and the whole loss"

    def net(self, x, y, out, col, name):
        cols = VGroup(*[VGroup(*[Circle(radius=.1, color=c, fill_opacity=.5, stroke_width=2).move_to([x + dx, y + (k - (n - 1) / 2) * .3, 0]) for k in range(n)])
                        for dx, n, c in ((0, 4, DIM), (1.1, 6, col), (2.2, 6, col), (3.3, out, col))])
        ln = VGroup(*[Line(a.get_center(), b.get_center(), color=FAINT, stroke_width=1) for l, m in zip(cols[:-1], cols[1:]) for a in l for b in m])
        return VGroup(ln, cols, tx("64", 24, DIM, (x + 1.1, y + 1.1)), tx("64", 24, DIM, (x + 2.2, y + 1.1)), tx(name, 32, col, (x + 1.65, y - 1.25)))

    def construct(self):
        with self.beat(0):
            a = self.net(-6.2, 1.2, 2, YELLOW, r"policy: mean $\mu(s)$")
            self.play(FadeIn(a), run_time=1)
            sd = eq(r"\sigma\ \text{free, not a function of }s", size=34, color=YELLOW, at=(1.2, 1.9))
            self.cue("The standard deviations", FadeIn(sd))
            r = eq(r"r=\exp\big(\log\pi_\theta-\log\pi_{\text{old}}\big)", size=42, at=(1.9, .8))
            self.cue("so the ratio is exact", Write(r), t=1.5)
        with self.beat(1):
            b = self.net(-6.2, -1.9, 1, BLUE, "value $V(s)$")
            self.play(FadeIn(b), run_time=.9)
            self.cue("squared error", FadeIn(eq(r"\big(V(s)-V^{\text{targ}}\big)^2", size=42, color=BLUE, at=(1.2, -1.6))))
        with self.beat(2):
            self.wipe()
            t = eq("L=", r"\hat{\mathbb E}\Big[\,L^{CLIP}", r"-\,c_1(V-V^{\text{targ}})^2", r"+\,c_2\,\mathcal H[\pi]", r"\Big]", size=48, at=(0, 1.8))
            t[1].set_color(YELLOW), t[2].set_color(BLUE), t[3].set_color(PURPLE)
            self.play(Write(t), run_time=1.6)
            tb = table([("", "value loss shared", "entropy bonus"), ("Atari", ("$c_1=1$", BLUE), ("$c_2=0.01$", PURPLE)), ("Robots", ("separate network", DIM), ("none", DIM))], (0, -.8), (2.2, 4, 3.4), .9, 34)
            self.until("There's also")
            self.show(tb[0], tb[1])
            self.cue("On the robot tasks", FadeIn(tb[2]))
        with self.beat(3):
            self.wipe()
            fr, c = code("loss = -(clip_obj - c1*vf + c2*entropy)", "loss.backward()", "adam.step()", size=30, at=(0, .3), buff=.5)
            self.play(FadeIn(fr), run_time=.3)
            for ph, l in zip(("Compute the loss", "call backward", "step Adam"), c):
                self.cue(ph, FadeIn(l, shift=RIGHT * .2), t=.4)


class S08(F):
    section, heading = 8, "Count a run"

    def construct(self):
        with self.beat(0):
            self.show(tx("one PPO run, in numbers", 48, YELLOW))
        self.wipe()
        with self.beat(1):
            steps = tx("2,048 steps", 36, BLUE, (-5, 2.3))
            self.show(steps)
            self.cue("Compute advantages", FadeIn(tx(r"$\to$ GAE", 36, at=(-2.8, 2.3))))
            self.cue("Split into", FadeIn(tx(r"$\to$ 32 minibatches of 64", 36, at=(1, 2.3))))
            g = grid(10, 32, .3, (-.4, -.5), FAINT)
            lab = VGroup(tx("32 minibatches", 28, DIM).next_to(g, UP, buff=.15), tx("10 epochs", 28, DIM).rotate(PI / 2).next_to(g, LEFT, buff=.2))
            self.play(FadeIn(g, lab), run_time=.6)
            self.until("Go through them")
            self.play(LaggedStart(*[s.animate.set_fill(YELLOW, .8) for s in g], lag_ratio=.02), run_time=3)
            self.cue("Three hundred and twenty", FadeIn(tx("320 gradient steps", 40, YELLOW, (-2.2, -2.8))))
            self.cue("TRPO took one", FadeIn(tx("TRPO: 1", 40, BLUE, (3, -2.8))))
        with self.beat(2):
            self.wipe()
            t = VGroup(eq(r"\frac{1{,}000{,}000}{2{,}048}", r"\approx488\ \text{batches}", size=48), eq(r"488\times320", r"=156{,}160\ \text{updates}", size=48)).arrange(DOWN, buff=.7).move_to([0, .8, 0])
            t[0][1].set_color(YELLOW), t[1][1].set_color(YELLOW)
            self.play(Write(t[0]), run_time=1.2)
            self.cue("So about a hundred", Write(t[1]), t=1.2)
            self.cue("Each sample", FadeIn(tx("every sample used 10 times, then gone", 34, DIM, (0, -1.8))))
        with self.beat(3):
            self.wipe()
            self.until("On a real robot")
            c = Circle(radius=1.5, color=INK, stroke_width=5).move_to([-3.6, 0, 0])
            h = Line(c.get_center(), c.get_center() + UP * 1.2, color=YELLOW, stroke_width=6)
            tt = big("13.9 h", "1M steps at 20 Hz", YELLOW, (2.4, .5), 90)
            self.play(Create(c), FadeIn(h), run_time=.5)
            self.play(Rotate(h, -TAU * 13.9 / 12, about_point=c.get_center()), FadeIn(tt), run_time=2.5)
            self.cue("workhorse of simulation", FadeIn(tx("so: thousands of simulated robots", 34, GREEN, (2.4, -1.6))))


class S09(F):
    section, heading = 9, "The evidence"

    def construct(self):
        with self.beat(0):
            sc = 2.6
            base = Line([-5.8, -.6, 0], [5.8, -.6, 0], color=DIM, stroke_width=2)
            t = tx("score: 0 = random, 1 = best setting; 7 tasks, 3 seeds", 30, DIM, (0, 2.7))
            self.play(FadeIn(base, t), run_time=.6)
            for ph, x, n, v, c in (("Clipping at", -3.8, "clip 0.2", .82, GREEN), ("The best adaptive", 0, "adaptive KL", .74, BLUE), ("No constraint", 3.8, "no constraint", -.39, RED)):
                r = Rectangle(width=1.7, height=abs(v) * sc, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, -.6, 0], aligned_edge=DOWN if v > 0 else UP)
                self.until(ph)
                self.play(GrowFromEdge(r, DOWN if v > 0 else UP), FadeIn(tx(n, 32).next_to([x, -.6, 0], DOWN if v > 0 else UP, buff=.2)), FadeIn(eq(f"{v:.2f}", size=44, color=c).next_to(r, UP if v > 0 else DOWN, buff=.15)), run_time=1)
        with self.beat(1):
            self.wipe()
            b = VBars([(r"$\epsilon=0.1$", .76, GREEN, "0.76"), (r"$\epsilon=0.2$", .82, GREEN, "0.82"), (r"$\epsilon=0.3$", .70, GREEN, "0.70")], (0, -.2), 1.5, 4, 3)
            self.until("Clip at zero")
            for i in range(3):
                self.play(*b.grow(i), run_time=.6)
        with self.beat(2):
            self.wipe()

            def stack(y, name, vals):
                tot, x, g = 49, -3.4, VGroup(tx(name, 32).move_to([-3.8, y, 0], aligned_edge=RIGHT))
                for n, v, c in vals:
                    r = Rectangle(width=9.4 * v / tot, height=.9, color=BG, stroke_width=3, fill_color=c, fill_opacity=.85).move_to([x, y, 0], aligned_edge=LEFT)
                    g.add(VGroup(r, tx(f"{n} {v}" if v > 3 else f"{v}", 28, BG).move_to(r)))
                    x += 9.4 * v / tot
                return g
            a = stack(1.2, "all of training", (("PPO", 30, YELLOW), ("ACER", 18, BLUE), ("A2C", 1, DIM)))
            b = stack(-.8, "last 100 episodes", (("PPO", 19, YELLOW), ("ACER", 28, BLUE), ("tie", 1, INK), ("A2C", 1, DIM)))
            self.show(tx("49 Atari games: who wins?", 36, at=(0, 2.6)))
            self.cue("Judged by average", FadeIn(a))
            self.cue("Judged only", FadeIn(b))
            self.cue("So PPO learns fast", FadeIn(tx("learns fast, doesn't always finish highest", 34, YELLOW, (0, -2.5))))


class S10(F):
    section, heading = 10, "What to remember"

    def construct(self):
        with self.beat(0):
            l = lines("no guarantee", "hungry for fresh data", "learns only from its own attempts", size=40, at=(0, .3), buff=.7)
            for ph, m in zip(("There's no guarantee", "The method is still", "And it learns only"), l):
                self.cue(ph, FadeIn(m, shift=RIGHT * .3))
        with self.beat(1):
            self.wipe()
            hub = box("PPO", (0, 1.7), 2.4, 1.1, YELLOW, 44)
            self.show(hub)
            q = quad((-4.6, -1.2), .8, 1.1)
            grp = VGroup(*[quad((-1.3 + 1.35 * i, -.8 - .9 * j), .7 * i + j, .5) for i in range(3) for j in range(2)])
            h = VGroup(hand((4.7, -1.7), .3, 1.1), cube3((4.6, -.55), .5))
            for ph, m, n, x in (("The adaptation policy", q, "RMA", -4.6), ("the walking robots", grp, "Legged Gym", 0), ("the hand that", h, "Dactyl", 4.7)):
                self.cue(ph, FadeIn(m), FadeIn(tx(n, 32, YELLOW, (x, -3.1))), Create(Line(hub.get_bottom(), [x, .25, 0], color=FAINT, stroke_width=3)))
        with self.beat(2):
            self.wipe()
            p = Plot((.4, 1.8), (.3, 1.4), 8, 3.4, (0, -.6), "ratio $r$", xt=(1, (1.2, "1.2")))
            c = VGroup(p.fn(lambda r: r, YELLOW, 7, .4, 1.2), p.fn(lambda r: 1.2, YELLOW, 7, 1.2, 1.8))
            self.show(p)
            self.play(Create(c[0]), run_time=1.6, rate_func=linear)
            self.cue("Just stop rewarding", Create(c[1]), t=1.2)
            self.play(FadeIn(tx("changed enough", 34, YELLOW).move_to(p.p(1.5, 1.32))), run_time=.5)
        with self.beat(3):
            self.wipe()
            o = Dot([0, 2.2, 0], color=INK, radius=.12)
            l, r = curve([[0, 2.2], [-.6, 1.2], [-3.4, .4]], YELLOW, 6), curve([[0, 2.2], [.6, 1.2], [3.4, .4]], BLUE, 6)
            self.play(FadeIn(o), Create(l), FadeIn(lines(("fresh data, simple", YELLOW), ("PPO", YELLOW), at=(-3.6, -.5), left=False)), run_time=1)
            self.play(Create(r), FadeIn(lines(("old data, needs a critic", BLUE), ("DDPG", BLUE), at=(3.6, -.5), left=False)), run_time=1)
