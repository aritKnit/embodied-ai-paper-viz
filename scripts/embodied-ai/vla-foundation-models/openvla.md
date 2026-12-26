# OpenVLA: seven billion parameters for everyone

**Paper:** Kim, Pertsch, Karamcheti et al., 2024, [arXiv:2406.09246](https://arxiv.org/abs/2406.09246)
**The question:** can an open model match RT-2-X with an eighth of its size, and can you adapt it on a single graphics card?
**By the end you can:** convert actions to Llama tokens, calculate what LoRA saves, and predict when quantisation makes a robot worse.
**Assumed:** RT-2, LoRA in outline, quantisation. **Built here:** quantile bins, two-eyed vision, adaptation on a budget. Watch [RT-2](rt-2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A model that nobody can use

> R T two showed that a vision-language model can control a robot. Fifty-five billion parameters, on computers in the cloud. The weights: secret. The training: described in outline.
>
> So if you're sitting in a laboratory with one arm and one graphics card, you've got a nice video, and nothing else.
>
> OpenVLA wants to change that. The same idea, but open. Weights, code, data. And small enough that you can work with it yourself.
>
> The surprise is that it's better, too. Seven billion parameters against fifty-five. Seventy-one percent against fifty-one, on the same robot. So it wasn't size that decided this. What was it?

**On screen:** a locked safe labelled "55 B", an open box "7 B". The bars 50.6 and 70.6.

**Source:** Abstract, Sec. 5.1, Fig. 3 (BridgeData V2, 170 rollouts per model).

## 2. Two eyes

> Let's walk through it from the front. The image goes through two different vision networks at the same time.
>
> One is called SigLIP. It was trained with images and captions. It knows what something is. The other is called DINO version two. It was trained only with images, without any text. It's better at where something is: edges, shapes, parts.
>
> For a caption, the first is enough. "A cup on a table." But if you want to grasp the handle, you need to know where it begins.
>
> For each patch of the image, both feature vectors are simply glued together. A small network translates them into the language of Llama. Then Llama reads the image like a sentence, and continues it. The answer is seven tokens.

**On screen:** the same cup through two eyes: one shows the word "cup", the other shows the outline and the handle. The vectors are joined patch by patch.

**Source:** Sec. 3.1, Fig. 2 (Prismatic-7B with Llama 2; the two encoders together have about 600M parameters).

## 3. Two hundred and fifty-six words, sacrificed

> The actions become tokens, as with R T two. Seven numbers, each in one of two hundred and fifty-six bins. But where do the bins begin and end?
>
> The obvious choice: from the smallest to the largest value in the data. Now imagine a single demonstration in which somebody jerked the controller. Suddenly, the range is ten times as wide. And your fine movements all fall into the same few bins.
>
> Let's calculate it. Movements between plus and minus one centimetre. With two hundred and fifty-six bins, that's less than a tenth of a millimetre each. With one outlier of ten centimetres on both sides, it's almost a full millimetre. So for grasping, you've thrown away a decimal place because of one jerk.
>
> The remedy: cut off the outermost one percent on both sides. From the first to the ninety-ninth percentile. Whatever lies outside goes into the last bin. And where do you get the tokens? Llama has no room for new words. So the two hundred and fifty-six rarest ones are overwritten.

**On screen:** a histogram with an outlier far to the right. Min–max bins: everything in three bars. Quantile bins: finely divided. Then the vocabulary with its last 256 words being repainted.

```math
\frac{20\,\text{mm}}{256}\approx0.08\,\text{mm}\quad\text{vs}\quad\frac{200\,\text{mm}}{256}\approx0.78\,\text{mm}
```

**Source:** Sec. 3.2. The numbers are ours.

## 4. The policy, and what was unusual in training

> So the policy is a chain of seven decisions. Each depends on the ones before it. The log probability is the sum of seven logarithms. Exact and cheap. The loss: cross-entropy on these seven tokens, nothing else.
>
> Nearly a million recordings, from Open X-Embodiment, weighted as in Octo. Sixty-four large graphics cards, fourteen days.
>
> What did they learn along the way? Three things. Larger images bring nothing, but take three times as long to train. So two hundred and twenty-four pixels. Then: normally, when you train such models, you freeze the eye. Here, that was a mistake. The eye has to learn, too. It was trained for captions, and not for millimetres.
>
> And third: train for a long time. Language models see their data once or twice. This one, twenty-seven times. The robot data is small, by comparison, and the actions have to be right on the dot.

**On screen:** the chain rule with seven boxes. Then three signs: "224 is enough", "don't freeze the eye", "27 times".

```math
\log\pi_\theta(a|o,\ell)=\sum_{d=1}^{7}\log p_\theta\big(a^d\mid o,\ell,a^{1:d-1}\big)
```

**Source:** Secs. 3.2–3.5 (970,000 trajectories; 21,500 A100 hours; learning rate 2e-5).

## 5. Your robot, your graphics card

> Now you want to adapt it to your arm. Full training: seven billion parameters, a hundred and sixty-three gigabytes of memory. That doesn't fit on any single card.
>
> The idea of LoRA: the change that you need is small. Not in its number of entries, but in its rank. Leave the large matrix as it is, and add a product of two narrow ones.
>
> An example. A matrix with four thousand and ninety-six rows and columns. Seventeen million numbers. With rank thirty-two, you need two strips of four thousand and ninety-six by thirty-two. Two hundred and sixty thousand. That's one and a half percent.
>
> And the result? Full training, seventy percent. LoRA, sixty-eight. The difference is within the error. On one card, in ten to fifteen hours. If you only train the last layer, it's thirty. If you freeze the eye, forty-seven. There it is again: the eye has to be involved.

**On screen:** the large matrix in grey, plus two thin coloured strips. The one strip begins at zero, so that nothing changes at first. Then the table as bars with the memory above them.

```math
W'=W+BA,\quad B\in\mathbb R^{4096\times32}=0,\ A\in\mathbb R^{32\times4096}:\qquad \frac{2\cdot4096\cdot32}{4096^2}=1.6\%
```

**Source:** Sec. 5.3, Table 1 (97.6M trainable parameters, 1.4%; 59.7 GB). The single matrix is ours.

## 6. Smaller numbers, and a strange dip

> Then the operation. Seventeen gigabytes in half precision. With numbers of only eight bits: ten. With four bits: seven. Does it cost anything?
>
> Half precision: seventy-one percent. Four bits: seventy-two. Eight bits: fifty-eight. So eight is worse than four? That can't be. More bits should be better.
>
> The answer isn't in the numbers. It's in the clock. On this card, the eight-bit version computes slowly, because of the way it's implemented. One point two decisions per second. Four bits: three per second. The training data was at five.
>
> A policy that's called four times too rarely sees a different world. Each action was meant for a fifth of a second. Now it lasts almost a whole one. When they correct for that in a test, the eight-bit version is as good as the others.
>
> You know this from your own work with real-time systems. Latency isn't a comfort feature. It's part of the model.

**On screen:** bars 71.3, 58.1, 71.9, with a question mark. Then the timelines at 5, 3 and 1.2 Hz with the same movement: at 1.2 Hz, it shoots past the target.

**Source:** Sec. 5.4, Table 2, Fig. 6, App. D for the blocking test. Check the exact scores of that test in the paper before using them on screen.

## 7. What it can do

> Out of the box, on the WidowX arm: seventeen tasks, a hundred and seventy attempts. R T one X: nineteen percent. Octo: twenty. R T two X: fifty-one. OpenVLA: seventy-one.
>
> There's one category in which the large closed model stays ahead: concepts from the web. Celebrities, rare things. It's larger, and web data was mixed in until the end. OpenVLA was only trained on robots after that, and it forgets a bit.
>
> And for adaptation to new robots with ten to a hundred and fifty demonstrations? There, Diffusion Policy is the opponent. For a single, narrow task, Diffusion Policy is as good or better. It's smoother. As soon as there are several objects and the sentence decides, OpenVLA wins.
>
> So it's not "large beats small". It's: language helps when language is needed.

**On screen:** the four bars with error ranges. Then a balance: "one task, precise" (Diffusion Policy) and "many tasks, language" (OpenVLA).

**Source:** Secs. 5.1, 5.2, Table 4.

## 8. Six times a second

> And there are its limits. Six decisions per second, on a very good card. One action per decision. ALOHA needs fifty. So folding or threading is out of the question.
>
> Where's the time going? For each of the seven numbers, the entire model with seven billion parameters runs once. One after the other. If you wanted chunks of fifty steps, that would be three hundred and fifty passes.
>
> It also sees only a single image, with no history. It has no sense of its own joints. And it succeeds in less than ninety percent, on almost all tasks.
>
> The next model replaces precisely this end. The large model still understands. But the actions aren't spelled out one by one any more. They flow, all at once.

**On screen:** seven passes through the large model, with a clock. Then 350 passes for a chunk. The counter explodes.

**Source:** Secs. 3.5, 6. 50 steps × 7 dimensions = 350 is our calculation.

## 9. What stays

> OpenVLA became the workbench for a whole community. If someone has an idea for vision-language-action models, they try it out here first. There's a successor recipe with parallel decoding and chunks, that fixes much of what we've just criticised.
>
> And for you, there are three rules in it. Bins according to quantiles. Don't freeze the eye. And measure the clock rate before you blame the quantisation.

**On screen:** the three rules, each with its small picture from this video.

**Source:** synthesis; the follow-up recipe is OpenVLA-OFT (2025), which isn't in our charter yet.

## Maths sheet

**M1. Bins.** b = floor(255·clip((a − q₁)/(q₉₉ − q₁), 0, 1)); token = V − 1 − b, or similar. The direction of the mapping is a convention: check the code.

**M2. Policy.** Autoregressive categorical; log π exact. This is why RL fine-tuning with PPO-like methods is possible here, unlike with flow heads.

**M3. LoRA.** ΔW = (α/r)BA. Gradient steps only on A and B. With B = 0, the start is the original model.

**M4. Clock mismatch.** If a delta action is held for Δt′ instead of Δt, the movement per decision stays the same in position control, but reacts 1/(Δt′/Δt) as often. In speed control, the distance grows by Δt′/Δt = 5/1.2 ≈ 4.2.

**M5. Passes.** Autoregressive: H·D. Parallel or flow: 1, or the number of integration steps.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Model | SigLIP + DINOv2, 2-layer projector, Llama 2 7B | Sec. 3.1 |
| Image | 224 × 224, a single one | Sec. 3.4 |
| Action | 7 tokens, 256 bins between the 1st and 99th percentile | Sec. 3.2 |
| Data | 970,000 trajectories | Sec. 3.3 |
| Training | learning rate 2e-5 fixed, no warm-up, 27 epochs, batch 2048 | Secs. 3.4, 3.5 |
| Adaptation | LoRA r = 32, 10–15 h on one A100 | Sec. 5.3 |
| Inference | 15 GB, about 6 Hz on an RTX 4090 | Sec. 3.5 |
| Quantised | int4: 7.0 GB, 3 Hz on an A5000 | Table 2 |
| Caveat | Tables 1 and 2 use a variant with SigLIP only | footnote 4 |

```python
def action_to_tokens(a, q01, q99, V):
    x = ((a - q01) / (q99 - q01)).clip(0, 1)
    return V - 1 - (x * 255).round().long()

ids = tok(f"In: What action should the robot take to {task}?\nOut:")   # check the exact prompt
logits = vla(img, concat(ids, act_tokens))
loss = cross_entropy(logits[act_positions - 1], act_tokens)

peft = get_peft_model(vla, LoraConfig(r=32, target_modules="all-linear"))
```

**Tests for the future code**
1. Tokens and back: error at most half a bin within the percentiles, clipping outside.
2. The loss mask covers exactly 7 positions per example.
3. LoRA at step 0: outputs identical to the base model.
4. Run the policy at half the clock rate in a simulator, with speed control: success drops without any change of weights.
5. The action statistics of the robot are saved together with the checkpoint, and loading without them raises an error.

**Start small.** A small vision-language model (under 1B parameters) with 256 action tokens on Push-T, once with LoRA, once in full.

## Check yourself
1. Why did freezing the vision encoder cost so much here, when it's standard practice for chatbots?
2. You have a card with 24 GB. How do you adapt OpenVLA? What do you give up?
3. How would you test whether a drop in success comes from the bits or from the clock?
