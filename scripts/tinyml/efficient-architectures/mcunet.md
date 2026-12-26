# MCUNet: ImageNet in 320 kilobytes

**Paper:** Lin et al., NeurIPS 2020, [arXiv:2007.10319](https://arxiv.org/abs/2007.10319)
**The question:** which resource actually runs out first on a microcontroller, and why can better software raise accuracy?
**By the end you can:** estimate a layer's peak SRAM by hand, and explain why the network and the runtime must be designed together.
**Assumed:** CNNs, int8 quantisation, inference runtimes. **Built here:** peak activation memory, constrained search, integer arithmetic, in-place depthwise convolution. This one has no RL policy, so the foundation script isn't needed.

Lines starting with `>` are narration, spoken word for word.

## 1. The budget

> If you've deployed models at the edge, you've probably fought for milliseconds on a device with gigabytes of memory. Let's take the gigabytes away.
>
> This is an STM32F746 microcontroller. It has three hundred and twenty kilobytes of SRAM, and one megabyte of flash. There's no DRAM to fall back on. A phone from the same period has four gigabytes of memory, more than ten thousand times as much.
>
> The task is ImageNet. A thousand classes. The obvious candidate is MobileNetV2, a network designed to be small. Quantise it to eight bits, and it still needs one point seven megabytes of memory at its peak. That's five point three times too much.
>
> So a network famous for being small does not fit. Small in what sense, then?

**On screen:** bars on a log axis: 4 GB phone, 1.7 MB int8 MobileNetV2, and a thin 320 kB line. Zoom until the 320 kB line fills the frame, and the 1.7 MB bar runs off the top.

**Source:** Sec. 1, Table 1.

## 2. Two memories, two different problems

> A microcontroller has two kinds of memory, and they hold different things.
>
> Flash is read-only while the program runs. Weights don't change during inference, so they live there. SRAM is what you can write to. Activations, the numbers flowing between layers, have to live there.
>
> So flash limits how many parameters you have in total. SRAM limits something else: the worst single moment, when a layer needs its input and its output alive at the same time.
>
> Let's compute one of those moments. A typical first layer takes an image of two twenty-four by two twenty-four by three. In eight bits that's about a hundred and fifty kilobytes. It produces a map of a hundred and twelve by a hundred and twelve, with thirty-two channels. That's about four hundred kilobytes.
>
> The output of the very first layer is already bigger than all the memory we have. Add the input, and we're at five hundred and fifty.
>
> And here's the trap. How many weights does that layer have? Three by three, by three, by thirty-two. Eight hundred and sixty-four. In a parameter count, this layer is invisible. In SRAM, it ends the project.

**On screen:** split screen of flash (weights, static) and SRAM (activations, breathing in and out as a cursor moves through the layers). At layer 1, two blocks, 151 kB and 401 kB, stack past the 320 kB line. The weight counter beside them reads 864.

**Source:** the memory split is Sec. 1. The layer calculation is ours, for a standard stride-2 first convolution, using 1 kB = 1000 bytes.

## 3. Optimising the wrong number

> This explains an odd fact in the paper. Compare MobileNetV2 with ResNet-18, at similar accuracy. MobileNetV2 has four point six times fewer parameters. But its peak activation is one point eight times larger.
>
> Years of work on efficient networks reduced parameters and operations. Peak memory wasn't the target, so nobody was guarding it. It got worse.
>
> The natural repair is to scale the whole network down. Use fewer channels, and smaller images. Activation memory falls with the square of the resolution, so this does work. It fits. And accuracy falls to thirty-five percent.
>
> Shrinking treats every layer the same. But only a few layers are at the peak. We're starving the whole network to fix its worst moment.

**On screen:** memory profile per layer as a skyline with one tall tower. Uniform scaling lowers every building until the tower fits, leaving wasted empty space above the rest.

**Source:** Sec. 1, Fig. 1, Fig. 11, Table 2.

## 4. Say it as an optimisation problem

> Let's write down what we actually want. Choose an architecture, a. Maximise its accuracy, after its weights have been trained. Subject to three limits: peak memory under the SRAM, model size under the flash, and latency under the deadline.
>
> The three limits scale differently, and that's the key to the whole paper. Let r be the resolution, and w the width. Activations are height times width times channels. So they grow with r squared, times w. Weights are kernel area, times input channels, times output channels. So they grow with w squared, and don't depend on r at all. Computation is the product of both effects: r squared, w squared.
>
> Try it. Halve the resolution: activations fall four times, and weights don't move. Halve the width instead: activations only halve, and weights fall four times.
>
> So resolution is the lever for SRAM, and width is the lever for flash. Each chip has its own ratio of the two, and so its own best combination.
>
> And notice that this isn't a problem you can solve with gradients. Accuracy sits behind a full training run, and the memory limit is a hard yes or no. Some architecture-search methods treat that as reinforcement learning: a policy proposes networks, and the reward is accuracy. MCUNet doesn't. There's no policy here, and no reward signal. It uses a memory check, a counting heuristic, and evolution.

**On screen:** the constrained problem below. Then two sliders, r and w, driving three gauges (SRAM, flash, MACs) at rates r²w, w² and r²w².

```math
\max_a\ \text{Acc}\big(a,\theta^*(a)\big)\quad\text{s.t.}\quad \text{Peak}(a)\le S_{\text{RAM}},\quad \text{Size}(a)\le S_{\text{flash}},\quad \text{Latency}(a)\le T
```

**Source:** our formalisation of Sec. 3. The scaling laws are standard and hold for the convolution layers.

## 5. Search the space before you search the network

> So use architecture search. Let an algorithm pick the kernel sizes, depths and widths for each layer. But search inside what space? Someone has to choose the overall image resolution and the width of the network. For phones, people use settings refined over years. For a microcontroller, there's no such tradition.
>
> TinyNAS makes that the first stage of the search. Take twelve resolutions and nine width multipliers. That gives a hundred and eight candidate spaces. Each one contains around ten to the twenty-five networks. We cannot train our way through that.
>
> So they need a cheap test for a good space. Here it is. Sample a thousand networks from each space. Keep those that fit in memory. Then look at how much computation they do. Choose the space with the highest average.
>
> That should feel backwards. Aren't we trying to reduce computation? No. Memory is the hard wall. Among the networks that already fit behind the wall, more computation usually means more capacity, and more capacity usually means better accuracy. So a good space is one that turns each byte of SRAM into the most useful arithmetic.
>
> It's a rule of thumb, and the authors check it empirically rather than prove it. But it needs no training at all, so a hundred and eight spaces become affordable.
>
> The second stage is more familiar. Train one large network that contains all the smaller ones and shares their weights. Then run an evolutionary search over it, rejecting anything that doesn't fit.

**On screen:** a 12 × 9 grid of spaces. Each cell drops 1000 dots, dots over the memory wall vanish, and the survivors form a FLOPs histogram. The cell with the rightmost mean lights up.

**Source:** Sec. 3.1, App. D.

## 6. Where else is the memory going?

> So far we've blamed the network. Now look at the software that runs it.
>
> A typical runtime for microcontrollers is an interpreter. It carries the model as data, and decides what to do while running. That's flexible, and flexibility has a price. The paper measures it: up to sixty-five percent of peak memory, and twenty-two percent extra latency.
>
> But on a microcontroller, the model never changes after you flash it. So why decide anything at run time? TinyEngine moves those decisions to compile time. It generates code for exactly this network. Operations you don't use are never compiled in. Loops are unrolled for the kernel sizes you actually have. Memory is planned for the whole network, not one layer at a time.
>
> Then there's a lovely trick. A depthwise convolution filters each channel separately. Channel seven's output depends only on channel seven's input. So once channel seven is done, its input is dead.
>
> The usual implementation keeps all N input channels and all N output channels. Two N buffers. Instead, compute the first channel into one spare buffer. Now channel one's input is free, so write channel two's output there. Then channel three's output goes into channel two's old place, and so on. At the end, copy the spare buffer back. N plus one buffers instead of two N.
>
> For thirty-two channels, that's thirty-three instead of sixty-four. Almost half. On real hardware, they measure a reduction of one point six times.

**On screen:** 32 input tiles and 32 output tiles. The output tiles dissolve, leaving one spare tile. Colours then shift along the row one step at a time as each output lands in the slot just freed.

**Source:** Secs. 2 and 3.2, Fig. 5.

## 7. Arithmetic without floats

> To write this engine, we need one more piece: how a chip runs a layer with integers only.
>
> Every real number r is stored as an eight-bit integer q, with a scale S and an offset Z. Real equals scale, times q minus Z.
>
> Multiply a weight by an input, and the two scales multiply as well. Add up the products in a thirty-two-bit accumulator. Then convert back to the scale of the output. That conversion is multiplication by a single constant, M: the two input scales over the output scale.
>
> M is known before the program ever runs. So we store it as an integer and a shift. Take scales of zero point zero two and zero point zero zero five, and an output scale of zero point zero five. M is zero point zero zero two. If the accumulator holds twelve thousand, the output is twenty-four. No floating point was used on the device.
>
> The four-byte accumulator also explains something about memory. Only one is needed per output value, and only while that value is being computed. The large arrays stay at one byte per element.

**On screen:** an int8 dot product flowing into a 32-bit accumulator showing 12000. It passes through "× M₀, shift" and lands as 24 in an 8-bit cell.

```math
r=S(q-Z),\qquad q_3=Z_3+M\sum_i (q_{1,i}-Z_1)(q_{2,i}-Z_2),\qquad M=\frac{S_1S_2}{S_3}=2^{-n}M_0,\ M_0\in[0.5,1)
```

**Source:** the standard integer-only scheme (Jacob et al., [arXiv:1712.05877](https://arxiv.org/abs/1712.05877), also in this charter). MCUNet uses int8 linear quantisation (App. E). The numbers are ours.

## 8. Software that raises accuracy

> Now the result I find most instructive. Same chip: three hundred and twenty kilobytes, one megabyte. Four combinations.
>
> Start with the scaled-down MobileNetV2 on Arm's existing library, CMSIS-NN. Thirty-five point two percent.
>
> Change only the engine. The accuracy becomes forty-seven point four. But an engine doesn't change what a network computes. How can it change accuracy? Because it frees memory, and a larger version of the network now fits.
>
> Go back, and change only the network search. Fifty-five point five.
>
> Change both. Sixty-one point eight.
>
> That's the argument for co-design. The engine decides how much room there is, and the search decides how to fill it. If you search against the wrong engine, you get the best network for a budget you don't really have.

**On screen:** a 2 × 2 table filling in: 35.2, 47.4, 55.5, 61.8. Beside it, the SRAM box physically widens when the engine changes, and the network inside grows to fill it.

**Source:** Table 2.

## 9. How far it goes

> Move to a bigger microcontroller, the H743, with five hundred and twelve kilobytes of SRAM and two megabytes of flash. With four-bit weights, MCUNet reaches seventy point seven percent. The paper claims this is the first result above seventy on an off-the-shelf commercial microcontroller.
>
> But don't quote that number without its conditions. It's the larger chip, with four-bit quantisation. And if you need speed, accuracy drops: on the smaller board, at ten frames per second, it's forty point five.
>
> There's also a useful design rule in how the search behaves. Give it more SRAM, and it chooses higher resolution. Give it more flash, and it chooses wider layers. That's just what our two-memories picture predicts. Resolution costs activations. Width costs weights most of all.

**On screen:** an accuracy ladder with conditions attached to each rung: 40.5% (F746, 10 FPS), 49.9% (F746, 5 FPS), 61.8% (F746), 70.7% (H743, 4-bit). Then two sliders, SRAM pulling the image larger and flash pulling the layers wider.

**Source:** Tables 3 and 4, Fig. 12.

## 10. The tower is still there

> What's left? Look at the memory skyline once more. Even in a searched network, the early layers are the tall ones, because that's where the image is still large.
>
> MCUNet makes the tower shorter. It still computes each layer over the whole image. The follow-up asks a sharper question: do we need the whole image in memory at once? What if we process those early layers one patch at a time?
>
> That's MCUNet version two. And after that comes a harder question. All of this was inference. Training has to keep activations for the backward pass. Can that fit in two hundred and fifty-six kilobytes?
>
> For now, keep one habit from this paper. Before you ask how big a model is, ask: big in which memory, and at which moment?

**On screen:** the skyline again, with the first towers sliced into patches as a teaser. End on the two-memory split screen.

## Maths sheet

**M1. Cost of a layer** (output H × W, kernel k, channels C_in → C_out, int8, no bias):

| Layer | MACs | Weights (bytes) |
|---|---|---|
| Standard conv | H·W·k²·C_in·C_out | k²·C_in·C_out |
| Depthwise | H·W·k²·C | k²·C |
| Pointwise (1×1) | H·W·C_in·C_out | C_in·C_out |

Depthwise plus pointwise against standard: ratio = 1/C_out + 1/k². For k = 3 and C_out = 128 that's 0.119, or 8.4× fewer MACs.

**M2. Peak memory.** At step l, everything still needed must be alive:

```math
\text{Peak}=\max_l\ \sum_{t\,\in\,\text{live}(l)} H_tW_tC_t
```

For a plain chain, live(l) is input + output. A residual block also keeps the skip tensor alive until the addition. In-place depthwise replaces 2·H·W·C with H·W·(C + 1).

**M3. Buffer sizing** (paper Eqs. 1–2). M = max over layers of (k² · C_in). Layer j then tiles its output width by ⌊M / (k_j² · C_in,j)⌋, so small layers reuse the buffer that the largest layer forces us to allocate.

**M4. Choosing the space.** For each of 108 pairs (w, r), sample 1000 networks, keep those with Peak ≤ SRAM and Size ≤ flash, and pick the space with the largest mean MACs.

## Build sheet

Build in this order: **(1)** peak-memory calculator, **(2)** space selection, **(3)** in-place depthwise in C, **(4)** search. The first two need no training and no hardware.

| Setting | Value | From |
|---|---|---|
| Resolutions | 48 to 224 in steps of 16 (12 values) | Sec. 3.1 |
| Width multipliers | 0.2 to 1.0 in steps of 0.1 (9 values) | Sec. 3.1 |
| Per-block choices | kernel {3, 5, 7}, expansion {3, 4, 6}, depth {2, 3, 4} | App. D |
| Supernet | SGD, momentum 0.9, weight decay 5e-5, lr 0.05 per 256 samples, cosine; 4 sampled sub-networks per batch | App. D–E |
| Evolution | population 100, parents 20, 50 crossover + 50 mutation (p = 0.1), 30 rounds | App. D |
| Stage widths, exact peak-SRAM procedure | **not stated in the paper**: start from MobileNetV2's stage table | n/a |

```python
def peak_sram(net):                          # int8: 1 byte per element
    peak = 0
    for op in schedule(net):
        live = tensors_needed_at_or_after(op) # includes any pending skip connection
        mem  = sum(t.h * t.w * t.c for t in live)
        if op.is_depthwise and op.stride == 1:
            mem -= op.out.h * op.out.w * (op.out.c - 1)     # in-place saving
        peak = max(peak, mem)
    return peak

def choose_space(spaces, sram, flash):
    def score(s):
        ok = [n for n in sample(s, 1000) if peak_sram(n) <= sram and size(n) <= flash]
        return mean(macs(n) for n in ok) if ok else 0
    return max(spaces, key=score)

def depthwise_inplace(x, kernels):           # x: C planes of H*W, stride 1
    tmp = filter2d(x[0], kernels[0])
    for c in range(1, C):
        x[c-1] = filter2d(x[c], kernels[c])  # overwrites a plane that is already finished
    x[C-1] = tmp                             # outputs are now rotated by one channel
```

The rotation in the last line is easy to miss: output 0 sits in slot C−1. Either tell the next layer about the offset or shift the planes back.

**Tests for the future code**
1. The first layer (224²×3 → 112²×32) must report 551,936 bytes. At 112² input it must report 137,984.
2. In-place and ordinary depthwise must match exactly after undoing the rotation. We checked this numerically.
3. Requantisation: 12000 with M₀ = 1099511628 (that is, 0.512 · 2³¹) and shift n = 8 gives 24.
4. `choose_space` should prefer higher resolution when you raise only SRAM, and wider networks when you raise only flash (Fig. 12).

## Check yourself
1. Halve the input resolution of the first layer in scene 2. What is the new input + output peak? Does it fit in 320 kB?
2. Why can't an ordinary convolution be updated in place the way a depthwise one can?
3. Engine alone gives +12.2 points and search alone +20.3, but both give +26.6. Why isn't it 32.5?

**Note on the paper's own numbers:** the text and captions disagree in places, for example 22× against 20× for MobileNetV2's memory overshoot. The script avoids those figures.
