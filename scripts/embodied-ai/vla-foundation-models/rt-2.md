# RT-2: teaching a language model to move an arm

**Paper:** Brohan et al., CoRL 2023, [arXiv:2307.15818](https://arxiv.org/abs/2307.15818)
**The question:** a web-trained model knows what a banana is. How do you get that knowledge all the way into motor commands?
**By the end you can:** decode an RT-2 action string by hand, and say precisely what web data did and did not buy.
**Assumed:** transformers, cross-entropy, end-effector control. **Built here:** action tokens, the cloning objective, co-fine-tuning, constrained decoding. Watch [Policies and the one gradient](../../foundations/policy-math.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. An instruction the robot was never taught

> Here is an instruction from the paper's evaluation. Move the banana near the sum of two plus one. On the table there are cards with numbers on them.
>
> To do this, you need arithmetic. You need to read a card. You need to recognise a banana. And you need to move an arm through space.
>
> The robot demonstrations teach the last part. They don't teach arithmetic. A web-trained vision-language model has the opposite problem: it has seen plenty of sums and bananas, and has never moved anything.
>
> So we have two bodies of knowledge. What is the narrowest bridge that joins them?

**On screen:** table with number cards and a banana. Four skill tags drop in: arithmetic, reading, recognition, motion. Three slide to a "web" pile, one to a "robot" pile.

**Source:** the instruction is from the math-reasoning list, Table 3.

## 2. The obvious bridge, and what it loses

> The obvious design is a hierarchy. Let the language model plan in words, then hand each step to a separate low-level policy. Pick up banana. Place near three.
>
> That works, as long as the low-level policy already understands every word it's handed. But the small policy was trained only on robot data. If the plan mentions an object it has never seen, the knowledge stops at the interface. The planner knows. The controller doesn't.
>
> You've probably met this shape before in robotics software: a rich upstream module, a thin message, and everything the message can't express is lost.
>
> What if there were no interface? What if the same weights that recognise the banana also produced the motion?

**On screen:** a planner box and a controller box joined by a thin pipe. A rich banana representation squeezes into the word "banana" and arrives as a question mark. Then the boxes merge.

## 3. An action is eight integers

> A language model outputs tokens. So we need to write a motion as tokens.
>
> An action here has eight parts. One flag that says whether to end the episode. Three numbers for the change in position. Three for the change in rotation. One for the gripper. Every continuous number is cut into two hundred and fifty-six equal bins, and we keep only the bin's index.
>
> What does that cost in precision? Suppose, just for scale, one axis covers plus or minus five centimetres. That's a hundred millimetres in two hundred and fifty-six bins, so each bin is about zero point four millimetres wide. The worst rounding error is half of that. For picking up a banana, the bins are not the bottleneck.
>
> So an action becomes a short string. Here's one from the paper. The instruction is: I'm hungry. The action is: one, one twenty-eight, one twenty-four, one thirty-six, one twenty-one, one fifty-eight, one eleven, two fifty-five.
>
> Read it like an engineer. The middle of the scale is about one twenty-seven and a half. So one twenty-eight means almost no motion on x. One twenty-four is a small step in the negative y direction. One thirty-six, a slightly larger step in positive z. And two fifty-five is the gripper, at one end of its range.

**On screen:** the string `1 128 124 136 121 158 111 255` splits into labelled slots: terminate, Δx, Δy, Δz, Δrot x, Δrot y, Δrot z, gripper. Each value drops onto its own 0–255 ruler, with the offset from centre drawn as an arrow: +0.5, −3.5, +8.5, −6.5, +30.5, −16.5.

**Source:** Sec. 3.2; string from the chain-of-thought example. The ±5 cm range is ours, for scale only.

## 4. What the model thinks a number is

> Now something strange. To the model, one twenty-eight is not a quantity. It's a symbol, like a word. Nothing in the loss says that one twenty-eight is close to one twenty-nine. If the right answer is one twenty-eight, then predicting one twenty-nine and predicting five can be punished equally.
>
> That sounds like a flaw. But look at what we gain. The model outputs a probability for every bin. If demonstrations went left half the time and right half the time, it can put a peak on each side. A network trained with squared error would average them and drive down the middle.
>
> And the tokens come one at a time, each conditioned on those before it. A joint table over eight slots would need two hundred and fifty-six to the power eight entries. That's two to the sixty-four. Predicting in sequence needs just eight choices among two hundred and fifty-six.
>
> There's a practical detail as well: where do the symbols come from? One of the base models, PaLI-X, already has a separate token for every integer up to a thousand, so it just uses them. The other, PaLM-E, doesn't, so the authors overwrite its two hundred and fifty-six least used tokens. Rare words are sacrificed, and become motor commands.

**On screen:** two-peaked histogram over bins, with the squared-error mean marked between the peaks. Then an 8-step chain where each slot lights the next.

**Source:** Sec. 3.2. The loss comparison is our reading of standard cross-entropy.

## 5. The policy, written down

> Let's write the policy properly. The state is the image and the instruction. The action is eight tokens. The probability of the whole action is a product: the first token, then the second given the first, and so on.
>
> Training maximises the log probability of what the demonstrator did. The product becomes a sum, and that sum is exactly the language model's cross-entropy loss. So next-token prediction on robot data is behaviour cloning. The paper says so directly.
>
> What does the gradient look like? For one token, the network produces a score for each symbol, and the softmax turns scores into probabilities. The gradient with respect to the scores is wonderfully simple: predicted probability, minus one for the right answer, minus zero for the others. Push up the bin the expert used. Push down everything else, in proportion to how much you believed in it.
>
> Put a scale on it. A policy that knows nothing spreads its belief evenly over two hundred and fifty-six bins. Its loss is the log of two hundred and fifty-six: five point five five per token. Eight tokens, forty-four point four. If your training starts near that number, your labels are wired correctly. If it starts much higher, something's wrong.
>
> Notice what's missing. No reward, no advantage, no exploration. RT-2 is not reinforcement learning. But unlike the diffusion policy, it can tell you log pi for any action, exactly. That's the quantity policy-gradient methods need, so this kind of model can be fine-tuned with them later.

**On screen:** the chain of eight slots, each with its softmax. The expert's bin gets an upward arrow and the rest get small downward arrows, sized by p − y. A loss gauge starts at 44.4.

```math
\pi_\theta(a\mid o,\ell)=\prod_{i=1}^{8}p_\theta(b_i\mid o,\ell,b_{<i}),\qquad \mathcal L=-\sum_{i=1}^{8}\log p_\theta(b_i\mid o,\ell,b_{<i}),\qquad \frac{\partial\mathcal L_i}{\partial z_{i,j}}=p_{i,j}-\mathbb 1[j=b_i]
```

**Source:** objective App. E. The uniform-loss figure is ours. It assumes probability only over the 256 action tokens.

## 6. Don't let it forget

> Now fine-tune the model on robot data. There's a danger. Train long enough on kitchen demonstrations, and the model can drift away from the very knowledge we wanted.
>
> So they keep the original web data in the mix. They call it co-fine-tuning. Some examples ask a question about a picture. Others ask what the robot should do. Same weights, same loss, same output format. Robot data is weighted up, to about half the mixture for PaLI-X and about two thirds for PaLM-E.
>
> One safety catch. When the prompt is a robot task, the decoder may only choose from valid action tokens. Otherwise the model could answer a motor command with a word.
>
> How much does each ingredient matter? Look at the success rates on unseen conditions. A five-billion-parameter model trained from scratch: nine percent. The same model, pretrained and then fine-tuned on robot data: forty-two. With co-fine-tuning: forty-four. Now go up to fifty-five billion. Fine-tuned: fifty-two. Co-fine-tuned: sixty-three.
>
> So be precise about the lesson. The biggest jump comes from pretraining at all. Co-fine-tuning adds two points on the small model, and eleven on the large one.

**On screen:** a batch of mixed cards (web, robot). Then five bars growing in order: 9, 42, 44, 52, 63, with the gaps +33, +2 and +11 bracketed.

**Source:** Sec. 3.2, App. B, Table 6.

## 7. The price is time

> Now the part that matters when this meets a real control loop.
>
> The large model runs at one to three hertz. That's between a third of a second and a full second for each decision. The small one manages about five hertz. Neither runs on the robot. The robot sends its request over the network to a cluster of TPUs.
>
> Put that in physical terms. If the hand moves at ten centimetres per second, then at one hertz it travels ten centimetres between decisions. At three hertz, a little over three. In that time, the world is assumed to stand still.
>
> For tabletop pick and place, that's tolerable. For catching something, or for balancing, it isn't. A faster low-level controller still has to track each command, and the language model acts as a slow outer loop.

**On screen:** the hand moving at 10 cm/s, with decision ticks at 1, 3 and 5 Hz leaving gaps of 10, 3.3 and 2 cm. A nested-loop diagram: slow outer policy, fast inner tracking.

**Source:** Sec. 3.3. The hand speed is ours, for scale.

## 8. What the web bought, and what it didn't

> The authors ran about six thousand evaluation trials. On tasks seen in training, RT-2 scores ninety-one percent, and the older RT-1 scores ninety-two. No gain at all.
>
> On unseen objects, backgrounds and environments, it's sixty-two against thirty-two. That's where the web shows up.
>
> And on the emergent tests, with symbols, reasoning, and recognising people, the best model averages sixty percent, against seventeen for RT-1.
>
> Now the most important sentence in the paper, in my view. The robot does not learn any new motions. Web data widened the set of situations where existing skills are applied. It did not add skills. Ask for wiping, or folding a towel, and it fails, because no demonstration contained those movements.
>
> Knowledge of what transfers. Knowledge of how does not.

**On screen:** paired bars: seen 91 vs 92, unseen 62 vs 32, emergent 60 vs 17. Then a map where the "situations" axis stretches and the "motions" axis stays fixed.

**Source:** Tables 4 and 5, Sec. 5, App. G.

## 9. Thinking out loud, and what came next

> One last experiment. They add a short plan before the action. The instruction is, I'm hungry. The model writes: plan, pick rxbar chocolate. And then it writes the numbers. Reasoning and motor control, in one stream of text. These results are examples, not a measured score, so treat them as a hint.
>
> RT-2 leaves two problems open. The actions are coarse symbols, produced one at a time. And the loop is slow. OpenVLA asks how small and how open the same recipe can be. Pi-zero drops the tokens, and generates smooth continuous motion with the flow idea from the diffusion video.
>
> But the bridge held. It turned out to be eight integers wide.

**On screen:** the text stream types out as one line: instruction, plan, action string. It then forks into two thumbnails, OpenVLA and π0.

**Source:** Sec. 4.4.

## Maths sheet

**M1. Encode and decode one dimension** with range [lo, hi] and w = (hi − lo)/256:

```math
b=\text{clip}\big(\lfloor (a-lo)/w\rfloor,\,0,\,255\big),\qquad \hat a=lo+(b+\tfrac12)\,w,\qquad |a-\hat a|\le \tfrac{w}{2}
```

For ±50 mm: w = 0.3906 mm and the worst error is 0.1953 mm. The paper only says "256 bins, uniform". The floor-and-centre convention is our choice.

**M2. Softmax gradient.** Lᵢ = −z_b + log Σⱼ e^{zⱼ}, so ∂Lᵢ/∂zⱼ = pⱼ − 𝟙[j = b].

**M3. Two modes.** If the expert uses bins L and R half the time each, cross-entropy is minimised by p_L = p_R = ½. Squared error is minimised by the mean, which is neither. Taking the argmax or sampling both give a valid action here.

**M4. Constrained decoding.** With V_act the set of legal tokens:

```math
\tilde p_j=\frac{e^{z_j}\,\mathbb 1[j\in V_{act}]}{\sum_{m\in V_{act}}e^{z_m}}
```

In code, set the illegal logits to −∞ before the softmax.

**M5. Co-fine-tuning objective.** With robot share ρ: L = ρ·E_robot[L] + (1 − ρ)·E_web[L], where ρ ≈ 0.5 (PaLI-X) or ≈ 0.66 (PaLM-E). In practice this is done by sampling the batch in that ratio.

## Build sheet

A 55B model isn't a home project. The useful build is the **action tokeniser, loss, mixing and constrained decoder** around a small open VLM.

| Setting | Value | From |
|---|---|---|
| Prompt | `Q: what action should the robot take to [task instruction]? A:` | Sec. 3.2 |
| Target | 8 tokens: terminate, Δpos ×3, Δrot ×3, gripper | Sec. 3.2 |
| Learning rate, batch, steps | 55B: 1e-3, 2048, 80K. 5B: 1e-3, 2048, 270K. 12B: 4e-4, 512, 1M | App. E |
| Robot share | about 50% (PaLI-X), about 66% (PaLM-E) | App. B |
| Action ranges, decoding temperature, optimiser, schedule | **not stated in the paper**: choose ranges from the data (e.g. 1st–99th percentile) | n/a |

```python
def encode(a, lo, hi):                       # a: [B, 7] continuous dims
    b = floor((a - lo) / (hi - lo) * 256)
    return clip(b, 0, 255).long()

def batch(rho):                              # co-fine-tuning
    return robot_examples(int(rho * B)) + web_examples(B - int(rho * B))

def loss(model, ex):                         # same loss for both kinds of example
    logits = model(ex.image, ex.prompt, ex.target[:-1])
    return cross_entropy(logits, ex.target)  # only over target positions, never the prompt

def act(model, image, instruction):
    toks = []
    for i in range(8):
        z = model.next_logits(image, prompt(instruction), toks)
        z[~action_token_mask] = -inf
        toks.append(argmax(z))
    return decode(toks)
```

**Tests for the future code**
1. Encode then decode 100,000 random actions. No error may exceed w/2.
2. At random initialisation, loss over the 256 action tokens is near 5.545 per token.
3. Two-mode toy: train on ±1 with equal counts. Cross-entropy puts about half the mass on each. An MSE head outputs 0.
4. With the mask on, no prompt can ever produce a non-action token.

## Check yourself
1. Decode `1 128 91 241 5 101 127` (the paper's other example). Which slot is missing, and which axis moves most?
2. Co-fine-tuning helped the 5B model by 2 points and the 55B by 11. Give one explanation, and one experiment that would test it.
3. Your loop must react within 100 ms. Which parts of RT-2 can you keep?
