# DD-PPO: two and a half billion steps, and nobody in charge

**Paper:** Wijmans et al. (Facebook AI Research, Georgia Tech), ICLR 2020, [arXiv:1911.00357](https://arxiv.org/abs/1911.00357)
**The question:** what's left of a hard task if you can practise it for eighty years?
**By the end you can:** distribute PPO over many GPUs without a central server, deal with stragglers, and say what "solved" means.
**Assumed:** PPO, GAE. **Built here:** synchronous data-parallel RL, AllReduce, preemption, power-law learning curves. Watch [PPO](../../robot-rl/rl-algorithms/ppo.md) and [Habitat](habitat.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Eighty years in three days

> A child learns to find its way around a house in a few years. Let's give an agent more. Let's give it eighty.
>
> Two and a half billion steps. If you take one step per second, without sleeping, without eating, then that's about eighty years. A human life, spent only on walking from A to B in unfamiliar buildings.
>
> They did it in under three days. On sixty-four graphics cards.
>
> The result's one of the few places in this charter where you can write "solved". Ninety-eight percent success in buildings that it's never seen. Almost always along the shortest path.
>
> The question is how you share out one life among sixty-four machines. And what an agent knows, after eighty years, that it didn't know after two.

**On screen:** a small figure walks through corridors. A counter of years runs: 1, 10, 80. Then the picture splits into 64 small windows, and the clock shows 2.75 days.

```math
\frac{2.5\cdot10^9\ \text{s}}{3600\cdot24\cdot365}\approx79\ \text{years},\qquad \frac{2.5\cdot10^9}{2.75\cdot86400}\approx10{,}500\ \text{steps/s}
```

**Source:** Abstract, Sec. 6 (64 V100, 2.75 days, about 180 GPU days). The conversion to one step per second follows the paper's own comparison.

## 2. The boss as a bottleneck

> How would you distribute it? The obvious way: a boss and many workers. The workers walk through houses, and send their experiences to the boss. The boss computes the update, and sends the new network back.
>
> With four workers, that's fine. With sixty-four, look at the boss's desk. Sixty-four streams of images arrive at the same time. The workers wait. You buy more workers, and the queue gets longer.
>
> There's a way around it: the workers don't wait. They just carry on with an old version of the network. That's called asynchronous. But then the experiences come from a policy that no longer exists. And P P O, you'll remember, is on-policy. It's only allowed to learn from its own, fresh data. A little staleness can be corrected. A lot of it destroys the learning.
>
> So: no boss, and no old data. Is there a third way?

**On screen:** a star: the boss in the middle, workers around it. The parcels pile up in the middle. Then a second picture: workers with different version numbers of the network, 17, 16, 14.

**Source:** Secs. 1, 3 (parameter servers, staleness).

## 3. Everyone does everything

> Yes. Fire the boss.
>
> Every worker gets a complete copy of the network, and its own houses. It collects its own experiences. It calculates its own gradient, from its own data. Nobody sends any images. That's the trick: images are large. Gradients are comparatively small.
>
> Then comes the only moment when they talk to each other. They form the average of all gradients. Everybody applies the same average to the same copy. So afterwards, all the copies are identical again, down to the last bit. Without anybody having had to send the network around.
>
> The averaging is called AllReduce. You can imagine the workers in a circle. Everyone passes a piece on to their neighbour, who adds their own. After two rounds, everybody has the total. The amount that each one has to send hardly depends on how many are in the circle.
>
> That's how image networks had been trained for years. The new thing is only that somebody did it with reinforcement learning, and held on to it strictly.

**On screen:** the star dissolves into a circle. Coloured blocks go round, and get mixed. In the end, everybody holds the same mixed colour.

```math
\theta_n^{k+1}=\text{ParamUpdate}\Big(\theta_n^k,\ \text{AllReduce}\big(\nabla_\theta J^{PPO}(\theta_1^k),\dots,\nabla_\theta J^{PPO}(\theta_N^k)\big)\Big)
```

**Source:** Sec. 3, Eqs. 3–4. The ring is the common implementation of AllReduce, not specific to this paper.

## 4. Is that still the same algorithm?

> Let's check whether we've broken anything. The gradient of P P O is an average over data. If sixty-four workers each form an average over the same number of steps, then the average of the averages is exactly the average over everything. So sixty-four workers with a small portion are, mathematically, one worker with a huge portion.
>
> Each has four houses, and takes a hundred and twenty-eight steps in each. That's five hundred and twelve. Times sixty-four: almost thirty-three thousand steps per round.
>
> So there's no approximation in it. The data's fresh, everybody has the same policy. What changes is the size of the batch. And a larger batch means a quieter gradient. The noise falls with the square root: with sixty-four times as much data, it's eight times smaller.
>
> A small detail that's easy to miss. Usually, you normalise the advantages, so that they have a mean of zero. They leave that out. Every worker would otherwise do its own normalisation, and then the average wouldn't be the average any more.

**On screen:** 64 small bags are emptied into one large one. An equals sign. Then an arrow that trembles, and the same arrow, trembling eight times less.

```math
\frac1N\sum_{n=1}^N\frac1B\sum_{i\in\mathcal B_n}g_i=\frac1{NB}\sum_{i}g_i,\qquad 64\cdot4\cdot128=32{,}768,\qquad \text{sd}\propto\frac1{\sqrt{N}}
```

**Source:** Sec. 4 (4 environments, 128 steps, 2 epochs, 2 mini-batches). The reason for not normalising is our reading.

## 5. The slowest one

> And now the problem that image networks don't have. With photos, every portion takes the same time. With houses, it doesn't. One worker has a tiny flat, and is finished at once. The next has a palace with a million triangles, and has to load a new one in the middle.
>
> Everybody waits for the slowest. Suppose each worker has a five percent risk of being held up in a round. With one worker, that's rare. With sixty-four? The probability that nobody's held up is zero point nine five to the power of sixty-four. Under four percent. So practically every round is slow.
>
> The solution's disarmingly simple. As soon as sixty percent are finished, the rest are told: stop. Give us what you have. An unfinished walk is also experience. The value function takes care of the missing end, as always.
>
> That way, the last ones lose a few steps, and everybody else wins time.

**On screen:** 64 bars grow at different speeds. When 60% have reached the finish, a line falls, and the rest are cut off where they are. Below, the time saved.

```math
P(\text{nobody is late})=0.95^{64}\approx0.04,\qquad \hat A_T\ \text{uses}\ V(s_T)\ \text{at the cut}
```

**Source:** Sec. 3 (threshold p = 60%; at least a quarter of the maximum steps). The five percent are ours.

## 6. How well does it scale?

> With eight cards, it's seven point three times as fast as with one. With a hundred and twenty-eight, a hundred and seven times. With two hundred and fifty-six, a hundred and ninety-six.
>
> Divide by the number, then you've got the efficiency. Ninety-one percent, eighty-four, seventy-seven. So of two hundred and fifty-six cards, about sixty are only there for the waiting. That's very good, by the way.
>
> But be careful what this measures. Steps per second. Not learning per second. A batch that's twice as large isn't twice as useful. At some point, the gradient's quiet enough, and more data per round brings nothing. How far you can go depends on the task.
>
> They themselves show that ninety percent of the performance was there after a hundred million steps. On this machine, that's a tenth of a day. The remaining ten percent cost the other ninety-six percent of the time.

**On screen:** the diagonal of perfect scaling and the measured points below it. Then the learning curve with a logarithmic axis: the 90% mark very early.

```math
\frac{7.3}{8}=0.91,\qquad \frac{107}{128}=0.84,\qquad \frac{196}{256}=0.77
```

**Source:** Abstract (107× on 128), Sec. 5 (7.3×, 196×), Sec. 6 (90% after about 100M steps).

## 7. What does "solved" mean?

> The numbers. An S P L of zero point nine five in the test, with a success of ninety-eight percent. In the validation buildings even ninety-nine point seven. Habitat's best was zero point seven nine, only months earlier.
>
> Zero point nine five is a remarkable value. The agent's never been in this building. It doesn't know where the doors are. And still, its path is only about five percent longer than that of somebody with the floor plan in their hand. It must guess, and it guesses right. After thousands of flats, it knows how people build flats.
>
> And with colour only, without depth? Zero point nine two. The gap that was so large at seventy-five million steps has almost closed. So it wasn't a law that colour's worse. It was a matter of patience, again.
>
> Even the blind agent arrives in ninety-five percent of cases. It needs far longer, but it arrives.

**On screen:** the paths of the agent and the shortest one, nearly on top of each other. Then the bars: 0.79 (Habitat, depth), 0.92 (colour), 0.95 (colour and depth), 0.68 (blind).

**Source:** Tables 1 and 2 (test: 0.948 SPL, 0.980 success; RGB 0.920; blind 0.676 and 0.947).

## 8. Pull the plug on the compass

> And now take away its compass. The perfect G P S that tells it at each moment where the goal is. It only gets the goal once, at the beginning. After that, it has to keep track of its own movement.
>
> After a hundred million steps: zero. After two and a half billion: zero point one five.
>
> Eighty years of practice, and it can't do it. So what was solved? Not "finding your way". But "finding your way with a perfect sense of position". The hard part that remained was exactly the one that classical SLAM is about: where am I?
>
> That's an important lesson about benchmarks. A task can be solved without the problem being solved. The perfect sensor was so natural that hardly anyone noticed how much of the work it was doing.
>
> Later work did make progress here, by the way. By giving the agent a learned odometry. So a bit of the old school came back in.

**On screen:** the agent with a compass, and an elegant path. The compass goes out. The same agent now turns in circles. SPL 0.95 → 0.15.

**Source:** Sec. 6 (no GPS+Compass, RGB: 0 at 100M, 0.15 at 2.5B). The last paragraph refers to later work outside this paper; verify and cite before animating.

## 9. What you take home

> What can you take away for your own code? Three things.
>
> One: if your simulator runs on the graphics card, don't send any images around. Send gradients. Sixty lines around your existing P P O.
>
> Two: never wait for the last one.
>
> Three: draw your learning curve on a logarithmic axis. On a normal axis, everything looks finished after a hundred million. The authors showed that the walk on the plateau still leads uphill.
>
> And one for thinking about. This agent knows houses, better than any of us. But you can't talk to it. It only understands: five metres ahead, three to the left. If you say "go to the kitchen, and wait at the fridge", it's helpless. That's the next video.

**On screen:** three cards: "gradients, not images", "cut off the last ones", "log axis". Then a speech bubble in front of the agent: "Go to the kitchen and wait at the fridge." It stands still.

**Source:** see [Vision-and-Language Navigation](vln-r2r.md). "Sixty lines" is our estimate.

## Maths sheet

**M1. Equivalence.** Section 4. Holds only for equal B on each worker. With preemption, weight by the number of steps, or accept the small error.

**M2. Ring AllReduce.** Each worker sends 2(N − 1)/N · |θ|. For 10M parameters with 4 bytes: just under 80 MB, independent of N.

**M3. Images instead.** 512 steps × 256 × 256 × 4 bytes = 134 MB per worker per round, and all of it arrives at one point: 8.6 GB for 64 workers.

**M4. Bootstrapping at the cut.** δ_T = r_T + γV(s_{T+1}) − V(s_T), as at the end of any PPO rollout.

**M5. Reward.** r_t = −Δd_geo − 0.01; at the end 2.5·SPL. So here, the score itself is part of the reward.

**M6. Policy.** Categorical over four actions, log π exact; ratio and clipping as in PPO.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Eye | ResNet50 or SE-ResNeXt, half the channels, GroupNorm instead of BatchNorm | Sec. 4, App. C |
| Memory | 2-layer LSTM, 512 (best: 1,024) | Sec. 4, Table 1 |
| PPO | γ 0.99, GAE 0.95, Adam 2.5e-4, 2 epochs, 2 mini-batches | Sec. 4 |
| Collecting | 4 environments × 128 steps per GPU | Sec. 4 |
| Advantages | not normalised | Sec. 4 |
| Straggler threshold | 60% finished, at least 1/4 of the steps | Sec. 3 |
| Scale | 64 V100, 2.5B steps, 2.75 days | Sec. 6 |
| Clip parameter, entropy weight | **not in our extraction** | n/a |

```python
dist.init_process_group("nccl");  policy = DDP(policy, device_ids=[rank])
done = SharedCounter()

for it in range(iters):
    done.reset(); buf = Rollout()
    for t in range(128):
        buf.add(step_envs(policy, envs))
        if t >= 32 and done.value >= 0.6 * world_size: break      # cut off the stragglers
    done.add(1)
    adv = gae(buf, bootstrap=policy.value(envs.obs, h), gamma=.99, lam=.95)
    for _ in range(2):
        for mb in buf.minibatches(2):                             # recurrent: whole sequences
            loss = ppo_loss(policy, mb, adv)
            opt.zero_grad(); loss.backward(); opt.step()          # DDP averages the gradients
```

GroupNorm matters: BatchNorm statistics would differ between the workers and between successive images of one walk.

**Tests for the future code**
1. After 100 rounds, the parameters of all workers are identical (compare checksums).
2. Two workers with half the batch give the same gradient as one with the whole, up to 1e-6.
3. Make one worker artificially slow: the time per round hardly changes.
4. Draw the reward over log(steps).
5. The same number of steps with 1 and with 8 workers: does it learn equally well? Only then is the speed-up real.

**Start small.** Two processes on the CPU (backend `gloo`) with the grid world from the Habitat script. The first two tests already catch most mistakes.

## Check yourself
1. Why isn't throwing away the slowest 10% of walks completely harmless? Think of which houses are slow.
2. When would you prefer an asynchronous method after all?
3. The agent has 95% SPL with a compass and 15% without. What exactly has it learned?
