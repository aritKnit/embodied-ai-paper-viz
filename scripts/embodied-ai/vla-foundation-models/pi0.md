# π0: a large model that lets its actions flow

**Paper:** Black et al. (Physical Intelligence), 2024, [arXiv:2410.24164](https://arxiv.org/abs/2410.24164)
**The question:** how do you get the knowledge of a language model and the smooth, fast movements of a diffusion policy in one network?
**By the end you can:** derive the flow-matching loss, integrate it by hand, and explain two sets of weights with one attention.
**Assumed:** transformers with KV cache, Diffusion Policy. **Built here:** flow matching, action experts, block masks, dataset weighting. Watch the [Diffusion Policy](../imitation-learning/diffusion-policy.md) film and [OpenVLA](openvla.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Folding laundry

> A robot takes a crumpled shirt out of the dryer, puts it on the table, smooths it, folds it, and puts it on the pile. That takes several minutes, and thousands of small corrections. No shirt ever lies there in the same way twice.
>
> OpenVLA understands "fold the shirt". But it makes six decisions per second, each spelled out in seven tokens. You can't smooth fabric like that.
>
> ACT and Diffusion Policy move smoothly, at fifty hertz. But they don't understand any sentences, and learn each task from zero.
>
> So one has the head, the other has the hands. Pi zero sews them together. The question is where exactly to put the seam.

**On screen:** left: a large head with stuttering hands. Right: nimble hands without a head. In the middle, a needle and thread.

**Source:** Secs. I, VI-D.

## 2. From noise to action, in a straight line

> Let's start with the hands. In diffusion, we took noise, and removed a bit of it in many small steps. The path was crooked, and the schedule was a science in itself.
>
> Flow matching is simpler. Take a real action. Take a random point of noise. Draw a straight line between them. At time zero, you're at the noise. At time one, at the action. In between, a mixture.
>
> What's the speed on this line? Action minus noise. It's constant. And that's exactly what the network learns: you're here, at this time, in this situation. In which direction does it go, and how fast?
>
> The loss is one line. Predicted velocity minus the real one, squared. No schedule, no square roots. If you've understood the film about Diffusion Policy, you'll be able to code this in ten minutes.

**On screen:** cloud of noise on the left, actions on the right, straight threads between them. On one thread, a point with a velocity arrow. The network's arrow turns until it matches.

```math
A^\tau=\tau A+(1-\tau)\varepsilon,\qquad \mathcal L=\mathbb E_{\tau,\varepsilon}\big\|v_\theta(A^\tau,o)-(A-\varepsilon)\big\|^2
```

**Source:** Sec. IV, App. B.

## 3. Many threads through one point

> But hold on. Many threads pass through the same point. One leads to the left, one to the right. The network can only name one velocity. With squared error, it names the average. Isn't that the old mistake?
>
> Let's do the calculation. Two possible actions, minus one and plus one. The noise lands at zero point three. In the beginning, the network has no idea where it's going. The average of the two goals is zero. So it drifts slowly towards the middle.
>
> But as time goes on, the point tells you more and more about which thread you're on. A bit to the right of the centre: then it's more likely the right one. The arrow turns. Watch the numbers: zero point three, zero point two one in the middle, and then zero point three seven, zero point five eight, one.
>
> It decides, although every single prediction was an average. The average is taken over directions, at this place, at this time. Not over the results. But if you take just one single large step, you land at zero. Precisely in the middle. So you need a few steps. Pi zero takes ten.

**On screen:** the field of arrows between noise and the two actions. The path of the point: 0.30, 0.27, 0.24, 0.22, 0.21, 0.21, 0.25, 0.37, 0.58, 0.79, 1.00. Next to it, one single step: lands on 0.

```math
v^*(x,\tau)=\frac{\mathbb E[A\mid x]-x}{1-\tau},\qquad \mathbb E[A\mid x]=\tanh\!\frac{\tau x}{(1-\tau)^2}\quad\text{for }A=\pm1
```

**Source:** the example is ours, with the paper's Euler method and δ = 0.1.

## 4. Two experts, one conversation

> Now the seam. The language model, PaliGemma, has about three billion parameters. If it had to be run ten times for each movement, it'd be too slow. And if you train it with noisy actions, you ruin what it knows.
>
> So there are two sets of weights. The large one for image and text. And a small one, three hundred million, for the actions. They're called experts. Each token is processed by its own expert.
>
> But they meet in every layer, in the attention. The action tokens can look at everything that the language model is thinking at that level. Not just at the final result. At every layer. The other way round, it's forbidden: the language model doesn't see the actions.
>
> That's a very tight seam. In Octo, the head got one vector at the end. Here, the hand reads along with the head's thoughts, from the first layer to the last.

**On screen:** two columns of layers, thick (2048 wide) and thin (1024), connected at each level by an attention bridge with an arrow in only one direction.

**Source:** Sec. IV, App. B (18 layers each).

## 5. The mask that saves time

> The mask has three blocks. First, image and sentence. They see each other. Then the state of the robot. It sees the first block. Then the fifty noisy actions. They see everything, and also each other.
>
> Since nobody looks back at the actions, the first two blocks don't change at all while the actions are flowing. So compute them once, and keep their keys and values. The ten steps of the flow only go through the small expert.
>
> The clock: fourteen milliseconds for the images. Thirty-two for the large model. And all ten flow steps together: twenty-seven. In total, seventy-three milliseconds. And what comes out of it is a chunk of fifty steps, one second of movement.
>
> Of these, it carries out half, and thinks again. That's why it can move at fifty hertz, although the large model only runs twice a second.

**On screen:** the 3 × 3 block mask. The first two blocks freeze ("cache"), the third flickers ten times. The time bar 14 + 32 + 27 = 73 ms next to the chunk of 1,000 ms.

**Source:** App. B, App. D, Table I (RTX 4090; robots at 50 Hz replan after 25 actions).

## 6. The policy, and its probability

> What kind of policy is it now? You give it noise, and it gives you a chunk. With different noise, a different one. So it's a real distribution, with several modes, in seven hundred dimensions or so.
>
> But what's the probability of a given chunk? In principle, you can calculate it. You'd run the flow backwards, and add up how much it compresses space along the way. That's expensive, and it isn't done here. So in our table, there's an X again for the log probability.
>
> It's trained by pure imitation. Nobody needs the probability for that. But as soon as you want it to learn from success and failure, this X is in the way. How to get past it was the subject of the video on pi star zero point six: with an additional word instead of a gradient.
>
> One more detail in training. The times tau aren't chosen evenly. Early ones, with a lot of noise, are more frequent. Because that's where it's decided which movement it'll be. The rest is polishing.

**On screen:** the table of all policies so far: sample ✓, loss ✓, log π ✗. Then the density of τ, which leans towards 0, with a mean of 0.4.

```math
\tau=s(1-u),\ u\sim\text{Beta}(1.5,1),\ s=0.999\quad\Rightarrow\quad\mathbb E[\tau]\approx0.40
```

**Source:** App. B, Fig. 14; mean and dimension count (50 × 14 = 700) are ours.

## 7. Ten thousand hours

> The data: more than ten thousand hours. Seven kinds of robot, sixty-eight tasks. Plus a bit of open data.
>
> Robots with different numbers of joints? Fill up with zeros to eighteen. That's all. Which arm it is, the network can see in the image. We know that from Open X.
>
> And the imbalance? If folding laundry has a thousand times as much data as opening a box, then it'd see almost nothing else. If you weight all tasks equally, you repeat the small ones until they're memorised. So a compromise: the number to the power of zero point four three. A thousand times as much data gets about twenty times as much attention.
>
> Then the training has two stages. First broadly: everything, good and mediocre. Then for the hard tasks: a small, clean dataset, in which everybody uses the same strategy. The first teaches ability. The second teaches style. If you've ever trained a language model, you know this scheme.

**On screen:** the data bars, 1000 : 1, under the lens n^0.43 → 19.5 : 1. Then the two stages as a broad river and a narrow channel.

```math
w_i\propto n_i^{0.43},\qquad 1000^{0.43}\approx19.5
```

**Source:** Secs. V-A, V-C, Fig. 4 (903M time steps of own data; 9.1% open data; 5 to over 100 hours for the second stage).

## 8. What it does

> Folding laundry, clearing tables, building boxes, packing eggs. On all of the long tasks, it reaches more than half of the possible points. No other method came close at that time.
>
> The more interesting question: what does the pretraining bring? They give all methods little data for new tasks. One hour, five hours, ten. With one hour, pi zero is clearly ahead for some of them. With five, others catch up on the easy ones. For the hard ones, the lead stays.
>
> And what does the language model bring? There's a small version without it. When it comes to following sentences, it's clearly worse. The hands are the same. The head is missing.
>
> For very long instructions, by the way, there's another language model on top of it, that turns "clear the table" into "pick up the napkin". So the hierarchy is still there. It's just moved up a floor.

**On screen:** the long tasks with their scores as bars, from the figure. Then the learning curves over hours of data, and the split "with head / without head" on language tasks.

**Source:** Sec. VI, Figs. 7–13. The figures' values weren't in our text copy; read them off before animating.

## 9. Open ends

> Not all of it is reliable. Nobody knows what the best mixture of data is. And it works in the rooms in which it was trained. In a strange kitchen, it's a different matter. That's the topic of pi zero point five.
>
> But the building plan has caught on. A large model that understands, and a small expert that flows. GR00T has it, and SmolVLA, and many more.
>
> And if you remember one picture from this video, take the point at zero point three. It doesn't know where it's going. It follows an average. And yet, at the end, it's made a decision.

**On screen:** the point's path once more, from the noise to +1. Beside it, a second at −0.3, which ends at −1.

**Source:** Sec. VII; see [π0.5](pi0-5.md), [GR00T N1](gr00t-n1.md).

## Maths sheet

**M1. Conditional path.** A^τ | A ~ N(τA, (1−τ)²I). The paper writes the spread as (1−τ)I.

**M2. Why the conditional loss is enough.** The minimiser is v*(x, τ) = E[A − ε | A^τ = x], the marginal velocity. Its flow transports N(0, I) to the data distribution.

**M3. Rewriting.** From x = τA + (1−τ)ε follows A − ε = (A − x)/(1 − τ). Hence the formula in section 3.

**M4. Euler.** x ← x + δ·v(x, τ), τ ← τ + δ. K = 1: x₁ = ε + E[A − ε | ε] = E[A]: the mean. For the toy: K = 1 → 0, K = 2 → 0.291, K = 4 → 0.997, K = 10 → 1.000.

**M5. Log-probability.** log p(A) = log N(ε) − ∫₀¹ div v dτ along the path. Costs many passes with derivatives.

**M6. Weighting.** p_i = n_i^0.43/Σn_j^0.43. The exponent 0: uniform, 1: proportional.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Large expert | PaliGemma: width 2048, 18 layers, MLP 16,384 | App. B |
| Action expert | width 1024, MLP 4096, same depth, about 300M | App. B |
| Chunk | H = 50 | Sec. IV |
| Dimensions | filled up with zeros to 18 | Sec. V-C |
| τ | s(1 − u), u ~ Beta(1.5, 1), s = 0.999 | App. B |
| Integration | 10 Euler steps | Sec. IV |
| Input of the action token | W₃·swish(W₂·[W₁a, φ(τ)]) | App. B |
| Replanning | after 25 of 50 (50 Hz), after 16 (20 Hz) | App. D |
| Temporal ensembling | tried, made it worse | App. D |
| Learning rate, batch, steps | **mostly not stated**; one comparison names 160,000 steps | Sec. VI-A |

```python
# training
tau = 0.999 * (1 - beta(1.5, 1.0).sample((B, 1, 1)))
eps = randn_like(A)
x   = tau * A + (1 - tau) * eps
v   = model(images, text, state, x, tau)
loss = (mask * (v - (A - eps))**2).mean()              # masks the filled dimensions (our addition)

# operation
cache = model.prefix(images, text, state)              # once
x = randn(1, 50, 18)
for k in range(10): x = x + 0.1 * model.suffix(x, k/10, cache)
```

**Tests for the future code**
1. The toy with ±1 and the exact velocity: from 0.3 to 1.000 in 10 steps, to 0 in one.
2. A single data point: every start ends exactly there, for any K.
3. With and without the cache: identical output.
4. The mean of τ is 0.40 ± 0.01.
5. A gradient through the action loss reaches the large expert here. In later models, it's cut.

**Start small.** Replace the noise prediction in the Diffusion Policy code with the velocity. Compare 1, 2, 4 and 10 steps on Push-T.

## Check yourself
1. Why does the point first move towards the centre, although it ends up at the edge?
2. What would go wrong if the image tokens were allowed to look at the noisy actions?
3. You want to go from 10 steps to 2. What are your options?
