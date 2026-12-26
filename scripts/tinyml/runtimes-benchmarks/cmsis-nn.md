# CMSIS-NN: four and a half times faster, without changing the network

**Paper:** Lai, Suda, Chandra (Arm), 2018, [arXiv:1801.06601](https://arxiv.org/abs/1801.06601)
**The question:** where does the time go when a tiny processor multiplies, and how do you get it back?
**By the end you can:** read a kernel, explain SIMD on a Cortex-M, and say why channel counts should be divisible by four.
**Assumed:** convolution, int8 quantisation. **Built here:** registers and memory accesses, SIMD, partial im2col, in-register tricks. Watch [Integer quantisation](../compression-quantization/integer-quantization.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Most of the time is not multiplying

> A neural network is multiplication and addition. Again and again. So write a loop: fetch a weight. Fetch an input. Multiply. Add. Next one.
>
> Look at what the chip does there. Fetching. Fetching. One single multiplication. Then: move the pointer, move the other pointer, increase the counter, check whether we've finished, jump back.
>
> Of eight steps, one is the one that we want. The rest is administration. And that's how it is if you write convolutions simply, in three lines of C.
>
> This paper doesn't change the network. Not a single weight, not a single layer. It only writes down the same calculation differently. In the end, it's four and a half times faster. And uses almost five times less energy.

**On screen:** the naive loop as a conveyor belt with eight stations. Only one of them glows green: "multiply". The others are grey.

**Source:** Secs. 1, 4, Table 2 (4.6× throughput, 4.9× energy efficiency). The eight steps are a schematic picture of ours, not a cycle count.

## 2. Two at once

> The processor has an instruction with a wonderful name. S M L A D. It takes two registers with thirty-two bits each. And regards each as two numbers of sixteen. It multiplies the upper two, multiplies the lower two, and adds both to a sum. In one single step.
>
> So two multiplications at once. The name for it is SIMD: one instruction, several data.
>
> But our numbers have eight bits. For them, there's no such instruction on this chip. So they have to be widened first, from eight to sixteen. There's an instruction for that as well, which takes four small numbers, and turns two of them into two large ones.
>
> An example. Two weights: three and minus two. Two inputs: ten and four. The instruction delivers thirty minus eight. Twenty-two. One step.
>
> Now the game is: how do we get the numbers into the registers in such a way that this instruction always has something to do?

**On screen:** two 32-bit registers, each divided into two halves. (3 | −2) and (10 | 4). Two multiplication signs glow at the same time, the sum 22 falls into the accumulator.

```math
\text{SMLAD}(x,y,s)=s+x_{hi}y_{hi}+x_{lo}y_{lo}:\qquad 0+3\cdot10+(-2)\cdot4=22
```

**Source:** Sec. 3.1 (SXTB16 for widening), Sec. 3.2. The numbers are ours.

## 3. Never fetch anything twice

> The next waste: fetching. A processor like this has sixteen registers. That's its entire desk. Everything else is in the drawer, and opening the drawer costs time.
>
> If you calculate one output after the other, you fetch each input again for each output. A thousand times the same drawer.
>
> So calculate four outputs at once. Two rows of weights, two columns of inputs. Two by two. Each fetched number's used twice, before it leaves the desk.
>
> Why not four by four? Then everything would be used four times. But count: the inputs, the weights, four or even sixteen running sums, the pointers, the counter. The desk's full. Two by two is what fits.
>
> That's a small example of a big thought. The best algorithm depends on the size of your desk.

**On screen:** a desk with 16 slots. The 2 × 2 kernel fills it exactly. With 4 × 4, things fall over the edge. A drawer next to it, with a counter of how often it's opened: it halves.

```math
\begin{pmatrix}y_{11}&y_{12}\\y_{21}&y_{22}\end{pmatrix}=\begin{pmatrix}w_1^\top\\w_2^\top\end{pmatrix}\begin{pmatrix}x_1&x_2\end{pmatrix}
```

**Source:** Sec. 3.2, Fig. 3. The count of slots is a sketch.

## 4. Convolution as a matrix

> A convolution slides over a picture. The numbers that it needs are scattered in memory: three from this row, three from the next, three from the one after that. A matrix multiplication would like them neatly in a row.
>
> There's an old trick for that. Copy each window into a column. Then the whole convolution's one large matrix multiplication. It's called im2col.
>
> The snag: neighbouring windows overlap. With three by three, each pixel gets copied up to nine times. The picture becomes nine times as large. On a chip where every kilobyte counts, that's madness.
>
> So do it in part. Only ever prepare two windows. Calculate with those. Then overwrite them with the next two. Because the calculating core only needs two columns at a time anyway.
>
> For the test network, it makes the difference between a hundred and thirty-three and three hundred and thirty-two kilobytes. And at the same speed.

**On screen:** the picture, a window goes over it, column after column is created, a huge matrix grows. Rewind. Now, there are only two columns, which are overwritten again and again.

```math
\text{im2col: }k^2\,C\cdot HW\qquad\text{partial: }2\cdot k^2\,C
```

**Source:** Sec. 3.3, Fig. 4 (133 KB against 332 KB, Sec. 4).

## 5. How the picture lies in memory

> A picture has height, width, and channels. The memory's only a long row. So who's next to whom?
>
> On graphics cards, it's usual to store channel by channel. First the entire red picture, then the green one. Here, they compare the two, and take the other order. For each pixel, all the channels next to each other.
>
> The calculation takes the same time in both cases. But the preparing of the columns becomes much faster. Because a window consists of short strips that belong together, and those can be copied as a whole block. The more channels, the better.
>
> And for one-by-one convolutions, it's ideal: a pixel with all its channels already is a finished column. You remember: in MobileNet, that's ninety-five percent of the work.

**On screen:** a small colour picture, unrolled in two ways: RRRR GGGG BBBB, and RGB RGB RGB. A window reaches in. In the first case, it picks up single crumbs, in the second, whole strips.

```math
\text{HWC: addr}(h,w,c)=(h\,W+w)\,C+c
```

**Source:** Sec. 3.3, Fig. 5 (comparison of CHW and HWC). The MobileNet remark is ours.

## 6. A ReLU without an "if"

> My favourite detail. ReLU: if the number's negative, make it zero. An "if" for each number. And a processor hates "ifs", because it never knows how to go on.
>
> Now look at how a negative number's stored. Eight bits, and the first one says: minus. So take this one bit. If it's one, make a mask of eight zeros from it. If it's zero, eight ones. Then AND it with the number. Negative numbers disappear, positive ones stay.
>
> And as you're working with a thirty-two-bit register anyway, you do it with four numbers at once. No "if" anywhere. Just a few bit operations.
>
> That's about four times faster than the loop. And it's nice to look at, because it shows: a nonlinearity isn't something mystical. Here, it's a mask.

**On screen:** four bytes in a register: 5, −3, 12, −100. The sign bits glow: 0, 1, 0, 1. They unfold into masks: FF, 00, FF, 00. After the AND: 5, 0, 12, 0.

```math
m=\text{QSUB8}\big(0,\ (x\gg7)\ \&\ \texttt{0x01010101}\big),\qquad \text{ReLU}(x)=x\ \&\ \lnot m
```

**Source:** Sec. 3.5, Fig. 7 (about 4×). The numbers are ours.

## 7. The bill

> A small network for tiny colour pictures, with ten classes. Before: four hundred and fifty-six milliseconds. After: ninety-nine. Ten pictures a second instead of two.
>
> And look at where the time is. Ninety-seven percent in the convolutions. Pooling and ReLU practically don't show up any more. So if you want to go on optimising, you know where.
>
> Let's calculate how good that is. A hundred and twenty-four million multiplications a second, with an additional addition each. The chip has two hundred and sixteen million clock ticks. So there's a bit more than half a multiplication per tick. The instruction could do two.
>
> So where's the rest? In the fetching, widening, storing, scaling. We've pushed the administration back. It hasn't gone.

**On screen:** the bar with 456 ms, broken down into layers. It shrinks to 99. Then a gauge: 0.57 of 2 possible multiplications per tick.

```math
\frac{24.7\text{M Ops}}{99.1\ \text{ms}}\approx249\ \text{MOps/s},\qquad \frac{249/2}{216}\approx0.58\ \frac{\text{MAC}}{\text{tick}}\ \text{of 2}
```

**Source:** Sec. 4, Tables 1, 2 (STM32F746ZG at 216 MHz; accuracy 79.9% after quantisation, 80.3% before). Multiplication and addition count as two operations: recomputing the three convolutions (3→32, 32→32, 32→64 channels, 5 × 5) gives 12.3M multiplications, half of the 24.7M.

## 8. What the network designer can learn

> Now you understand the riddle from the MicroNets video. A layer with a hundred and thirty-eight channels was slower than one with a hundred and forty. The kernels take channels in pairs, or fours. If there's something left over, a slow extra loop has to do the rest.
>
> And you understand why depthwise convolutions are slower per operation. A pixel with all its channels lies next to each other. But depthwise wants a single channel, over several pixels. So exactly the scattered crumbs again.
>
> So if you design a network for such a chip, a few rules of thumb. Channel counts divisible by four. A lot of one-by-one. ReLU instead of anything fancy. And only ever judge the speed on the chip itself.
>
> The kernel and the network are two halves of the same thing. MCUNet later took that literally, and had both designed together.

**On screen:** two layers: 140 channels in clean groups of four; 138, with two left over, and a snail comes for them. Then a zip: network on the left, kernel on the right.

**Source:** our synthesis; see [MicroNets](../efficient-architectures/micronets.md) (Sec. 3.2 there), [MCUNet](../efficient-architectures/mcunet.md).

## 9. A quiet kind of progress

> There's no new idea about intelligence in this paper. No one will put it on a poster. But four and a half times faster means: a drone that sees ten pictures a second instead of two. The difference between flying and falling.
>
> Nearly every robot has such a layer, that nobody talks about. Somebody's counted registers there, so that you can write "conv2d" at the top.
>
> The next paper builds the storey above. If you've got fast kernels for one chip, how do you get one and the same model onto a hundred different chips?

**On screen:** a building with storeys: at the top "policy", below it "network", "runtime", "kernel", "chip". The light in the kernel storey is on. The lift goes one storey up.

**Source:** see [TFLite Micro](tflite-micro.md).

## Maths sheet

**M1. SIMD bound.** 2 MAC per SMLAD. For int8 on Armv7E-M, plus widening. Newer chips (Helium/MVE) have more.

**M2. Reuse.** For an a × b kernel: loads per MAC = 1/a + 1/b (in units of numbers). 1 × 1: 2, 2 × 2: 1, 4 × 4: 0.5.

**M3. Memory.** 2·k²·C values of 16 bits for the columns.

**M4. Scaling.** Powers of two: output = (sum + ½·2ⁿ) ≫ n, saturated. Coarser than M₀·2⁻ⁿ from the quantisation paper; later versions of the library also support that.

**M5. Sigmoid, tanh.** A table over [−8, 8].

**M6. No policy.** But for the control loop: the time is nearly constant from run to run on a chip without a cache miss problem. That's worth as much as speed.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Chip | Cortex-M7, 216 MHz (NUCLEO-F746ZG) | Sec. 4 |
| Formats | q7, q15, sums q31 | Sec. 2 |
| Kernel | 2 × 2 (convolution), 1 × 4 with rearranged weights (fully connected) | Sec. 3.2 |
| Order | HWC | Sec. 3.3 |
| Test network | CIFAR-10, 24.7M operations, 87 KB weights, 55 KB activations | Table 1, Sec. 4 |

```c
int32_t dot_q7(const int8_t *w, const int8_t *x, int n) {
  int32_t s = 0;
  for (; n >= 4; n -= 4) {
    uint32_t a, b; memcpy(&a, w, 4); memcpy(&b, x, 4); w += 4; x += 4;
    uint32_t a0 = __SXTB16(a), a1 = __SXTB16(__ROR(a, 8));     // bytes 0,2 and 1,3
    uint32_t b0 = __SXTB16(b), b1 = __SXTB16(__ROR(b, 8));
    s = __SMLAD(a0, b0, s);  s = __SMLAD(a1, b1, s);
  }
  while (n--) s += *w++ * *x++;                                // the slow rest
  return s;
}
```

This is our simplified version. The library widens the inputs only once.

**Tests for the future code**
1. SMLAD with (3, −2), (10, 4): 22.
2. dot_q7 equals the naive loop for random vectors of length 0 to 33.
3. The ReLU mask: all 256 values of a byte.
4. Partial im2col gives the same result as the naive convolution, with borders.
5. Time over the number of channels, from 130 to 144, in QEMU (count instructions) or on the chip: a sawtooth with period 4.

**Start small.** Emulate SMLAD in Python with 32-bit integers. Tests 1 to 3 need no hardware.

## Check yourself
1. Why does a 2 × 2 kernel halve the loads?
2. Your network has 30 channels in each layer. What would you propose, and what does it cost?
3. Why is the preparation of columns unnecessary for 1 × 1 convolutions?
