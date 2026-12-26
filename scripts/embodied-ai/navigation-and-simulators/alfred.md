# ALFRED: "put a clean, sliced apple in the fridge"

**Paper:** Shridhar et al., CVPR 2020, [arXiv:1912.01734](https://arxiv.org/abs/1912.01734)
**The question:** how far do we get if language, seeing, walking and handling have to work in one go, fifty steps long?
**By the end you can:** calculate why long tasks collapse, build an imitation policy with a mask output and progress monitors, and use ablations to expose shortcuts.
**Assumed:** seq2seq with attention, imitation. **Built here:** compounding sub-goals, interaction masks, progress monitoring. Watch [AI2-THOR](ai2-thor.md) and [VLN](vln-r2r.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A sentence with a tail

> "Put a clean, sliced apple in the fridge." Ten words. A child of six can do it.
>
> Now write down what's hidden in it. Find an apple. Where's a knife? Pick up the knife. Go to the apple. Slice it. Put the knife down again, because you've only got one hand. Take a slice. To the sink. Put it in, tap on, tap off, take it out again. To the fridge. Open it. Put it in. Close it.
>
> That's fifty actions. And each one depends on the one before. If you forget to put the knife down, then you can't take the apple, and everything that follows is meaningless.
>
> In the last video, one mistake cost you a few metres. Here, one mistake costs you the apple. And the paper that built this test has a result that you rarely see in print. The best model reached zero point four percent.

**On screen:** the sentence, and below it, the list unrolls, longer and longer, out of the picture. Then a counter of success: 0.4%.

**Source:** Sec. 1 (50 steps on average), Table 3 (test, unknown rooms: 0.4%). The list is our rendering of such a task.

## 2. Seven kinds of housework

> The collection's called ALFRED. Twenty-five thousand descriptions for eight thousand demonstrations, in the hundred and twenty rooms of AI2-THOR.
>
> There are seven kinds of task. Pick something up and put it somewhere. Stack. Two of the same. Look at something under the lamp. And three with a detour: wash it, heat it, cool it.
>
> Each demonstration comes with two kinds of language. The goal, in one sentence. And the steps, sentence by sentence: "turn left and go to the counter; pick up the knife next to the sink". So you can test whether an agent only needs the goal, or whether it has to be taken by the hand.
>
> Who demonstrated it? Not a person. A planner that knows everything: every position, every state. It computes the sequence, and people write the sentences to go with it afterwards. That's the privileged information from the A I two THOR video, used in the permitted place.

**On screen:** seven little pictures. Then one demonstration as a film strip, with the goal sentence above it, and the step sentences beneath the sections.

**Source:** Sec. 3, Fig. 2 (25,743 directives, 8,055 demonstrations; at least three annotators each).

## 3. Not only which, but where

> In navigation, a button was enough. Here, "pick up" raises a question: pick up what?
>
> You could say: "pick up apple number three". But then you'd be giving the agent a list of the objects. That'd be the forbidden kind of knowledge again. A real robot doesn't get a list. It gets a picture.
>
> So the agent has to point. It paints a mask over the picture: these pixels. The simulator looks at which object fits best under it, and carries out the action on that one. If the mask lies next to it, on the table, nothing happens.
>
> So the action has two parts. A word out of thirteen, and a picture with three hundred by three hundred yes-or-no decisions. A policy with two outputs. That's a clean compromise. The fingers are still a trick. But the pointing's real.

**On screen:** the agent's view with an apple. A glowing area is painted over it, and slips a bit onto the table. An overlap bar decides. Below, thirteen buttons.

```math
a_t=(\underbrace{\text{type}}_{13},\ \underbrace{m_t\in\{0,1\}^{300\times300}}_{\text{only for 7 of them}}),\qquad \text{object}=\arg\max_i\ \text{IoU}(m_t,M_i)
```

**Source:** Sec. 4.1 (5 movements, 7 interactions, stop; choice by overlap: footnote 1).

## 4. The model

> The model's a relative of the one from the last video. One network reads the text, in both directions. A second one acts, step by step. Before every step, attention searches the text for the passage that matters now.
>
> In: the picture, as features of a finished network, the passage of text, and its own last action. Out: the action word, and via a small network that enlarges again, the mask.
>
> The training is imitation. Cross-entropy for the word, and for each pixel of the mask, a yes-or-no loss. Teacher forcing. The agent's led along the demonstration.
>
> But we'd just learned that you should let the student walk! The authors know that. It's just that here, it's difficult. After a wrong action, there's a sliced tomato lying around, or a cup in the wrong cupboard. Then the planner would have to find a completely new way from every such mess. In a graph of rooms, that's free. In a kitchen, it isn't.

**On screen:** the block diagram with two exits: thirteen bars and a mask. Then a kitchen in chaos, and a planner that scratches its head.

```math
h_t=\text{LSTM}([v_t;\hat x_t;a_{t-1}],h_{t-1}),\quad a_t=\arg\max(W_a[h_t;u_t]),\quad m_t=\sigma(\text{deconv}[h_t;u_t])
```

**Source:** Sec. 4.1–4.2, Eqs. 1–3; on student forcing: Sec. 4.2.

## 5. How far am I?

> With fifty steps, there's another problem. The agent forgets where it is. It heats the egg. Then it heats the egg. And then it heats the egg. The picture in front of the microwave always looks the same, after all.
>
> So they give it two additional questions. At every moment, it's supposed to say: what fraction of the time has passed? And: how many of the sub-goals have been completed?
>
> Nobody needs the answers. They aren't used for acting. But in order to be able to answer, the memory has to contain something like progress. The loss forces the L S T M to keep a kind of clock.
>
> That's called an auxiliary task. We had it in the world models: whoever has to predict something learns to notice it. It doubles the success in known rooms, from two to four percent. Doubled. And still four.

**On screen:** the loop with the egg: microwave, egg, microwave, egg. Then a progress bar appears in the agent's memory, and the loop breaks open.

```math
p_t=\sigma(W_p[h_t;u_t])\to\frac tT,\qquad c_t=\sigma(W_c[h_t;u_t])\to\frac{c^*_t}{C},\qquad \mathcal L=\mathcal L_{a}+\mathcal L_{m}+0.1\,(\mathcal L_p+\mathcal L_c)
```

**Source:** Sec. 4.2, Eqs. 4–5, App. B (weight 0.1), Table 3 (known rooms, test: 2.1 → 4.0).

## 6. Why it collapses

> Zero point four percent. Is the model hopeless? Let's do the sums.
>
> They also measure the sub-goals separately. Put the agent in the right place, with a correct past, and let it do only the next piece. In unknown rooms, it manages forty-six percent on average. Not bad.
>
> But a task has seven and a half such pieces on average. So zero point four six, to the power of seven and a half. That's zero point three percent.
>
> That's practically the measured value. There's no mystery. It's nothing but the chain. In known rooms, it's sixty-eight percent per piece, so five and a half for the whole. Measured: four.
>
> Turn it round, too. How good would each piece have to be, for the whole to succeed half the time? The seven-and-a-halfth root of a half: ninety-one percent. For ninety percent overall: ninety-eight point six. That's the real message of the paper. For long tasks, you don't need a slightly better model. You need pieces that practically never fail. Or a way of noticing when they do.

**On screen:** seven dominoes, each stands with 46%. The product shrinks to 0.3%. Then the slider for each piece is moved up: at 91%, the whole is at 50.

```math
0.46^{7.5}\approx0.003,\qquad 0.68^{7.5}\approx0.055,\qquad 0.5^{1/7.5}\approx0.912,\qquad 0.9^{1/7.5}\approx0.986
```

**Source:** Sec. 5.2 (7.5 sub-goals), Table 4 (averages 46 and 68, weighted by path length, validation), Table 3. The product is our estimate and assumes independence.

## 7. Take something away

> Now a test that you should copy for your own work. Take away the agent's language. It doesn't know the task any more. Result: zero point two percent. Take away its eyes: also zero point two.
>
> And the whole model? Zero point four. With more than fifteen hundred attempts, that's six successes against three. That's nearly noise.
>
> There's a second score, that's more sensitive. It counts how many of the conditions have been fulfilled. The apple's sliced: one point. It's in the fridge: another one. There, the whole model gets seven percent. And the blind one gets six point six.
>
> So: in unknown rooms, the agent isn't seeing anything useful. It's learned what you usually do. Walk forward, pick something up. The authors print this openly. It's worth more than any victory. If your blind agent's nearly as good as your seeing one, then you haven't got a seeing one.

**On screen:** three agents: complete, blindfolded, with cotton wool in its ears. The bars are nearly the same height: 7.0, 6.6, 6.6. A magnifying glass over the difference.

**Source:** Table 3 (unknown rooms, test: tasks 0.4 / 0.2 / 0.2; conditions 7.0 / 6.6 / 6.6; 1,529 instructions). The numbers of successes are our conversion.

## 8. And people?

> Is the task perhaps impossible? They let people do it, with the same view and the same buttons. A hundred tasks. Ninety-one percent.
>
> So that's the distance: ninety-one to zero point four. When it appeared, this was one of the widest gaps in the field.
>
> How was it closed, over the following years? Not with a larger L S T M. With structure. One part that turns the sentence into a list of sub-goals. One that builds a map, so that the agent knows where the fridge was. One that recognises objects. And one that tries again, if something doesn't work.
>
> Sound familiar? That's the LLM planning cluster. SayCan for the list, Inner Monologue for the trying again. The chain with zero point four six turned out to be the best argument for feedback. From our calculation there: if you notice failures in ninety percent of cases and repeat, then a zero point four six turns into a zero point nine.

**On screen:** the two bars, 91 and 0.4. Then the monolith breaks into four building blocks: list, map, eye, repeat. The dominoes from section 6 now get up again by themselves.

```math
\frac{0.46}{1-0.54\cdot0.9}\approx0.895,\qquad 0.895^{7.5}\approx0.43
```

**Source:** Sec. 6.4 (human), Sec. 7 (suggestions: maps, segmentation, state). The overview of later work and the calculation are ours; see [Inner Monologue](../llm-planning-grounding/inner-monologue.md).

## 9. The end of the cluster

> Five videos, one path. AI2-THOR built a house that reacts. Habitat made glances so fast that you can ask new questions. D D P P O walked for eighty years, and solved a task without solving the problem. R two R brought in language. And ALFRED put everything together, and showed how far away we were.
>
> The best benchmarks aren't the ones on which you win. It's those that tell you precisely what you're losing by. Here, the answer was a power with an exponent of seven and a half.
>
> When you next see a robot that does one thing with eighty percent, ask how many things the task consists of. And then take your calculator.

**On screen:** the five stations as rooms in one house. The camera flies through, and stops in front of the fridge. The apple's inside.

**Source:** synthesis ours.

## Maths sheet

**M1. Chain.** P = Π p_i. For equal p: p^n. Needed: p = P^{1/n}.

**M2. Mask loss.** Binary cross-entropy per pixel; weight the rare positive pixels, or use Dice.

**M3. Path-weighted score.** p_s = s · L*/max(L*, L̂) (Eq. 6): the SPL idea, with actions instead of metres.

**M4. Conditions.** On average 2.55 per task. Conditions fulfilled = Σ fulfilled / Σ all.

**M5. Random search.** The paper puts the size of the action tree at about 10⁵³: exploration without demonstrations is ruled out.

**M6. Statistics.** 6 against 3 successes out of 1,529: standard error of each about 0.1–0.16 points. No reliable difference.

**M7. Policy.** Categorical over 13 types, times Bernoulli per pixel: log π(a) = log p(type) + Σ_px log p(m_px). Exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Eye | ResNet-18, frozen, 512 × 7 × 7 → 64 × 7 × 7 → 2,500 | Sec. 4, App. B |
| Image | 300 × 300, reduced to 224 × 224 | App. B |
| Text | bidirectional LSTM, 100, learned from scratch | App. B |
| Acting | LSTM 512, dropout 0.3 | App. B |
| Training | Adam 1e-4; auxiliary losses × 0.1 | App. B |
| End | 1,000 steps or more than 10 failed actions | Sec. 5 |
| Splits | 21,023 / 820 / 821 / 1,533 / 1,529 | Table 2 |
| Batch, epochs | **not in our extraction** | n/a |

```python
for t in range(T):
    x_hat = attend(lang, h @ W_x)
    u = cat(vis(img[t]), x_hat, emb(a_star[t-1]))
    h, c = cell(u, (h, c));  z = cat(h, u)
    loss += ce(head_a(z), a_star[t])
    if needs_mask(a_star[t]): loss += bce(deconv(z), mask_star[t])
    loss += 0.1 * (mse(sigmoid(head_p(z)), (t+1)/T) + mse(sigmoid(head_c(z)), done[t]/C))
```

**Tests for the future code**
1. Play the expert's actions back: 100% of the tasks succeed. (If not, the simulator's version or the seed is wrong.)
2. The progress output rises over an episode, on average monotonically.
3. A mask on the wrong object: the action fails or hits the wrong thing, but never the "intended" one.
4. Always run three ablations: without image, without text, both random.
5. Predict the overall success from the sub-goals (M1), and compare it with the measured one.

**Start small.** A grid kitchen with an apple, a knife, a sink and a fridge. A scripted expert, 1,000 demonstrations, a small LSTM. Measure success over the number of sub-goals, and put the curve pⁿ on top.

## Check yourself
1. When is the product rule too pessimistic, and when too optimistic?
2. Why don't the progress monitors have to be accurate in order to help?
3. You have the choice: 0.46 → 0.6 per piece, or a failure detector with 80%. Which one do you take?
