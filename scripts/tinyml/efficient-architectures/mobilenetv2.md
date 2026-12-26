# MobileNetV2: think wide, remember thin

**Paper:** Sandler et al. (Google), CVPR 2018, [arXiv:1801.04381](https://arxiv.org/abs/1801.04381)
**The question:** how thin can the connections between layers get, before a ReLU destroys something?
**By the end you can:** explain linear bottlenecks with a small experiment, build an inverted residual, and work out its peak memory.
**Assumed:** depthwise separable convolution, residual connections. **Built here:** manifolds and ReLU collapse, inverted residuals, memory accounting. Watch [MobileNets](mobilenets.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The slider that goes wrong

> MobileNet has a slider for the width. Pull it down, and the network gets thinner and cheaper. For a while, that goes well. And then, at a quarter, the accuracy suddenly breaks away. Down from sixty-four to fifty-one percent.
>
> Why? You might say: well, fewer channels, less room. But then it ought to go down evenly. Here, something's breaking.
>
> There's a suspect. It's in every layer, it's harmless, and you've used it a thousand times. The ReLU. Everything negative becomes zero.
>
> With five hundred channels, that doesn't matter. If something's lost in one, it's still in another. But with four channels? Then a zero may have wiped out the only copy.
>
> This paper takes the suspicion seriously. And builds one of the most successful blocks of all time from it.

**On screen:** the curve of accuracy over the width, with the kink at the bottom. A magnifying glass over a layer: four channels, two of them turn to zero.

**Source:** MobileNets, Table 6 (63.7% → 50.6%); Sec. 3.2 of this paper. Linking the kink to the ReLU is our way in.

## 2. A spiral in a crowd

> An experiment that you can copy in ten lines. Draw a spiral on a sheet of paper. Each point has two numbers. That's our information. Two-dimensional.
>
> Now throw it into a larger space. Multiply by a random matrix, so that there are n numbers per point. Then a ReLU. Then try to get the spiral back.
>
> With n equal to two: a disaster. Whole parts of the spiral collapse onto a line or a point. With three: still crumpled. With fifteen or thirty: it's all still there.
>
> Why? In order to restore a point with two numbers, you need at least two channels that haven't been set to zero for it. With n equal to two, that's the case for a quarter of the points. With three, for half. With fifteen, for ninety-nine point seven percent.
>
> So a ReLU is dangerous where the data is squeezed together. And harmless where it has room.

**On screen:** the spiral. Next to it, the results for n = 2, 3, 5, 15, 30. At first, it's a crumpled star, in the end, a clean spiral. The share of rescued points runs along: 25, 50, 79, 99.7, 99.8%.

```math
y=\text{ReLU}(Tx),\ T\in\mathbb R^{n\times2}:\qquad P(\text{at least 2 active})=1-\frac{1+n}{2^n}:\quad n{=}2:0.25,\ \ n{=}3:0.5
```

**Source:** Sec. 3.2, Fig. 1. The shares are our own simulation with 200 random matrices; the formula assumes independent signs, so for larger n it's only approximate.

## 3. Information is thin

> But if you always need a lot of room, why not simply make everything wide? Because it costs.
>
> And because it isn't necessary. The authors assume: what really matters about an image at one place is little. Although there are five hundred channels, the values lie on a thin surface within. Like the spiral, which lives on a sheet of paper, even if you hang it in a hall. The name for this is manifold.
>
> So you should be able to press the essentials into a few channels, twenty-four, for example. And store them like that. Only: no ReLU is allowed there. Because there, everything's packed tightly, every channel counts.
>
> That's the first half of the idea. Thin places in the network remain linear. Multiply, and nothing after that. It's called a linear bottleneck.
>
> They check it. A ReLU at the thin place costs clearly measurable accuracy.

**On screen:** a hall with 500 axes, and in it, a thin, waving sheet. It's rolled up and put into a narrow tube. At the tube, there's a sign: "no ReLU".

**Source:** Sec. 3.2; Fig. 6a (the gap can be read off the figure; our extraction has no exact number for it).

## 4. Pack, unpack, work, pack

> And the second half. If the storage is thin, but you need room for the nonlinearity, then unpack for the work.
>
> The block has three steps. First, one-by-one, from twenty-four channels to a hundred and forty-four. Six times as wide. Then a ReLU, there's enough room. Second, the depthwise filter, three by three. It looks around, on each of the hundred and forty-four channels. Another ReLU. Third, one-by-one, back to twenty-four. And no ReLU.
>
> Why does the second step take place in the wide part? Because it's cheap there. You remember: depthwise costs practically nothing. If you want to filter in a hundred and forty-four channels, that's the way to afford it.
>
> The analogy: a zip file. It's stored compressed. To work on it, you unpack it. Then you pack it again.

**On screen:** a thin ribbon, it unfolds to six times the width, a small filter runs over it, it folds up again. The ReLU symbol appears twice in the wide part, and at the end, it's crossed out.

```math
24\ \xrightarrow{1\times1,\ \text{ReLU6}}\ 144\ \xrightarrow{3\times3\ \text{dw},\ \text{ReLU6}}\ 144\ \xrightarrow{1\times1,\ \text{linear}}\ 24
```

**Source:** Sec. 4, Table 1 (expansion t = 6). ReLU6 = min(max(x, 0), 6).

## 5. The shortcut, upside down

> Now the residual connection, that you know from ResNet. The input's carried around the block, and added at the end. In ResNet, it links the wide places. The inside is narrow.
>
> Here, it's the other way round. The shortcut links the thin ends. The inside is wide. Hence the name: inverted residual.
>
> Why does that make sense? If the thin places really contain everything important, then that's what has to be passed on. The wide part is only a workbench. You don't carry the workbench from room to room.
>
> And there's a very practical gain. The shortcut has to be kept in memory, while the block's working. If it's six times thinner, then it takes six times less space. In the experiment, it's also the more accurate version.

**On screen:** ResNet: wide – narrow – wide, with a thick arc. MobileNetV2: narrow – wide – narrow, with a thin arc. Next to it, the memory of the arc: six times smaller.

```math
y=x+F(x)\quad\text{(if stride}=1\text{ and }d'=d'')
```

**Source:** Sec. 3.3, Fig. 3, Fig. 6b.

## 6. What does it cost?

> Let's calculate one block. Image fifty-six by fifty-six, twenty-four channels in and out, expansion six.
>
> The cost has three parts: unpacking, looking, packing. Height times width, times the hundred and forty-four wide channels, times a bracket: twenty-four plus nine plus twenty-four. Fifty-seven. That makes twenty-six million.
>
> Look at the bracket. The looking is again the smallest entry. And because the ends are so thin, the mixing's cheap, too. In the first MobileNet, at this size of image, there were a hundred and twenty-eight channels going in and a hundred and twenty-eight coming out.
>
> The entire network: three hundred million operations and three point four million parameters. The first one had almost twice as many operations. And the new one's better: seventy-two instead of seventy point six percent. On a phone, seventy-five instead of a hundred and thirteen milliseconds.

**On screen:** the bracket (24 + 9 + 24) as three bars. Then the two networks side by side with four numbers each.

```math
h\,w\,t\,d'\,(d'+k^2+d'')=56^2\cdot144\cdot(24+9+24)\approx25.7\text{M}
```

**Source:** Sec. 3.3, Table 4 (V1: 70.6%, 4.2M, 575M, 113 ms; V2: 72.0%, 3.4M, 300M, 75 ms on a Pixel 1).

## 7. The memory, for once

> And here it becomes interesting for small chips. How much RAM does this block need at the same time?
>
> At first glance: too much. The wide part has a hundred and forty-four channels, at fifty-six by fifty-six. Four hundred and forty-one kilobytes. Once as the input of the filter, once as the output. Almost nine hundred.
>
> But look at what's happening. Depthwise means: each channel for itself. So you don't have to have all of the wide channels at the same time. Unpack only a few, filter them, add them straight into the thin result, and forget them. Then the next few.
>
> That way, the wide part never exists as a whole. What remains are the thin ends: seventy-three kilobytes each. Plus a small workbench.
>
> Behind the formula in the paper, there's a simple sentence: the memory's determined by the bottlenecks, not by the expansion. It's just that your software has to play along. If it calculates layer by layer, then you pay for the full nine hundred.

**On screen:** the block with the wide ribbon as a mountain: 882 KB. Then it's sawn into strips, and one after the other moves over the workbench. The memory gauge stays at just under 150 KB plus a little.

```math
M(G)=\max_{op\in G}\Big[\sum_{A\in in}|A|+\sum_{B\in out}|B|+|op|\Big],\qquad 2\cdot73.5\ \text{KB}+\text{bench}\ \ \text{instead of}\ \ 2\cdot441\ \text{KB}
```

**Source:** Sec. 5.1, Eq. 2 (the paper recommends 2 to 5 strips; more would cost speed). The example in int8 is ours.

## 8. The block that's everywhere

> The network's a stack of these blocks, with a few channels at the front and three hundred and twenty at the end. An expansion of six is the authors' choice for all their main experiments.
>
> And then the block set off on a career that hardly any other has had. The next paper, EfficientNet, consists of it. MCUNet consists of it. Many of the automatic architecture searches of the following years used it as their brick.
>
> For object recognition, they also separate the head of the detector. The result is as good as YOLO version two. With twenty times fewer operations.
>
> Why has it lasted so long? I think, because it can do two things at once. It gives the nonlinearity room, and the memory none. Before that, you had to choose.

**On screen:** the block as a brick. It's copied into three buildings: EfficientNet, MCUNet, "searched networks". Then the detector comparison.

**Source:** Secs. 4, 6.2, Tables 2, 6 (22.1 mAP with 0.8B against 21.6 with 17.5B operations).

## 9. What you should remember

> Three thoughts.
>
> A ReLU is a sieve. In a wide stream, enough remains. In a thin one, the river may be gone.
>
> Second: distinguish between storing and working. What's passed on may be thin. Where work's done, it should be wide.
>
> And third: the memory of a network isn't a property of the network alone. It's a property of the network and of the order in which you calculate. We'll take this thought to extremes with M C U Net version two. There, the image itself is cut up.

**On screen:** three pictures: a sieve in a wide and in a thin stream; a zip file next to a workbench; the memory mountain in two calculation orders.

**Source:** see [EfficientNet](efficientnet.md), [MCUNet](mcunet.md), [MCUNetV2](mcunetv2.md).

## Maths sheet

**M1. Recoverability.** x ∈ ℝ², y = ReLU(Tx). If the rows of T that are active for x have rank 2, x is uniquely determined. For x in a d-dimensional subspace, you need d active rows.

**M2. Probability.** With independent random signs: P(≥ d active) = 1 − Σ_{i<d} C(n, i)/2ⁿ.

**M3. Cost.** h·w·t·d′(d′ + k² + d″), stride 1.

**M4. Parameters.** t·d′·(d′ + k² + d″): 144·57 = 8,208 for the example.

**M5. Memory by strips.** |x| + |y| + 2·(t·d′/s)·h·w for s strips.

**M6. Capacity and expressiveness.** The thin ends determine the capacity, the expansion the expressiveness: separately adjustable (Sec. 3.3).

**M7. No policy.** An eye. It's used as one in many later robot papers.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Structure (t, c, n, s) | (1,16,1,1) (6,24,2,2) (6,32,3,2) (6,64,4,2) (6,96,3,1) (6,160,3,2) (6,320,1,1) | Table 2 |
| Front and back | Conv 32 s2; 1 × 1 to 1,280; average; classifier | Table 2 |
| Optimiser | RMSprop, decay and momentum 0.9, weight decay 4e-5 | Sec. 6.1 |
| Learning rate | 0.045, × 0.98 per epoch | Sec. 6.1 |
| Batch | 96, 16 asynchronous GPU workers | Sec. 6.1 |

The sum of the n column is 17; the text speaks of 19 residual bottleneck layers.

```python
class InvertedResidual(nn.Module):
    def __init__(self, cin, cout, stride, t):
        super().__init__();  w = cin * t
        self.skip = stride == 1 and cin == cout
        exp = [] if t == 1 else [nn.Conv2d(cin, w, 1, bias=False), nn.BatchNorm2d(w), nn.ReLU6()]
        self.f = nn.Sequential(*exp,
            nn.Conv2d(w, w, 3, stride, 1, groups=w, bias=False), nn.BatchNorm2d(w), nn.ReLU6(),
            nn.Conv2d(w, cout, 1, bias=False), nn.BatchNorm2d(cout))       # no ReLU here
    def forward(self, x): return x + self.f(x) if self.skip else self.f(x)
```

**Tests for the future code**
1. 3.4M parameters and about 300M operations at 224 × 224.
2. The block (24, 24, t = 6) at 56 × 56: 25.7M.
3. The spiral experiment: shares of 0.25, 0.5, and nearly 1 for n = 2, 3, 15.
4. Calculation in strips gives the same result as the ordinary one, up to rounding, with BatchNorm in evaluation mode.
5. Measure the peak memory of both orders.

**Start small.** Test 3 as an animation. Then CIFAR-10 with a ReLU at the thin end, once with and once without.

## Check yourself
1. Why is a ReLU in ResNet's wide ends harmless?
2. How does the block change if depthwise convolutions are slow on your chip?
3. Estimate the peak memory for the block (16 → 24, stride 2) at 112 × 112, layer by layer.
