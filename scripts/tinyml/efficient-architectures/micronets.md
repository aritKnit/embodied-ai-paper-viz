# MicroNets: counting is enough, if you count the right things

**Paper:** Banbury et al. (Arm, Harvard), MLSys 2021, [arXiv:2010.11267](https://arxiv.org/abs/2010.11267)
**The question:** can you predict how fast a network runs on a microcontroller without ever loading it onto one?
**By the end you can:** say when operations are a good stand-in for time and energy, and write a differentiable search with memory constraints.
**Assumed:** MobileNetV2 blocks, quantisation basics. **Built here:** latency models, energy from power and time, differentiable architecture search. Watch [MCUNet](mcunet.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The long way through the cable

> You want to know how fast your network is on a small chip. So: convert the model. Compile it. Plug in the cable. Flash it. Start it, and stop the time. If it goes well, a minute.
>
> Now you want to let a programme search for the best network. It'd like to try out a hundred thousand. That's ten weeks. For one chip.
>
> With large networks, you help yourself. You count the operations, and say: that'll be the time, more or less. And then somebody always stands up and says: that isn't true! The number of operations isn't the time. In this series, I've said it several times myself.
>
> This paper takes a chip, a stopwatch and a power meter. And finds out that both sides are right.

**On screen:** the loop of convert, flash, measure, with a clock. Times 100,000. Then two people arguing: "Count!" – "Measure!"

**Source:** Secs. 1, 3. The minute is our estimate.

## 2. A single layer lies

> First, single layers. Ordinary convolution, depthwise, fully connected, many sizes. Draw the time over the number of operations.
>
> The points are scattered all over the place. Two layers with the same number of operations can take very different times. Depthwise convolutions, for example, are slow per operation.
>
> And then there are curiosities. A layer with a hundred and thirty-eight channels: thirty-seven milliseconds. Now make it larger, a hundred and forty channels. Twenty-one! More work, and almost half the time.
>
> Why? The fast routines process channels in groups of four. A hundred and forty is divisible by four. A hundred and thirty-eight isn't. So the slow path has to help out.
>
> The first lesson, then: whoever says that counting's no use is right. For a single layer.

**On screen:** a cloud of points without a clear line. Then two bars: 138 channels, 37.5 ms; 140 channels, 21.5 ms. Four fingers grip blocks of four, and in the first case, two are left over.

```math
140=4\cdot35,\qquad 138=4\cdot34+2,\qquad \frac{37.5}{21.5}\approx1.74
```

**Source:** Sec. 3.2, Fig. 3. (The paper speaks of a "57% speedup"; from the two times, it's a factor of 1.74.) The groups of four match the CMSIS-NN kernels.

## 3. The whole tells the truth

> Then the second experiment. They take entire networks. Many of them, randomly assembled from the same kit. And again: time over operations.
>
> A straight line. Almost perfect. It explains between ninety-five and ninety-nine percent of the differences.
>
> How's that possible, if the parts are so scattered? Because in networks from the same kit, the mixture's always similar. So much of this kind, so much of that. The special cases average out. It's like a supermarket. A single article may be cheap or expensive. But two full trolleys, filled by the same family, cost about the same per kilo.
>
> But only by the same family! With a different kit, there's also a straight line. With a different slope. The kit for speech is forty percent faster per operation than the one for small images.
>
> So the second lesson: within one search space, you may count. Between two of them, you mayn't.

**On screen:** the points of the entire networks line up. Then a second line, with another slope, in another colour. The trolleys of two families.

```math
t(m)\approx a_{\mathcal S}\cdot\text{Ops}(m)+b,\qquad 0.95<r^2<0.99,\qquad a_{\mathcal S}\ \text{depends on the kit }\mathcal S
```

**Source:** Sec. 3.3, Fig. 4. The trolley explanation is ours.

## 4. And the battery?

> Now the power meter. Four hundred networks, of all sizes. How much power does the chip draw while it's calculating?
>
> Always the same. The variation's under one percent. The chip doesn't care which network it's running. It's on, or it's off.
>
> That makes the energy simple. Energy is power times time. If the power's constant, then only the time counts. And the time's proportional to the operations. So: half as many operations, half as much battery.
>
> And one more consequence that's surprising. Compare two chips. The larger one's twice as fast, but draws three times the power. Then it needs more energy per image, although it's finished earlier. If you've got time, take the slow one.
>
> With large processors, all this is messier. They clock up and down, they've got caches and many cores. The simplicity of small chips is a gift. You can still calculate with a pencil.

**On screen:** the power meter: a flat line, whether a large or a small network. Then rectangles: power × time = area. A low, long rectangle against a tall, short one.

```math
E=P\cdot t,\quad \frac{\sigma_P}{\mu_P}=0.0073\ \Rightarrow\ E\propto t\propto\text{Ops};\qquad 0.1\,\text{W}\cdot0.426\,\text{s}\approx43\ \text{mJ},\quad 0.3\,\text{W}\cdot0.187\,\text{s}\approx56\ \text{mJ}
```

**Source:** Sec. 3.4, Fig. 5, Table 1. The two energies are our estimate from the nominal powers; measured for this network (KWS-M): 70.6 and 83.2 mJ (Table 4). The order's the same.

## 5. A network that contains all networks

> So: counting's allowed. And operations have a wonderful property compared with a stopwatch. You can differentiate them.
>
> The search works like this. Build a super-network. At every layer, there isn't a single width, but ten candidates. Ten percent, twenty percent, up to a hundred. And each candidate has a slider z, that says how much it contributes. The sliders add up to one.
>
> The output of the layer is the mixture. In the beginning, everybody has a say. During training, two things are learned at the same time: the weights of the filters, and the sliders. In the end, only one slider's left at one, and the others are at zero.
>
> So a choice has been turned into a mixture. You can't differentiate a choice. You can a mixture. With the R T one tokens, we saw the opposite move. There, something continuous was made discrete, so that you could classify. Here, something discrete is made continuous, so that you can climb.

**On screen:** a layer as a mixing desk with ten faders. At first, all are half up. Then one after the other goes down, until a single one is at the top.

```math
y=\sum_{k=1}^{K}z_k\,f_k(x,\theta_k),\qquad \sum_kz_k=1
```

**Source:** Sec. 5.1, Eq. 1; the ten widths: Sec. 5.2. The exact relaxation of z (e.g. Gumbel-softmax) should be looked up in Sec. 5.1 before coding.

## 6. Paying the budgets

> And now the three bills. All three can be written with the sliders.
>
> Flash: the sum of the weights, each weighted with its slider. Time: the sum of the operations, weighted in the same way. That's simple, because both add up over the layers.
>
> The RAM is trickier. It doesn't add up. What counts is the worst moment. So for each layer: everything that has to be in memory at the same time, inputs plus outputs. And over that, the maximum.
>
> Then a penalty. If you're under the budget, it's zero. If you're over it, it costs. The gradient flows back to the sliders, and says: take the narrower one here.
>
> The maximum has a peculiarity. The gradient only goes to the one layer that's the peak at the moment. All the others feel nothing. If this one shrinks, another becomes the peak. So the search files down one mountain after the other, until everything's equally flat. You've seen this picture. It's the memory profile from MCUNet.

**On screen:** three gauges: flash (sum), time (sum), RAM (maximum). In the memory profile, the highest peak glows red, and is filed down. Then the next one glows.

```math
\mathcal L=\mathcal L_{CE}+\lambda_1\Big[\sum_n\sum_kz_{nk}|\theta_{nk}|-F\Big]_++\lambda_2\Big[\sum_n\sum_kz_{nk}c_{nk}-C\Big]_++\lambda_3\Big[\max_n\big(\textstyle\sum|x_n|+\sum|y_n|\big)-R\Big]_+
```

**Source:** Sec. 5.1 with Eq. 2, Secs. 5.1.1, 5.1.2. The hinge form of the penalty is our summary; check the exact form in the paper.

## 7. Three tasks

> They search for three kinds of tasks that small chips really do. Is there a person in the picture? Which of twelve words was spoken? Does this machine sound strange?
>
> For words, on the smallest of the three chips, one that costs about three dollars: ninety-five point eight percent, with a hundred and three kilobytes of RAM. A known network with the same accuracy needs twice as much. And doesn't fit.
>
> For the machine sounds, the difference is even larger. The usual small solution scores eighty-five. The networks that they found: ninety-five to ninety-seven, still on the chip.
>
> For the person in the picture, it's less clear. There, others reach more, on the largest chip. And the open runtime from Google that the authors use takes a share of the memory for itself. The strongest rival, MCUNet, comes with its own.

**On screen:** three little scenes: a doorbell, a voice, a machine. For each one, the chip on which it runs, and the bar next to the reference.

**Source:** Tables 1–4, Secs. 6.2–6.5 (KWS-M 95.8%, 103.3 KB, against DS-CNN-L 95.9%, 201.3 KB; anomaly detection: AUC 84.8 against 95.4–97.3).

## 8. Four bits, on a chip that can't do that

> And a trick at the end. If the memory's short, could you go from eight bits to four? Everything half as large?
>
> The chip can't calculate with four bits. It has to unpack each pair into two larger numbers, calculate, and pack them again. That costs time. About twenty to thirty percent.
>
> But in return, twice as large a network fits. And a larger one with four bits beats a smaller one with eight: half a point better, with a similar memory.
>
> Here, too, there's an exchange rate, then. You're paying with time, and buying memory. Whether that's a good deal depends on what you're short of. Do you notice how often this sentence comes up? In TinyML, there's no "better". There's only "better for this chip".

**On screen:** a byte is split into two halves. An unpacking station in front of the calculator, a clock runs along: +29%. Next to it, the memory: −42%.

**Source:** Sec. 6.3, Table 2 (KWS-L: 96.5%, 208 KB, 0.59 s with 8 bits; 96.3%, 121 KB estimated, 0.76 s with 4 bits), App. D.

## 9. When may you count?

> Let's finish the argument from the beginning. "Operations aren't the time." True, for a single layer, for different kits, for a phone with eight cores.
>
> "Operations predict the time." Also true. For whole networks, from the same kit, on a simple chip.
>
> Both sides had measured properly. They'd only measured different things. That's worth remembering for more than just this topic. If two experts contradict each other, ask first about the conditions.
>
> And for your next project, a recipe. Take your kit. Measure twenty random networks on your chip. Draw the line. If it fits, throw away the cable, and count.

**On screen:** the two people from the beginning shake hands. Between them, two diagrams: a cloud and a line. Then twenty points and a ruler.

**Source:** synthesis ours; see [MLPerf Tiny](../runtimes-benchmarks/mlperf-tiny.md), [CMSIS-NN](../runtimes-benchmarks/cmsis-nn.md).

## Maths sheet

**M1. Why sums become linear.** t = Σ_l o_l/v_{type(l)}. If the shares s_j = O_j/O are similar in the kit: t ≈ O·Σ_j s_j/v_j. The scatter of the shares gives the scatter around the line.

**M2. Energy.** E = P·t for a constant P. With sleep: E_day = N·P·t + P_sleep·(T − N·t). With few images per day, the sleep dominates.

**M3. Relaxation.** z = softmax((α + g)/τ), g ~ Gumbel; τ → 0: a choice.

**M4. Subgradient of the maximum.** Only the arg max receives a gradient. A smooth version: τ·log Σ exp(m_n/τ).

**M5. Shared weights.** The candidates of different widths may use the same first channels: a mask over the channels instead of ten filters.

**M6. No policy.** Compare with the reinforcement search behind EfficientNet: there, log π(m)·R; here, a gradient straight through the mixture.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Chips | F446RE (M4, 128 KB, 0.5 MB, 0.1 W), F746ZG (M7, 320 KB, 1 MB, 0.3 W), F767ZI (M7, 512 KB, 2 MB, 0.3 W) | Table 1 |
| Images | MobileNetV2 kit, widths 10–100%, grey, 50 × 50 or 160 × 160, 200 epochs, batch 768, learning rate 0.36 → 0.0008 | Sec. 5.2 |
| Words | enlarged DS-CNN, 100 epochs, batch 512, 0.01 → 1e-5 | Sec. 5.2 |
| Sounds | DS-CNN-L, 50 epochs, mixup 0.3 | Sec. 5.2 |
| Channels | multiples of 4 | Sec. 5.2 |
| Teacher | MobileNetV2, weight 0.5, temperature 4 (images) | Sec. 5.2 |
| Fixed costs | 4 KB RAM, 37 KB flash for the runtime | Sec. 3.1 |
| λ₁, λ₂, λ₃ | **not in our extraction** | n/a |

```python
class SearchConv(nn.Module):
    def __init__(self, cin, cmax, widths):
        super().__init__(); self.conv = nn.Conv2d(cin, cmax, 3, padding=1)
        self.alpha = nn.Parameter(torch.zeros(len(widths)))
        self.register_buffer("mask", stack([(arange(cmax) < w).float() for w in widths]))
    def forward(self, x, cin_eff, tau):
        z = F.gumbel_softmax(self.alpha, tau)
        m = z @ self.mask;  c = m.sum()                     # effective width, differentiable
        y = self.conv(x) * m[None, :, None, None]
        H, W = y.shape[-2:]
        return y, c, dict(flash=9*cin_eff*c, ops=9*cin_eff*c*H*W, ram=cin_eff*x.shape[2]*x.shape[3] + c*H*W)

loss = ce + l1*relu(sum(flash) - F_max) + l2*relu(sum(ops) - C_max) + l3*relu(max(ram) - R_max)
```

This is our own compact version with a shared filter.

**Tests for the future code**
1. With λ = 0, the search tends towards the widest network.
2. With a tight RAM budget, the early layers shrink, not the late ones.
3. The effective width at the end equals exactly one of the candidates (τ small).
4. 20 random networks on the chip or in an emulator: r² > 0.95.
5. Layers with 138 and 140 channels: compare the times. The effect should appear with CMSIS-NN.

**Start small.** Speech commands with a four-layer network and the RAM budget as the only constraint. Everything on the laptop, the chip only at the end.

## Check yourself
1. Your kit now contains fully connected layers of very different sizes. Does the line still hold?
2. When does the faster chip need less energy after all? (Think of M2.)
3. Why can you simply add up the flash bill, but not the RAM bill?
