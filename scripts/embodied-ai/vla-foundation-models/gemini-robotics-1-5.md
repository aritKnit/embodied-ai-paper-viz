# Gemini Robotics 1.5: think first, then move, in any body

**Paper:** Gemini Robotics Team (Google DeepMind), 2025, [arXiv:2510.03342](https://arxiv.org/abs/2510.03342)
**The question:** can a robot model reason in words between its movements, and use a skill that only another robot has practised?
**By the end you can:** formulate acting with a chain of thought as a policy, build an orchestrator with success detection, and break an agent's failures down by cause.
**Assumed:** Gemini Robotics, Open X-Embodiment, SayCan in outline. **Built here:** thinking policies, motion transfer as a claim, agent error budgets. Watch [Gemini Robotics](gemini-robotics.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Sort the laundry

> "Sort the laundry by colour." A person hears this and does a lot in their head. White goes on the left. This is a sock, it's red. So it goes to the right. Take hold of it at the edge. Oh, it's slipped, again.
>
> A model like the previous one has to put all of that into a single step. From image and sentence straight to motor commands. It must have understood, implicitly, that red isn't white.
>
> For short tasks, that's fine. For long ones, it gets lost. It doesn't know where it is. It can't tell you, either.
>
> In language models, one simple trick has helped a great deal. Let it write down its thoughts before it answers. So why not for movements?

**On screen:** a pile of laundry. A thought bubble with four short sentences appears next to the robot, one after the other, each with a little movement.

**Source:** Secs. 1, 2.1.

## 2. A sentence between two movements

> The idea is called embodied thinking. The model doesn't only output actions. Now and then, it first outputs a sentence. "Move the gripper to the left, above the red sock." And then the actions that go with it.
>
> Why does that help? It splits a difficult step into two easy ones. The first: what should happen in the next second? That's a language question, and the large model is good at language. The second: how do I carry out this one little sentence? For that, there's masses of data.
>
> Formally, it's a hidden variable. You don't go from the image to the action directly, but via a thought. And unlike the style variable in ACT, you can read this one. If the robot does something strange, you look at what it was thinking.
>
> The price is time. Every word costs a calculation step. So the thoughts are short, and they don't come before each movement.

**On screen:** an arrow o → a, which gets a stopover: o → "sentence" → a. The stopover is legible.

```math
\pi(a,z\mid o,\ell)=\underbrace{\pi(z\mid o,\ell)}_{\text{thought}}\ \underbrace{\pi(a\mid o,\ell,z)}_{\text{movement}}
```

**Source:** Secs. 2.1, 3.3, Fig. 7. The factorisation is ours; the report describes it in words.

## 3. Does thinking pay off?

> They switch the thinking on and off, in the same model. For all three robots, the progress on tasks with several steps rises. Most clearly for ALOHA.
>
> And something appears that nobody trained for. A bottle slips out of the gripper. The next thought is: pick up the bottle. The model has noticed that it went wrong. Because it had to write down what the situation is.
>
> I find that instructive. Whoever has to describe the situation has to look at it. A policy without thoughts can overlook that its hand is empty. One that has to write a sentence about it, not so easily.
>
> But careful with the interpretation. The sentence isn't a window into the network. It's a second output. It can sound right while the action does something else.

**On screen:** the progress with and without thinking, three pairs of bars, read off from Fig. 6. Then the bottle: slips, new sentence, new grasp.

**Source:** Sec. 3.3, Figs. 6 and 7. The assignment of the bars must be checked in the figure. The last remark is ours.

## 4. One model, three bodies

> The second claim is about bodies. ALOHA with its two small arms. Two large Franka arms. And Apollo, a humanoid. All three are controlled by the same model with the same weights. Without extra training for each of them.
>
> And beyond that: a task that was only ever demonstrated on ALOHA is carried out by the Franka arms. Without a single demonstration there.
>
> Remember Open X-Embodiment. There, the coordinate systems weren't aligned, and transfer happened, but in a rather uncontrolled way. Here, there's supposed to be a mechanism behind it. They call it motion transfer. It's meant to bring the movements of different robots into a common understanding.
>
> How exactly? The report says: a new architecture and a new training recipe. That's all. So we can say what it achieves. How, we can't.

**On screen:** three robots around a shared core. A movement is demonstrated on ALOHA, and appears on Franka. The core is a closed box: "motion transfer: not described".

**Source:** Secs. 1, 2.1, 3.2.

## 5. How would you prove it?

> If you can't open the box, you have to be all the more careful with the experiments. What would you compare?
>
> First: train only on data of one robot. Then test the task that it doesn't know. The result: poor, as expected.
>
> Second: data from all robots, but the ordinary recipe. If that already helps, then it's the data. Third: data from all, plus motion transfer. The difference between the second and the third is the contribution of the mechanism.
>
> That's precisely what they do. And it's the reason that you can take the claim seriously, although the mechanism is missing. It helps the most where a robot has a medium amount of data of its own. With the humanoid, the effect is smaller. The authors suspect that there isn't enough data for it.
>
> Remember the scheme. Alone, together, together plus trick. With only two of these, you can't tell what was responsible.

**On screen:** three columns: "one robot", "all robots", "all + MT". The two differences are marked: "data" and "mechanism".

**Source:** Secs. 3.1, 3.2, Figs. 4 and 5 (values only in the figures).

## 6. Two models, one agent

> For really long tasks, one more layer comes on top. "Pack my suitcase for London." For that, you need to know the weather in London. That's a matter for a search engine.
>
> So there are two models. The orchestrator: a reasoning model that plans, may search the web, and watches whether a step has worked. And the acting model: it gets one short instruction at a time, and carries it out.
>
> You know this arrangement from SayCan. What's different? In SayCan, the planner was blind. It chose a next step, and assumed that it would work. Here, it watches. Has the step succeeded? If not, again, or differently.
>
> So it's a closed loop on the level of whole tasks. And just as in control engineering, the sensor is what everything depends on. Here, the sensor is a question to a model: is it done?

**On screen:** two loops, one inside the other: the inner one at 50 Hz (acting model), the outer one in seconds (orchestrator). On the return path of the outer one, the question "done?".

**Source:** Sec. 5, Fig. 17.

## 7. Where do agents fail?

> Then there's a table that I'd like to see in every agent paper. They count what caused the failures.
>
> With an ordinary language model as orchestrator: in twenty-five and a half percent of the runs, the plan was wrong. In six, it misjudged whether a step was done. In thirteen, the movement went wrong. Altogether, forty-four and a half percent failures.
>
> With the specialised one: nine, four, and nine. Twenty-two altogether. Half as many.
>
> Look at which number changed most. Planning. From twenty-five to nine. And the acting model was the same in both cases. Yet even the failures in movement dropped. A better plan gives instructions that are easier to carry out.
>
> If you build such a system: count by cause. Otherwise, you'll be improving the gripper, while the plan was wrong.

**On screen:** two stacked bars: 25.5 + 6 + 13 = 44.5 and 9 + 4 + 9 = 22, in three colours.

**Source:** Table 1 (Gemini 2.5 Flash against GR-ER 1.5, eight long tasks).

## 8. Ninety percent in simulation

> A side remark in the report that says a lot about everyday life. During development, more than ninety percent of all test runs took place in simulation.
>
> Why? A test run on the real robot costs minutes and a person. If you want to compare twenty variants on two hundred tasks, that's impossible.
>
> But can you trust the simulation? They don't check whether the numbers agree. They check whether the order agrees. If variant A is better than B in simulation, is it better in reality, too? That's a much weaker requirement. And it's enough, if you only want to choose.
>
> We had the opposite with the Rubik's cube: there, the simulation gave a wrong picture of the differences. So check the ranking, for your own system, again and again.

**On screen:** two scales, simulation and reality, with five variants. The values differ, the lines between them don't cross.

**Source:** Sec. 2.3, App. B.1, Fig. 21. The comparison to the cube is ours.

## 9. What remains open

> Being nimble hasn't got any better, compared to the last version. The authors say so themselves. What's new is on the side of thinking, and of transfer.
>
> And the success detection has a problem with time. It has to be quick, because the robot is waiting. But the reliable answer takes long thinking. That's a trade-off that you have to make explicitly.
>
> I'd keep two things. A thought between image and movement makes long tasks manageable, and errors visible. And: an agent is a control loop. It's only as good as its answer to the question: is it done?

**On screen:** the double loop once more. The word "done?" is highlighted. Below it, a slider: "fast" to "reliable".

**Source:** Secs. 4.2, 7.

## Maths sheet

**M1. Thinking policy.** π(a|o, ℓ) = Σ_z π(z|o, ℓ)π(a|o, ℓ, z). In practice, one sample z instead of the sum.

**M2. Training.** With labelled thoughts, the loss is separable: −log π(z|o, ℓ) − log π(a|o, ℓ, z). If the second part is a flow, it's replaced by the flow loss.

**M3. Success of an agent with repetition.** p = success per attempt, d = probability of recognising a failure, f = probability of a false "not done". With unlimited attempts and f = 0: P = p/(1 − (1 − p)d). For p = 0.7 and d = 0.9: 0.7/(1 − 0.27) = 0.959. For d = 0: 0.7.

**M4. Chain.** For n steps: P^n. With n = 8: 0.7⁸ = 0.058, and 0.959⁸ = 0.715.

**M5. Rank agreement.** Spearman's ρ between simulation and reality over the variants. That's the number that counts for choosing.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Robots | ALOHA 2, two Franka arms, Apollo | Sec. 1 |
| Tests | 230 tasks, measured as progress between 0 and 1 | Sec. 3 |
| Orchestrator | GR-ER 1.5, with tools such as web search | Sec. 5 |
| Failure causes | plan, recognition, movement: 9, 4, 9% | Table 1 |
| Development | > 90% of the runs in MuJoCo | Sec. 2.3 |
| Size, loss, motion transfer, length of the thoughts | **not disclosed** | n/a |

```python
def agent(task):
    history = []
    while True:
        step = orchestrator.plan(task, camera(), history)     # may call tools
        if step == "finished": return
        for attempt in range(3):
            t0 = time()
            while time() - t0 < step.timeout:
                z = vla.think(camera(), step.text)            # only when the situation changes
                execute(vla.act(camera(), step.text, z))
                if orchestrator.done(step, camera()): break
            history.append((step, attempt, orchestrator.done(step, camera())))
            if history[-1][2]: break
```

**Tests for the future code**
1. Simulate M3 with random numbers: 0.959 for p = 0.7, d = 0.9.
2. Add a false alarm rate f = 0.1. When does the loop get worse than without checking?
3. Every failed run gets exactly one cause. The sums match the total.
4. Switching off the thoughts doesn't change the interface.

**Start small.** SayCan's loop with a small vision-language model as the judge, in a simulated kitchen with a 70% gripper. Plot the success over d.

## Check yourself
1. Improve either p from 0.7 to 0.8, or d from 0.9 to 0.95. Which one helps more over eight steps?
2. How would you check whether the thought really influences the movement?
3. Which experiment is missing, if somebody only shows you "one robot" and "all robots + trick"?
