# EfficientNet: three sliders, one hand

**Paper:** Tan and Le (Google), ICML 2019, [arXiv:1905.11946](https://arxiv.org/abs/1905.11946)
**The question:** you've been given twice the computing budget. Deeper, wider, or sharper pictures?
**By the end you can:** derive compound scaling, run the small grid search yourself, and turn it round for tiny devices.
**Assumed:** MobileNetV2 blocks, operation counting. **Built here:** scaling rules for architectures, constrained optimisation over depth, width and resolution. Watch [MobileNetV2](mobilenetv2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A present

> You have a network. It works. Then somebody comes along, and gives you twice as much computing power. What do you do with it?
>
> Put more layers on top? That's what the ResNet people did: eighteen, fifty, a hundred and one, a hundred and fifty-two. Or make each layer wider? That's the slider from MobileNet. Or put in larger pictures? Others did that.
>
> Three sliders. In twenty nineteen, most people turned the one that they liked best. By hand, according to feeling. And everybody made the same discovery: at first it helps. And then it helps less and less.
>
> This paper asks the obvious question that nobody had asked properly. Is there a rule for how you should divide it up?

**On screen:** three sliders: depth, width, resolution. Three people, each pulling on one. Three curves, which all bend at the top.

**Source:** Secs. 1, 3.

## 2. Each one alone gets tired

> Look at the three individually. With their small basic network, seventy-seven percent.
>
> Four times as deep: seventy-nine. Twice as wide: seventy-eight point nine. Twice the resolution: seventy-nine point one. In all three cases, about four and a half times as much computing. And each time, not quite two points.
>
> Why do they get tired? If the picture's twice as large, then there are twice as many pixels across the same ear. A network that isn't any deeper doesn't get to see the entire ear at once any more. It's got better glasses, but it's standing too close.
>
> If the network's deeper, but the picture stays coarse, then there are twenty layers to think about a few pixels. There's nothing left to find.
>
> So they aren't independent. More pixels need more layers, so that the field of view grows with them. And more channels, so that the finer patterns fit in somewhere.

**On screen:** a dog's ear. The resolution doubles, the network's field of view (a square) stays small and shows only fur. Then the network gets deeper, the square grows, and the ear's there again.

**Source:** Secs. 3.2, 3.3 (Observations 1 and 2), Table 7 (77.3%, 0.4B; depth 79.0, width 78.9, resolution 79.1 at 1.8–1.9B). The ear is ours.

## 3. What does each slider cost?

> Before we divide, we need the prices.
>
> Depth. Twice as many layers, twice as much work. The price is d.
>
> Width. Twice as many channels. But each layer has channels going in and coming out. Two times two. The price is w squared.
>
> Resolution. Twice the edge length, that's four times the area. Price: r squared.
>
> So the total bill is d, times w squared, times r squared. Now we want: with each step up, the bill should double. Then d times w squared times r squared equals two. That's a budget with three items, of which two are expensive.
>
> That's an optimisation problem you can hold in your hand. Maximise the accuracy, on the surface on which this product equals two.

**On screen:** a price tag on each slider: d, w², r². Then a curved surface in space with three axes. A point wanders on it.

```math
\text{FLOPs}\propto d\cdot w^2\cdot r^2,\qquad \max_{\alpha,\beta,\gamma}\ \text{Acc}\quad\text{s.t. }\ \alpha\beta^2\gamma^2\approx2,\ \ \alpha,\beta,\gamma\ge1
```

**Source:** Sec. 3.3, Eqs. 2, 3.

## 4. The rule

> They look for the best point with a small grid search, on the small network. That's cheap, because it's small.
>
> The result: depth times one point two. Width times one point one. Resolution times one point one five. Check it: one point two, times one point two one, times one point three two. One point nine two. Good enough for two.
>
> And now comes the bold part. They claim: this ratio's right not only for the first step. It's right for all of them. So a single number, phi, is enough. Phi equals one: everything once. Phi equals three: each factor to the power of three.
>
> A single slider, that pulls all three. In the right proportion. That's why it's called compound scaling.
>
> Is that proven? No. It's a rule of thumb that works. The authors say themselves that a search on the large networks might find something better. But it'd cost a fortune.

**On screen:** the three sliders are linked with a rod. A single handle, φ. When you pull it, all three go up, at different speeds.

```math
d=1.2^{\varphi},\quad w=1.1^{\varphi},\quad r=1.15^{\varphi},\qquad 1.2\cdot1.1^2\cdot1.15^2\approx1.92,\qquad \text{FLOPs}\approx1.92^{\varphi}
```

**Source:** Sec. 3.3, Sec. 4 (grid search at φ = 1).

## 5. Does it bring anything?

> The fair test. The same small network, the same budget. One point eight billion operations each.
>
> Only one slider: seventy-nine percent, whichever you take. All three together: eighty-one point one. Two more points, for the same price.
>
> And if you look into the network, at the places that it reacts to, you see the difference. The networks with only one slider miss object details, or look past the object. The balanced one covers the relevant regions, with more detail.
>
> It works for other people's networks, too. MobileNet, wider: seventy-four point two. Balanced: seventy-five point six. ResNet, deeper: seventy-eight point one. Balanced: seventy-eight point eight. There, it's only seven tenths of a point. The gain isn't the same everywhere. But in their tables, it's always there.

**On screen:** four bars with equal costs: 79.0, 78.9, 79.1, 81.1. Then four pictures with heat maps over the same object.

**Source:** Table 7, Fig. 7, Table 3.

## 6. A good beginning

> A rule for enlarging doesn't make a bad network good. You need a decent beginning. They have it searched for.
>
> A programme builds many small networks from the bricks of MobileNetV2, and scores them. The score has two parts. The accuracy, times a penalty for the cost. If a network has twice the desired operations, its score is multiplied by two to the power of minus zero point zero seven. That's zero point nine five. So it has to be five percent better in order to make up for it.
>
> You could read this as reinforcement learning. In the work that it builds on, that's how it's done: there's a policy that builds networks brick by brick, and this score's its reward. The gradient's the one from the foundations. Log probability, times advantage.
>
> The result's called B zero. Seventy-seven percent, with zero point four billion. And from there up with phi, to B seven: eighty-four point three.

**On screen:** a small hand puts bricks together, a scoreboard shows the reward. Then B0 stands there, and the slider φ pulls it up through B1, B2, … to B7.

```math
R(m)=\text{ACC}(m)\cdot\Big[\frac{\text{FLOPS}(m)}{T}\Big]^{w},\quad w=-0.07,\ T=400\text{M},\qquad 2^{-0.07}\approx0.953
```

**Source:** Sec. 4, Table 1, Table 2. The policy-gradient controller belongs to MnasNet, whose search space and objective this work reuses.

## 7. The price at the top

> B seven has sixty-six million parameters. The best network before it had the same accuracy with five hundred and fifty-seven. Eight point four times smaller. On an ordinary processor, about six times faster.
>
> But look at the ladder. From B zero to B seven, accuracy climbs by seven points. The operations by a factor of ninety-five. That's six and a half doublings. So about one point per doubling. At the bottom, more than two. At the top, zero point three.
>
> The compound slider gets tired as well. Only later.
>
> And a warning about "operations". These networks consist of depthwise convolutions. Many graphics cards don't get their full speed out of those. The number of calculations isn't the time. You'll hear that from me again and again.

**On screen:** the ladder B0–B7 over a logarithmic axis. The steps get flatter. Then two clocks: "operations" and "seconds" don't run in step.

```math
\log_2\frac{37}{0.39}\approx6.6\ \text{doublings for }7.2\ \text{points}
```

**Source:** Tables 2, 4 (B1: 5.7× faster than ResNet-152, B7: 6.1× faster than GPipe on a CPU). The remark on graphics cards is general experience, not from this paper.

## 8. The ladder downwards

> We're in the TinyML part. We don't want up. We want down. Does it work the other way round?
>
> In principle, yes. Phi equals minus one, minus two. But two things are different.
>
> First: the price list changes. On a microcontroller, it's often not the operations that are scarce, but the RAM. And what does that depend on? On the width once, on the resolution squared, and on the depth not at all. So depth is free there! Then the best mixture is a completely different one: more layers, smaller pictures.
>
> And second: at the bottom, rounding's coarse. A layer with one point three repeats doesn't exist.
>
> That's why MCUNet doesn't scale by a fixed rule. It searches anew for each chip, with the prices of that chip. So take the method with you, not the numbers. One point two, one point one, one point one five are valid for this price list.

**On screen:** two price lists next to each other. Data centre: d·w²·r². Microcontroller: RAM w·r², flash d·w², time d·w²·r². The optimum on the surface jumps to another place.

```math
\text{RAM}\propto w\,r^2,\qquad \text{Flash}\propto d\,w^2,\qquad \text{Time}\propto d\,w^2r^2
```

**Source:** our transfer; see [MCUNet](mcunet.md) for the search with these budgets.

## 9. The thought behind it

> What stays? Not B seven. It's been overtaken.
>
> What stays is the question. If you have a budget and several sliders, don't look at each one for itself. Write down the price of each. Look for the best point on the surface. And check whether the ratio still holds when things get larger.
>
> A question of exactly this kind came back later, with language models. More parameters or more text, for the same money? There, too, people had mostly pulled one slider. And there, too, the answer was: both, together.
>
> When something gets tired, don't pull harder. Look at which other slider is standing still.

**On screen:** the three sliders turn into two: "parameters" and "text". The same surface with constant cost. A point wanders to the middle.

**Source:** the comparison to language model scaling (Hoffmann et al. 2022) is ours.

## Maths sheet

**M1. Lagrange.** max A(ln d, ln w, ln r) s.t. ln d + 2 ln w + 2 ln r = ln 2. At the optimum: ∂A/∂ln d = ½·∂A/∂ln w = ½·∂A/∂ln r: the same gain per unit of cost.

**M2. Scaling.** FLOPs(φ) = (αβ²γ²)^φ. For φ = 6: 1.92⁶ = 50.

**M3. Resolution.** r = 1.15^φ, base 224: φ = 1 → 258, φ = 3 → 341. The published B-models use rounded values.

**M4. Receptive field.** Grows roughly linearly with the depth. For the object to be covered: d ≳ r.

**M5. Pareto reward.** ACC·(F/T)^w: along a constant reward, ΔACC/ACC ≈ −w·ln(F/T).

**M6. REINFORCE.** The controller: ∇E[R] = E[∇log π(m)(R(m) − b)]. That's the only policy here, and it chooses architectures.

## Build sheet

| Setting | Value | From |
|---|---|---|
| B0 | MBConv blocks: 16, 24, 40, 80, 112, 192, 320 channels; 1, 2, 2, 3, 3, 4, 1 layers; kernels 3, 3, 5, 3, 5, 5, 3 | Table 1 |
| Optimiser | RMSprop 0.9/0.9, BatchNorm 0.99, weight decay 1e-5 | Sec. 5.2 |
| Learning rate | 0.256, × 0.97 every 2.4 epochs | Sec. 5.2 |
| Tricks | SiLU, AutoAugment, stochastic depth 0.8, dropout 0.2 → 0.5 | Sec. 5.2 |
| Batch, epochs | **not in our extraction** | n/a |

```python
def scale(cfg, phi, a=1.2, b=1.1, g=1.15, base=224):
    d, w, r = a**phi, b**phi, g**phi
    return [(round8(c*w), math.ceil(n*d), *rest) for c, n, *rest in cfg], int(round(base*r))

def round8(c):                              # multiples of 8, never more than 10% lower
    n = max(8, int(c + 4) // 8 * 8);  return n + 8 if n < 0.9*c else n

grid = [(a, b, g) for a in A for b in B for g in G if abs(a*b*b*g*g - 2) < 0.1]
best = max(grid, key=lambda p: train_and_eval(scale(B0, 1, *p)))
```

`round8` is the usual convention from public code, not described in the paper.

**Tests for the future code**
1. 1.2·1.1²·1.15² = 1.92.
2. B0: 5.3M parameters, 0.39B operations.
3. The operations of the scaled networks follow 1.92^φ approximately (rounding!).
4. Four networks with the same budget: one slider each, and all three. All three should win.
5. Replace the price list with RAM: the search finds a different ratio.

**Start small.** CIFAR-10 with a tiny base network (10M operations) and 20 points on the surface, 10 epochs each. Draw the accuracy as a colour over (α, γ).

## Check yourself
1. Why is the constraint αβ²γ² and not αβγ?
2. Derive the ideal ratio if only the RAM counts. What makes the result absurd, and which second budget prevents that?
3. B7 has 95 times the operations of B0. Would you rather have one B7, or 95 looks through B0?
