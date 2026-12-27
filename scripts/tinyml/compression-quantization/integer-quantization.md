# Integer-only inference: a network without a decimal point

**Paper:** Jacob et al. (Google), CVPR 2018, [arXiv:1712.05877](https://arxiv.org/abs/1712.05877)
**The question:** how do you run a trained network on a chip that only knows whole numbers?
**By the end you can:** quantise a layer by hand, multiply with integers and shifts only, and train a network so that it hardly notices the rounding.
**Assumed:** matrix multiplication, batch norm. **Built here:** affine quantisation, zero points, fixed-point multipliers, fake quantisation. Watch [Deep Compression](deep-compression.md) first; [MCUNet](../efficient-architectures/mcunet.md) uses all of this.

Lines starting with `>` are narration, spoken word for word.

## 1. Zero point seven three

> Your network says: zero point seven three times one point two. On your laptop, that's one instruction. On a small microcontroller, it may be a whole subroutine, because many of them have no part for decimal numbers. Dozens of steps, for a single multiplication.
>
> But they can multiply whole numbers. Fast, and some even several at once.
>
> In the last paper, the weights were replaced by group numbers. That made the file small. But for calculating, you had to look up the real decimal number again. So nothing was gained in time.
>
> Now the goal's a different one. The entire calculation, from the pixel to the answer, only with whole numbers. No look-up, no decimal point anywhere. It sounds like a loss. In the end, it'll be faster, four times smaller, and almost as accurate.

**On screen:** 0.73 × 1.2 on a chip: the gears grind. Then 73 × 120, and it purrs. The question: where did the decimal point go?

**Source:** Secs. 1, 2.

## 2. A ruler with 256 marks

> Let's take a layer whose outputs lie between minus one and plus three. We have eight bits. That's two hundred and fifty-six whole numbers, from zero to two hundred and fifty-five.
>
> So put a ruler along it. The distance between two marks: four, divided by two hundred and fifty-five. About zero point zero one five seven. That's called the scale, S.
>
> And where's the real zero? At mark sixty-four. That's the zero point, Z.
>
> Then for each number: real value equals scale, times whole number minus zero point. Take one point zero. Divided by the scale, plus sixty-four: a hundred and twenty-seven point seven five. Rounded: a hundred and twenty-eight. Convert it back: one point zero zero four. So we're four thousandths off. Never more than half a mark, as long as we stay within the ruler.

**On screen:** a number line from −1 to 3. Below it, a ruler with 0 to 255. The mark 64 sits exactly beneath the zero. The value 1.0 falls between 127 and 128, and snaps in.

```math
r=S(q-Z):\qquad S=\frac{3-(-1)}{255}\approx0.0157,\quad Z=64,\qquad 1.0\to128\to1.0039
```

**Source:** Sec. 2.1, Eq. 1. The range is ours.

## 3. Why the zero has to be exact

> Did you notice that I put the zero exactly on a mark? Without rounding, it'd have been sixty-three point seven five. I moved it a little, to sixty-four. The entire ruler shifts by a quarter of a mark.
>
> Why the effort? Because zero isn't just any number. At the edge of an image, it's filled up with zeros. A ReLU produces zeros en masse. If the real zero lay between two marks, each of these zeros would have a tiny error. Always in the same direction. Thousands of tiny errors in the same direction are a large one.
>
> This is a rule that's valid far beyond this topic. Random errors largely cancel each other out. Systematic ones add up. So put the value that occurs most often exactly on a mark.

**On screen:** the edge of an image with zeros. In one version, each has a little arrow of +0.004, all to the right, and they add up to a long one. In the other, there are no arrows.

```math
\Big|\sum_{i=1}^{n}e_i\Big|\sim\begin{cases}\sqrt n\,\sigma&\text{random}\\ n\,\bar e&\text{systematic}\end{cases}
```

**Source:** Secs. 2.1, 3.1 (nudging the ranges so that 0.0 can be represented exactly).

## 4. The multiplication

> Now the heart of it. A layer multiplies weights by inputs, and adds up. Every one of these numbers now has its own ruler. Weights: scale S one. Inputs: S two. And the result's supposed to be on a third one: S three.
>
> Insert it. S three, times result minus zero point. Equals S one times S two, times the sum over products of whole numbers. The scales are the same for all of them, so pull them out in front of the sum.
>
> And look: inside the sum, there are only whole numbers. That's where all the work is, millions of multiplications. Outside, there's a single decimal number: S one times S two, divided by S three. The authors call it M.
>
> So the decimal point's been driven back into a corner. One single awkward number per layer. And that one, we'll get now.

**On screen:** the equation, coloured. The integers inside turn green, the scales move out in front of the sum, and melt together into a red M.

```math
q_3=Z_3+M\sum_{j}(q_1^{(j)}-Z_1)(q_2^{(j)}-Z_2),\qquad M=\frac{S_1S_2}{S_3}
```

**Source:** Sec. 2.2, Eqs. 3–5.

## 5. The last decimal number

> M is always between zero and one, in practice. An example: zero point zero zero two.
>
> Any such number can be written as something between a half and one, divided by a power of two. Zero point zero zero two is zero point five one two, divided by two to the power of eight. Dividing by a power of two is about the cheapest thing for a chip: shift the bits to the right. Eight places. Done.
>
> And zero point five one two? Multiply it by two to the power of thirty-one, and round. One billion, ninety-nine million, and a bit. A whole number. Multiply by it, and then shift another thirty-one places to the right.
>
> So: a multiplication of whole numbers, and a shift. Check it: the sum's twelve thousand three hundred and forty-five. Times M: twenty-four point six nine. With shifting: twenty-four point six nine. There's no longer a decimal point anywhere.

**On screen:** 0.002 → 0.512 · 2⁻⁸. The number 0.512 becomes 1,099,511,628. Then the calculation with 12,345, once with a decimal point, once with shifted bits: the same result.

```math
M=2^{-n}M_0,\ M_0\in[0.5,1):\quad 0.002=2^{-8}\cdot0.512,\qquad \text{round}(0.512\cdot2^{31})=1{,}099{,}511{,}628
```

**Source:** Sec. 2.2, Eq. 6. The number M is ours.

## 6. Three sorts of numbers

> Now the household. Weights and inputs have eight bits. Two of them multiplied: sixteen. Hundreds of them added up: that doesn't fit into sixteen. So the sum gets thirty-two bits. It's the big pot, into which everything's poured. At the end, it's scaled down with M, and cut back to eight.
>
> And the bias, the number that's added on at the end? It gets thirty-two bits, too. Why so generous? There are few of them. And its error would affect many outputs, in the same direction. Systematic, again.
>
> With its scale, there's a nice trick: simply take S one times S two. Then it has the same unit as the pot, and you can throw it straight in, without converting.
>
> And the ReLU? It practically disappears. If the output's ruler begins at zero, then everything negative's automatically cut off when it's cut to eight bits. The nonlinearity's a by-product of the clipping.

**On screen:** a funnel: 8-bit × 8-bit → a 32-bit pot. The bias falls in, without conversion. Below, a valve "× M, shift", and an 8-bit cup. Values below zero drip off at the edge: "ReLU".

```math
\text{int32}\mathrel{+}=\text{uint8}\times\text{uint8},\qquad S_{bias}=S_1S_2,\ Z_{bias}=0
```

**Source:** Sec. 2.4, Eqs. 10, 11.

## 7. Practise under real conditions

> Take a finished, large network, round it: often, little happens. Take a small one: the accuracy can break down. Why the small one? It has no surplus. Every number matters. And in some layers, some channels have a hundred times larger weights than others. They all share the same ruler. The small ones are all rounded to almost nothing.
>
> The solution: let the network feel the rounding while it's still learning. In the forward pass, round as you will later on the chip, and then convert straight back to decimal numbers. That's called fake quantisation. The network calculates with decimals, but only with those that lie on a mark.
>
> And backwards? Rounding's a staircase. Its slope is zero nearly everywhere. No gradient gets through. So cheat: pretend that the rounding hadn't been there. Simply let the gradient through. That's called the straight-through estimator. It isn't correct. But it works, because the staircase does go up on average.
>
> The network then moves its weights to where the rounding does little harm.

**On screen:** a weight wanders along a staircase. Forwards, it snaps to a step. Backwards, the staircase turns into a ramp. Then two channels on the same ruler: the small one is completely swallowed by the zero.

```math
\hat w=S\,\text{round}(w/S)\ \ (\text{forward}),\qquad \frac{\partial\hat w}{\partial w}:=1\ \ (\text{backward, within the range})
```

**Source:** Sec. 3, Eq. 12 (weights: minimum to maximum; activations: moving average of the ranges; rounding of activations only switched on after a while). "Straight-through" is the usual name for this treatment of the gradient.

## 8. What comes out

> ResNet with fifty layers: from seventy-six point four to seventy-four point nine percent. One and a half points. For a file that's four times smaller.
>
> For MobileNet, they compare differently, and more fairly. Not: how much do I lose? But: what do I get in the same time? On the small cores of a phone, thirty-three milliseconds per image. There, the whole-number network's about ten points better than the one with decimals. Because it's faster, you can afford a larger one.
>
> For finding objects, the time's cut by up to half, and the accuracy falls by less than two percent of its value.
>
> But look at the other phone in the paper. Its decimal unit is better optimised, and there, the advantage's smaller. So once again: it depends on the chip. On a microcontroller without a decimal unit, there's hardly a choice at all.

**On screen:** two curves of accuracy over milliseconds. A vertical line at 33 ms, the integer curve is 10 points higher. Then a second phone, with the curves closer together.

**Source:** Table 4.1, Secs. 4.2.1, 4.2.2, Table 4.4, Figs. 1.1c, 4.1, 4.2 ("∼10%" on Snapdragon 835 LITTLE cores).

## 9. For your robot

> Is that all right for a policy? Take one whose output is a torque: two hundred and fifty-six steps between minus and plus forty newton metres. That's a third of a newton metre per step. For a leg, that's probably fine. For threading a needle, it isn't.
>
> So a tip: leave the last layer at higher precision. It costs next to nothing.
>
> And check the closed loop. In the test set, you see one percent less accuracy. In the loop, a small, systematic rounding error can turn into a drift, always in the same direction. The same thing as with the zero in section three.
>
> Fixed-point arithmetic is older than neural networks on chips. What this paper's done is to spell out every single step, until no decimal point was left. That's what engineering is, sometimes. A scheme like this one is at the bottom of the runtimes that come later in this series.

**On screen:** a motor with 256 steps. Then a balancing robot that slowly drifts to one side. A corrective: the last layer in 16 bits. In the end, the overall equation once more, with not a single decimal point.

```math
\frac{80\ \text{Nm}}{255}\approx0.31\ \text{Nm per step}
```

**Source:** our transfer; see [CMSIS-NN](../runtimes-benchmarks/cmsis-nn.md), [TFLite Micro](../runtimes-benchmarks/tflite-micro.md), [PULP-DroNet](../edge-robotics/pulp-dronet.md).

## Maths sheet

**M1. Rounding error.** Uniform in ±S/2: variance S²/12. Signal-to-noise ratio: about 6 dB per bit.

**M2. Zero points, expanded.** Σ(q₁ − Z₁)(q₂ − Z₂) = Σq₁q₂ − Z₁Σq₂ − Z₂Σq₁ + NZ₁Z₂. Only the first term is expensive, the sums are computed once per row and column (Eqs. 7–9).

**M3. No overflow.** 255²·N < 2³¹ ⇒ N < 33,000 summands.

**M4. Folding in the batch norm.** w_fold = γw/√(EMA(σ²) + ε), then quantise (Eq. 14).

**M5. Per channel.** One S per channel instead of per layer solves the problem of section 7. A later standard for weights, not the scheme of this paper.

**M6. Weights in [−127, 127].** Never −128, which allows a faster implementation (Sec. 3).

**M7. Policy.** If you execute quantised actions, evaluate log π at the action that was actually executed. Don't mix a float policy and an int8 policy in one PPO ratio.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Weights, activations | 8 bits; bias and sum 32 bits | Secs. 2.1, 2.4 |
| Range of weights | min, max; values −127 to 127 | Sec. 3.1 |
| Range of activations | moving average, smoothing close to 1 | Sec. 3.1 |
| Start of activation rounding | after 50,000 to 2M steps | Sec. 3.1 |
| M₀ | int32, at least 30 bits of precision | Sec. 2.2 |

```python
def qparams(lo, hi, n=256):
    lo, hi = min(lo, 0.), max(hi, 0.)
    S = (hi - lo) / (n - 1);  return S, int(round(-lo / S))

class FakeQuant(torch.autograd.Function):
    @staticmethod
    def forward(c, x, lo, hi):
        S, Z = qparams(lo, hi);  c.save_for_backward((x >= lo) & (x <= hi))
        return S * ((x / S + Z).round().clamp(0, 255) - Z)
    @staticmethod
    def backward(c, g): return g * c.saved_tensors[0], None, None

def int_layer(q1, q2, Z1, Z2, Z3, bias32, M0, n):       # integers only
    acc = ((q1 - Z1) @ (q2 - Z2)) + bias32               # int32
    out = (acc.long() * M0 + (1 << (30 + n))) >> (31 + n)
    return (out + Z3).clamp(0, 255).to(torch.uint8)
```

The rounding here adds one half before shifting; the paper discusses the rounding of ties separately.

**Tests for the future code**
1. Range [−1, 3]: S = 0.01569, Z = 64, 1.0 → 128.
2. 0.0 is mapped exactly to 0.0, for 1,000 random ranges.
3. int_layer against the float calculation with fake quantisation: at most 1 step apart.
4. M = 0.002, acc = 12,345: 24.69, so 25 after rounding.
5. The network with fake quantisation and the integer network give the same class on nearly all images. Investigate every exception.

**Start small.** An MLP on MNIST in pure NumPy with int8 and int32, without a single float in the forward pass. Then the same in C.

## Check yourself
1. Why is an error in the bias worse than one in a weight?
2. A layer has outputs between 0 and 6, but 99% lie below 1. What do you do?
3. Where in this pipeline could a sigmoid cause trouble, and how would you solve that with integers?
