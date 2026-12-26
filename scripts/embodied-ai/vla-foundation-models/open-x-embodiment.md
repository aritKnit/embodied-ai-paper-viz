# Open X-Embodiment: one dataset for 22 robots

**Paper:** Open X-Embodiment Collaboration, 2023, [arXiv:2310.08864](https://arxiv.org/abs/2310.08864)
**The question:** can a robot learn from data that was recorded on completely different robots?
**By the end you can:** put heterogeneous robot data into one format, name what is and isn't aligned, and read a transfer experiment critically.
**Assumed:** RT-1 and RT-2. **Built here:** cross-embodiment training, coarse alignment, positive transfer. Watch [RT-1](rt-1.md) and [RT-2](rt-2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Everyone starts from zero

> A laboratory in Freiburg teaches a Franka arm to open drawers. A laboratory in Berkeley teaches a WidowX to put pots on a stove. One in New York opens doors. Each collects a few thousand demonstrations, trains a network, writes a paper. And the next one starts from zero.
>
> With images, it was like that, too, once. Then came shared datasets, and suddenly you could begin with a network that had already seen the world.
>
> Why not for robots? Because every robot is different. Six joints or seven. Camera on the left, on the right, on the wrist. Large or small.
>
> The question sounds simple. If my robot watches yours, does it learn anything? More than twenty institutions put their data together to find out. Over a million recordings, from twenty-two types of robot.

**On screen:** a world map with laboratories, each with its own small heap of data. The heaps roll together: 60 datasets, 22 robots, over 1M trajectories.

**Source:** Abstract, Sec. III (21 institutions, 34 labs, 527 skills).

## 2. The obvious way: do it cleanly

> The engineer in you says: first clean up. All cameras calibrated. All movements converted into the same coordinate system. All speeds, all scales, unified.
>
> For sixty datasets from thirty-four laboratories, that's hopeless. Often, nobody knows any more exactly where the camera was.
>
> So how much tidiness do you really need? The authors make a brave decision: hardly any. One camera per dataset, scaled to the same size. The action is seven numbers: shift, rotation, gripper. Each dataset is normalised for itself. That's it.
>
> The coordinate systems aren't aligned. For one robot, plus x means forward, for the other, to the left. With one, it's a speed, with the other, a target position. The same seven numbers can move two robots in completely different ways. And the network isn't told.

**On screen:** two robots get the same vector (0.5, 0, 0, …). One reaches forward, the other to the side. Above it, the sentence from the paper: "we do not align the coordinate frames".

**Source:** Sec. IV.A.

## 3. Why that can work at all

> That sounds like a mistake. Why doesn't it average out into nonsense?
>
> Because the network sees the image. In the image, you can see which robot it is. A black WidowX on a wooden table: here, plus x means to the left. A grey Google robot in a kitchen: here, it means forward. The network works out the coordinate system from the picture. It learns a policy per robot, inside one set of weights.
>
> What does it share, then? The things that are the same everywhere. What's a mug? Where do you grasp it? What does "next to" mean? First approach, then close.
>
> So the output is specific to each robot, and understanding is common property. But that also says what doesn't work. A completely new robot, that's never appeared in the data. For that one, the network has no coordinate system. The paper is honest about this: it didn't test it.

**On screen:** a network with a shared trunk ("mug, handle, next to") and many small exits, one per robot, selected by the image. A 23rd robot stands in front of a closed door.

```math
\pi_\theta(a\mid o,\ell),\qquad a_{\text{norm}}=\text{norm}_k(a)\ \text{for dataset }k;\quad k\ \text{is never given, only visible in }o
```

**Source:** Secs. IV.A, VI. The interpretation is ours.

## 4. The policy: known from two videos

> They don't invent a new network. They take the two that exist. R T one, small, with thirty-five million parameters. And R T two, the vision-language model with fifty-five billion. Trained on the mixture, they're called R T one X and R T two X.
>
> Both choose among two hundred and fifty-six bins for each dimension. Seven for the movement, one for "finished". The loss is the cross-entropy, plain imitation. The logarithm of the probability is available. No reward, no critic.
>
> The mixture for training is smaller than the whole dataset: nine kinds of arm. The rest arrived too late for the experiments. If you read "trained on twenty-two robots" anywhere, that's not right.
>
> So the only thing that changes in this paper is the data. That makes it a clean experiment. The same network, with foreign data and without.

**On screen:** the diagrams of RT-1 and RT-2 with an X. The data pipe is replaced: from one colour to nine.

**Source:** Secs. IV.B, IV.C.

## 5. Small laboratories win

> First result. Five laboratories with little data of their own. Each had developed its own method, for its own robot. Now they get R T one X, trained on everybody's data.
>
> In four of five cases, the foreign generalist beats the local specialist. On average, it's fifty percent better.
>
> Think about what that means. Somebody spent months tuning a method to one robot. And a general network that's seen mostly other robots does it better.
>
> It's the same logic as with images. If you have little data, then what you share with others is more than what's special about you.

**On screen:** five laboratories, two bars each. In four, the shared one is higher.

**Source:** Sec. V.A, Fig. 4. We quote the average from the caption; the single values are only in the figure.

## 6. Large laboratories need large networks

> Second result, and it goes the other way. Two datasets that are already large. Here, R T one X is worse than the same network trained only on local data. Seventy-three instead of ninety-two percent, on Google's own tasks.
>
> The small network is full. Thirty-five million parameters aren't enough to be good at everything at once. It has to divide itself up. In technical terms: it's underfitting.
>
> And the large one, with fifty-five billion? It doesn't lose anything there: ninety-one percent. And on the other dataset, it's better than the local one: fifty against forty.
>
> So you can't say: foreign data helps. Or: foreign data hurts. It depends on whether there's enough space in the network, and on how much data of your own you have. Capacity and data have to grow together.

**On screen:** a glass (small network), which overflows when the second jug is poured in. A bucket (large network) takes both. Then the table 92/73/91.

**Source:** Sec. V.A, Table I.

## 7. Skills that wander over

> Third result, the most exciting one. The Google robot has never seen certain tasks in its own data. But they're in the data of the WidowX, a small arm in Berkeley. "Put the apple between the can and the orange." Fine spatial distinctions like that.
>
> Can the Google robot do it, after training together? Without the foreign data: twenty-seven percent. With it: seventy-six. Almost three times as much.
>
> Now, that could have a thousand reasons. More data, a longer training. So they make the decisive check. Leave everything in, except the WidowX data. The success drops to forty-three.
>
> So about two thirds of the gain comes from this one small arm. A robot from Berkeley has taught a robot from Google something, and they've never met.

**On screen:** two robots with a dotted arrow. The bars 27.3, 42.8, 75.8. The gap between the last two is labelled "WidowX".

```math
\frac{75.8-42.8}{75.8-27.3}=\frac{33.0}{48.5}\approx0.68
```

**Source:** Sec. V.B, Table II rows 1–3. The share is our calculation.

## 8. Reading the table of ablations

> The other rows of the table are a small textbook. A short history of images: from fifteen to forty-four percent. Pretraining on the web: without it, zero. Not "a bit worse". Zero.
>
> That puts the result into perspective. The transfer between robots works on the foundation of a network that already knows what an apple is and what "between" means. The robots teach each other movements. The web teaches them the words.
>
> And another honest detail. Training web and robot data at the same time, or first one and then the other? It makes hardly any difference here. In the R T two paper, mixing was important. So results of this kind depend on the details. If somebody tells you a general law, ask about the setting.

**On screen:** the table as a staircase: 5B without history 14.5, with history 44.4, from scratch 0, 55B 75.8.

**Source:** Table II rows 2, 4–7.

## 9. What it became

> The real legacy is the dataset. Practically every open robot model since then has started with it: Octo, OpenVLA, pi zero. All with small corrections, because the mixture is uneven. A few datasets make up most of it. Many have no language. Some are almost worthless.
>
> The open question is still there. When does transfer help, and when does it hurt? The authors say plainly that they have no rule for it.
>
> The next two papers take these data and build what was missing: models that anybody can download and adapt to their own robot.

**On screen:** the dataset as a root; three branches: Octo, OpenVLA, π0. A signpost with a question mark: "when does it help?".

**Source:** Sec. VI; see [Octo](octo.md) and [OpenVLA](openvla.md).

## Maths sheet

**M1. Mixture objective.** L = −Σ_k w_k E_{D_k}[log π(norm_k(a) | o, ℓ)]. The weights w_k are a design decision, not a detail.

**M2. Implicit embodiment.** If k can be read off from o, then the optimum is π(a|o) = π_{k(o)}(a|o). There's no conflict in the target, only in the capacity.

**M3. When it conflicts.** If the images of two datasets are indistinguishable, but the conventions aren't, the policy becomes a mixture of both conventions: Σ_k P(k|o)π_k(a|o).

**M4. Normalisation per dataset.** At run time, you need the statistics of the correct dataset to convert back. A wrong key gives movements on the wrong scale.

**M5. Policy.** Categorical, factorised (RT-1-X) or autoregressive (RT-2-X). log π exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Format | RLDS: episodes of steps, tfrecord | Sec. III.A |
| Image | one canonical camera per dataset, resized | Sec. IV.A |
| Action | 7-D end effector + termination, 256 bins | Secs. IV.A, IV.B |
| Mix | 9 arms, 12 datasets | Sec. IV.C |
| RT-1-X | 35M, history of 15 images | Sec. IV.B |
| RT-2-X | PaLI-X variant, 5B and 55B; about 1:1 web and robot data | Secs. IV.B, V |
| Rates | 3–10 Hz | Sec. V |
| Evaluation | 3,600 trials on 6 robots | Sec. V |
| Weights per dataset | **not in our extraction** | n/a |

```python
def standardise(step, ds):
    img = resize(step.obs[ds.canonical_camera], (H, W))
    a = ds.to_eef7(step.action)                    # only renaming and ordering
    a = (a - ds.stats.lo) / (ds.stats.hi - ds.stats.lo)
    return img, step.language, clip(a, 0, 1)

batch = [draw(datasets[k]) for k in choice(K, size=B, p=weights)]

# at run time
a = policy(img, text) * (stats[my_robot].hi - stats[my_robot].lo) + stats[my_robot].lo
```

**Tests for the future code**
1. After normalisation, every dataset has a similar spread for each dimension.
2. Round trip: normalise and restore gives the original action.
3. Toy with two "robots": the x axis is mirrored, and the background colour tells them apart. One network must learn both.
4. The same toy with identical backgrounds: the network fails, or produces two modes. That's M3.
5. Reduce the network's width in test 3 until it's worse than two separate networks. That's section 6.

**Start small.** Tests 3 to 5 with a 2-D reacher. It's an afternoon's work and contains the entire paper.

## Check yourself
1. Why wasn't it told to the network which robot it is? What speaks for and against it?
2. How would you check whether the gain in section 7 comes from the objects or from the movements in the WidowX data?
3. You add a dataset with 500,000 identical grasps. What do you do with its weight?
