"""Drawing kit shared by the narrated films: equations, plots, charts, diagrams and robot sketches.

Every film does `from animations.common.kit import *`. That also brings in manim and numpy.
Coordinates: the frame is 14.2 wide and 8 high. The heading uses y > 3.2, so content lives in y from -3.6 to 3.1.
"""
import numpy as np
from manim import *  # noqa: F401,F403

from .narrated import NarratedScene, T  # noqa: F401
from .style import BG, BLUE, DIM, GREEN, INK, PURPLE, RED, TEAL, YELLOW

FAINT = "#374151"
PANEL = "#161b22"
CODE = "JetBrains Mono"


# ---- text and equations ---------------------------------------------------------------------
def eq(*tex, size=40, color=INK, at=None, **kw):
    m = MathTex(*tex, font_size=size, color=color, **kw)
    return m if at is None else m.move_to([*at, 0])


def tx(text, size=32, color=INK, at=None, **kw):
    m = T(text, size, color, **kw)
    return m if at is None else m.move_to([*at, 0])


def lines(*rows, size=32, color=INK, at=(0, 0), buff=.3, left=True):
    """Several text rows. A row can be a string or a (string, colour) pair."""
    g = VGroup(*[tx(r, size, color) if isinstance(r, str) else tx(r[0], size, r[1]) for r in rows])
    return g.arrange(DOWN, buff=buff, **({"aligned_edge": LEFT} if left else {})).move_to([*at, 0])


def code(*rows, size=22, at=(0, 0), buff=.26):
    """Code lines on a panel. Returns (panel, lines) so lines can appear one at a time."""
    g = VGroup()
    for r in rows:
        body = r.lstrip()
        t = Text(body or ".", font=CODE, font_size=size, color=INK)
        t.indent = len(r) - len(body)
        g.add(t)
    g.arrange(DOWN, buff=buff, aligned_edge=LEFT)
    for t in g:
        t.shift(RIGHT * t.indent * size * .0085)
    g.move_to([*at, 0])
    return SurroundingRectangle(g, color=FAINT, fill_color=PANEL, fill_opacity=1, buff=.35, corner_radius=.12), g


def big(value, label="", color=GREEN, at=(0, 0), size=96, sub=34):
    g = VGroup(tx(value, size, color))
    if label:
        g.add(tx(label, sub))
        g.arrange(DOWN, buff=.35)
    return g.move_to([*at, 0])


# ---- curves, axes, plots --------------------------------------------------------------------
def curve(pts, color=INK, width=4, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return m.set_points_smoothly([np.array([*p[:2], 0.0]) for p in pts])


def poly(pts, color=INK, width=4, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return m.set_points_as_corners([np.array([*p[:2], 0.0]) for p in pts])


class Plot(VGroup):
    """Axes with optional ticks and labels. `line(xs, ys)` and `fn(f)` return curves in its coordinates."""

    def __init__(self, xr, yr, w=5.5, h=3.4, at=(0, 0), x="", y="", xt=(), yt=(), size=26, fmt="{:g}"):
        super().__init__()
        self.xr, self.yr = xr, yr
        self.ax = Axes(x_range=[*xr, xr[1] - xr[0]], y_range=[*yr, yr[1] - yr[0]], x_length=w, y_length=h, tips=False,
                       axis_config={"color": DIM, "stroke_width": 2, "include_ticks": False}).move_to([*at, 0])
        self.add(self.ax)
        if xr[0] < 0 and not y and not yt:   # nothing to read on the vertical axis
            self.ax.y_axis.set_opacity(0)
        x0, y0 = min(max(0, xr[0]), xr[1]), min(max(0, yr[0]), yr[1])
        for v in xt:
            v, s = v if isinstance(v, tuple) else (v, fmt.format(v))
            p = self.p(v, y0)
            self.add(Line(p + UP * .06, p + DOWN * .06, color=DIM, stroke_width=2), tx(s, size, DIM).next_to(p, DOWN, buff=.14))
        for v in yt:
            v, s = v if isinstance(v, tuple) else (v, fmt.format(v))
            p = self.p(x0, v)
            self.add(Line(p + LEFT * .06, p + RIGHT * .06, color=DIM, stroke_width=2), tx(s, size, DIM).next_to(p, LEFT, buff=.14))
        if x:
            self.add(tx(x, size + 2, DIM).next_to(self.p((xr[0] + xr[1]) / 2, yr[0]), DOWN, buff=.5 if xt else .22))
        if y:
            t = tx(y, size + 2, DIM)
            t.next_to(self.p(x0, yr[1]), UP, buff=.12)
            self.add(t.shift(RIGHT * max(0, self.p(x0, 0)[0] - .5 - t.get_left()[0])))

    def p(self, x, y):
        return self.ax.c2p(x, y)

    def fn(self, f, color=INK, width=4, lo=None, hi=None, n=160):
        xs = np.linspace(self.xr[0] if lo is None else lo, self.xr[1] if hi is None else hi, n)
        return poly([self.p(v, f(v)) for v in xs], color, width)

    def line(self, xs, ys, color=INK, width=4):
        return poly([self.p(a, b) for a, b in zip(xs, ys)], color, width)

    def dot(self, x, y, color=YELLOW, r=.1):
        return Dot(self.p(x, y), color=color, radius=r)

    def hline(self, y, color=DIM, dash=True):
        return (DashedLine if dash else Line)(self.p(self.xr[0], y), self.p(self.xr[1], y), color=color, stroke_width=3)

    def vline(self, x, color=DIM, dash=True):
        return (DashedLine if dash else Line)(self.p(x, self.yr[0]), self.p(x, self.yr[1]), color=color, stroke_width=3)

    def area(self, xs, ys, color, opacity=.25):
        b = min(max(0, self.yr[0]), self.yr[1])
        return VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity).set_points_as_corners(
            [self.p(xs[0], b), *[self.p(a, c) for a, c in zip(xs, ys)], self.p(xs[-1], b), self.p(xs[0], b)])


def bell(x, m=0.0, s=1.0, peak=None):
    """Gaussian density, or a bump of height `peak`."""
    return (1 / (s * np.sqrt(2 * np.pi)) if peak is None else peak) * np.exp(-(np.asarray(x) - m) ** 2 / (2 * s * s))


# ---- charts ---------------------------------------------------------------------------------
class HBars(VGroup):
    """Horizontal bars. rows = [(name, value, colour, shown text)]. Reveal one with `scene.play(*bars.grow(i))`."""

    def __init__(self, rows, at=(0, 0), w=6.0, h=.42, gap=.95, vmax=1.0, size=30, name_w=None):
        super().__init__()
        self.rows = []
        names = VGroup(*[tx(r[0], size) for r in rows])
        nw = name_w or max(n.width for n in names) + .3
        for i, r in enumerate(rows):
            name, v, c = r[:3]
            y = -i * gap
            n = names[i].move_to([nw - .3, y, 0], aligned_edge=RIGHT)
            track = Line([nw, y - h * .75, 0], [nw, y + h * .75, 0], color=FAINT, stroke_width=2)
            bar = Rectangle(width=max(.02, abs(v) / vmax * w), height=h, stroke_width=0, fill_color=c, fill_opacity=.9)
            bar.move_to([nw, y, 0], aligned_edge=LEFT if v >= 0 else RIGHT)
            val = tx(r[3] if len(r) > 3 else f"{v:g}", size + 2, c)
            val.next_to(bar, RIGHT, buff=.18) if v >= 0 else val.next_to([nw, y, 0], RIGHT, buff=.18)
            self.rows.append((n, track, bar, val, v))
            self.add(n, track, bar, val)
        self.move_to([*at, 0])

    def grow(self, i):
        n, t, b, v, x = self.rows[i]
        return [FadeIn(n), FadeIn(t), GrowFromEdge(b, LEFT if x >= 0 else RIGHT), FadeIn(v)]


class VBars(VGroup):
    """Vertical bars on a baseline. rows = [(name, value, colour, shown text)]."""

    def __init__(self, rows, at=(0, 0), w=1.2, h=3.4, gap=2.2, vmax=1.0, size=28):
        super().__init__()
        self.rows = []
        n = len(rows)
        base = Line([-gap * n / 2, 0, 0], [gap * n / 2, 0, 0], color=DIM, stroke_width=2)
        self.base = base
        self.add(base)
        for i, r in enumerate(rows):
            name, v, c = r[:3]
            x = (i - (n - 1) / 2) * gap
            bar = Rectangle(width=w, height=max(.02, abs(v) / vmax * h), stroke_width=0, fill_color=c, fill_opacity=.9)
            bar.move_to([x, 0, 0], aligned_edge=DOWN if v >= 0 else UP)
            nm = tx(name, size).next_to([x, 0, 0], DOWN if v >= 0 else UP, buff=.2)
            val = tx(r[3] if len(r) > 3 else f"{v:g}", size + 4, c).next_to(bar, UP if v >= 0 else DOWN, buff=.12)
            self.rows.append((nm, bar, val, v))
            self.add(nm, bar, val)
        self.move_to([*at, 0])

    def grow(self, i):
        nm, b, val, v = self.rows[i]
        return [FadeIn(nm), GrowFromEdge(b, DOWN if v >= 0 else UP), FadeIn(val)]


# ---- diagrams -------------------------------------------------------------------------------
def box(text, at=(0, 0), w=2.4, h=1.0, color=INK, size=28, fill=PANEL):
    r = RoundedRectangle(width=w, height=h, corner_radius=.12, color=color, fill_color=fill, fill_opacity=1, stroke_width=3)
    t = tx(text, size)
    if t.width > w - .2:
        t.scale_to_fit_width(w - .2)
    return VGroup(r, t).move_to([*at, 0])


def arrow(a, b, color=DIM, buff=.1, width=4, **kw):
    """Arrow between mobjects (edge to edge) or points."""
    pa = a.get_center() if isinstance(a, Mobject) else np.array([*a[:2], 0.0])
    pb = b.get_center() if isinstance(b, Mobject) else np.array([*b[:2], 0.0])
    d = pb - pa

    def edge(m, p, s):
        if not isinstance(m, Mobject):
            return p
        u = s * d / np.linalg.norm(d)
        k = min(m.width / 2 / abs(u[0]) if abs(u[0]) > 1e-6 else 99, m.height / 2 / abs(u[1]) if abs(u[1]) > 1e-6 else 99)
        return p + u * k
    return Arrow(edge(a, pa, 1), edge(b, pb, -1), buff=buff, color=color, stroke_width=width, max_tip_length_to_length_ratio=.25, tip_length=.2, **kw)


def flow(names, y=0.0, w=2.2, h=1.0, gap=.6, colors=None, size=28, x=0.0):
    """Boxes in a row with arrows. Returns (boxes, arrows)."""
    n = len(names)
    total = n * w + (n - 1) * gap
    bs = VGroup(*[box(t, (x - total / 2 + w / 2 + i * (w + gap), y), w, h, (colors or [INK] * n)[i], size) for i, t in enumerate(names)])
    return bs, VGroup(*[arrow(a, b, buff=.06) for a, b in zip(bs[:-1], bs[1:])])


def ring(names, at=(0, 0), rx=3.6, ry=1.9, w=2.3, h=.85, colors=None, size=26, start=PI / 2):
    """Boxes on an ellipse, clockwise, with arrows. Returns (boxes, arrows)."""
    n = len(names)
    ang = [start - TAU * i / n for i in range(n)]
    bs = VGroup(*[box(t, (at[0] + rx * np.cos(a), at[1] + ry * np.sin(a)), w, h, (colors or [INK] * n)[i], size) for i, (t, a) in enumerate(zip(names, ang))])
    return bs, VGroup(*[arrow(bs[i], bs[(i + 1) % n], buff=.08) for i in range(n)])


def grid(rows, cols, cell=.4, at=(0, 0), color=FAINT, fill=None, opacity=.8, gap=.06):
    g = VGroup(*[Square(cell - gap, color=color, stroke_width=1.5, fill_color=fill or color, fill_opacity=opacity if fill else 0)
                 .move_to([c * cell, -r * cell, 0]) for r in range(rows) for c in range(cols)])
    return g.move_to([*at, 0])


def table(rows, at=(0, 0), colw=2.6, rowh=.75, size=30, head=DIM, first=None):
    """rows of strings or (string, colour). Returns a VGroup of row VGroups; the first row is the header."""
    n = len(rows[0])
    ws = colw if isinstance(colw, (list, tuple)) else [colw] * n
    xs = np.cumsum([0, *ws])
    out = VGroup()
    for i, r in enumerate(rows):
        g = VGroup()
        for j, c in enumerate(r):
            s, col = c if isinstance(c, tuple) else (c, head if i == 0 else INK)
            m = tx(s, size, col)
            m.move_to([xs[j], -i * rowh, 0], aligned_edge=LEFT) if j == 0 else m.move_to([(xs[j] + xs[j + 1]) / 2, -i * rowh, 0])
            g.add(m)
        out.add(g)
    out[0].add(Line([0, -rowh / 2, 0], [xs[-1], -rowh / 2, 0], color=FAINT))
    return out.move_to([*at, 0])


def tick(at, color=GREEN, s=1.0):
    x, y = at
    return VMobject(stroke_color=color, stroke_width=8).set_points_as_corners([[x - .22 * s, y, 0], [x - .05 * s, y - .2 * s, 0], [x + .28 * s, y + .24 * s, 0]])


def cross(at, color=RED, s=1.0):
    x, y = at
    d = .2 * s
    return VGroup(Line([x - d, y - d, 0], [x + d, y + d, 0]), Line([x - d, y + d, 0], [x + d, y - d, 0])).set_stroke(color, 8)


def veil(mob, opacity=.8):
    """Dim whatever is behind it. set_opacity would also fill in open curves."""
    return SurroundingRectangle(mob, buff=.05, stroke_width=0, fill_color=BG, fill_opacity=opacity)


def meter(value, at=(0, 0), w=3.0, vmax=1.0, color=YELLOW, label="", fmt="{:.2f}", h=.3):
    """A bar and number that follow a ValueTracker."""
    x, y = at
    frame = Rectangle(width=w, height=h, color=FAINT, stroke_width=2).move_to([x, y, 0])
    bar = always_redraw(lambda: Rectangle(width=max(.01, min(1, value.get_value() / vmax) * w), height=h, stroke_width=0, fill_color=color,
                                          fill_opacity=.9).move_to(frame.get_left(), aligned_edge=LEFT))
    num = always_redraw(lambda: eq(fmt.format(value.get_value()), size=34, color=color).next_to(frame, RIGHT, buff=.2))
    g = VGroup(frame, bar, num)
    if label:
        g.add(tx(label, 28).next_to(frame, UP, buff=.15))
    return g


# ---- robots ---------------------------------------------------------------------------------
def limb(a, b, color=INK, width=9):
    return Line([*a, 0], [*b, 0], color=color, stroke_width=width, cap_style=CapStyleType.ROUND)


def arm(q=(1.9, -.9, -.9), at=(0, 0), L=(1.1, 1.0, .55), color=INK, grip=.22, scale=1.0, held=None):
    """Planar robot arm. q are relative joint angles; `grip` is the finger opening."""
    p, a = np.array(at, float), 0.0
    g = VGroup(Rectangle(width=.7 * scale, height=.18 * scale, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([p[0], p[1] - .09 * scale, 0]))
    joints = [p]
    for ang, l in zip(q, L):
        a += ang
        n = p + scale * l * np.array([np.cos(a), np.sin(a)])
        g.add(limb(p, n, color, 10 * scale))
        p = n
        joints.append(p)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    for s in (-1, 1):
        k = p + s * grip * scale * v
        g.add(limb(p, k, color, 6 * scale), limb(k, k + .28 * scale * u, color, 6 * scale))
    for j in joints[:-1]:
        g.add(Dot([*j, 0], radius=.085 * scale, color=BLUE))
    g.tip = np.array([*(p + .22 * scale * u), 0])
    if held is not None:
        g.add(held.move_to(g.tip))
    return g


def quad(at=(0, 0), phase=0.0, scale=1.0, color=INK, lift=.18, tilt=0.0, leg=(.42, .42), box_=None, ground=None):
    """Side view of a four-legged robot in a trot. `at` is the body centre. ground(x) gives foot height."""
    c = np.array(at, float)
    r = np.array([[np.cos(tilt), -np.sin(tilt)], [np.sin(tilt), np.cos(tilt)]])
    g = VGroup()
    l1, l2 = leg
    stand = (l1 + l2) * .86
    for hx, off, far in ((-.55, PI, 1), (.55, 0, 1), (-.55, 0, 0), (.55, PI, 0)):
        hip = c + scale * r @ np.array([hx, -.08])
        ph = (phase + off) % TAU
        sx = .2 * np.cos(ph) if ph < PI else .2 * np.cos(ph)
        up = lift * max(0, -np.sin(ph))
        foot = np.array([hip[0] + scale * sx, (c[1] - scale * (stand + .08) if ground is None else ground(hip[0] + scale * sx)) + scale * up])
        d = foot - hip
        D = min(np.linalg.norm(d), scale * (l1 + l2) * .999)
        a = np.arctan2(d[1], d[0])
        b = np.arccos(np.clip((D ** 2 + (scale * l1) ** 2 - (scale * l2) ** 2) / (2 * D * scale * l1), -1, 1))
        knee = hip + scale * l1 * np.array([np.cos(a - b), np.sin(a - b)])
        col = interpolate_color(ManimColor(color), ManimColor(BG), .55) if far else color
        g.add(limb(hip, knee, col, 8 * scale), limb(knee, foot, col, 6 * scale), Dot([*foot, 0], radius=.055 * scale, color=col))
    body = RoundedRectangle(width=1.5 * scale, height=.42 * scale, corner_radius=.12 * scale, color=color, fill_color=PANEL, fill_opacity=1, stroke_width=3)
    head = RoundedRectangle(width=.32 * scale, height=.28 * scale, corner_radius=.06 * scale, color=color, fill_color=BLUE, fill_opacity=.6, stroke_width=2)
    head.move_to([.88 * scale, .08 * scale, 0])
    g.add(VGroup(body, head).rotate(tilt, about_point=ORIGIN).shift([*c, 0]))
    return g


def walker(at=(0, 0), phase=0.0, scale=1.0, color=INK, fallen=False):
    """Stick biped. `at` is the hip."""
    g = VGroup()
    h = np.array([0.0, 0.0])
    top = np.array([.08, .75])
    g.add(limb(h, top, color, 8 * scale), Circle(radius=.17, color=color, stroke_width=4).move_to([.12, .96, 0]))
    for off in (0, PI):
        a = .5 * np.sin(phase + off)
        k = h + .5 * np.array([np.sin(a), -np.cos(a)])
        s = a - .5 * max(0, np.cos(phase + off))
        g.add(limb(h, k, color, 7 * scale), limb(k, k + .5 * np.array([np.sin(s), -np.cos(s)]), color, 6 * scale))
    g.scale(scale, about_point=ORIGIN)
    if fallen:
        g.rotate(-PI / 2, about_point=ORIGIN)
    return g.shift([*at, 0])


def drone(at=(0, 0), tilt=0.0, scale=1.0, color=INK):
    g = VGroup(limb((-.55, 0), (.55, 0), color, 7 * scale), RoundedRectangle(width=.4, height=.24, corner_radius=.06, color=color, fill_color=PANEL, fill_opacity=1))
    for x in (-.55, .55):
        g.add(limb((x, 0), (x, .14), color, 5 * scale), Ellipse(width=.6, height=.09, color=BLUE, fill_opacity=.5, stroke_width=2).move_to([x, .17, 0]))
    return g.scale(scale, about_point=ORIGIN).rotate(tilt, about_point=ORIGIN).shift([*at, 0])


def cube3(at=(0, 0), s=1.0, faces=(BLUE, YELLOW, RED), n=1, letter=""):
    """Isometric cube; n > 1 draws stickers."""
    front = np.array([*at, 0.0])   # the corner nearest the viewer, where three faces meet
    ex, ey, ez = np.array([.87, -.5, 0]) * s, np.array([-.87, -.5, 0]) * s, np.array([0, 1.0, 0]) * s
    g = VGroup()
    for (u, v), col in zip(((-ey, -ez), (-ex, -ez), (-ex, -ey)), faces):
        for i in range(n):
            for j in range(n):
                a, b = i / n, j / n
                d = 1 / n
                g.add(Polygon(front + a * u + b * v, front + (a + d) * u + b * v, front + (a + d) * u + (b + d) * v, front + a * u + (b + d) * v,
                              color=BG, stroke_width=3, fill_color=col, fill_opacity=.95))
    if letter:
        g.add(tx(letter, 40 * s, BG).move_to(front - ey * .5 - ez * .5))
    return g


def hand(at=(0, 0), curl=0.0, scale=1.0, color=INK):
    """Palm-up hand seen from the front: four fingers rise around whatever lies on the palm.
    curl (0 to 1) moves neighbouring fingers in opposite directions, so animating it looks like regrasping."""
    g = VGroup(limb((-.28, -.9), (-.28, -.3), color, 9 * scale), limb((.28, -.9), (.28, -.3), color, 9 * scale),
               RoundedRectangle(width=2.0, height=.4, corner_radius=.18, color=color, fill_color=PANEL, fill_opacity=1))
    for x, side, a0, bend in ((-.88, 1, .55, .5), (-.42, 1, .3, .28), (.42, -1, .3, .28), (.88, -1, .55, .5)):
        c = .4 * (curl if (x < 0) == (abs(x) > .5) else -curl)
        a = PI / 2 + side * (a0 - .25 * c)
        p = np.array([x, .18])
        for l in (.5, .42, .3):
            q = p + l * np.array([np.cos(a), np.sin(a)])
            g.add(limb(p, q, color, 9 * scale), Dot([*q, 0], radius=.05, color=BLUE))
            p, a = q, a - side * (bend + .3 * c)
    return g.scale(scale, about_point=ORIGIN).shift([*at, 0])


def card(text="$(s,a,r,s')$", at=(0, 0), color=BLUE, w=1.9, h=.62, size=26):
    """One stored transition."""
    r = RoundedRectangle(width=w, height=h, corner_radius=.08, color=color, fill_color=PANEL, fill_opacity=1, stroke_width=2)
    return VGroup(r, tx(text, size, color)).move_to([*at, 0])


# ---- cameras, people, objects ----------------------------------------------------------------
def cup(at=(0, 0), s=1.0, color=BLUE):
    b = Polygon([-.26, .3, 0], [.26, .3, 0], [.2, -.3, 0], [-.2, -.3, 0], color=color, fill_color=color, fill_opacity=.85, stroke_width=2)
    h = Arc(radius=.14, start_angle=-PI / 2, angle=PI, color=color, stroke_width=5).move_to([.33, .04, 0])
    return VGroup(b, h).scale(s, about_point=ORIGIN).shift([*at, 0])


def bottle(at=(0, 0), s=1.0, color=GREEN):
    b = RoundedRectangle(width=.42, height=.75, corner_radius=.1, color=color, fill_color=color, fill_opacity=.85, stroke_width=2)
    n = Rectangle(width=.16, height=.28, color=color, fill_color=color, fill_opacity=.85, stroke_width=2).move_to([0, .5, 0])
    return VGroup(b, n).shift(DOWN * .12).scale(s, about_point=ORIGIN).shift([*at, 0])


def sponge(at=(0, 0), s=1.0, color=YELLOW):
    return RoundedRectangle(width=.7, height=.36, corner_radius=.08, color=color, fill_color=color, fill_opacity=.85, stroke_width=2).scale(s).move_to([*at, 0])


def photo(at=(0, 0), w=2.4, h=1.7, objs=(), frame=INK):
    """A small camera picture: a table with objects. `objs` are mobjects placed relative to the picture's centre."""
    r = Rectangle(width=w, height=h, color=frame, stroke_width=3, fill_color="#0b0f14", fill_opacity=1)
    t = Rectangle(width=w - .06, height=h * .42, stroke_width=0, fill_color="#3a2f25", fill_opacity=1).align_to(r, DOWN).shift(UP * .03)
    return VGroup(r, t, *objs).shift([*at, 0])


def camera(at=(0, 0), angle=0.0, s=1.0, color=INK, view=0.0):
    """Camera looking along `angle`; view > 0 also draws its field of view."""
    g = VGroup()
    if view:
        g.add(Polygon([.2, 0, 0], [view, view * .45, 0], [view, -view * .45, 0], stroke_width=0, fill_color=YELLOW, fill_opacity=.14))
    g.add(RoundedRectangle(width=.5, height=.34, corner_radius=.06, color=color, fill_color=PANEL, fill_opacity=1, stroke_width=3),
          Polygon([.25, .08, 0], [.42, .15, 0], [.42, -.15, 0], [.25, -.08, 0], color=color, fill_color=color, fill_opacity=.7, stroke_width=2))
    return g.scale(s, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift([*at, 0])


def person(at=(0, 0), s=1.0, color=INK, arms=((-.5, .1), (.5, .1))):
    """Stick figure. `at` is the hip; `arms` are the hand positions relative to it."""
    g = VGroup(Circle(radius=.17, color=color, stroke_width=4).move_to([0, .95, 0]), limb((0, 0), (0, .75), color, 7 * s),
               limb((0, 0), (-.2, -.75), color, 7 * s), limb((0, 0), (.2, -.75), color, 7 * s))
    for h in arms:
        g.add(limb((0, .62), h, color, 6 * s))
    return g.scale(s, about_point=ORIGIN).shift([*at, 0])


def gripper(at=(0, 0), s=1.0, gap=.5, angle=0.0, color=INK):
    """Two-finger gripper pointing down."""
    g = VGroup(limb((0, .95), (0, .5), color, 9 * s), limb((-gap / 2 - .08, .5), (gap / 2 + .08, .5), color, 9 * s))
    for d in (-1, 1):
        g.add(limb((d * (gap / 2 + .08), .5), (d * (gap / 2 + .08), 0), color, 8 * s))
    return g.scale(s, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift([*at, 0])


def tokens(n, at=(0, 0), color=BLUE, cell=.3, gap=.07, labels=None, size=22, opacity=.85):
    """A row of token squares, optionally with a label in each."""
    g = VGroup()
    for i in range(n):
        q = Square(cell - gap if labels is None else cell, stroke_width=0, fill_color=color, fill_opacity=opacity)
        g.add(q if labels is None else VGroup(q, tx(labels[i], size, BG)))
    return g.arrange(RIGHT, buff=gap).move_to([*at, 0])


def bubble(text, at=(0, 0), color=BLUE, size=30, tail=LEFT, pad=.28):
    """Speech bubble. `tail` is the side of the speaker."""
    t = tx(text, size)
    r = RoundedRectangle(width=t.width + 2 * pad, height=t.height + 2 * pad, corner_radius=.18, color=color, fill_color=PANEL, fill_opacity=1, stroke_width=3)
    x = r.get_left()[0] + .35 if tail[0] < 0 else r.get_right()[0] - .35
    y = r.get_bottom()[1]
    k = Polygon([x - .12, y + .02, 0], [x + .12, y + .02, 0], [x + .3 * np.sign(tail[0]), y - .3, 0], color=color, fill_color=color, fill_opacity=1, stroke_width=1)
    return VGroup(k, r, t).move_to([*at, 0])


def heat(vals, cell=.4, at=(0, 0), color=YELLOW, gap=.03, vmax=None):
    """Matrix drawn as squares whose opacity is the value."""
    v = np.asarray(vals, float)
    top = vmax or max(v.max(), 1e-9)
    R, C = v.shape
    return VGroup(*[Square(cell - gap, stroke_width=1, stroke_color=FAINT, fill_color=color, fill_opacity=float(np.clip(v[r, c] / top, 0, 1)))
                    .move_to([(c - (C - 1) / 2) * cell, ((R - 1) / 2 - r) * cell, 0]) for r in range(R) for c in range(C)]).move_to([*at, 0])


# ---- chips and convolutions -----------------------------------------------------------------
def filt(at, k=3, depth=1.6, s=.22, color=TEAL):
    """A convolution filter as a block: k by k in front, `depth` long."""
    g = VGroup()
    d = np.array([depth * .8, depth * .35, 0])
    w = k * s
    g.add(Polygon([0, w, 0], [w, w, 0], np.array([w, w, 0]) + d, np.array([0, w, 0]) + d, color=color, stroke_width=2, fill_color=color, fill_opacity=.35),
          Polygon([w, 0, 0], [w, w, 0], np.array([w, w, 0]) + d, np.array([w, 0, 0]) + d, color=color, stroke_width=2, fill_color=color, fill_opacity=.2))
    for i in range(k):
        for j in range(k):
            g.add(Square(s, color=color, stroke_width=2, fill_color=color, fill_opacity=.6).move_to([(i + .5) * s, (j + .5) * s, 0]))
    return g.move_to([*at, 0])


def chip(at=(0, 0), s=1.0, color=TEAL, text="", size=26):
    """A microcontroller seen from above, with its pins."""
    g = VGroup(Square(1, color=color, stroke_width=4, fill_color=PANEL, fill_opacity=1))
    for k in (-.3, 0, .3):
        for d in (-1, 1):
            g.add(Line([d * .5, k, 0], [d * .66, k, 0], color=color, stroke_width=4), Line([k, d * .5, 0], [k, d * .66, 0], color=color, stroke_width=4))
    g.scale(s, about_point=ORIGIN)
    if text:
        g.add(tx(text, size))
    return g.shift([*at, 0])


def fill(value, at=(0, 0), w=3.0, h=.4, vmax=1.0, color=TEAL):
    """A container and how full it is. Over the limit, the bar sticks out. Returns (frame, bar)."""
    fr = Rectangle(width=w, height=h, color=DIM, stroke_width=3).move_to([*at, 0])
    b = Rectangle(width=max(.02, value / vmax * w), height=h - .06, stroke_width=0, fill_color=color, fill_opacity=.85).move_to(fr.get_left(), aligned_edge=LEFT)
    return VGroup(fr, b)


# ---- the scene ------------------------------------------------------------------------------
class Film(NarratedScene):
    domain = "robot-rl"

    def show(self, *mobs, t=.7, **kw):
        self.play(*[FadeIn(m, **kw) for m in mobs], run_time=t)

    def hide(self, *mobs, t=.4):
        self.play(*[FadeOut(m) for m in mobs], run_time=t)

    def swap(self, old, new, t=.6):
        """Replace one thing by another in the same place."""
        self.play(FadeOut(old, shift=UP * .2), FadeIn(new, shift=UP * .2), run_time=t)
        return new

    def wipe(self, t=.4, keep=()):
        """Clear everything except the heading."""
        stay = {id(f) for k in (*self._chrome, *keep) for f in k.get_family()}
        gone = [m for m in self.mobjects if id(m) not in stay
                and not (m.submobjects and all(id(s) in stay for s in m.submobjects))]
        for m in gone:
            m.clear_updaters()
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=t)

    def cue(self, phrase, *anims, t=.7, lead=.25):
        """Wait for a phrase, then play."""
        self.until(phrase, lead)
        self.play(*anims, run_time=t)
