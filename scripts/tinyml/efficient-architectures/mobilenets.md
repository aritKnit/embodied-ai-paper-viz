# MobileNets: two small steps instead of a big one

**Paper:** Howard et al. (Google), 2017, [arXiv:1704.04861](https://arxiv.org/abs/1704.04861)
**The question:** a convolution does two jobs at the same time. What if you separate them?
**By the end you can:** derive the cost of depthwise separable convolutions, scale a network with two multipliers, and predict where the time goes.
**Assumed:** convolutions, parameter counting. **Built here:** factorised convolution, width and resolution multipliers, accuracy–cost curves. Watch [SqueezeNet](squeezenet.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The wrong currency

> SqueezeNet saved on numbers. Fifty times fewer. And then it needed more than twice as much computing.
>
> For a phone in twenty seventeen, that's the wrong currency. It has gigabytes of storage. What it lacks is time and battery. The camera delivers thirty images per second. So there's a thirtieth of a second for each, and then the next one's there.
>
> The time depends on the number of multiplications. So let's count those. Not how much is written down. How much is done.
>
> And for that, you have to look at the workhorse. The ordinary three-by-three convolution. It does nearly all the work in most networks. And it does two things at the same time, without anyone having asked it to.

**On screen:** a phone with a camera: a new image every 33 ms. Next to it, two counters: "numbers" (small) and "multiplications" (racing).

**Source:** Secs. 1, 2; operations of SqueezeNet: Table 9 (1,700M).

## 2. Two jobs in one

> Take a layer in the middle of the network. The image is fourteen by fourteen, and five hundred and twelve channels deep. Five hundred and twelve should come out again.
>
> What does one filter do? It looks at a three-by-three window. In all five hundred and twelve channels at once. It multiplies everything, adds it up, one number. Then the next filter does the same again.
>
> So there are two things in it. It looks around in space: is there an edge here? And it mixes the channels: edge plus red plus round gives apple.
>
> The bill: nine, times five hundred and twelve, times five hundred and twelve, times a hundred and ninety-six places. Four hundred and sixty-two million multiplications. For a single layer.
>
> The two jobs are multiplied with each other. Nine times five hundred and twelve. And whenever something's multiplied, you should ask whether you could add it instead.

**On screen:** a filter as a thick block. Two arrows colour it: sideways "look", in depth "mix". The counter: 462M.

```math
\text{Cost}=D_K^2\cdot M\cdot N\cdot D_F^2=9\cdot512\cdot512\cdot14^2\approx462\text{M}
```

**Source:** Sec. 3.1, Eq. 2, Table 3 (D_K = 3, M = N = 512, D_F = 14).

## 3. One after the other

> So, one after the other. First only looking. Each channel gets its own small filter, three by three, one layer thick. It doesn't look at the other channels. That's called depthwise.
>
> Cost: nine times five hundred and twelve times a hundred and ninety-six. Zero point nine million. That's practically nothing.
>
> Then only mixing. A one-by-one filter, that at every place goes through all five hundred and twelve channels. It doesn't look at any neighbours. That's called pointwise. And there are five hundred and twelve of them. Fifty-one million.
>
> Together: fifty-two. Instead of four hundred and sixty-two. Nearly nine times less.
>
> The formula for it is beautifully short. One over the number of output channels, plus one over the window size squared. The first is tiny. So what remains is a ninth. Just as if the looking had become free.

**On screen:** the thick block falls into 512 thin little discs and 512 long needles. The two sums, 0.9M and 51.4M. Then the formula, and the first term fades.

```math
\frac{D_K^2MD_F^2+MND_F^2}{D_K^2MND_F^2}=\frac1N+\frac1{D_K^2}=\frac1{512}+\frac19\approx0.113
```

**Source:** Sec. 3.1, Eqs. 3–5, Table 3 (52.3M).

## 4. What have we lost?

> That can't be free of charge. An ordinary filter can look for an edge in the red channel, and for a spot in the green one, and combine the two. And the next one can combine a different edge with a different spot.
>
> After the separation, there's only one single look per channel. All five hundred and twelve outputs have to be mixed from the same five hundred and twelve pre-processed images. There's no longer a separate look for each output.
>
> In the language of linear algebra: fix one input channel. The filters for all outputs form a matrix. Nine rows for the places, one column per output. Before, any matrix was allowed. Now, only a column times a row. Rank one.
>
> And how much does that hurt? They build the same network twice. With ordinary convolutions: seventy-one point seven percent. With separated ones: seventy point six. One point. For eight and a half times less work and seven times fewer numbers. That's one of the best deals in the history of this field.

**On screen:** a 9 × N matrix, freely filled. Next to it, one that arises from a column and a row. Then the two accuracy bars, almost equal, and the two cost bars, very unequal.

```math
K_{:,m,:}\in\mathbb R^{9\times N}\ \text{free}\quad\longrightarrow\quad K_{:,m,n}=\hat K_{:,m}\,P_{m,n}
```

**Source:** Table 4 (4,866M against 569M; 29.3M against 4.2M parameters). The matrix view is standard, and ours in this form (it ignores the nonlinearity in between).

## 5. The entire network

> The rest of the construction is nearly boring. One ordinary layer at the front. Then thirteen pairs: look, mix. Look, mix. Now and then, a step of two, so that the image gets smaller, and in return the channels get more. Average, classifier, done. Twenty-eight layers.
>
> After every layer, normalisation and a ReLU. No branches. No shortcuts.
>
> And where does the time go now? Ninety-five percent into the mixing. Three percent into the looking. We've made the looking so cheap that it no longer matters.
>
> That has a practical consequence. A one-by-one convolution is nothing but a matrix multiplication. Pixels by channels, times channels by channels. And matrix multiplications are what every chip has been optimised for, for decades. So it's not only fewer calculations. They're also the kind that the hardware likes best.

**On screen:** the chain of layers, coloured by time: a long green ribbon (mixing) with thin blue threads (looking). Then the 1 × 1 convolution folds up into a matrix multiplication.

```math
\underbrace{G}_{HW\times N}=\underbrace{F}_{HW\times M}\ \underbrace{P}_{M\times N}
```

**Source:** Sec. 3.2, Tables 1, 2 (1×1: 94.86% of operations, 74.59% of parameters; depthwise: 3.06%).

## 6. Two sliders

> And now something that the paper owes much of its success to. It's not one network. It's a family.
>
> There are two sliders. The first is called alpha, and makes every layer thinner. At a half, every layer has half the channels. Half going in, half coming out: a quarter of the cost.
>
> The second is called rho, and makes the image smaller. Half the edge length: also a quarter of the cost. The parameters stay the same.
>
> Alpha has four positions, rho as well. Sixteen networks. The largest has five hundred and sixty-nine million operations and seventy point six percent. With a quarter of the width, forty-one million, and fifty point six.
>
> Why does that matter so much? Because no two devices are the same. With this, you don't look for a network. You look at your budget, and pull the slider to it. If you draw the accuracy over the logarithm of the cost, you get almost a straight line. So each halving costs you roughly the same number of points.

**On screen:** two sliders. A small network shrinks and grows. Sixteen points appear on the chart, almost in a line, with a kink at the bottom.

```math
\text{Cost}(\alpha,\rho)\approx\alpha^2\rho^2\cdot\text{Cost}(1,1),\qquad \alpha=0.5:\ 569\cdot0.25=142\ \text{(paper: 149)}
```

**Source:** Secs. 3.3, 3.4, Eqs. 6–7, Tables 6, 7, Fig. 4.

## 7. Thinner or shorter?

> If you have to save, you could also leave layers out. What's better: a thin, deep network or a wide, short one?
>
> They try it out, with the same budget. Three quarters of the width: sixty-eight point four percent. Five layers fewer: sixty-five point three. So thin wins, by three points.
>
> Why? Every looking step widens the field of view. If you remove five of them, then the network sees less of the picture in the end. And between the steps, there are nonlinearities, which are lost as well.
>
> But hold on to this: it's an experiment at one point. EfficientNet asks this question systematically, two videos from now. Width, depth, resolution: how do you divide a budget between three sliders? And it'll turn out that you should never pull only one.

**On screen:** two networks with the same area: long and narrow, short and wide. The fields of view as squares over a picture: large and small.

**Source:** Table 5 (325M and 307M operations). The explanation by the receptive field is ours.

## 8. Compared, and used

> Against the big names. V G G sixteen, the workhorse of these years: seventy-one point five percent, with fifteen billion operations. MobileNet: seventy point six, with half a billion. One point less, twenty-seven times less work.
>
> Against SqueezeNet, with half the width and a smaller picture: more accurate by almost three points, and twenty-two times less work. With about the same number of parameters. Here you see the difference between the two currencies.
>
> And it isn't only for sorting photos. It finds objects, it recognises faces, and it guesses where a photo was taken. Often with a trick: a large network as a teacher, and the small one learns from its answers. We'll get to that in the video about distillation.

**On screen:** the chart with logarithmic cost. VGG far to the right, MobileNet far to the left, at almost the same height. SqueezeNet at the bottom right.

**Source:** Tables 8, 9 (0.50 MobileNet-160: 60.2%, 76M, 1.32M parameters; SqueezeNet: 57.5%, 1,700M, 1.25M), Secs. 4.3–4.7.

## 9. From the phone to the chip

> For a phone, that was the breakthrough. For a microcontroller, one question remains, and you know it. What about the RAM?
>
> The first layers have large images. A hundred and twelve by a hundred and twelve, times sixty-four channels. That's eight hundred kilobytes for a single intermediate result. The chip has three hundred.
>
> So the sliders have to go a long way down. A quarter of the width, a picture of ninety-six pixels. Then it fits. Exactly this network is the "is there a person?" test in the MLPerf benchmark for tiny devices.
>
> The idea has outlived many of its successors. When you see "separable" somewhere today, that's this. Two jobs, that had always been done together. If you ever have a product of two large numbers in your code, take a look. Perhaps there's a sum hidden in it.

**On screen:** the first layers as a big block on a small chip. The sliders move down, it fits. Then the word a × b, which turns into a + b.

```math
112\cdot112\cdot64\ \text{bytes}\approx784\ \text{KB}\ \ (\text{int8})
```

**Source:** Table 1 for the shape; the memory calculation is ours. MLPerf Tiny: α = 0.25, 96 × 96. See [MobileNetV2](mobilenetv2.md), [Distillation](../compression-quantization/distillation.md), [MLPerf Tiny](../runtimes-benchmarks/mlperf-tiny.md).

## Maths sheet

**M1. Reduction.** 1/N + 1/D_K². For D_K = 5: ≥ 1/25. So larger windows hardly cost anything here.

**M2. Tensor view.** K_{ijmn} = K̂_{ijm}P_{mn}: rank one per input channel. With a depth multiplier r: rank r.

**M3. Sliders.** Cost ∝ α²ρ² (the depthwise part only ∝ α), parameters ∝ α², RAM ∝ αρ².

**M4. Receptive field.** RF_{l+1} = RF_l + (k − 1)·Π strides.

**M5. Two currencies.** Time ≈ operations/throughput only holds if memory accesses aren't the bottleneck. Depthwise layers have a lower throughput per operation on most chips.

**M6. No policy.** A classifier, or the eye of a policy.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Structure | Conv 32 s2; then 64, 128 s2, 128, 256 s2, 256, 512 s2, 5 × 512, 1024 s2, 1024; average; 1,000 | Table 1 |
| After each layer | BatchNorm, ReLU | Sec. 3.2 |
| Optimiser | RMSprop, asynchronous | Sec. 3.2 |
| Weight decay | (almost) none on depthwise filters | Sec. 3.2 |
| Augmentation | less than for large networks, no label smoothing | Sec. 3.2 |
| Learning rate, batch | **not in our extraction** | n/a |

Table 1 gives the last depthwise layer a stride of 2, although the size remains 7 × 7. Take 1.

```python
def sep(cin, cout, stride):
    return nn.Sequential(
        nn.Conv2d(cin, cin, 3, stride, 1, groups=cin, bias=False), nn.BatchNorm2d(cin), nn.ReLU(),
        nn.Conv2d(cin, cout, 1, bias=False), nn.BatchNorm2d(cout), nn.ReLU())

cfg = [(64,1),(128,2),(128,1),(256,2),(256,1),(512,2)] + [(512,1)]*5 + [(1024,2),(1024,1)]
def mobilenet(alpha=1.0, classes=1000):
    c = int(32*alpha); layers = [conv_bn(3, c, stride=2)]
    for out, s in cfg: layers.append(sep(c, int(out*alpha), s)); c = int(out*alpha)
    return nn.Sequential(*layers, nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(c, classes))
```

**Tests for the future code**
1. 4.2M parameters and 569M operations for α = 1, 224 × 224.
2. One layer with 512 → 512 at 14 × 14: 52.3M.
3. The share of the 1 × 1 convolutions in the operations: about 95%.
4. α = 0.5 gives 149M and 1.3M.
5. Measure the time per layer on your device. Compare the share of the depthwise layers with 3%. Expect it to be higher.

**Start small.** CIFAR-10 with stride 1 at the front. Ordinary against separable, then a grid of α and image size, as a chart over log(operations).

## Check yourself
1. Why are 5 × 5 depthwise filters almost free, and why don't people always use them?
2. Your budget falls by half. How do you distribute that between α and ρ if your RAM is short as well?
3. Where in this network would you look for the RAM peak?
