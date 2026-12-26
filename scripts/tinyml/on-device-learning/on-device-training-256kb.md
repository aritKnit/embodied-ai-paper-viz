# On-device training under 256 KB: learning on a chip for a few dollars

**Paper:** Lin et al. (MIT), NeurIPS 2022, [arXiv:2206.15472](https://arxiv.org/abs/2206.15472)
**The question:** can a microcontroller learn, not only answer?
**By the end you can:** repair the gradients of a quantised network, choose which weights are worth learning under a memory budget, and explain what a compiler contributes.
**Assumed:** integer quantisation, backpropagation. **Built here:** quantisation-aware scaling, contribution analysis, sparse updates, compile-time autodiff. Watch [Integer quantisation](../compression-quantization/integer-quantization.md) and [TinyTL](tinytl.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Three hundred megabytes too much

> Take a small network that recognises whether a person's in the picture. Answering: fits on the chip. Now have it learn, with the usual tool, PyTorch. Three hundred and three megabytes.
>
> The chip has a quarter of one megabyte. We're more than a thousand times too large.
>
> TinyTL has shown us the direction: watch out for the notes. That brings us a factor of ten. We need a hundred more.
>
> There isn't a single trick that gives you this factor. In this paper, there are three, and they come from three different fields. One from numerics: how do you learn with whole numbers? One from optimisation: what's even worth learning? And one from compiler construction: who's wasting memory here?

**On screen:** a scale with 303 MB at the top and 256 KB at the bottom. Three steps lead down: "numbers", "selection", "compiler".

**Source:** Sec. 1, Fig. 1.

## 2. Eight bits don't want to learn

> On the chip, the weights are whole numbers, with eight bits. So we have to learn with those. The gradient's calculated, and the whole numbers are moved.
>
> They try it. With decimals: seventy-three percent, averaged over several tasks. With whole numbers: sixty-five. Eight points gone.
>
> You might say: well, coarse numbers. But that isn't it. Something else is wrong. Look at how large the step is, compared with the weight. With decimals, there's a certain ratio. With whole numbers, this ratio's completely different, by orders of magnitude.
>
> Every weight wants to be moved by a sensible fraction of its size. But here, some don't move at all, and others jump.

**On screen:** two diagrams, one bar per layer: the weight-to-gradient ratio. In decimals: a calm line. In whole numbers: a line far away from it, with jagged peaks.

**Source:** Sec. 2.1, Fig. 2, Table 1 (average: 73.3% with decimals, 64.9% with int8, both SGD with momentum).

## 3. The scale is to blame

> Why? Remember the ruler. The real weight equals the scale, times the whole number. An example. Real weight: zero point five. Scale: zero point zero one. Then the whole number is fifty.
>
> Now the gradient. If I raise the whole number by one, the real weight only rises by a hundredth. So the gradient for the whole number is a hundred times smaller than that for the real weight.
>
> So: the weight became a hundred times larger. The gradient a hundred times smaller. Together, the ratio's off by ten thousand. One over scale, squared.
>
> And every layer has its own scale. So every layer's off by a different amount. There's no single learning rate that'd suit them all.

**On screen:** the weight 0.5 becomes 50 (× 100). The gradient 0.02 becomes 0.0002 (÷ 100). Between the two, the gap opens up: 10,000.

```math
W=s\bar W\ \Rightarrow\ G_{\bar W}=\frac{\partial\mathcal L}{\partial\bar W}=s\,G_W,\qquad \frac{\|\bar W\|}{\|G_{\bar W}\|}=\frac{\|W\|/s}{s\,\|G_W\|}=s^{-2}\frac{\|W\|}{\|G_W\|}
```

**Source:** Sec. 2.1, Eqs. 3–4 (approximately, because of rounding). The numbers are ours: s = 0.01 gives a factor of 10,000.

## 4. One multiplication

> If you know the mistake that precisely, the repair's simple. Multiply the gradient by one over the scale squared. Done.
>
> They call it quantisation-aware scaling. It has no knob to turn. The scale's known, it's already in the network.
>
> And the result: seventy-three and a half percent. The same as with decimals. The eight points are back.
>
> There would've been other ways. An optimiser like Adam keeps track of a suitable step size for each weight. That almost works as well: seventy-two. But it has to remember two extra numbers for each one. Three times the memory. Here, the scale does the same job for free.
>
> I like this one a lot. A problem that looked like "too few bits" was in reality a problem of units. As if somebody had mixed up metres and centimetres.

**On screen:** the jagged line from section 2, multiplied by s⁻². It falls onto the calm one. Then three bars: 64.9, 71.8 (Adam, 3× memory), 73.5.

```math
\tilde G_{\bar W}=G_{\bar W}\cdot s_W^{-2},\qquad \tilde G_{\bar b}=G_{\bar b}\cdot s_W^{-2}s_x^{-2}
```

**Source:** Sec. 2.1, Eq. 5, Table 1.

## 5. What's worth learning?

> Now the notes. Everything can't be learned, the memory isn't enough. TinyTL said: only the biases, plus side roads. Here, they go through the network more thoroughly.
>
> For each layer, they measure: what does it bring if I only learn this one, in addition to the last layer? How many points of accuracy? And what does it cost in memory? That gives a price list. This one brings a lot for little. That one brings almost nothing.
>
> And weights don't have to be learned as a whole. You can take a quarter of the channels. An eighth. Half.
>
> Then they have to choose. Which selection brings the most points, without exceeding the budget? That's the knapsack problem. You have a rucksack, and things with a value and a weight. An evolutionary search finds a good filling, on a large computer, once, in advance. The chip only gets the finished packing list.

**On screen:** the layers as things lying on a table, each with "points" and "KB". A rucksack with 100 KB. The search packs, takes something out, packs again.

```math
\max_{k,\,\mathbf i,\,\mathbf r}\ \Delta acc_{b[:k]}+\sum_{i\in\mathbf i,\,r\in\mathbf r}\Delta acc_{W_{i,r}}\quad\text{s.t. Memory}(k,\mathbf i,\mathbf r)\le\text{budget}
```

**Source:** Sec. 2.2 (contribution analysis); biases of the last k layers, weights with ratios 0, 1/8, 1/4, 1/2, 1; around 10³⁰ possible selections. The sum assumes that the contributions simply add up.

## 6. The compiler tidies up

> And the third field. In PyTorch, the backward pass is planned while it's running. For that, there has to be a whole machinery on the device, with libraries, and Python. On a chip without an operating system, that's impossible.
>
> So they move the planning forward. Everything's worked out on the big computer: the forward pass, the backward pass, the update. Then you've got a complete list of operations, a graph. And you can look at it at your leisure.
>
> First, throw away. Layers that aren't learned don't need a gradient. And everything that was only calculated for those can go too. Then rearrange. If a layer's gradient's ready, use it immediately, and throw it away. Don't first collect all of them, and update at the end.
>
> Both together reduce the peak by a factor of twenty. And the network still calculates the same thing.

**On screen:** a graph with a forward and a backward branch. Grey nodes fall off. Then the rest is shuffled like cards: gradient, update, away. Next to it, the memory curve sinks.

```math
\text{old: }G_1,\dots,G_L\ \text{then update}\qquad\text{new: }(G_L,\,W_L\!\leftarrow),\,(G_{L-1},\,W_{L-1}\!\leftarrow),\dots
```

**Source:** Sec. 2.3 (rearranging: 2.4 to 3.2 times less; in total 20 to 21 times), Fig. 8.

## 7. And it learns

> Then the test on a real chip. Three hundred and twenty kilobytes of memory, one megabyte of flash. One picture after the other, batch size one.
>
> They call up the camera, show it a person, press a button: "person". An empty room: "no person". A step of learning each time.
>
> The accuracy: eighty-nine percent on the standard task. The version from the cloud, with everything that goes with it, came to eighty-eight point seven.
>
> And the memory: from three hundred and three megabytes to about a hundred and fifty kilobytes. Two thousand times less. Compared to a simple conversion with standard routines, it's over twenty times faster as well.
>
> Two thousand times. Not through one brilliant thought, but through three decent ones, that don't get in each other's way.

**On screen:** the chip with a camera and two buttons. Pictures come in one after the other, the display gets more certain. Then the waterfall from 303 MB to 141 KB.

**Source:** Sec. 3, Table 5, Figs. 1, 9 (STM32F746; 89.1% against 88.7%; 141 KB in this paper, 149 KB in the later survey by the same group; 23 to 25 times faster than a full update with TF-Lite Micro kernels, whose time is projected because it doesn't fit).

## 8. A policy that goes on learning

> What does that mean for a robot? You know the adaptation from the R M A video. There, the policy was frozen, and a second network guessed what the ground was like. That was necessary, because you couldn't learn on the robot.
>
> Now you could. In principle. But let's take a look at what's missing.
>
> Here, there was a label with each picture. A button was pressed. A robot doesn't have that. It has a reward, perhaps, and it's delayed. With one example at a time, the gradient's very noisy. And if you learn from your own experience, you can also learn something bad. Then you've got a policy that gets worse in the field, and nobody notices.
>
> So for a start, something more modest: learn what gives you a label for free. Predict the next sensor value. Adjust the model of the motors. The truth comes one moment later, by itself.

**On screen:** a small robot. Three candidates for learning: "label from a person", "reward, delayed", "next sensor value". The third one is lit up: a free teacher.

```math
\mathcal L_t=\big\|\hat o_{t+1}(o_t,a_t;\theta)-o_{t+1}\big\|^2\qquad\text{(a label for every step)}
```

**Source:** our outlook. The paper only covers image recognition; see [RMA](../../robot-rl/sim-to-real/rma.md), [Adaptation and residuals](../../foundations/policy-math.md).

## 9. The recipe

> Let's hold on to the recipe, rather than to the number.
>
> First: check your units. If something doesn't learn, look at the ratio of the step to the weight, layer by layer. That helps far beyond small chips.
>
> Second: not everything's equally important. Measure what a part contributes, and what it costs. Then pack your rucksack.
>
> Third: plan before you run. Anything that you know in advance doesn't have to be found out on the device.
>
> And now, we've seen networks for small chips, and learning on small chips. The next cluster is about the unspectacular part, without which all this would stay on paper. Who actually multiplies the numbers? And how do you measure honestly, who does it best?

**On screen:** three cards: "check the units", "pack the rucksack", "plan before running". Then the camera drives down into the chip, to the individual instructions.

**Source:** synthesis ours; see [CMSIS-NN](../runtimes-benchmarks/cmsis-nn.md).

## Maths sheet

**M1. QAS.** With G̃ = s⁻²·sG_W = G_W/s, the step in real units is s·ηG̃ = ηG_W: exactly the ordinary SGD step in W. The bias: its scale is s_W·s_x, so (s_W s_x)⁻².

**M2. Why Adam nearly heals it.** m/√v is invariant to scaling the gradient; the step is then independent of s, but it still has to be compared with the size of W̄.

**M3. Rounding small steps.** If |ηG̃| < 0.5, an int8 weight wouldn't move at all. So you need the update in a finer format, or accumulated. The paper accumulates gradients for VWW (without it: 86.6 instead of 89.1%), but doesn't say how smaller steps are rounded: **not stated in the paper**.

**M4. Knapsack.** Additive contributions are an approximation. Memory isn't additive (a maximum over time).

**M5. Memory of a channel ratio r.** For gradients of r·C output channels, the weight gradient shrinks to r. The stored input shrinks only if the selection concerns the input channels.

**M6. Policy.** Not in the paper. If you use −log π·Â: with batch 1, the variance is large; see M-sheets in the foundations.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Chip | STM32F746, 320 KB RAM, 1 MB flash | Sec. 3 |
| Networks | MobileNetV2 (0.35), ProxylessNAS (0.3), MCUNet (23M operations, 0.48M parameters) | Sec. 3 |
| Batch, optimiser | 1; SGD with QAS, no momentum, no weight decay; gradient accumulation for VWW | Sec. 3 |
| Epochs | 50 (VWW: 10), cosine with warm-up | Sec. 3 |
| Ratios | 0, 1/8, 1/4, 1/2, 1 | Sec. 2.2 |
| Search | evolutionary, offline | Sec. 2.2 |
| Learning rate | tuned per run, **no number stated in the paper** | Sec. 3 |

```python
def qas_step(net, lr):                                   # after backward on the int graph
    for l in net.trainable:
        l.W_int -= lr * l.W_int.grad[l.sel] / l.s_w**2
        l.b_int -= lr * l.b_int.grad / (l.s_w * l.s_x)**2

# offline: price list, then search
base = finetune(net, train=["head"])
gain = {(i, r): finetune(net, train=["head", W(i, r)]) - base for i in layers for r in (1/8, 1/4, 1/2, 1)}
plan = evolve(score=lambda p: gain_bias[p.k] + sum(gain[x] for x in p.items), limit=peak_memory, budget=100_000)

# compile: graph = forward + backward(plan); drop dead nodes; schedule each update right after its gradient
```

**Tests for the future code**
1. s = 0.01: the ratio is off by exactly 10⁴ without QAS, and by 1 with it.
2. One QAS step in int (without rounding) equals an SGD step in float, up to 1e-6.
3. Remove the dead nodes: same gradients as before for the selected weights.
4. With the update placed directly after the gradient: the same weights after the step. (Careful: the layer before still needs the old W for its own gradient!)
5. Fine-tuning with int8: SGD < SGD + QAS ≈ float.

**Start small.** A network with three layers and fake quantisation, on the laptop. Draw ‖W‖/‖G‖ per layer, with and without QAS. That's section 2 as an animation.

## Check yourself
1. Two layers have scales of 0.01 and 0.1. By what factor do their correct learning rates differ without QAS?
2. Why is it dangerous to add up individually measured contributions?
3. Which signal on your robot delivers a label for free, 100 times per second?
