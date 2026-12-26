# TinyML, progress and futures: the whole map on one table

**Paper:** Lin, Zhu, Chen, Wang, Han (MIT), 2023/2024, [arXiv:2403.19076](https://arxiv.org/abs/2403.19076)
**The question:** what have we understood in ten years about small machines, and what's still missing?
**By the end you can:** order this domain by its bottlenecks, connect its papers, and pick your own next question.
**Assumed:** the domain so far. **Built here:** no new method, but the system view: network, engine, learning, future. Watch the other TinyML scripts first; this is the closing chapter.

Lines starting with `>` are narration, spoken word for word.

## 1. The empty space

> Put the devices of this world next to each other. A graphics card in a data centre: tens of gigabytes. A phone: several gigabytes. And then nothing for a long time. Then, a thousand times further down: a microcontroller, a quarter of a megabyte.
>
> There are phones by the billion. But there are many more of these small chips. In washing machines, in cars, in hearing aids, in every single joint of a robot.
>
> And right up to the end of the twenty-tens, hardly anybody was putting deep networks there. Not because it was forbidden. Because everything we had was a hundred times too large.
>
> This paper's an overview. Written by the group that you know from MCUNet. So it's a map, drawn by somebody who lives in the country. Let's go over it, and see how the pieces belong together.

**On screen:** a logarithmic scale from GB to KB. Data centre and phone are full of names of networks. Then a gap of three orders of magnitude. At the bottom, a chip on which there's nothing.

**Source:** Sec. I, Fig. 1 (memory about three orders of magnitude below phones, five to six below cloud GPUs).

## 2. A trap that everybody falls into

> The first insight. "Small" isn't a property. It's at least two.
>
> MobileNetV2, in a wide version, has over four times fewer parameters than ResNet fifty. And yet its memory peak while calculating is over twice as high.
>
> For a long time, people had been shrinking the wrong thing. On a phone, that doesn't stand out, there's enough working memory. On a small chip, it's the first thing that kills you.
>
> You've met this in several films. With SqueezeNet, where the parameters shrank and the images stayed. With MCUNet, where the search finally had the peak in view. With TinyTL, where it was the notes for learning.
>
> If you take a single sentence from this domain, then take this one. Not the size of the knowledge is the bottleneck, but the size of the desk.

**On screen:** two bars each for two networks: "bookshelf" (parameters) and "desk" (memory peak). For MobileNetV2, the shelf's small, and the desk overflows.

```math
\text{Flash}\ \sim\ \sum_l|\theta_l|,\qquad \text{RAM}\ \sim\ \max_l\big(|a_{l-1}|+|a_l|\big)
```

**Source:** Sec. I, Fig. 2 (MobileNetV2-1.4: 4.2× smaller, peak 2.3× larger than ResNet-50).

## 3. Lever one: the network

> There are four levers. The first one: build the network differently.
>
> By hand, that went from the Fire module to separable convolutions, to the inverted block. Then by machine. But not as people imagine it: "computer, find me the best network". Rather, in two steps.
>
> First, choose the space. A hundred and eight combinations of resolution and width. In each of them, an unimaginable number of networks. For each space, look at a random sample: how much computing do the networks have that just fit into the memory? The space with the most is the best. Because more computing, at the same memory, usually means more accuracy.
>
> Only then do you search inside it. That's like looking for a flat. First choose the district, then the street.

**On screen:** a map with 12 × 9 districts. Over each one, a small distribution curve. The one furthest to the right lights up. The camera dives into it.

```math
12\times9=108\ \text{spaces},\quad \sim3.3\cdot10^{25}\ \text{networks each}
```

**Source:** Sec. III (TinyNAS); see [MCUNet](../efficient-architectures/mcunet.md), [MicroNets](../efficient-architectures/micronets.md).

## 4. Lever two: the engine

> The second lever: the software that works the network off.
>
> A person detector, eighty-seven percent. With the general runtime: five hundred and eighty-seven milliseconds. With the engine tailor-made for it: twenty-seven. The same network. The same chip.
>
> Twenty-two times. That's more than many years of progress in hardware bring. And where does it come from? Generated code instead of an interpreter. Loops that are cut to fit exactly this network. And intermediate results that overwrite themselves, if a channel's no longer needed.
>
> But be careful with such numbers. Compared with the best commercial tool, it's one and a half times. The factor tells you just as much about the opponent as about the winner. So always ask: compared with whom?

**On screen:** two stopwatches: 587 ms, 27 ms. Then further opponents come: 22×, 2.3×, 1.5×. The bar shrinks with each stronger opponent.

**Source:** Sec. III (TinyEngine, up to 22× against TF-Lite Micro, 2.3× against CMSIS-NN, 1.5× against X-Cube-AI; STM32H743 for the 27 ms).

## 5. Lever three: the order

> The third lever's the most elegant one for me. Change neither the network nor the arithmetic. Only the order.
>
> At the front, the pictures are large. So don't look at the entire picture at once, but patch by patch. Eight times less memory at the peak.
>
> And with depthwise convolutions, calculate one channel, and write it over the old one straight away. One and a half times less.
>
> And in learning, don't collect all the gradients first, but use each one immediately. Two to three times less.
>
> Three completely different places. The same thought each time. When was this number needed for the last time? After that moment, its place belongs to somebody else. If you ask yourself this question for every number in your programme, you'll be surprised.

**On screen:** three small animations next to each other: patches over a picture, channels that overwrite themselves, gradients that disappear. Above them, the same sentence: "last needed at …".

```math
\text{lifetime}(x)=[\,t_{\text{created}},\,t_{\text{last used}}\,],\qquad \text{RAM}=\max_t\sum_{x\ \text{alive at}\ t}|x|
```

**Source:** Sec. III (patches: 8×; in-place depthwise: 1.6×), Sec. IV (reordering 2.4–3.2×).

## 6. Lever four: learning

> And the last one. For ten years, learning was reserved for the data centre. Learning needs about seven times as much memory as answering, even with the small networks.
>
> Then came the chain that you know. Only learn what's worthwhile. Repair the scales. Do the planning on the large computer. From three hundred and three megabytes to a hundred and forty-nine kilobytes.
>
> Why's that more than a trick? Because it changes who owns the knowledge. A device that learns by itself doesn't have to send anything anywhere. It gets to know your voice, your corridor, your way of walking. And that stays with it.
>
> For robots, I'd add: every gearbox wears out differently. A machine that can't learn is at its best on its first day.

**On screen:** the waterfall 303 MB → 149 KB, step by step. Then two houses: in one, a cable goes to the cloud. In the other, the light stays inside.

```math
\frac{303\ \text{MB}}{149\ \text{KB}}\approx2{,}077
```

**Source:** Sec. IV (training memory 6.9× that of inference; 2,077×); see [On-device training under 256 KB](../on-device-learning/on-device-training-256kb.md). The last paragraph is ours.

## 7. Multiply, don't add

> Now put everything together. The gap was a factor of over a thousand, says the paper. How do you close something like that?
>
> Not with one idea. Nobody's ever found a trick that brings a thousand. But eight from the order. Four from whole numbers. A few from the network. Twenty from the engine.
>
> And the point is: they multiply. That's not a matter of course. It only works if they act at different places. Two methods that remove the same surplus don't multiply. The second finds nothing left.
>
> So if you combine things, ask first: do they work on the same thing? Deep Compression asked that. This paper gives the answer on a large scale. You have to design the network, the engine and the learning together. Whoever only turns one lever quickly reaches a wall.

**On screen:** a wall with the number 1,000. Four small cogs, 8 × 4 × …, engage with each other, and lift it. Then two cogs on the same axle: they spin idly.

**Source:** Sec. I, Fig. 3 (co-design); the picture with the factors is ours, and is meant as an order of magnitude, not as an exact product of the quoted numbers.

## 8. And now?

> What's still missing? The authors name a few directions. Nearly everything so far has been convolution. But the world has moved on to transformers. They have other bottlenecks. Other tricks are needed.
>
> Learning on the device still needs somebody who says what's right. In real life, there's nobody pressing buttons. So: learning without labels.
>
> And the tricks for the very small help the very large, too. A language model with a hundred billion parameters on a graphics card is in the same position as a small network on a small chip. Too large for its desk.
>
> And from our point of view, there's an entire continent missing on this map. Hardly anything here moves. These systems see and hear. They don't act. What becomes of all these levers if the output's a torque, and the next picture depends on it? That's the last cluster.

**On screen:** the map from the beginning, now populated. Three white areas: "transformers", "without labels", and, drawn in by us, "acting".

**Source:** Sec. V (outlook: beyond CNNs, self-supervised learning, relationship between TinyML and large models). The "acting" gap is our addition.

## 9. A question for you

> At the end of an overview, there's usually a summary. I'd rather give you a list of questions. They've come up in every single film in this domain.
>
> What's the real bottleneck: the shelf, the desk, the time, or the battery? Did you measure it, or do you believe it? When's each number needed for the last time? What could you decide beforehand, instead of on the device? And what do you compare yourself with?
>
> These aren't questions about small chips. They're questions about scarcity. And scarcity doesn't go away when the computers get larger. It only moves.
>
> If you're building something and get stuck, go through these five. I'll bet that one of them hits.

**On screen:** five questions, one after the other, each with the thumbnail of a film from the domain. At the end, they circle around an empty field: "your project".

**Source:** synthesis ours. Next: [PULP-DroNet](../edge-robotics/pulp-dronet.md).

## Maths sheet

**M1. Peak.** Section 5. For learning, the lifetime of an activation lasts until its layer's gradient has been calculated.

**M2. Factors that multiply.** Independent reductions f₁, f₂ of the same quantity: f₁·f₂. If they act on different summands (weights, activations): total = Σ_i x_i/f_i. So the largest unreduced summand dominates (Amdahl).

**M3. Amdahl.** Speed-up S = 1/((1 − p) + p/s). With p = 0.97, s = 4.6: S = 4.15.

**M4. Space selection.** Compare the cumulative distributions of operations among networks that fit. The more mass on the right, the better.

**M5. No policy here.** From the next cluster on: loop latency, closed-loop success, energy per task.

## Build sheet

An overview has nothing to rebuild. But a tool that uses all the scripts of this domain is worthwhile: a **budget calculator**.

| Input | Output | Script |
|---|---|---|
| Graph with shapes, k, stride, bits | parameters, operations, RAM peak per step | MobileNets, MCUNet |
| Patches P, front layers | new peak, additional operations | MCUNetV2 |
| Set of trainable tensors | training peak | TinyTL, 256 KB |
| Measured throughput per type of layer | time, energy | MicroNets, CMSIS-NN |
| Buffers with lifetimes | arena plan | TFLite Micro |

```python
def profile(graph, bits=8, patches=1, trainable=()):
    ops, flash = sum(l.ops for l in graph), sum(l.params for l in graph) * bits // 8
    life = lifetimes(graph, trainable)                 # [first, last] per tensor
    ram = [sum(size(x) for x in life if life[x][0] <= t <= life[x][1]) for t in steps(graph, trainable)]
    if patches > 1: ops, ram = apply_patches(graph, patches, ops, ram)
    return dict(ops=ops, flash=flash, peak=max(ram), curve=ram)
```

**Tests for the future code**
1. MobileNetV2 at 224: 300M operations, 3.4M parameters.
2. With patches 4 × 4: the peak falls by a factor of about 8.
3. Trainable = biases only: hardly more than inference plus masks.
4. The Amdahl example: 4.15.
5. The curve has its maximum in the first third for every standard CNN.

**Start small.** The curve "RAM over time" for one network, live, while you turn the sliders. That's the animation for the entire domain.

## Check yourself
1. Two methods each save a factor of four. When do you get sixteen, when four, when something in between?
2. A transformer has the same activation size in every layer. Which of the four levers loses its effect?
3. Which of the five questions would have helped you most in your last project?
