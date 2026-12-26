# Deep Compression: throw away, round off, abbreviate

**Paper:** Han, Mao, Dally, ICLR 2016, [arXiv:1510.00149](https://arxiv.org/abs/1510.00149)
**The question:** how many bits does a trained network really contain?
**By the end you can:** prune and retrain, share weights with k-means, calculate the bits of a sparse layer, and say why energy is the actual reason.
**Assumed:** backprop, k-means. **Built here:** magnitude pruning, sparse storage, trained quantisation, entropy coding. Watch [SqueezeNet](../efficient-architectures/squeezenet.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The expensive way to the memory

> A single addition of two numbers costs a chip about a picojoule. A millionth of a millionth. Fetching a number from the small memory right next to it: five. And fetching it from the large memory outside: six hundred and forty.
>
> So calculating is almost free. Fetching is expensive. Seven hundred times as expensive.
>
> Now take a network with a billion connections, twenty images a second. Each weight has to come from outside. Multiply: a billion, times twenty, times six hundred and forty picojoules. Twelve point eight watts. Only for the carrying. No phone can afford that.
>
> So the size of a network isn't just a question of storage space. It's a question of the battery. If it were so small that it fitted into the memory on the chip, then each access would cost less than a hundredth. That's the goal. And this paper gets there in three steps.

**On screen:** three bars: 0.9 pJ, 5 pJ, 640 pJ. The third one goes through the roof. Then a phone, and the battery drains while the numbers are being carried.

```math
10^9\cdot20\,\tfrac1{\text s}\cdot640\cdot10^{-12}\,\text J=12.8\ \text W
```

**Source:** Sec. 1, Fig. 1 (energies at 45 nm).

## 2. Step one: throw away

> Look at the weights of a trained layer as a histogram. Most are near zero. A weight of zero point zero zero one contributes practically nothing. So set it to zero.
>
> If you do that with a few percent, you don't notice anything. Take too many, and the accuracy sinks. So the naive idea ends there.
>
> The trick's what comes afterwards. Train on. The surviving weights are allowed to adjust, those thrown away stay at zero. The survivors take over the tasks of the missing ones. The accuracy comes back.
>
> With AlexNet, in the end, eleven percent of the weights are left. Sixty-one million become under seven. With V G G, seven and a half percent. Without any loss in accuracy.
>
> And it's unevenly distributed. In the first layer, that looks at the pixels, eighty-four percent stay. In the large ones at the back, nine.

**On screen:** the histogram. A window around zero is cut out. The accuracy drops, then the training runs, and it climbs again. Then the layers as bars: 84, 38, 35, 37, 37, 9, 9, 25%.

```math
m_{ij}=\mathbb 1[|W_{ij}|>\tau],\qquad W\leftarrow m\odot\big(W-\eta\,\nabla_W\mathcal L\big)
```

**Source:** Sec. 2, Table 4 (AlexNet: 9×), Table 5 (VGG-16: 13×).

## 3. The address costs, too

> Now there are only a few numbers left in a large table. How do you store that? You need the values. And you need to know where they belong.
>
> The places cost. If each value has thirty-two bits, and you write down a thirty-two-bit address for each one, then half of the space goes on addresses.
>
> So don't write down the place. Write down the distance to the previous one. "Four further on. Then one further on. Then six." These are small numbers. For the large layers, five bits are enough.
>
> And if a gap is larger than what fits into five bits? Then you put a zero in between, a real one, as a stepping stone. A small loss, that's rarely needed.

**On screen:** a long row with few coloured fields. The addresses 1, 4, 15 turn into distances 1, 3, 11. With the large gap, a small zero is put in as a stepping stone.

```math
\text{Bits}\approx a\,(b_{\text{value}}+b_{\text{distance}})\quad\text{instead of}\quad 32\,n
```

**Source:** Sec. 2, Fig. 2 (8 bits for convolutions, 5 bits for fully connected layers).

## 4. Step two: round off, together

> The surviving weights still have thirty-two bits. Four billion possible values. Do we need them?
>
> Take all the weights in a layer, and form thirty-two groups. Everything that's close together ends up in the same one. That's k-means, in one dimension. Then each weight only stores the number of its group. Five bits. And next to that, there's a little table with the thirty-two mean values, in full precision.
>
> An example from the paper. Sixteen weights, four groups. Before: sixteen times thirty-two bits. After: sixteen times two bits for the numbers, plus four times thirty-two for the table. A hundred and sixty. Three point two times smaller. And with a large layer, the table no longer counts at all.

**On screen:** a 4 × 4 field with sixteen numbers. They get four colours. The field turns into a small number field plus a colour table with four entries.

```math
r=\frac{nb}{n\log_2k+kb}=\frac{16\cdot32}{16\cdot2+4\cdot32}=3.2
```

**Source:** Sec. 3, Eqs. 1, 2, Fig. 3.

## 5. And learn on, as a group

> Rounding hurts, too. So the same recipe: train on. But how do you train something that consists of group numbers?
>
> The groups stay fixed. What's learned is the table. For each weight, you calculate the gradient as usual. Then you look at who belongs to group three, and add up their gradients. And with this sum, you shift the mean value of group three. All its members move along.
>
> It's nothing but the chain rule. If a number appears in seven places, then its gradient's the sum of the seven. With convolutions, you've been doing exactly that all along.
>
> One detail that decides a lot: where do the groups start? If you distribute the starting points where most of the weights are, then nearly all of them land near the crowd. The few large weights get a bad approximation. But those are the important ones. So distribute them evenly between the smallest and the largest. Then the large ones have somebody, too.

**On screen:** the gradient field with the same four colours. The fields of the same colour run together and shift the table entry. Then two number lines: starting points clustered around the crowd, and evenly spread.

```math
\frac{\partial\mathcal L}{\partial C_k}=\sum_{i,j}\frac{\partial\mathcal L}{\partial W_{ij}}\,\mathbb 1[I_{ij}=k]
```

**Source:** Secs. 3.2, 3.3, Eq. 3, Fig. 4, Sec. 6.2 (linear initialisation works best, except at 3 bits).

## 6. Step three: abbreviate

> The last step doesn't change anything about the network. It's pure bookkeeping.
>
> Some group numbers occur more often than others. Some distances as well: small gaps are frequent, large ones rare. So don't give everyone five bits. Give the frequent ones short codes, and the rare ones long ones. As in Morse code, where "E" is a single dot.
>
> An example. Four symbols, that occur with a half, a quarter, an eighth, an eighth. Fixed length: two bits each. With codes of one, two, three and three bits: one point seven five on average. That's exactly the entropy. You can't get below that, symbol by symbol.
>
> It's called Huffman coding, it's from nineteen fifty-two, and saves another twenty to thirty percent. Without any loss, because nothing's being rounded.

**On screen:** four symbols with their frequencies. A binary tree grows from the bottom up. The codes 0, 10, 110, 111 appear. The average drops from 2 to 1.75.

```math
H=-\sum_ip_i\log_2p_i=\tfrac12\cdot1+\tfrac14\cdot2+2\cdot\tfrac18\cdot3=1.75\ \text{bits}
```

**Source:** Sec. 4, Fig. 5. The four probabilities are ours.

## 7. All three together

> AlexNet: from two hundred and forty megabytes to six point nine. Thirty-five times smaller. V G G: from five hundred and fifty-two to eleven point three. Forty-nine times. The accuracy's the same, or even a touch better.
>
> The interesting question's whether the steps get in each other's way. After all, they live off the same surplus. The answer's a clear no. If you only prune, the accuracy starts to drop at about eight percent of the size. If you only quantise, at about eight as well. Together, you get down to three.
>
> One reason: after the pruning, there are fewer weights left. Seven million instead of sixty. The thirty-two groups now have to represent fewer numbers, so they do it better. One step makes the next one easier.
>
> And how many bits are left per surviving weight? Six point nine megabytes for just under seven million weights. A good eight bits. Including the address.

**On screen:** the chain 240 → 27 → 8.9 → 6.9 MB. Then three curves of accuracy over size: only pruning, only rounding, both together. The third one stays up the longest.

```math
240\xrightarrow{9\times}27\xrightarrow{3\times}8.9\xrightarrow{1.3\times}6.9\ \text{MB},\qquad \frac{6.9\cdot8\ \text{Mbit}}{6.7\text{M}}\approx8.2\ \text{bits}
```

**Source:** Tables 1, 7, Fig. 6, Sec. 6.1.

## 8. Smaller, but faster?

> Now the usual question about the small print. It fits into the memory on the chip. For energy, that's the prize. But is it faster?
>
> For the pruned layers, they measure three to four times. But with one single image at a time. If you process sixty-four at once, a graphics card is often faster with the full matrix. It loves regular patterns. Zeros scattered at random are poison for it.
>
> And the version with the group numbers? They openly write that they couldn't measure it. The usual libraries can't look up a value in a table while they multiply. For that, they propose their own hardware.
>
> For your microcontroller, that means: this method makes your flash small. The time stays the same, if your software unpacks everything again first. If you want to have it faster, throw away entire channels, not single weights. Then a small, dense network's left. That's less elegant, but every chip understands it.

**On screen:** two matrices: with random holes, and with whole columns missing. A calculator with eight arms: it stumbles over the first, and simply grabs the second, only that it's narrower.

**Source:** Sec. 6.3, Figs. 9–10, appendix Tables 8–9, Sec. 8. The recommendation of whole channels is ours (structured pruning).

## 9. What does that say about learning?

> Ninety percent of the connections are superfluous, once the network's been trained. So why did we train them?
>
> You could suspect that they were only necessary for the learning. Like scaffolding on a building. When the house is standing, you take it down.
>
> Or could you have started with the small network straight away? The common experience at the time said: no, that doesn't work, it learns worse. A few years later, somebody took a closer look, and found an astonishing exception. That's the paper about the lottery tickets.
>
> The three steps have remained. Most tools today that make a network small ask the same questions: which numbers do I need? How exactly? And how do I write them down?

**On screen:** a house with scaffolding, which is removed. Then the question: a small house, without any scaffolding. A question mark. A lottery ticket flutters into the picture.

**Source:** see [The lottery ticket hypothesis](lottery-ticket.md), [Integer quantisation](integer-quantization.md).

## Maths sheet

**M1. Sparse bits.** Dense: 32n. Sparse: a(b_w + b_i) + codebook. Break-even without quantisation (b_w = 32, b_i = 5): a/n < 0.86.

**M2. k-means.** min Σ_k Σ_{w∈c_k}(w − c_k)² (Eq. 2). For a uniform distribution with k groups: error (range/k)²/12.

**M3. Huffman.** H ≤ L̄ < H + 1. Coded in blocks, it approaches H.

**M4. Second-order view.** ΔL ≈ ½Σ H_ii w_i²: the size |w| is a good criterion only if the curvatures are similar. (Optimal Brain Damage uses H_ii.)

**M5. Structured.** Removing a share q of the channels everywhere: cost × (1 − q)², real on every chip.

**M6. No policy.** But if you prune one: small errors add up in closed loop, so test in the simulator, not only on the validation set.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Kept (AlexNet) | 84, 38, 35, 37, 37, 9, 9, 25% | Table 4 |
| Bits | 8 (convolution), 5 (fully connected) | Sec. 3, Table 4 |
| Distances | 8 and 5 bits (text); 4 bits in Table 4 for AlexNet | Sec. 2, Table 4 |
| Starting points | linear | Sec. 6.2 |
| Thresholds, learning rates for retraining | **not in our extraction** | n/a |

```python
mask = {n: p.abs() > quantile(p.abs(), q[n]) for n, p in weights(net)}
train(net, after_step=lambda: apply(mask))              # repeat with a higher q if you like

for n, W in weights(net):
    C = linspace(W[mask[n]].min(), W[mask[n]].max(), k)
    I, C = kmeans_1d(W[mask[n]], C)
    codebook[n], index[n] = nn.Parameter(C), I          # forward: W = C[I]; autograd sums per group
train(codebooks_only)
bits = huffman(index) + huffman(gaps(mask))
```

**Tests for the future code**
1. The example with 16 weights: rate 3.2.
2. With `W = C[I]`, the gradient of C is exactly the sum per group (compare with Eq. 3).
3. Compress, unpack: bit-identical weights.
4. Average code length ≥ entropy, and < entropy + 1.
5. Accuracy over size for: only pruning, only quantising, both.

**Start small.** LeNet-300-100 on MNIST (266,000 weights). Goal from the paper: 8% left, 40 times smaller, 1.58% error.

## Check yourself
1. At what share of surviving weights does sparse storage with 8-bit values and 5-bit distances pay off compared with dense 8 bits?
2. Why do the first layers tolerate less pruning?
3. Your chip has 512 KB of flash, and calculates only densely. Which of the three steps still helps you?
