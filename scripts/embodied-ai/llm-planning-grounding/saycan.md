# SayCan: what would help, times what would work

**Paper:** Ahn et al. (Google), CoRL 2022, [arXiv:2204.01691](https://arxiv.org/abs/2204.01691)
**The question:** a language model knows how to clean up a spill, but not that there's no sponge in reach. How do you tell it?
**By the end you can:** combine a language model with value functions, score instead of generate, and locate the errors of such a system.
**Assumed:** language models as distributions, Q-functions. **Built here:** affordances as values, scoring over skills, grounded planning. The [policy maths](../../foundations/policy-math.md) script has the value function.

Lines starting with `>` are narration, spoken word for word.

## 1. "I spilled my drink, can you help?"

> Ask a language model in twenty twenty-two. It answers: you could use a vacuum cleaner. Another one says: do you want me to find you a cleaner? A third one: I'm sorry, I didn't mean to spill it.
>
> None of that's wrong. As text. But there's a robot standing here, with an arm and a gripper. It has no vacuum cleaner. It can pick up a sponge, drive to a table, put things down.
>
> The language model has read a million household tips. But it's never been in this kitchen. It doesn't know what body it has, and it doesn't know what's lying around.
>
> The robot, on the other hand, knows exactly what it can do. But it doesn't understand the sentence. So we've got two halves of an intelligence, and they don't speak the same language.

**On screen:** the spilled drink. Three speech bubbles with well-meant, useless answers. Next to them, the robot with its short list: "pick up sponge", "go to table", "put down".

**Source:** Sec. 1, Fig. 1.

## 2. Don't ask, let it choose

> The first idea: tell the language model to answer with something the robot can do. It'll comply, most of the time. And sometimes, it'll write "wipe up with a cloth", and there isn't a skill called that.
>
> The better idea: don't let it write at all. Let it grade.
>
> The robot has a fixed list of skills, each with a name. Five hundred and fifty-one of them. "Pick up the sponge." "Go to the table." "Pick up the apple." For each name, ask the model: how probable would this sentence be as the next one?
>
> A language model can do that. That's what it does all the time: assign a probability to every continuation. So you get five hundred and fifty-one numbers. The model can no longer say anything impossible. It can only distribute its votes among the possible.

**On screen:** a text field that's crossed out. Instead, a list of names, each with a bar. "Pick up the sponge" is high, "pick up the apple" low.

```math
p(\ell_\pi\mid i)=\prod_{k}p_{LM}(w_k\mid i,\text{history},w_{<k}),\qquad \ell_\pi=w_1w_2\dots
```

**Source:** Sec. 3 (551 skills, seven families, 17 objects: Sec. 4).

## 3. The value function knows the room

> So now the model says: "pick up the sponge", clearly. But the sponge is in the other room. The robot can only see a table with an apple. If it now executes "pick up the sponge", it grabs thin air.
>
> Who knows whether a skill is going to work here? We've had something for that, since the foundations. The value function.
>
> Imagine the skill "pick up the sponge" was trained with reinforcement learning. One point, if it succeeds. Zero, otherwise. No discounting. Then what's the value of a state? The expected number of points. So: the probability of success from here.
>
> That's a wonderful coincidence. What the training produces anyway, as a by-product, is exactly the answer to the question: could I do this, right now? In psychology, that's called an affordance. The room offers the robot something.

**On screen:** the camera image of the table. Above the objects, there are little bars: "pick up apple" 0.9, "pick up sponge" 0.1, because it isn't there.

```math
r\in\{0,1\}\ \text{only at the end},\ \gamma=1:\qquad V^{\pi}(s,\ell_\pi)=\mathbb E\Big[\sum_tr_t\Big]=P(\text{success}\mid s,\ell_\pi)=p(c_\pi\mid s,\ell_\pi)
```

**Source:** Sec. 2, Sec. 4.

## 4. Say times can

> Now multiply. How useful would the skill be, according to the language model? Times how likely is it to work, according to the value function?
>
> An example with four skills. The model says: pick up the sponge, forty-five percent. Put down the sponge, thirty. Look for the sponge, fifteen. Go to the table, ten. So picking it up is ahead.
>
> But the value function says: there isn't a sponge here. Ten percent. Putting it down: you aren't holding anything. Ten percent. Looking for it: ninety. Driving works too: eighty.
>
> The products: zero point zero four five. Zero point zero three. Zero point one three five. Zero point zero eight. So: look for the sponge. A sensible next step, and neither of the two would have come up with it alone. The language model wanted to grab straight away. The value function doesn't even know that anything's been spilled.

**On screen:** two columns of bars, "say" and "can". A third one, the product. The winner changes from "pick up" to "look for".

```math
\pi^*=\arg\max_\pi\ p(c_\pi\mid s,\ell_\pi)\;p(\ell_\pi\mid i):\qquad (0.045,\ 0.030,\ \mathbf{0.135},\ 0.080)
```

**Source:** Sec. 3. The four numbers are ours.

## 5. The loop

> Then execute that. And ask again. Only now, the text is longer. "One: find a sponge." The language model sees what's already been done. "Two:" and it grades again. In the meantime, the robot's in front of the sponge, and the value function says: picking up is possible now.
>
> This goes on until the model gives the highest grade to a special skill. It's called "done".
>
> What sort of policy is this? On top, there's a choice from a list. You could normalise the products, and you'd have a distribution over skills, with a log probability. But it isn't trained. It comes from a finished language model and finished values. Beneath it, there are the skills, each one a small policy of its own, learned by imitation or with reinforcement.
>
> And one important detail: the text says "I would do". It isn't checked. The model assumes that step one worked. Hold on to this thought. The next paper is about it.

**On screen:** the list grows: 1. find a sponge, 2. pick up the sponge, 3. go to the table, 4. done. On the right, the picture of the room changes with it.

```math
i_{n+1}=i_n\oplus\ell_{\pi_n},\qquad \text{until }\ell_\pi=\text{“done”}
```

**Source:** Algorithm 1, App. D.3 (dialogue prompt with 17 examples).

## 6. Values aren't probabilities yet

> A stumbling block for anyone who builds this. In theory, the value is a probability. In practice, it's the output of a network, with all its quirks. One skill never goes above zero point five, even if everything's perfect. Another is always above zero point eight.
>
> If you multiply that by the language model, the optimistic skill always wins. So calibrate. For grasping, they set: everything above zero point five counts as one, everything below zero point two as zero. In between, a line. For driving, the value is calculated from the distance. For putting something down, it's just one.
>
> That isn't elegant. It's the kind of thing that's in the appendix, and decides whether it works.
>
> And you know the reason from the video about C Q L. Values from different networks aren't on the same scale. Whoever multiplies them has to put them on one first.

**On screen:** two raw value bars with different ranges. Two rulers stretch them to 0–1. The table with the thresholds.

```math
p=\text{clip}\Big(\frac{Q-v_{min}}{v_{max}-v_{min}},0,1\Big),\quad v_{min}=0.2,\ v_{max}=0.5\ \text{(grasping)}
```

**Source:** App. D.2 (terminate: fixed at 0.1).

## 7. A hundred and one requests

> The test: a hundred and one instructions. From simple, "bring me an apple", to roundabout, "I've just done some sport, bring me something to recover". In a mock-up of the kitchen: eighty-four percent of the plans are sensible. Seventy-four percent are actually carried out to the end.
>
> Then the real office kitchen. The planning hardly suffers: eighty-one. The execution does: sixty. The language model doesn't mind the new room. The hands do.
>
> And without the value function? Only sixty-seven percent sensible plans. If you let the model write freely, and look for the most similar skill: seventy-four. So the value function saves half of the plans that would otherwise go wrong.
>
> And if you give the sentence directly to the learned hand, without a planner: zero. "I've just done some sport" isn't a movement.

**On screen:** the bars 84/74 and 81/60. Then planning without values 67, writing freely 74, with values 84.

**Source:** Table 2, Sec. 5.1. From 33% to 16% bad plans.

## 8. Who's to blame?

> They also sort the errors. Sixty-five percent are the language model's fault, thirty-five the value function's.
>
> With long tasks, the model often says "done" too early. With negations, it stumbles: "bring me something that isn't an apple". It reads apple, and brings an apple. The remedy there: let it write an explanation first, before it grades. "The person wants something other than an apple." After that, it works better.
>
> And a nice side effect of the construction. They exchange the language model for a better one, and the entire robot gets better. With an older one, seventy percent sensible plans. With the new one, eighty-four. No new demonstration, no new training for the hand.
>
> That was an important insight at the time. Progress with language models arrives at the robot free of charge.

**On screen:** the pie 65/35. Then the exchange of a building block: FLAN (70) → PaLM (84), while the robot below stays the same.

**Source:** Sec. 5.1, Table 3, Sec. 5.2, Table 4.

## 9. The limit

> SayCan can't do more than its list. If there's no skill called "wring out the sponge", then it won't be wrung out. And each skill had to be collected and trained at great expense.
>
> And it's blind to its own failure. If the sponge slips out of its hand, the text still says: two, pick up the sponge. Done. Then it drives to the table with an empty hand, and wipes.
>
> But the thought behind it has remained. There's a voice that says what would be good. And one that says what's possible. You need both. And if you multiply them, neither can overrule the other.

**On screen:** the empty gripper, which wipes earnestly across the table. Then the formula in words: "good × possible".

**Source:** Sec. 8; see [Inner Monologue](inner-monologue.md).

## Maths sheet

**M1. Derivation.** p(c_i | i, s, ℓ_π) ∝ p(c_π | s, ℓ_π)·p(ℓ_π | i): the skill helps, if it's the right one and succeeds. Assumes that a failed skill brings nothing, and that both factors are independent.

**M2. Scoring.** Σ_k log p(w_k | …). Longer names get smaller products. Compare names of similar length, or normalise.

**M3. V instead of Q.** For a skill with its own policy: V(s) = max_a Q(s, a), as in QT-Opt.

**M4. Chain.** P(everything) = Π P(step). At 0.95 for each of 6 steps: 0.74. At 0.9: 0.53.

**M5. Is it a policy?** π(ℓ | s, i) = p(ℓ|i)p(c|s, ℓ)/Σ(…): categorical, log π computable, not trained.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Skills | 551 in 7 families, 17 objects; tests with 15 objects, 5 places | Secs. 4, 5 |
| Language model | PaLM 540B; also FLAN 137B, open-source version with GPT-3 | Secs. 5, 6 |
| Prompt | dialogue, 17 examples; 4 are almost as good (82% against 88%) | Table 5 |
| Values | from MT-Opt-like training, policies from BC-Z | App. C |
| Calibration | grasping 0.2–0.5; driving from the distance; putting down 1; finishing 0.1 | App. D.2 |
| Reward | 1 or 0, judged by three people | Sec. 4 |

```python
def saycan(instruction, skills, max_steps=16):
    prompt = EXAMPLES + f"Human: {instruction}\nRobot: 1. "
    for n in range(1, max_steps):
        say = exp([lm.logprob(prompt, sk.name) for sk in skills])
        can = [sk.calibrate(sk.value(camera())) for sk in skills]
        sk = skills[argmax(array(say) * array(can))]
        prompt += f"{sk.name}.\n{n+1}. "
        if sk.name == "done": return
        sk.run()
```

The step limit is ours.

**Tests for the future code**
1. The example gives "look for".
2. If all values are 1, the result equals the pure language model.
3. A skill with a value of 0 is never chosen.
4. Learn V with rewards 0/1 and γ = 1 on a toy: V corresponds to the measured success rate.
5. Two names for the same skill, one of them longer: how far do the scores differ? That's M2.

**Start small.** A grid world with rooms, eight skills, a small open language model for scoring. Values from counting successes.

## Check yourself
1. What happens if a skill has a high value but the wrong effect?
2. Why does a γ below 1 disturb the interpretation as a probability?
3. How would you extend SayCan so that it asks when it isn't sure?
