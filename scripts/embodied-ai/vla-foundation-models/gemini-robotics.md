# Gemini Robotics: a brain in the cloud, a reflex on the robot

**Paper:** Gemini Robotics Team (Google DeepMind), 2025, [arXiv:2503.20020](https://arxiv.org/abs/2503.20020)
**The question:** if a model already understands space, how much of the robot problem is left?
**By the end you can:** separate embodied reasoning from acting, design a cloud–edge split with a latency budget, and read an industry report with the right questions.
**Assumed:** π0, control loops with delay. **Built here:** embodied reasoning benchmarks, code as a policy, split inference. Watch [π0](pi0.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Where would you grasp it?

> Show a language model a photo of a coffee mug, and ask: what is this? A mug. What is it for? For drinking. All correct.
>
> Now ask: show me the pixel at which you'd grasp it. And from which angle. Suddenly, it gets difficult. That's never written in a caption.
>
> But that's exactly the knowledge that a robot needs. Not words about the world, but places in it. The authors call it embodied reasoning. Pointing at things. Estimating boxes in three dimensions. Predicting a path. Recognising the same point from two cameras.
>
> The bet of this paper: first teach the big model that. Then the way to acting is short.

**On screen:** a mug with labels: "mug", "for drinking". Then the question "where?", and a point on the handle with an angle.

**Source:** Sec. 2.

## 2. Testing understanding without a robot

> How do you measure that? They build a test with four hundred questions about images. In which direction must the gripper move? Which of the marked paths would close the lid? Four options.
>
> The best models answer around half of them correctly. Guessing gives a quarter. So there's still a lot of air above.
>
> One detail is worth pausing on. If you ask the models to think step by step first, they all get better. The largest Gemini rises from forty-eight to fifty-five percent. So there's something in the model that doesn't come out in a quick answer.
>
> And a specialised version, Gemini Robotics E R, is trained further for pointing and three-dimensional boxes. In pointing, it's well ahead on two of three tests. On the third, an open model wins, one that was built for pointing.

**On screen:** an example question with four paths. Bars: 25 (guessing), 48.3 and 54.8. Then the pointing table, with one cell in which the other model is ahead.

**Source:** Sec. 2.1, Tables 1–3. Guessing at 25% assumes four options.

## 3. The model writes the program

> Now without any training on robot movements. Give the model access to a few functions. Detect object. Move gripper to. Close gripper. And ask it to write a program that does the task.
>
> It works, to some extent. In simulation, the ordinary model succeeds in twenty-seven percent. The specialised one in fifty-three. Same functions, same tasks. The difference is only that it knows better where things are.
>
> Then show it ten demonstrations, as text in the prompt. No gradient, no training. Just examples. That raises it to sixty-five.
>
> On the real robot, zero-shot, it's only twenty-five percent. And folding a dress: zero. You can't fold fabric with "move gripper to". Understanding where the hem is isn't the same as feeling how it falls. So at some point, you need a model that itself outputs movements.

**On screen:** a small generated program next to the scene. The bars 27, 53, 65 in simulation, and 25 for real. Then the dress with a zero.

**Source:** Sec. 2.3, Tables 5 and 6 (real robot with 10 examples: 65% on average).

## 4. Too large for the robot, too slow for the hand

> The large model runs in a data centre. The robot is standing in a laboratory. In between, there's a network cable. One request there and back: under a hundred and sixty milliseconds, and that's already a trimmed-down version.
>
> The hand wants a new command every twenty milliseconds. So the large model is at least eight times too slow.
>
> The solution is a division of labour that you may know from your own spinal cord. The large part in the cloud looks at the images and the sentence, and sends back a compressed thought. A small part on the robot, the action decoder, turns it into movements, on the spot, fifty times a second.
>
> Altogether, there's about a quarter of a second between seeing and acting. In addition, the actions come in chunks, so there's never a gap. In the time of one delay, about thirteen steps are carried out. They have to be in the last chunk already.

**On screen:** cloud and robot, with a packet travelling between them. The timeline: 160 ms there and back, 250 ms in total, 20 ms per command. 12.5 steps are bridged.

```math
n_{\text{bridge}}=\Big\lceil\frac{0.25\ \text{s}}{0.02\ \text{s}}\Big\rceil=13\ \text{steps},\qquad H\ge n_{\text{bridge}}+n_{\text{executed}}
```

**Source:** Sec. 3.1, Fig. 14. The step calculation is ours.

## 5. What we aren't told

> At this point, normally, there's the formula of the loss. How many parameters, which learning rate? The report doesn't say. How exactly does the small decoder work? It doesn't say that, either.
>
> We do know: thousands of hours of demonstrations, collected on two-armed robots over twelve months. Mixed with web data, code and image questions. And actions in chunks.
>
> So what can we say about the policy? It's trained by imitation. It's conditioned on image and sentence. Whether it's a flow, or tokens, or something else, isn't stated. So we don't know either whether a log probability would be available.
>
> I'm saying that out loud, because it's part of reading. A paper that you can't rebuild is a report. You can learn from it what's possible. How it's done, you need to look up elsewhere. In our code sheet, we'll therefore use the head from pi zero, and mark it as our own choice.

**On screen:** the build sheet from the other videos, with many empty fields: "not disclosed". Only four are filled in.

**Source:** Sec. 3.1; the model card in the appendix wasn't in our copy.

## 6. Three kinds of new

> How good is it? They test generalisation in three ways, and this division is worth remembering.
>
> New to look at: a different background, different light, strange objects on the table. New in the wording: the instruction in Spanish, or with a typo. New in the movement: the object lies somewhere else, or has a different shape.
>
> A model can be excellent in one and useless in another. If it's only seen English, Spanish is an abyss. But for a language model, it's nothing at all. There, the pretraining pays off directly.
>
> Gemini Robotics is ahead of the comparison models on all three axes. And the interesting cases are where the others are at zero, and it isn't. Zero is a different quality from "a bit worse".

**On screen:** three axes: "looks", "words", "movement". A test scene changes along each of them. The comparison bodies are flat along the "words" axis.

**Source:** Sec. 3.4, Fig. 21 (85 tasks). The exact bars must be read off from the figure.

## 7. Origami

> Then the showpieces. Fold a fox out of paper. Pack a lunch box: bread into the bag, zip it up, everything into the box. That takes over two minutes. Play cards.
>
> For each of these tasks, there are between two and five thousand additional demonstrations. After that: seventy-nine percent on average. The lunch box: a hundred.
>
> And now the counter-check. The same network, the same demonstrations, but without the pretraining. Zero percent. On all six.
>
> So five thousand demonstrations alone aren't enough. And the pretraining alone isn't either. It needs both: the broad ability, and the special practice. That's the same picture as with pi zero, with two completely different systems.

**On screen:** the fox being folded, in steps. Then a two-by-two table: pretraining yes/no, special data yes/no. Only one field is bright: 79. Next to it: 0.

**Source:** Sec. 4.1, Figs. 22–23.

## 8. Quickly something new

> And if you only have a hundred demonstrations? That's between a quarter of an hour and an hour of work. On seven of eight short tasks, it gets over seventy percent.
>
> On the easy ones, by the way, the small models do just as well. For "pour the lettuce", you don't need a data centre.
>
> Another robot? Two Franka arms, instead of ALOHA: sixty-three percent on average, after adaptation. And there's a humanoid with five-fingered hands, but only as a demonstration, without numbers.
>
> And they test safety. Not only: does the robot stop before it hits somebody? But also: does the model understand that you don't put a hot pan next to a child? That's a new kind of test. It's about judgement, not about force limits.

**On screen:** eight tasks with a bar each, a line at 70. Then a scene with a pan and a table edge: "is that a good idea?".

**Source:** Secs. 4.3, 4.4, 5 (ASIMOV).

## 9. What you can take from it

> The most important idea is the split. Understanding needs size, and may be slow. Movement needs speed, and may be small. In between: a compressed thought, and enough steps in reserve to bridge the delay.
>
> If you've ever put an application together out of a server and an edge device, you know the questions. What if the network drops out? How old may the thought be? What does the reflex do when nothing comes?
>
> The report doesn't answer these. In the next version, the model learns something different: to think before acting. And to transfer what it's learned from one body to another.

**On screen:** the split as the final diagram, with three open questions on the connection.

**Source:** Sec. 6; see [Gemini Robotics 1.5](gemini-robotics-1-5.md).

## Maths sheet

**M1. Delay.** Observation o_t, action available at t + L. Without bridging, the policy acts on the state from L ago. Chunk: a_{t:t+H}; use a_{t+L/Δt} onwards.

**M2. Largest gap.** With chunks of H steps, started every R steps, there's no gap if H ≥ R + ⌈L_max/Δt⌉. Use the largest latency, not the mean.

**M3. Conditional policy.** π(a_{t:t+H} | o_t, ℓ) by cloning. The form of the head isn't disclosed.

**M4. In-context control.** π(a | o, D_10), where D_10 stands in the prompt: adaptation without a gradient step.

**M5. Grasp.** (y, x, θ): a point in the image plus an angle. For 3-D: x_3D = depth·K⁻¹[u, v, 1]ᵀ, then the extrinsic transform.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Backbone | in the cloud, distilled from Gemini Robotics-ER, < 160 ms | Sec. 3.1 |
| Decoder | on the robot, 50 Hz | Sec. 3.1 |
| End to end | about 250 ms | Sec. 3.1 |
| Data | thousands of hours, ALOHA 2, 12 months | Sec. 3.1 |
| Specialisation | 2,000–5,000 demonstrations per task | Sec. 4.1 |
| Fast adaptation | up to 100 demonstrations | Sec. 4.3 |
| Size, loss, form of the head, learning rates | **not disclosed** | n/a |

```python
# our reconstruction of the split; the flow head is OUR choice
async def cloud(obs_t):   return backbone(obs_t.images, obs_t.text)      # feature, with time stamp
def edge_loop():                                                        # 50 Hz
    if new_feature: chunk, t0 = decoder(feature, proprio()), feature.t_obs
    i = round((now() - t0) / 0.02)
    if i < len(chunk): send(chunk[i])
    else: hold_position()                                                # the thought is too old
```

**Tests for the future code**
1. Artificial delay of 0 to 500 ms: without bridging, the success drops steadily. With it, only once H is too short.
2. Drop 5% of the packets: no jump in the commands, `hold_position` at the latest after H steps.
3. The index i is computed from time stamps, not from counters.
4. Point → 3-D → image returns the same pixel.

**Start small.** Push-T with a policy in another process and `sleep(0.25)`. Measure the success over the delay, with and without skipping the expired steps.

## Check yourself
1. Why isn't it enough to know the average latency?
2. Which of the three kinds of generalisation would you get for free from a language model, and which not?
3. The test with four hundred questions rises by ten points. What does that say about the robot's success? What would you need to measure?
