# TinyVLA: a small head, but the right mouth

**Paper:** Wen et al., 2024, [arXiv:2409.12514](https://arxiv.org/abs/2409.12514)
**The question:** does a robot that understands language really need seven billion parameters and a million demonstrations?
**By the end you can:** put a diffusion head on a small vision-language model, use LoRA, and calculate what the token detour costs.
**Assumed:** VLA idea, diffusion policy, LoRA in outline. **Built here:** frozen backbone plus continuous head, latency of autoregressive actions. Watch [Diffusion Policy](../../embodied-ai/imitation-learning/diffusion-policy.md) and [OpenVLA](../../embodied-ai/vla-foundation-models/openvla.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Seven billion for one gripper

> OpenVLA was a breakthrough. A robot that understands a sentence, freely available. But look at what it brings with it. Seven billion parameters. Almost a million demonstrations. And three hundred milliseconds of thinking, for each single movement.
>
> Three hundred milliseconds. After the last film, you know what that means. Three pictures a second. For a drone, that'd be the end. For an arm, it means jerky, careful, slow.
>
> And who can afford it? Not a lab with one graphics card. Certainly not a robot with a battery.
>
> So the question of this whole domain, one more time: what is it in there that's really needed? The understanding of language? The many robots? The size? Or is a large part of it only there, because the actions are being pressed through a strange little opening?

**On screen:** a huge head on a small robot arm. A thought bubble with a clock: 292 ms. Then a pair of scissors, and four labels on the head: "language", "pictures", "robot data", "tokens".

**Source:** Sec. 1, Table 2 (OpenVLA 7.2B, 292 ms on an A6000; 970,000 trajectories for its training).

## 2. The strange little opening

> You remember. R T two and OpenVLA speak their actions. Each movement's cut into seven numbers, and each number's a word. And the words come one after the other. Because that's how language models work.
>
> Seven words, that's seven times through the whole network. And the next one always has to wait for the previous one.
>
> That's as if you had to spell out every single movement of your hand. "X: one hundred and twenty-eight. Y: ninety-one." Until you've finished, the cup's fallen down.
>
> In addition, there's the rounding. Two hundred and fifty-six steps per axis. And if you wanted to plan sixteen steps in advance, that'd be a hundred and twelve words.
>
> So the mouth's the bottleneck, not only the head. If you only shrink the head, you still spell. In the experiment: a version with one billion parameters, that speaks in words, still needs a hundred and forty milliseconds.

**On screen:** a language model spells an action: seven boxes light up one after the other, with a clock for each. Then a chunk of 16 steps: 112 boxes, the clock races.

```math
t\approx t_{\text{prefill}}+n_{\text{tokens}}\cdot t_{\text{token}},\qquad n=7\cdot H:\quad H=1:7,\ \ H=16:112
```

**Source:** Sec. 1, Table 2 (OpenVLA-1B: 140 ms). The example with 16 steps is ours.

## 3. A new mouth

> So: a small head, and a different mouth. As a mouth, they take what you've already seen in full length: a diffusion policy.
>
> The language model looks at the picture and reads the sentence. Once. What comes out isn't a word. It's a vector, a summary of the scene and of the task. "There's a red cup at the left, and I'm supposed to put it onto the tray."
>
> This vector then goes to a small network, that forms a movement out of noise. The whole movement at once, with decimal numbers.
>
> So the expensive part runs once. The part that runs repeatedly is tiny. You've seen this pattern with pi zero. There, the thing was large, too. Here, everything's small.
>
> And together: fourteen milliseconds. Twenty times faster than OpenVLA.

**On screen:** picture and sentence go into a small head. A single glowing vector comes out. It hovers over a cloud of noise, that turns into a trajectory. The clock: 14 ms.

```math
z=\text{VLM}(o,\ell),\quad c=\text{MLP}(\text{pool}(z),q),\qquad \hat\epsilon=\epsilon_\phi(a^k,k,c),\qquad \frac{292}{14}\approx21
```

**Source:** Sec. 3, Fig. 2, Table 2.

## 4. A small head

> Which head? They start with Pythia, a family of small language models. From seventy million up to one point four billion parameters. And they teach them to see. A picture encoder, a small bridge, and many question-answer pairs about pictures.
>
> That gives three sizes. S, B and H: small, medium, large. The largest has one point three billion parameters, altogether. The robot gets to see it only afterwards.
>
> That's an order worth noting. First the world: what's a cup, what does "left of" mean? You can learn that from the internet, without a robot. And only at the end: how do I move?
>
> OpenVLA had an additional stage in between: a million demonstrations from other robots. TinyVLA leaves it out. Completely. It only gets the hundred demonstrations for its own task.

**On screen:** a staircase: "language" → "pictures + language" → (stage crossed out: "a million robot demonstrations") → "100 demonstrations".

**Source:** Secs. 3.1, 3.2 (training of the vision-language models in the style of LLaVA; S 422M, B 740M, H 1.3B).

## 5. Freeze and add

> A hundred demonstrations and a billion parameters. If you let all of them learn, the model forgets what a cup is within an hour, and learns your hundred films by heart.
>
> So freeze the head. And allow only small corrections. That's called LoRA. Instead of changing a large matrix, you add a product of two narrow ones.
>
> A calculation. A matrix with two thousand by two thousand: four million numbers. A correction of rank sixteen: two times two thousand times sixteen. Sixty-four thousand. One point six percent.
>
> In total, five percent of the parameters of the head are trained. And the entire diffusion head, because that's new.
>
> Does the thought seem familiar to you? TinyTL: freeze the main road, learn a narrow side road. There, it was because of memory. Here, it's so that the knowledge survives. The same shape for two different reasons.

**On screen:** a large, frozen block, to which a narrow one is attached: 2000 × 16 times 16 × 2000. Next to it, the picture of the side road from TinyTL.

```math
W'=W+BA,\quad B\in\mathbb R^{d\times r},A\in\mathbb R^{r\times d}:\qquad \frac{2dr}{d^2}=\frac{2\cdot16}{2000}=1.6\%
```

**Source:** Sec. 3.3 (LoRA on Q, K, V; 5% trainable; H: 143M trainable parameters). Rank and size of the example are ours.

## 6. Does it work?

> Five tasks with a real arm. Close a drawer, stack cubes, open a box, stand a mug up, put a tennis ball away. A hundred demonstrations each, and twenty attempts.
>
> The large version: ninety-four percent. OpenVLA: sixty-eight. The diffusion policy without a language model: thirty-five.
>
> And between the sizes? Small: twenty-three. Medium: seventy-seven. Large: ninety-four. That's a steep staircase. So size does matter! Only not the last factor of five.
>
> And now the most important experiment. They leave the head, and swap the mouth. A simple network, that guesses the average movement: zero percent. One like in ALOHA: thirteen. Diffusion: ninety-four.
>
> That's an enormous difference for the last few layers. So it wasn't the head alone. A good head with a wrong mouth can do nothing.

**On screen:** the staircase of sizes: 23 → 77 → 94, next to it OpenVLA with 68. Then the same head with three different mouths: 0, 13, 94.

**Source:** Table 2 (averages over five tasks), Table V (MLP 0 on all five tasks; ACT 8 to 23, about 13 on average). That a simple regression head falls to 0 is surprisingly drastic; look at the authors' setup before you generalise it.

## 7. Out of the comfort zone

> Then they change things. Turn the camera by up to thirty degrees. On one task, TinyVLA still succeeds in twelve of sixteen attempts, OpenVLA in three. In the other cases as well, it's clearly ahead.
>
> New background, new lamp, distracting things on the table: both hold up well.
>
> And moving the object to a place that never occurred in training? There, OpenVLA's a touch better. No wonder. It's seen a million trajectories, all over the place. TinyVLA only a hundred. That's what the crossed-out stage would've been good for.
>
> With two arms at the same time, the average over three tasks is just under half. OpenVLA: zero. But be fair: it had never been trained with two arms.
>
> So look at which kind of novelty is being tested. A new view, a new light, a new place, a new body. These are four different exams. Whoever's good at one can fail in another.

**On screen:** four exam rooms: "camera", "light", "place", "two arms". In each, two small bars. In the room "place", the other one's ahead.

**Source:** Sec. 4, tables on generalisation (view 12/16, 6/16, 7/16 against 3, 0, 1; places 13 against 12 of 16 and 4 against 3 of 10 for OpenVLA; two arms 76.7/36.7/30 against 0).

## 8. Is that already "tiny"?

> Now let's be strict. We come from the world of kilobytes. One point three billion parameters, that's over a gigabyte, even with eight bits. The fourteen milliseconds were measured on a large workstation card.
>
> So on the scale of this domain, it isn't tiny. It's "small", compared to a giant. On a robot's onboard computer, it'd be a good deal slower. How much, the paper doesn't say.
>
> And it can do what it's been shown. A hundred demonstrations for each task. A new task that nobody's demonstrated is a different matter.
>
> But the direction counts. From seven billion to one, and at the same time better on these tasks. That's the same story as with SqueezeNet. First, somebody shows that it works at all, with brute force. Then somebody asks what of it was necessary.

**On screen:** the logarithmic scale of the domain. At the bottom, the chip with 256 KB. A long way up, TinyVLA with 1.3 GB. Even further up, OpenVLA. An arrow points downwards: "to be continued".

```math
1.3\cdot10^9\cdot1\ \text{byte}\approx1.3\ \text{GB (int8)}\ \approx\ 5{,}000\times256\ \text{KB}
```

**Source:** the assessment and the calculation are ours; hardware: Sec. 4 (A6000).

## 9. The lesson

> What do we take away from it? If something's too slow, don't look at the size first. Look at how often it runs. Seven times through the big network, or once?
>
> Second: separate what you know from what you do. Knowing changes slowly, and may be frozen. Doing has to be learned anew for each body.
>
> And third: the output format isn't a detail. It decides what can be said at all. Words for sentences. Trajectories for hands.
>
> There's one last paper in this series. It goes another step further: smaller still, trained only on data from hobbyists. On a robot that you can print yourself.

**On screen:** three sentences, each with a small icon: a loop, an ice block with a warm hand, a mouth that breathes out a curve. Then a 3D printer starts up.

**Source:** see [SmolVLA](smolvla.md), [π0](../../embodied-ai/vla-foundation-models/pi0.md).

## Maths sheet

**M1. Latency.** Tokens: t_prefill + 7H·t_tok. Diffusion: t_VLM + K·t_head. With a large head and a tiny denoiser, the second is nearly independent of H and K.

**M2. Loss.** E‖ε − ε_φ(√ᾱ_k a⁰ + √(1 − ᾱ_k) ε, k, c)‖². For the derivation: [Policy maths](../../foundations/policy-math.md).

**M3. LoRA.** ∂L/∂A = Bᵀ(∂L/∂W')... at the start B = 0: only B learns in the first step. The scale α/r is a constant factor.

**M4. Is log π available?** With tokens: yes, Σ log p(token). With diffusion: no, not directly. So PPO on TinyVLA would need one of the detours from the foundations.

**M5. Why averaging fails.** Two demonstrated ways around an obstacle: the L2 optimum is the mean, straight through the obstacle.

**M6. Statistics.** 20 attempts at 94%: σ ≈ 5 points. Over 5 tasks (100 attempts): 2.4.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Head | vision encoder + Pythia (70M–1.4B), pre-trained in the style of LLaVA | Sec. 3.1 |
| Trained | LoRA on Q, K, V (5%), diffusion head completely | Secs. 3.2, 3.3 |
| Condition | pooled features + joint positions, 3-layer MLP | Sec. 3.2 |
| Action | position, rotation, gripper: 7 numbers | Sec. 3 |
| Data | 100 demonstrations per task | Sec. 4 |
| LoRA rank, learning rate, length of the chunk | **not stated in the paper** | n/a |

```python
class TinyVLA(nn.Module):
    def __init__(self, vlm, act_dim=7, H=16, d=512):
        super().__init__();  self.vlm = add_lora(freeze(vlm), targets=("q", "k", "v"))
        self.proj = mlp([vlm.dim + STATE, d, d, d]);  self.eps = Unet1D(act_dim, cond=d);  self.H = H
    def cond(self, img, text, q):
        z = self.vlm.hidden(img, text).mean(1)              # one single pass
        return self.proj(cat([z, q], -1))
    def loss(self, img, text, q, a):
        k, e = randint(0, K, (len(a),)), randn_like(a)
        return mse(self.eps(q_sample(a, k, e), k, self.cond(img, text, q)), e)
    def act(self, img, text, q):
        c = self.cond(img, text, q)
        return ddim(lambda x, k: self.eps(x, k, c), shape=(1, self.H, 7), steps=10)
```

H = 16, d = 512 and 10 steps are our starting values.

**Tests for the future code**
1. At the start (B = 0), the head with LoRA delivers exactly the same as without it.
2. Trainable share of the head: about 5%.
3. `act` calls the VLM exactly once, regardless of H.
4. The toy "two ways around": MSE head goes into the obstacle, diffusion head doesn't.
5. Measure the latency against the length of the chunk: tokens linear, diffusion flat.

**Start small.** Take a frozen, small, ready-made vision-language model, and the diffusion head from our Diffusion Policy code. The task: Push-T with two sentences, "push to the left target" and "push to the right one".

## Check yourself
1. Where do the 140 ms of the 1B token model go?
2. What would the omitted stage, the million demonstrations, have improved?
3. You've got 60 ms on your onboard computer for everything. How do you divide them between head and mouth?
