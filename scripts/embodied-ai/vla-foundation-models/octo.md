# Octo: a robot model made for being taken apart

**Paper:** Octo Model Team, RSS 2024, [arXiv:2405.12213](https://arxiv.org/abs/2405.12213)
**The question:** how do you build a pretrained policy that can still be used when your robot has other cameras and other joints?
**By the end you can:** design a blockwise attention mask, use readout tokens, and attach a small diffusion head to a transformer.
**Assumed:** transformers, diffusion policies, Open X-Embodiment. **Built here:** modular tokenisation, readouts, hindsight goals. Watch the [Diffusion Policy](../imitation-learning/diffusion-policy.md) film first.

Lines starting with `>` are narration, spoken word for word.

## 1. It fits, except for your robot

> You download a pretrained robot model. It was trained on hundreds of thousands of recordings. It expects one camera from the front, a sentence, and it outputs a movement of the hand.
>
> Your robot has two cameras. A force sensor. And two arms that want to be controlled by joint angles. And now?
>
> With most models at that time, that was the end of the story. The inputs and outputs were baked in. You'd have to rebuild half of it, and lose what was pretrained.
>
> Octo asks the question differently. Not: what's the best model? But: what must a model look like, so that somebody else can still change it afterwards? That sounds like software engineering. But it leads to an interesting architecture.

**On screen:** a plug with one pin in front of a socket with three holes. Then a power strip with free slots.

**Source:** Secs. I–II.

## 2. Everything becomes tokens

> A transformer doesn't care what its tokens mean. It takes a list. So turn everything into tokens. The sentence: sixteen. The main camera: two hundred and fifty-six. The wrist camera: sixty-four. If you have a force sensor, build a small converter, and attach its tokens to the list.
>
> But wait. If you add new tokens, then all the others see them as well. And suddenly, the old ones behave differently, because they're paying attention to something they've never seen. What was pretrained is disturbed.
>
> That can be avoided with a rule about who's allowed to look at whom. The mask. In blocks: the images may look at the sentence and at earlier images. And if a camera is missing in one dataset, its block is masked. For the rest, it's as if it had never existed.

**On screen:** the token list as coloured blocks. Then the attention matrix, blockwise light and dark. A missing camera: its row and column go dark.

**Source:** Sec. III-A, App. D (T5-base, 111M, frozen; 256 and 64 patches).

## 3. Observers: the readout tokens

> And where do you read off the result? Octo puts special tokens into the list. Readouts. They may look at everything that came before. But nobody may look at them.
>
> They're like silent observers in a meeting. They listen, take notes, and nobody pays any attention to them. So their presence doesn't change the discussion.
>
> That's the trick. Do you need a second kind of output, say joint angles for two arms? Then put a second observer into the room, with a new notepad. The conversation of the others stays exactly as it was. Down to the last decimal place.
>
> In a mask, that's a column full of zeros. A tiny change, and from it follows that the model can be extended without breaking it.

**On screen:** the mask with the readout row (bright) and the readout column (dark). A second readout is added: the rest of the matrix stays the same, and next to it, "output of the old tokens: identical".

```math
h_i=\sum_{j}\frac{M_{ij}\,e^{q_i\cdot k_j/\sqrt d}}{\sum_{l}M_{il}\,e^{q_i\cdot k_l/\sqrt d}}\,v_j,\qquad M_{i,\text{readout}}=0\ \text{for } i\notin\text{readout}
```

**Source:** Sec. III-A, Fig. 2 (compared there with the [CLS] token in BERT).

## 4. A small head that dreams

> From the readouts, the action must be formed. And there, Octo learned from the film that you've already seen. No average. No bins. A diffusion head.
>
> But it's a small one. Three layers. The large transformer runs exactly once per decision. It delivers a vector, a summary of the situation. Then the small head takes noise, and transforms it into an action chunk in twenty steps. Only the small part is repeated. That makes it fast.
>
> The learning rule is the one you know. Take the real action, add noise, and let the head guess the noise. Squared error.
>
> And they compared, with everything else unchanged. With squared error directly on the action: thirty-five percent. With two hundred and fifty-six bins: eighteen. With diffusion: eighty-three.

**On screen:** the large transformer, which lights up once. Then the small head, which flickers twenty times, while a noisy path becomes smooth. The bars 35, 18, 83.

```math
x_{k-1}=\alpha\big(x_k-\gamma\,\epsilon_\theta(x_k,e,k)+\mathcal N(0,\sigma^2I)\big),\qquad \mathcal L=\mathbb E\|\epsilon-\epsilon_\theta(x_k,e,k)\|^2
```

**Source:** Sec. III-C, Eq. 1, Table II.

## 5. What the three failures look like

> These three numbers deserve a closer look, because the authors describe how it looks on the robot.
>
> With squared error, the robot hesitates. It moves slowly, towards a point between two objects. That's the average, live.
>
> With bins, it's the other way round. It's decisive. It picks an object, and goes for it. But it misses it by a centimetre. The classes know nothing about distance, and a choice of bins isn't fine enough to grasp.
>
> With diffusion, it's both: decisive, and precise. Decisive, because the noise at the beginning chooses one mode. Precise, because the output is continuous.
>
> Be careful with the conclusion, though. R T two uses bins, and is very good. OpenVLA as well. So bins aren't bad in themselves. In this network, with this amount of data, they lost.

**On screen:** three grasps in slow motion, side by side: between two objects; quickly, but next to it; right on target.

**Source:** App. E ("hedging", "decisive but imprecise"), Table II.

## 6. Data: weigh it, don't just pour it in

> The training data come from Open X-Embodiment. But not all of them. From one and a half million episodes, eight hundred thousand are selected. Twenty-five datasets. Without images, or with strange actions: out.
>
> Then they're weighted by eye. Varied datasets count double. Repetitive ones count less. The authors compare: the mixture of the R T X models gives sixty percent. Their own, more diverse one, eighty-three. Only one robot's data: forty-three.
>
> And many recordings have no sentence. Only about half do. What to do with the rest? A nice trick: take an image from later in the same recording, and say: this was the goal. Then it's a demonstration with a goal image. For free. You know this idea from hindsight experience replay.
>
> In training, sometimes the sentence is left out, sometimes the image. So the model can be instructed in both ways later.

**On screen:** a recording without a sentence. An arrow from the current image to a later one: "goal". Then the bars 43, 60, 83.

**Source:** Secs. II, III-B, III-D, Tables II and III; language in 56% of the data (Sec. V).

## 7. Making it yours

> Now the promise is put to the test. Take Octo, and a hundred demonstrations of your own. Train everything for fifty thousand steps. That takes five hours on one ordinary graphics card. The same settings for every robot.
>
> Six set-ups at different laboratories. One has a force sensor. One has joint angles instead of hand movements. One has two arms. Average success: seventy-two percent. The same architecture, trained only on the hundred demonstrations: twenty. With a pretrained eye for images: fifteen.
>
> The peg with the force sensor: ten percent from scratch, seventy with Octo. And remember: Octo had never seen a force before. The new tokens were simply attached.

**On screen:** six small robots, with changed parts highlighted. Three bars each: from scratch, image eye, Octo. Averages 20, 15, 72.

**Source:** Table I, Sec. IV-B.

## 8. Without any adaptation

> And straight out of the box, on robots from the training data? Better than R T one X, by twenty-nine percentage points on average. About as good as R T two X. Remember the sizes. Octo's base version has ninety-three million parameters. R T two X has fifty-five billion. That's a factor of about six hundred.
>
> Two of the findings go against intuition. If you give it a goal image instead of a sentence, it's twenty-five percent better. The image says more precisely what's wanted. And if you also give it the joint angles as an input, it gets worse. Probably because it then copies the recorded movement, and stops looking.
>
> The authors list a whole page of things that didn't work. That's rare, and worth more than another table.

**On screen:** two circles in a size ratio of 1 : 600, with similar bars. Then the list "didn't work", as a real list.

**Source:** Fig. 5, Sec. IV-A, App. E, Table V. 55 B / 93 M ≈ 590.

## 9. What's missing

> Octo is small, and that has a price. It doesn't know the web. The word "extinct" means nothing to it. A new skill, that isn't in the data, almost never works: five percent.
>
> So there are two opposite plans. Octo: a small, flexible model, made for adaptation. And the other way: take a large language model that knows the world, and squeeze the robot into it. That's OpenVLA.
>
> And a third, a few months later, that wants to have both. A large model for understanding, and a small, flowing head for the movement. That's pi zero.

**On screen:** three building plans side by side: Octo (small trunk + diffusion head), OpenVLA (large trunk + bins), π0 (large trunk + flow head).

**Source:** Table VII; see [OpenVLA](openvla.md), [π0](pi0.md).

## Maths sheet

**M1. Extension without interference.** If column j is zero for all i ≠ j, then the other tokens' outputs don't depend on token j. By induction, this holds through all the layers.

**M2. Diffusion head.** Input: noisy chunk, step k, readout vector e. Loss: noise prediction. K = 20, cosine schedule.

**M3. Cost.** One pass through the trunk, C, plus K·c for the head. With c ≪ C/K, it's as good as one pass.

**M4. Hindsight goals.** g = o_{t′}, t′ uniform from the future of the episode. Then π(a|o, g) is trained without a label.

**M5. Conditioning dropout.** With random dropping of ℓ or g, one network learns π(a|o, ℓ), π(a|o, g) and π(a|o).

**M6. log π.** Not available (diffusion).

## Build sheet

| Setting | Value | From |
|---|---|---|
| Small | 12 layers, 384 wide, MLP 1536, 6 heads, 27M | Table V |
| Base | 12 layers, 768 wide, MLP 3072, 12 heads, 93M | Table V |
| Language | T5-base, frozen, 16 tokens | App. D |
| Images | shallow CNN, 16 × 16 patches: 256 (main), 64 (wrist) | App. D |
| Head | 3-layer MLP, 256 wide, residual, 20 steps, cosine | App. D |
| Optimiser | AdamW 3e-4, warm-up 2,000, 1/√t decay, weight decay 0.1, clip 1 | Table IV |
| Batch, steps | 2048, 300,000 (14 h on a TPU v4-128) | Sec. III-D |
| History | two images | Sec. III-D |
| Fine-tuning | about 100 demonstrations, 50,000 steps, everything trainable, < 5 h on an A5000 | Secs. III-C, IV |
| Chunk length in pretraining | **not in our extraction** | see the code |

```python
seq  = [lang(16)] + [[img(256), wrist(64), readout(R)] for t in history]
mask = causal_blocks(seq)                       # observations: language + the past
mask[:, is_readout] = 0; mask[is_readout, is_readout] = 1   # simplified: readouts see themselves
h = transformer(tokens, mask)
e = h[last_readout].mean(0)
loss = mse(eps, head(noisy_actions, k, e))

# new robot
model.add_tokenizer("force", MLP(6, 384)); model.add_head("joint_chunk", DiffusionHead(14*64))
```

**Tests for the future code**
1. The outputs of all observation tokens are bit-identical with and without readouts.
2. The same after adding a second readout group.
3. A masked camera with random pixels: no influence on the output.
4. The transformer is called once per action, the head 20 times.
5. Two-mode toy: MSE in between, diffusion on both modes.

**Start small.** A transformer with 4 layers on Push-T. Pretrain with images only, then add the agent's position as a new token.

## Check yourself
1. Why does the wrist camera sometimes make the result worse, when only 27% of the data has one?
2. You want to add a value function to Octo. Where does it go?
3. Is the comparison "bins 18%, diffusion 83%" valid for a model with 7 billion parameters? What's your argument?
