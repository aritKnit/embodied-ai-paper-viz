# RT-1: one small transformer, 130,000 demonstrations

**Paper:** Brohan et al. (Google), 2022, [arXiv:2212.06817](https://arxiv.org/abs/2212.06817)
**The question:** does the recipe behind language models, lots of varied data and a transformer, also work for arms?
**By the end you can:** follow an image through FiLM, TokenLearner and the transformer to 11 discrete actions, and budget its latency.
**Assumed:** transformers, CNNs, cross-entropy. **Built here:** action tokens for robots, token compression, diversity against quantity. Watch [BC-Z](../imitation-learning/bc-z.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Seventeen months in a kitchen

> Thirteen robots stand in office kitchens. For seventeen months, people control them. Pick up the can. Open the drawer. Put the apple next to the sponge. In the end, there are a hundred and thirty thousand demonstrations for more than seven hundred instructions.
>
> In language and images, people had seen by then: if you have a lot of varied data, and a network that can absorb it, then abilities appear that nobody put in explicitly.
>
> For robots, this was open. Images from the internet cost nothing. A demonstration costs a minute of a person's time and a robot's. So is a hundred and thirty thousand a lot, or a little?
>
> And there's a second problem that a language model doesn't have. A robot can't think for as long as it likes. While it's calculating, the world goes on.

**On screen:** a calendar with 17 months, 13 robots. The counter rises to 130,000. Then a clock, with a can rolling towards the edge of the table.

**Source:** Secs. 1, 5.2, Table 1 (744 instructions).

## 2. A budget of a hundred milliseconds

> Let's start with the clock. The robot should decide three times a second. Camera, network, motor, everything has to fit into a third of a second. The network gets a hundred milliseconds of that.
>
> Now do the arithmetic with a transformer. An image yields eighty-one tokens. To understand movement, you want to see the last six images. That's four hundred and eighty-six tokens. Attention compares each with each. That's two hundred and thirty-six thousand comparisons, per layer and head.
>
> So something has to go. But what? Most of the kitchen in the image is irrelevant. The can matters. The gripper matters. The wallpaper doesn't.
>
> So let the network learn itself which eight summaries of the image it wants to keep. That's called TokenLearner. Eighty-one become eight. Six images give forty-eight tokens, and only two thousand three hundred comparisons. A hundred times fewer.

**On screen:** the time budget as a bar. Then the token matrix 486 × 486, which shrinks to 48 × 48.

```math
(6\cdot81)^2=236{,}196\quad\longrightarrow\quad(6\cdot8)^2=2{,}304\qquad(\approx 1/103)
```

**Source:** Sec. 5.1. TokenLearner makes the entire inference 2.4 times as fast, not 100 times, because the image network costs time as well.

## 3. The eye that already knows the task

> The eye is an EfficientNet, pretrained on ordinary photos. Into it, the instruction is mixed, with the method from the last cluster, FiLM. Each channel is turned up or down, depending on the sentence.
>
> But there's a danger. If you put random layers into a pretrained network, you destroy it at the first step. So the new layers start at zero, in such a way that they don't change anything at first. The factor is one, the shift is zero. The network behaves as before, and only gradually learns to listen.
>
> Remember this trick. A new part in an old network is connected so that it's silent at the beginning. You'll find it in LoRA, in ControlNet, everywhere.
>
> And then TokenLearner. It makes eight attention maps over the image, and for each, a weighted average of the features. It's related to the spatial softmax. But that only told you where something is. This one tells you what is there.

**On screen:** the EfficientNet with sliders, all at "1" and "0". Then eight heat maps over a kitchen scene, each one collapsing into one coloured token.

```math
\text{FiLM}(F)=(1+W_\gamma z)\odot F+W_\beta z,\ W_\gamma=W_\beta=0;\qquad t_k=\sum_{ij}\alpha^k_{ij}F_{ij},\ k=1..8
```

**Source:** Sec. 5.1, Fig. 3. The TokenLearner formula is simplified.

## 4. Actions as a choice

> What comes out? Eleven numbers. Seven for the arm: position, rotation, gripper. Three for the base. And one that says who's moving now: arm, base, or finished.
>
> Each number is divided into two hundred and fifty-six bins, and the network chooses one. So it's no longer a regression, but a classification. You've seen this with R T two. It comes from here.
>
> How much does that matter? They replaced it with continuous outputs, one number for each dimension, with squared error. Success on known tasks fell from ninety-seven to sixty-eight percent. With distracting objects, from eighty-three to thirty-seven.
>
> You know why. People do the same task in different ways. A choice over bins can say: here or there. A single number can only say: in the middle.

**On screen:** a scale with 256 fields, two peaks. The regression points in between. Then the bars 97 → 68 and 83 → 37.

**Source:** Sec. 5.1, Table 13 (App. D.4).

## 5. All at once, or one after the other?

> R T two chooses its numbers one after the other. Each one knows the ones before it. R T one chooses all eleven at the same time. So they're independent of each other, given the image.
>
> In theory, that's a weakness. Suppose half of the people go left and turn clockwise, the other half right and anticlockwise. Independent choices can combine left with anticlockwise. Nobody ever did that.
>
> They tried the other version. One after the other, it takes thirty-six milliseconds instead of fifteen. And it isn't better, but worse: eighty-five instead of ninety-seven.
>
> So the theory isn't wrong, but something else weighs more here. Perhaps it's that this version sees its own last actions, and simply carries on with them, instead of looking. That's a well-known disease in imitation learning. Whoever sees what they've just done, copies themselves.

**On screen:** a 2 × 2 table: left/right × clockwise/anticlockwise, with the diagonal filled. Independent margins fill all four fields. Then the timing bars 15 and 36 ms.

```math
\log\pi_\theta(a|o)=\sum_{d=1}^{11}\log p_\theta(a^d\mid o)\quad\text{(RT-1)}\qquad\text{vs}\qquad\sum_d\log p_\theta(a^d\mid o,a^{<d})
```

**Source:** Table 13. The copying explanation is a hypothesis that fits what's known as causal confusion; the paper doesn't prove it.

## 6. The policy and its loss

> So, formally. The policy is a product of eleven categorical distributions. The log probability is a sum of eleven logarithms. It's exact, and it costs nothing. You could use it for reinforcement learning straight away.
>
> But here, there's no reward. The loss is the negative logarithm of what the person did. Imitation, with every step weighted equally. The transformer has eight layers and nineteen million parameters. With the eye, that's thirty-five million. By the standards of language models, that's tiny.
>
> And why does it see six images, and not one? Without the history, success with distractors drops from eighty-three to fifty. If the arm covers the can for a moment, one image isn't enough. In the language of the foundations: a single image isn't a state.

**On screen:** the whole chain with dimensions: 6 × 300 × 300 × 3 → 6 × 81 × 512 → 48 tokens → 8 layers → 11 × 256. Parameters: 16 M + 19 M.

```math
\mathcal L=-\mathbb E_{(o,a)\sim\mathcal D}\sum_{d=1}^{11}\log p_\theta\big(\text{bin}(a^d)\mid o_{t-5:t},\ell\big)
```

**Source:** Sec. 5.1, model card in App. B, Table 13.

## 7. Does it hold up?

> On known instructions: ninety-seven percent. BC-Z gets seventy-two, Gato sixty-five. On new instructions, meaning new combinations of known words: seventy-six. In front of a new background, with a different tablecloth: fifty-nine.
>
> Then combine it with a planner, the language model SayCan. It breaks down "bring me something to drink" into steps. In the kitchen where the robot learned: sixty-seven percent of the plans are carried out to the end. In a second, unknown kitchen: also sixty-seven. The others collapse there, to thirteen and to zero.
>
> That's the strongest argument in the paper. A chain of ten steps only holds if every link holds. And in a new kitchen, for the first time, one did.

**On screen:** four pairs of bars, then two kitchens with the results 67/67, 53/13, 33/0.

**Source:** Tables 2 and 6.

## 8. Quantity or variety?

> Now the experiment that I find most important. They take data away. Once, they only remove quantity: half of all demonstrations, but all of the tasks are still there. Once, they only remove variety: a quarter of the tasks, but almost all of the data stays.
>
> Halving the data costs quite a lot. New instructions fall from seventy-six to fifty-two. But removing a quarter of the tasks, with ninety-seven percent of the data still there, does damage in the same range: sixty-seven for new instructions, and with distractors, from eighty-three to forty-two.
>
> The authors sum it up: variety is worth more than quantity. If you've got a thousand demonstrations to give away, don't show the same thing a thousand times.
>
> And they mix in foreign data. From a simulator, and from a completely different robot arm. The old abilities hardly suffer, and new ones are added. That's the seed of the next video.

**On screen:** two ways of shrinking a rectangle (tasks × demonstrations per task): narrower or lower. Below it, the scores.

**Source:** Table 7; Tables 4 and 5 (Kuka data: 22 → 39 on bin picking, −2 on the original tasks).

## 9. What it can't do

> It imitates. So it doesn't get better than the people. It combines known things. A movement that nobody has shown, it can't invent. And the tasks are pick, place, open. No threading, no folding.
>
> But it showed that the recipe works. Collect broadly, discretise, use a transformer. A few months later, the same group replaced the small network with a huge, pretrained one. That was R T two.
>
> The sentence to keep: with robots, the question isn't only what your model can do. It's what it can do in a hundred milliseconds.

**On screen:** RT-1 (35 M) next to RT-2 (55 B), to scale as areas. The clock from the beginning.

**Source:** Sec. 7; see [RT-2](rt-2.md).

## Maths sheet

**M1. Policy.** π(a|o) = Π_d Cat(a^d; softmax(l^d)). log π is exact. Independent given o.

**M2. Bins.** bin(x) = floor(256·(x − lo)/(hi − lo)), clipped. Back: the centre of the bin. The largest error is half a bin.

**M3. FiLM at initialisation.** Weights zero gives F → F. The gradient with respect to W_γ isn't zero, so it can learn.

**M4. Attention cost.** Quadratic in the number of tokens. Tokens of past images can be reused, since the images overlap by 5 of 6: a further factor of 1.7.

**M5. Independence error.** For the 2 × 2 example, the product of the margins puts 50% of its mass on combinations that never occurred.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Input | 6 images, 300 × 300 | Sec. 5.1 |
| Eye | EfficientNet-B3, ImageNet, FiLM, 16M parameters, output 9 × 9 × 512 | Sec. 5.1 |
| Sentence | universal sentence encoder | Sec. 5.1 |
| TokenLearner | 81 → 8 | Sec. 5.1 |
| Transformer | 8 layers, decoder only, 19M | Sec. 5.1 |
| Output | 11 × 256 (7 arm, 3 base, 1 mode) | Sec. 5.1 |
| Rate | 3 Hz, with a fixed 280 ms before the action is applied | App. C.1 |
| Data | about 130,000 episodes | Sec. 5.2 |
| Width, heads, learning rate, batch | **not in our extraction** | see the released code |

```python
def forward(images, text):                     # [B, 6, 3, 300, 300]
    z = sentence_encoder(text)
    f = effnet_film(images.flatten(0, 1), z)    # [6B, 81, 512]
    t = token_learner(f).view(B, 48, 512) + pos
    h = transformer(t, causal_mask)
    return head(h[:, -11:]).view(B, 11, 256)    # which tokens are read out: check the code

loss = cross_entropy(logits.flatten(0, 1), bin(a).flatten())
```

**Tests for the future code**
1. With FiLM at its initial values, the image network's output is the same for all sentences.
2. unbin(bin(x)) deviates by at most half a bin.
3. With tokens cached, the output is identical to a full calculation.
4. Two-mode toy: cross-entropy reproduces both modes, MSE lands in between.
5. Correlated 2 × 2 toy: measure the share of impossible combinations, about 50% for independent heads and about 0 for an autoregressive one.

**Start small.** Push-T with 2 × 256 outputs in place of diffusion. Compare it with the film's numbers for the two modes.

## Check yourself
1. Why does TokenLearner hurt less than halving the image resolution would?
2. When would autoregressive actions clearly be better, in spite of Table 13?
3. You have a budget for 10,000 demonstrations. How do you distribute them over tasks, objects and kitchens?
