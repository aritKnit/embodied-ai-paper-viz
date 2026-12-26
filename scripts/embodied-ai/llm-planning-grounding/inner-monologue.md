# Inner Monologue: tell the planner what just happened

**Paper:** Huang et al. (Google), CoRL 2022, [arXiv:2207.05608](https://arxiv.org/abs/2207.05608)
**The question:** what happens if the robot's sensors are allowed to talk to the language model?
**By the end you can:** turn feedback into text, calculate what a success detector is worth, and see planning as a closed loop.
**Assumed:** SayCan, feedback control. **Built here:** language as a feedback channel, three kinds of feedback, retry maths. Watch [SayCan](saycan.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The robot that doesn't notice

> SayCan is supposed to bring a cola can. Step one: find the can. Step two: pick it up. The gripper closes, slips off, and the can falls over. Step three: bring it to the person. The robot drives off. It arrives, holds out an empty gripper, and opens it.
>
> It isn't stupid. It just hasn't noticed. In its text, it says: "two, pick up the can". And after that, comes three.
>
> In control engineering, that's called open loop. You compute what's to be done, and then you do it, without looking. That works as long as nothing goes wrong. And with robots, something always does.
>
> You know the solution, it's a hundred years old. Feedback. Measure, compare, correct. The only question is: how do you feed a measurement into a language model?

**On screen:** the drive with the empty gripper. Then two block diagrams: a chain without a return path; a loop with one.

**Source:** Sec. 1. The example matches the paper's failure cases.

## 2. The channel is language

> With an ordinary controller, the feedback is a number. The difference between target and actual. But a language model doesn't compute with numbers. It reads.
>
> So write it down. After each step, a sentence is attached to the text. "Robot action: pick up the cola can. Success: no." And then let the model continue writing.
>
> What does it write? Probably: "Robot action: pick up the cola can." Again. Not because someone programmed it: if failed, repeat. But because, in all the texts that it's read, people do it like that. If something fails, you try again.
>
> That's the whole idea of the paper. No new training, no new module. The world gets a voice, and joins in the conversation that the model is having with itself. Hence the name: inner monologue.

**On screen:** the dialogue grows line by line, with three colours: person, robot, scene. The line "Success: no" appears in red, and the next one is the repetition.

**Source:** Secs. 3.1–3.3, Fig. 2.

## 3. Three voices

> They distinguish three kinds of feedback.
>
> The first: did it work? Yes or no. That comes from a small detector that compares the images before and after. It's sparse, but always relevant.
>
> The second: what can be seen? "Scene: there's a cola can, an apple, and a sponge." That's reported after every step, without being asked. So the model notices if something new appears, or if something's missing.
>
> The third: an answer to a question. The model itself asks: "is the drawer open?" And somebody answers. A person, or an image model. That's a new quality. The planner decides what it wants to know. In the language of robotics: active perception.
>
> The first two are like sensors that always run. The third is like a sensor that you point at something.

**On screen:** three microphones: "success", "scene", "question". The third has a little arm that turns towards the drawer.

**Source:** Sec. 3.3. Active questions were only answered by people in the paper.

## 4. What is a "no" worth?

> Let's calculate that. A skill succeeds in seventy percent of cases. Five skills in a row. Without feedback: zero point seven to the power of five. Seventeen percent.
>
> Now a detector that notices a failure in ninety percent of cases. Then you try again. How high is the success for one step now? Either it works immediately: seventy percent. Or it doesn't, thirty, and it's noticed, ninety percent of that, and you start from the beginning.
>
> That's a geometric series. Zero point seven divided by one minus zero point two seven. Ninety-six percent. To the power of five: eighty-one.
>
> From seventeen to eighty-one, without the hand getting any better. The same gripper, the same mistakes. Only that somebody's looking. I don't know of any cheaper improvement in robotics.

**On screen:** the tree: success 0.7, failure noticed 0.27 (arrow back), failure overlooked 0.03. Then the two chains over five steps: 0.17 and 0.81.

```math
P=\frac{p}{1-(1-p)\,d}=\frac{0.7}{1-0.3\cdot0.9}\approx0.959,\qquad 0.7^5\approx0.17,\quad 0.959^5\approx0.81
```

**Source:** the calculation is ours. It assumes that a failed attempt changes nothing and that you may repeat as often as you like.

## 5. The detector lies, too

> That was the ideal case. A real detector makes two kinds of mistakes. It overlooks failures: then the robot carries on, with an empty hand. And it reports failures that weren't any. Then the robot repeats something that's already done. It wants to pick up the can that it's already holding.
>
> The first one's the more dangerous. The second only costs time, mostly.
>
> And now you see why the second voice matters. If the scene description says "the can is no longer on the table", then the model can recognise that the detector was wrong. Several weak sensors that contradict each other are better than one. You know that as sensor fusion. Here, it's done by a language model, with common sense instead of a covariance matrix.
>
> The experiment shows it. Stacking blocks, on a real table, with artificial disturbances. Only the scene: forty percent. Only the success: forty. Both: a hundred.

**On screen:** the four cases as a table: correct, overlooked, false alarm. Then the bars 20, 40, 40, 100.

**Source:** Sec. 5, Table 2 (ten attempts per task; the first bar is the version that only sees the scene at the beginning).

## 6. The policy with a memory

> What has changed in the policy? With SayCan, the decision depended on the instruction and its own list of steps. Now, it depends on the whole history, including the observations.
>
> In the foundations, we said: if you can't see the state, you need the history. A partially observable problem. Here, the history is a text. The language model reads it, and forms its idea of the situation from it. Like the LSTM of the robot hand, only legible.
>
> The policy isn't trained. It's a distribution over skills, given the text. And it has a strange property: you can change it by writing something in. "Please don't use the apple." That's an additional input at run time. Nobody has planned a slot for it.
>
> The price: the text gets longer and longer. And whatever is in there is believed.

**On screen:** the LSTM with its opaque state h next to the text as state. Both have the same position in the diagram. Then a person writes a sentence into it.

```math
\pi(\ell_t\mid i,\,\ell_{1:t-1})\ \longrightarrow\ \pi(\ell_t\mid i,\,\ell_1,f_1,\dots,\ell_{t-1},f_{t-1}),\qquad f=\text{feedback as text}
```

**Source:** Sec. 3.1; the comparison with recurrent policies is ours.

## 7. When somebody interferes

> The hardest test: a person interferes on purpose. They take the can out of the gripper. They close the drawer again. In the kitchen with the mobile robot, a hundred and twenty attempts.
>
> SayCan without feedback, with disturbances: for grasping, twelve percent. For driving and for the drawers: zero. Of course. It doesn't notice anything.
>
> With the success message and the scene: a third for grasping, three quarters for driving, almost half for the drawers.
>
> Without any disturbances, it also gets better, from fifty to seventy-five for grasping. So even without a mischievous person, enough goes wrong by itself.
>
> But look at the limit. With the drawers, half still goes wrong. If the hand really can't manage it, then the best commentary doesn't help.

**On screen:** the pairs of bars with and without disturbance, for three task families. A hand comes from the side and takes away the can.

**Source:** Table 3.

## 8. Things that nobody ordered

> And then a list of things that simply appeared. You can change your mind in the middle: "no, stop, bring me the apple instead". It drops the old goal. You can say: "back to the previous task". It remembers.
>
> If a block's too heavy to be lifted, it suggests another one by itself. You can speak Chinese to it, although all the examples are in English. And you can ask it afterwards: which blocks are in the bowl? It answers from its history.
>
> Nobody trained that. It's all in the language model already. The closed loop only gives it the opportunity to show itself.
>
> Be careful with the word "emergent", though. These are individual examples, not a measurement. They show that it can happen. Not how often.

**On screen:** four little dialogues, one after the other. In the corner: "examples, not a statistic".

**Source:** Sec. 4.4, Figs. 5 and 9.

## 9. What remains

> In the kitchen, the scene description partly came from people. So the paper shows what would be possible with a good eye. Not that the eye's there. That's a limitation the authors state.
>
> Today, that gap's nearly closed. The language models can see for themselves. In Gemini one point five, a model asks itself after each step: is it done? The structure is exactly this one.
>
> So take away two things. A formula: success, divided by one minus the noticed failures. And a sentence: the cheapest improvement for a robot is that it notices when it's gone wrong.

**On screen:** the formula and the loop, next to each other. Then the same loop with the modern names.

**Source:** Secs. 4.3, 5; see [Gemini Robotics 1.5](../vla-foundation-models/gemini-robotics-1-5.md).

## Maths sheet

**M1. Unlimited repetition.** P = p + (1 − p)d·P ⇒ P = p/(1 − (1 − p)d).

**M2. At most n attempts.** P_n = p·(1 − q^n)/(1 − q), q = (1 − p)d. For n = 3: 0.940.

**M3. False alarms.** With probability f, a success is reported as a failure. If repeating is harmless: P is unchanged, but the expected number of attempts is 1/(1 − pf − (1 − p)d). For f = 0.1: 1/(1 − 0.07 − 0.27) = 1.52.

**M4. When repetition isn't independent.** If a failure happens for a fixed reason (too heavy), then P → p. Repetition only helps against chance.

**M5. POMDP.** The text is a (lossy) history. Sufficient only if the feedback mentions what matters.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Table, simulated and real | InstructGPT 1.3B | Sec. 4 |
| Kitchen | PaLM 540B with SayCan's skills | Sec. 4.3 |
| Success | fine-tuned CLIP classifier (kitchen), rules (table) | Secs. 4.2, 4.3 |
| Scene | MDETR (table), people (kitchen); ViLD: precision 85.7%, recall 72.0% | Secs. 4.2, 4.3, Table 5 |
| Step limit | 15 (simulated table) | Sec. 4.1 |
| Noise in tests | 4 mm, cut off at 2σ (real table) | Sec. 4.2 |

```python
log = PROMPT + f"Human: {instruction}\n"
for t in range(15):
    log += f"Scene: {', '.join(detector(camera()))}\n"
    line = lm.complete(log + "Robot: ", stop="\n")
    if line.startswith("ask:"):  log += f"Robot: {line}\nHuman: {vqa(camera(), line)}\n"; continue
    if line == "done": break
    before = camera(); skills[match(line)].run()
    log += f"Robot: {line}\nSuccess: {'yes' if success(before, camera(), line) else 'no'}\n"
```

The exact wording of the tags differs from domain to domain in the paper's prompts.

**Tests for the future code**
1. Simulate M1, M2 and M3: 0.959, 0.940, 1.52 attempts.
2. Switch the detector off: the result is that of the open loop.
3. A task with a permanent obstacle: does the planner give up, or does it repeat forever? Set a limit.
4. A contradiction between success and scene: which one does the model believe?
5. Shorten the history to the last three steps. What does it forget?

**Start small.** The grid world from SayCan with 70% reliable skills and a text log. Plot the success over d.

## Check yourself
1. Improve p from 0.7 to 0.8, or d from 0.9 to 1.0. Which is better, over five steps?
2. When does a false alarm cause real damage?
3. Why does the planner need the scene description, if the success detector is perfect?
