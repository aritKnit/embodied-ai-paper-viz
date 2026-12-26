# TinyTL: save the notes, not the numbers

**Paper:** Cai et al. (MIT), NeurIPS 2020, [arXiv:2007.11622](https://arxiv.org/abs/2007.11622)
**The question:** why does learning need so much more memory than answering, and which part of learning is free?
**By the end you can:** calculate training memory layer by layer, explain why biases need no stored activations, and add a lite residual branch.
**Assumed:** backpropagation, fine-tuning. **Built here:** activation memory, bias-only updates, lite residual learning. Watch [MobileNetV2](../efficient-architectures/mobilenetv2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The device that never learns

> A doorbell recognises people. It was trained in a data centre, on millions of pictures. Now it hangs on your door. It's dark there, there's a hedge, and your neighbour always wears a hat.
>
> It makes the same mistake every evening. And it'll do so for the next ten years. Because it doesn't learn. It only answers.
>
> You could send the pictures to the data centre. But then your front door's on somebody else's computer. It would be nicer if it learned on the spot. A few examples, a few adjustments, done.
>
> Then you try it, and the memory bursts. A network that easily fits when it's answering needs many times as much when it's learning. Why? It's the same network.

**On screen:** a doorbell in the evening, the same mistake over a calendar of days. Then two bars: "answer" and "learn". The second one shoots out of the picture.

**Source:** Sec. 1 (motivation: adapting models on edge devices, privacy). The doorbell is ours.

## 2. What learning has to remember

> When you calculate forwards, you can forget. Layer three needs the result of layer two. Once it's finished, layer two can go.
>
> When you learn, you go back again afterwards. And on the way back, each layer asks: what was my input at that time? So everything has to be kept. All the intermediate results, from the first to the last layer. For every picture in the batch.
>
> And here comes a surprise. People had been making networks with fewer and fewer parameters. MobileNetV2, in a wider version, has over four times fewer than a ResNet fifty. But its intermediate results? Only one point one times smaller.
>
> So all the work on small networks hardly helps you with learning. They'd saved on the numbers. The memory's filled by the notes.

**On screen:** forwards: a layer is calculated, the previous one fades. Then in learning mode: all the layers stay lit, the stack grows. Next to it, two pairs of bars: parameters 4.3×, activations 1.1×.

```math
\text{Memory}_{\text{train}}\approx\underbrace{\sum_l|\theta_l|}_{\text{weights}}+\underbrace{B\sum_l|a_l|}_{\text{notes, per image}}+\ldots
```

**Source:** Sec. 1, Fig. 1 (MobileNetV2-1.4 against ResNet-50).

## 3. Look closely at the formula

> Now the most important minute of this video. Let's take one layer. Output equals weight times input plus bias.
>
> We want to know how the loss changes when we move the weight. The chain rule says: the signal that comes from behind, times the input. So we need the input. It has to have been stored.
>
> And if we move the bias? The chain rule says: the signal that comes from behind. Full stop. The input doesn't occur.
>
> Look at it again. The bias is simply added on. How much it affects the result doesn't depend on what the input was. So you don't have to remember it.
>
> A tiny example. Weight two, input three, bias one. Output: seven. Behind it, the signal says: minus zero point five. The gradient for the weight: minus zero point five times three. You need the three. The gradient for the bias: minus zero point five. Done.

**On screen:** the two derivatives, one under the other. In the first, "a" glows red: "has to be stored". In the second, there's an empty space there. Then the numbers 2, 3, 1.

```math
a_{i+1}=a_iW_i+b_i:\qquad \frac{\partial\mathcal L}{\partial W_i}=a_i^\top\frac{\partial\mathcal L}{\partial a_{i+1}},\qquad \frac{\partial\mathcal L}{\partial b_i}=\frac{\partial\mathcal L}{\partial a_{i+1}}
```

**Source:** Sec. 3.1, Eq. 2. The numerical example is ours.

## 4. So only the biases?

> The obvious plan: freeze all the weights. Only learn the biases. Then you hardly have to store anything.
>
> What about the ReLU in between? On the way back, it needs to know where it let something through. Yes or no. That's one bit per value, instead of thirty-two. Thirty-two times smaller. A sigmoid or a swish needs the entire value, though. So stay with ReLU.
>
> And does the network learn anything like that? Something, yes. More than if you only exchange the last layer. But a bias can only shift. It can say: "in general, it's brighter here". It can't say: "from now on, look out for hats". For that, you'd have to learn new combinations. And that's what weights are for.
>
> So we have something cheap that can do too little. And something expensive that can do everything. Is there anything in between?

**On screen:** a feature map. With the bias, everything's shifted up or down, its pattern stays. The wish: a new pattern. Next to it, the ReLU mask as a black-and-white picture, "1 bit".

```math
\text{ReLU}'(a)=\mathbb 1[a>0]\ \ (1\text{ bit}),\qquad \sigma'(a)=\sigma(a)(1-\sigma(a))\ \ (\text{the full value})
```

**Source:** Secs. 3.1, 3.2 (Eq. 3).

## 5. A small side road

> The idea: leave the main road frozen. And build a small side road next to it. One that may learn weights, but whose notes are tiny.
>
> How do you make notes tiny? With two knobs. Halve the picture: a quarter of the points. And don't widen the channels. The main road of a MobileNet unfolds six times. The side road doesn't unfold at all.
>
> Multiply. Four times fewer points, a good six times fewer channels. Twenty-six times smaller notes.
>
> The side road then calculates its suggestion, on the small picture. It's enlarged again, and added to the result of the main road. "What you say, plus a small correction."
>
> At the beginning, that's a wonderful property. You've lost nothing. The old network's still there, complete. The side road only learns the difference.

**On screen:** the block of MobileNetV2 as a wide, frozen road. Next to it, a narrow path, which goes down (half the picture), runs along, and comes back up. The notes of both as piles: 26 to 1.

```math
a_{i+1}=\underbrace{\mathcal F_{W}(a_i)}_{\text{frozen}}+\,b\,+\,\underbrace{\mathcal F_{w_r}\big(\text{reduce}(a_i)\big)}_{\text{learned}},\qquad 2^2\cdot6.5=26
```

**Source:** Sec. 3.2, Eq. 4, Fig. 2 (average pooling 2 × 2, group convolution with 2 groups, kernel 5, bilinear enlargement).

## 6. One picture at a time

> Then there's still the batch. Eight pictures at once means eight times the notes. With one picture, you'd have an eighth.
>
> But the usual normalisation in networks doesn't like that. Batch norm calculates averages over the batch. Over one single picture, that's nonsense.
>
> So they swap it. Group norm calculates the average within a picture, over groups of channels. It doesn't care how many pictures there are. With that, you can learn with a single one. About sixteen megabytes in total.
>
> That's a pattern that you should remember for robots, too. Data doesn't come in batches there. It comes one after the other. Whatever assumes a batch is a disturbance there.

**On screen:** a stack of eight pictures, the averages go through the stack. Then a single picture, the averages go through its channel groups. The memory bar shrinks to an eighth, roughly.

**Source:** Sec. 4 (8 channels per group, with weight standardisation), batch size 1: about 16 MB. The remark on robots is ours.

## 7. What does it bring?

> The bill at batch size eight. Learn everything: three hundred and ninety-one megabytes. Only the last layer: thirty-one. TinyTL, with side roads and biases: thirty-seven.
>
> So for practically the same memory as with the last layer alone, you may adapt the entire network. And the difference is large. With cars: thirty-four points better. With aeroplane types: thirty and a half. With general pictures: about twelve.
>
> Why such a difference between tasks? For general pictures, the old features are good enough. A new last layer combines them. But whether a car's from this or that year depends on details that the old network never had to look at. There, the eyes themselves have to be adjusted.
>
> The small print: with a larger picture, it's sixty-five megabytes. And these numbers have been calculated, not measured on a device.

**On screen:** three bars: 391, 31, 37 MB. Then the gains by task: cars +34.1, aircraft +30.5, food +11.0, CIFAR-100 +12.6. For the cars, two almost identical models with a magnifying glass over the tail light.

**Source:** Table 2 (batch 8, 224 × 224; 65 MB at 320), Sec. 4. The explanation of the differences is ours.

## 8. Choosing the network as well

> One more turn. If you can adapt the network on the device so cheaply, then why does everybody get the same one to start with?
>
> They take a super-network that contains very many small ones. For each task, a small helper programme looks for the best sub-network. It tries out five hundred, learns to guess how good one is from them, and then continues with an evolutionary search.
>
> With that, they match a much larger network that was trained completely: sixty-six megabytes instead of eight hundred and fifty. Almost thirteen times less.
>
> But this search costs computing time, about as much as the training itself. So it's rather something for the moment before delivery. The side roads are for the time after it.

**On screen:** a super-network, from which a different small one lights up for each task. Then the bars: 850 MB and 66 MB at the same height of accuracy.

**Source:** Sec. 3.3, Table 2 (12.9×; Inception-V3 as comparison), appendix for the costs of the search.

## 9. From megabytes to kilobytes

> What about our small chip? Thirty-seven megabytes are fine for a phone or a Raspberry Pi. The microcontroller has a quarter of one megabyte. We're still a hundred times too large.
>
> But the direction's right. This paper has changed the question. Not: which numbers do I want to change? But: which notes would I need for that?
>
> The formula from section three is one of the most useful things that you can take away from this cluster. In every learning problem on a small device, ask yourself for each parameter: what would I have to remember in order to learn you?
>
> The next paper takes this question, and goes on until it fits. Two hundred and fifty-six kilobytes. Including the learning.

**On screen:** a scale from GB to KB. The point moves from 391 MB to 37 MB, and a flag stands far away, at 256 KB. Then the question as a sentence.

**Source:** see [On-device training under 256 KB](on-device-training-256kb.md). Comparison with LoRA (small trainable side paths): [OpenVLA](../../embodied-ai/vla-foundation-models/openvla.md).

## Maths sheet

**M1. Gradients.** For a layer y = xW + b: x is only needed for ∂L/∂W. For ∂L/∂x, you need W (which is stored anyway), not x.

**M2. When notes are needed.** Layer l has to store its input if W_l is trainable. Its nonlinearity needs a mask if anything before it is trainable.

**M3. Memory.** B·Σ_{l trainable}|a_l|·32 bits + B·Σ|a_l|·1 bit (ReLU).

**M4. Lite residual.** Ratio 2²·6.5 = 26 for the activations.

**M5. Group norm.** (x − μ_g)/σ_g over C/G channels × H × W; independent of B.

**M6. Relationship to LoRA.** y = xW + xAB: A needs the input x stored, B needs xA (small). So LoRA saves parameters and optimiser memory, but A still demands the full x.

**M7. For policies.** The same trick for adapting a policy on the robot: loss −log π(a|s) or a regression loss, trainable: biases and side roads. The gradient in front of the network changes nothing about the memory calculation.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Trainable | biases, side roads, last layer | Sec. 3.2 |
| Side road | average pooling 2 × 2; group convolution, 2 groups, kernel 5; 1 × 1; bilinear up | Sec. 3.2 |
| Norm | group norm, 8 channels per group, weight standardisation | Sec. 4 |
| Training | Adam, 50 epochs, batch 8, cosine | Sec. 4 |
| Frozen weights | 8 bits | Sec. 4 |
| Learning rates | tuned per data set; **not in our extraction** | Sec. 4 |

```python
class LiteResidual(nn.Module):
    def __init__(self, cin, cout, stride, k=5):
        super().__init__()
        self.f = nn.Sequential(nn.AvgPool2d(2),
            nn.Conv2d(cin, cin, k, stride, k//2, groups=2, bias=False), nn.GroupNorm(cin//8, cin), nn.ReLU(),
            nn.Conv2d(cin, cout, 1, bias=False), nn.GroupNorm(cout//8, cout))
        nn.init.zeros_(self.f[-1].weight)                       # starts as "no change"
    def forward(self, x, size): return F.interpolate(self.f(x), size, mode="bilinear", align_corners=False)

def block(x): y = mbconv(x); return y + lite(x, y.shape[-2:])
for n, p in net.named_parameters(): p.requires_grad = n.endswith("bias") or "lite" in n or "head" in n
```

The zero initialisation is our choice. `cin` has to be divisible by 8.

**Tests for the future code**
1. The example: gradients −1.5 (weight) and −0.5 (bias).
2. With the hook `torch.autograd.graph.saved_tensors_hooks`, count the bytes stored for backward: all, bias only, TinyTL.
3. Before the first step, the network with side roads equals the one without.
4. The frozen weights are unchanged after 100 steps.
5. Accuracy on Flowers-102: last layer < bias < TinyTL, and TinyTL close to everything.

**Start small.** Test 2 on MobileNetV2 with batch 8. The diagram "bytes per layer" is already half the film.

## Check yourself
1. Why do you need the input of layer 5 if only the weights in layer 5 are trainable, but not that of layer 7?
2. How large are the notes of LoRA compared with bias-only?
3. Why does the last layer do so badly with car types, but not with general images?
