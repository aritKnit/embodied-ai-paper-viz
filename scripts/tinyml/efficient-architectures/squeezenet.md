# SqueezeNet: the same exam, with a fiftieth of the notes

**Paper:** Iandola et al., 2016, [arXiv:1602.07360](https://arxiv.org/abs/1602.07360)
**The question:** how few numbers does a network have to store, to be as good as AlexNet?
**By the end you can:** count the parameters of any convolution, design a Fire module, and explain why few parameters doesn't mean fast.
**Assumed:** convolutions. **Built here:** parameter counting, bottlenecks through 1×1 filters, the difference between weights, activations and operations. This is a good first script for the TinyML domain.

Lines starting with `>` are narration, spoken word for word.

## 1. Two hundred and forty megabytes

> Twenty twelve. A network called AlexNet wins the big image competition, and with it, deep learning takes off. It's sixty-one million numbers. As a file: two hundred and forty megabytes.
>
> Now imagine you want this network in a drone. Or in a car that gets its updates over the mobile network. Or on a chip that has half a megabyte of storage altogether.
>
> For years, the competition had only one direction. More layers, more accuracy, more numbers. Hardly anyone asked the question the other way round. If I'm satisfied with AlexNet's marks, what's the smallest network that gets them?
>
> The answer was a shock. Four point eight megabytes. Fifty times smaller, and just as good. So nearly all of AlexNet's numbers were unnecessary. The question is: which ones? And how do you avoid them from the beginning?

**On screen:** a file, 240 MB, falls onto a scale, opposite a chip with 0.5 MB. Then the file shrinks to 4.8 MB. The accuracy next to it stays at 57%.

**Source:** Sec. 1, Table 2 (AlexNet 57.2% top-1, 80.3% top-5; SqueezeNet 57.5% and 80.3%).

## 2. Where do the numbers live?

> Let's count. A convolution slides a little window over an image. Three by three. But the image has depth: ninety-six channels, say. So a single filter has three times three times ninety-six numbers. And you want a hundred and twenty-eight of these filters.
>
> Multiply. Nine, times ninety-six, times a hundred and twenty-eight. A hundred and ten thousand numbers. For one single layer.
>
> Look at the formula. There are three knobs in it. The size of the window, squared. The number of channels that go in. And the number that come out.
>
> And something's missing from it: the size of the image. A filter's the same everywhere. Whether it walks over ten pixels or ten thousand, it's still the same numbers. Remember that. It'll come back later, and cause trouble.

**On screen:** a filter as a little block, 3 × 3 × 96. A hundred and twenty-eight of them line up. The counter climbs to 110,720. The image underneath grows and shrinks, the counter doesn't move.

```math
P=k^2\cdot C_{in}\cdot C_{out}+C_{out},\qquad 3^2\cdot96\cdot128+128=110{,}720
```

**Source:** standard; the sizes are those of the module "fire2" in Table 1.

## 3. Three rules

> Three knobs, three rules.
>
> One: replace three-by-three with one-by-one, wherever you can. A one-by-one filter has nine times fewer numbers. It can't see any neighbours. It only mixes the channels at one single point. But often, that's enough.
>
> Two: if you do need three by three, then don't let it look at so many channels. First squeeze them together, from ninety-six to sixteen. And only then the expensive window.
>
> Three is the odd one out. It has nothing to do with the number of parameters. It says: shrink the image late. Leave it large for as long as possible. That helps the accuracy, because fine details survive. And it costs, remember, not a single additional number.
>
> Two rules that save, and one that buys accuracy back, in a currency that nobody's counting. That's clever. And a bit sneaky.

**On screen:** the formula from before. Rule 1 turns k² from 9 to 1. Rule 2 turns C_in from 96 to 16. Rule 3 points at the image next to it, which isn't in the formula.

**Source:** Sec. 3.1.

## 4. The Fire module

> Put together, that gives you a building block. The authors call it Fire.
>
> First, the squeeze layer. Sixteen filters of one by one. The ninety-six channels are pressed into sixteen. Then expand: sixty-four filters of one by one, and next to them, sixty-four of three by three. Lay both outputs side by side: a hundred and twenty-eight channels. Just as many as with the ordinary layer.
>
> Now count. The squeezing: one and a half thousand. The small expanding ones: a thousand. The large ones: nine thousand. Together, eleven thousand nine hundred and twenty. Against a hundred and ten thousand.
>
> Nine times fewer. And what did we give up? The information has to pass through a bottleneck. At every point in the image, only sixteen numbers are allowed through. If there's more to say, it's lost. The bet is that there isn't.

**On screen:** the module as an hourglass: 96 → 16 → (64 | 64) → 128. Below each part, its number. The sum, 11,920, next to the block with 110,720.

```math
\underbrace{96\cdot16+16}_{1{,}552}+\underbrace{16\cdot64+64}_{1{,}088}+\underbrace{9\cdot16\cdot64+64}_{9{,}280}=11{,}920,\qquad \frac{110{,}720}{11{,}920}\approx9.3
```

**Source:** Sec. 3.2, Table 1 (fire2: s₁ₓ₁ = 16, e₁ₓ₁ = 64, e₃ₓ₃ = 64; 11,920 parameters).

## 5. No large layers at the end

> Eight of these modules in a row, an ordinary convolution at the front and one at the back. One million two hundred and forty-eight thousand numbers in total.
>
> And there's another saving that's easy to overlook. AlexNet ends in three large, fully connected layers. That's where the great majority of its numbers live. Every output is linked with every input.
>
> SqueezeNet has none. The last convolution has a thousand filters, one for each class. Each paints a map: where in the picture does it look like a dog? Then simply take the average of each map. That's the mark for "dog". An average has no parameters.
>
> If you look at a network, always look at the end first. If there's a fully connected layer there, you often find more savings in ten seconds than in the rest in a week.

**On screen:** the network as a chain of eight hourglasses. AlexNet's end next to it, as three fat blocks, which are crossed out. Then a thousand small heat maps, from each of which one number falls.

```math
\hat y_c=\text{softmax}\Big(\frac1{HW}\sum_{h,w}F_{c}(h,w)\Big)
```

**Source:** Sec. 3.3, Table 1 (1,248,424 parameters; conv10: 513,000).

## 6. And then squeeze again

> Is that the minimum? No. That's only the shape. The numbers themselves can still be compressed.
>
> There's a method for this that has its own video: Deep Compression. Throw away small weights. Two thirds of them disappear. And the rest don't need thirty-two bits any more. With six bits each, sixty-four possible values, the accuracy's still the same.
>
> In the end: zero point four seven megabytes. Five hundred and ten times smaller than AlexNet. With the same marks.
>
> The surprising thing isn't the number. It's that it works at all. You might have thought: a network that's already been designed to be small has no fat left. Both ideas live off the same surplus. But they don't. One saves on the wiring, the other on the precision. So they multiply.

**On screen:** the chain 240 → 4.8 → 0.66 → 0.47 MB, as shrinking squares, true to scale. Beside it, "same accuracy" each time.

```math
\frac{240}{4.8}=50,\qquad \frac{240}{0.47}\approx510
```

**Source:** Table 2 (8 bits: 0.66 MB, 363×; 6 bits: 0.47 MB, 510×), Table 1 (421,098 parameters after pruning).

## 7. Turning the knobs

> The authors do something else that's rare. They don't just present one network. They turn the knobs, and show what happens.
>
> How hard may you squeeze? At one eighth, you get eighty point three percent, counting the first five guesses. If you squeeze less, it goes up to eighty-six, with nineteen megabytes. After that, it stays flat, no matter how large you make it.
>
> How many of the filters need the large window? Half. More doesn't help.
>
> And a gift: a shortcut around every second module, that simply adds the input to the output. That costs no parameters at all. And it brings two point nine points. Why? The bottleneck in the module lets little through. The shortcut's a second road, on which nothing gets squeezed.

**On screen:** two curves that rise and then go flat. Then the chain of modules with arcs over them, and the bar jumps from 57.5 to 60.4.

```math
y=\text{Fire}(x)+x\qquad\text{(only if }C_{in}=C_{out})
```

**Source:** Secs. 5.2, 5.3, Fig. 3, Sec. 6, Table 3 (simple bypass: 60.4% top-1, still 4.8 MB). The explanation follows the authors' reasoning in Sec. 6.

## 8. The bill that nobody presented

> And now for the trouble that I promised. How fast is it?
>
> Remember the third rule. Keep the images large. Every filter has to visit every place. If the image has twice the width and twice the height, that's four times as much work. The parameters don't notice.
>
> Count the multiplications. AlexNet: seven hundred and twenty million. SqueezeNet: one point seven billion. The small network does more than twice the work.
>
> And the memory during operation? The large images have to be kept somewhere, too. On a microcontroller, there's a quarter of a megabyte for that. The network's numbers are in the flash, the images are in the RAM. SqueezeNet is designed for the one, and bursts the other.
>
> So there are three different bills. Parameters: does it fit into the flash? Activations: does it fit into the RAM? Operations: how long does it take? This paper has optimised one of them, magnificently. The rest of this cluster is the story of the other two.

**On screen:** three scales side by side: flash, RAM, time. SqueezeNet: featherlight on the first, heavy on the two others.

```math
\text{Ops}=k^2C_{in}C_{out}\cdot HW,\qquad \text{RAM}\approx C_{in}HW+C_{out}HW,\qquad \text{Flash}=k^2C_{in}C_{out}
```

**Source:** operations from Table 9 of the MobileNets paper (1,700M against 720M); the formulas are standard.

## 9. What it changed

> Today, hardly anybody uses SqueezeNet any more. But almost everybody uses its parts. One-by-one filters to steer the channels. Bottlenecks. No large layers at the end.
>
> And its question. "Hold the accuracy, and minimise the cost." Before that, it was usually the other way round. For anyone who works with small devices, it's the more sensible question.
>
> But always ask which cost. A number like "fifty times smaller" has a unit. It only counts if that unit is what you're short of.
>
> The next paper takes the convolution itself apart. And finds that eight ninths of the work in it can be avoided.

**On screen:** the question as a formula: minimise cost, under the condition of accuracy ≥ a. The word "cost" flickers between flash, RAM, time. Then a 3 × 3 × C block splits into two parts.

**Source:** see [MobileNets](mobilenets.md), [Deep Compression](../compression-quantization/deep-compression.md), [MCUNet](mcunet.md).

## Maths sheet

**M1. Parameters.** Σ over layers of k²C_inC_out + C_out.

**M2. Fire.** With squeeze s, expand e₁, e₃: C_in·s + s·e₁ + 9s·e₃ (without biases). For e₁ = e₃ = e/2 and s = SR·e: SR·e·C_in + 5·SR·e².

**M3. Rank.** The squeeze layer limits the rank of the mapping across channels to s. It's a factorisation W ≈ W_e·W_s with a ReLU in between.

**M4. Meta-parameters.** e_i = base_e + incr_e·⌊i/freq⌋, with 128, 128, 2; pct₃ₓ₃ = 0.5; SR = 0.125 (Sec. 5.1).

**M5. No policy.** This is a classifier: p(c|x) = softmax, loss −log p(c|x). It becomes a policy when the classes are actions; see [PULP-DroNet](../edge-robotics/pulp-dronet.md).

## Build sheet

| Setting | Value | From |
|---|---|---|
| Structure | conv1 (96), fire2–fire9, dropout 0.5, conv10 (1000), global average | Table 1, Sec. 3.3 |
| Squeeze | 16, 16, 32, 32, 48, 48, 64, 64 | from M4 |
| Pooling | after conv1, fire4, fire8 (stride 2) | Table 1 |
| Learning rate | 0.04, falling linearly | Sec. 3.3.1 |
| Batch, number of steps | see the authors' Caffe files; **not in our extraction** | Sec. 3.3.1 |

```python
class Fire(nn.Module):
    def __init__(self, c, s, e1, e3):
        super().__init__()
        self.s, self.e1, self.e3 = nn.Conv2d(c, s, 1), nn.Conv2d(s, e1, 1), nn.Conv2d(s, e3, 3, padding=1)
    def forward(self, x):
        z = F.relu(self.s(x))
        return cat([F.relu(self.e1(z)), F.relu(self.e3(z))], 1)
```

**Tests for the future code**
1. Fire(96, 16, 64, 64) has 11,920 parameters.
2. conv1 with 7 × 7 × 3 × 96 has 14,208; the entire network 1,248,424.
3. Count operations and the peak of the activations for 224 × 224. Compare with the two other bills.
4. The network accepts images of any (sufficient) size, because there's no fully connected layer.
5. With the shortcut: the same number of parameters, better accuracy on CIFAR-10.

**Start small.** Three Fire modules on CIFAR-10 against three ordinary layers with the same width. Then a second comparison, with the same number of parameters.

## Check yourself
1. You double SR. Which of the three bills change, and by how much?
2. Why does rule 3 cost no parameters, but RAM?
3. Your chip has 1 MB of flash and 64 KB of RAM. Is SqueezeNet a good starting point?
