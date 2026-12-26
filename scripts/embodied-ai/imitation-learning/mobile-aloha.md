# Mobile ALOHA: old data from the table helps the robot in the kitchen

**Paper:** Fu, Zhao, Finn, CoRL 2024, [arXiv:2401.02117](https://arxiv.org/abs/2401.02117)
**The question:** how do you teach a robot that drives and uses two hands at once, with only 50 demonstrations?
**By the end you can:** write the co-training objective, align two datasets with different action spaces, and compensate for a slow base.
**Assumed:** ACT, action normalisation. **Built here:** co-training, mobile bimanual actions, delay handling. Watch [ACT](act-aloha.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The table isn't the world

> A robot with two arms at a table can slot batteries. But what do people want help with? Frying shrimp. Putting a heavy pot into a cupboard. Calling the lift. Pushing chairs up to the table.
>
> None of that happens at one spot. And it isn't the case that you first drive, and then grasp. To open a cupboard with two doors, you take hold of both handles, and drive backwards. The wheels do the work. The arms are the hooks.
>
> So it needs one policy for the whole body. Two arms with their grippers: fourteen numbers. The base: forward speed and turning speed. Sixteen in all.
>
> And who's supposed to demonstrate that? The person has both hands full with the arms. They'd need a third one for the joystick.

**On screen:** the cupboard from above: grippers on both handles, the base rolls back, the doors swing open. Then the action vector: 14 + 2 = 16.

**Source:** Secs. 1, 3, 4.

## 2. Tied on at the waist

> The solution is wonderfully simple. The person is tied to the robot at the waist. If you walk, you push the robot along with your body. The wheels turn freely, and the encoders measure how fast. Those are the recorded speeds.
>
> So the hands are free for the two small arms, and you steer with your hips. When the robot bumps into something, you feel it.
>
> New users needed only a few attempts. After five, they were about forty to fifty percent faster than at the start, and close to the experts.
>
> The whole thing costs thirty-two thousand dollars, including battery and computer. It weighs seventy-five kilograms, and drives about as fast as a person walks. Comparable robots cost several times as much. The design is public.

**On screen:** person and robot from the side, with the belt. Walking moves the wheels, the encoders write v and ω. A learning curve: 46 → 28 s and 75 → 36 s.

**Source:** Secs. 3, 8, Fig. 5 (eight participants).

## 3. Fifty demonstrations aren't enough

> Now train ACT on it. Fifty demonstrations of wiping up spilled wine. Success: fifty percent. Calling the lift: zero. Pushing in the chairs, all five of them: zero.
>
> Why is it so much harder than at the table? There, the robot stood still. The cameras always saw the same scene from the same angle. Now, the base stops a bit differently each time. Five centimetres here, three degrees there. For the arms, everything's in a different place each time.
>
> You could collect five hundred demonstrations. But each one takes a minute or more, with a person tied to a robot.
>
> There's something in the archive, though. Eight hundred and twenty-five demonstrations from the old, stationary ALOHA. Zip bags, tape, a coffee machine. Different tasks, a black table, no base. Could that help?

**On screen:** the stopping positions of 20 runs as a scatter of small robots in front of the lift button. Then a dusty box labelled "825 episodes, table".

**Source:** Table 1, Sec. 4 (12 static tasks). The five centimetres and three degrees are ours; the paper reports deviations of over 10 cm when replaying an open-loop turn.

## 4. Just mix them

> The idea is called co-training. In every batch, half of the examples come from the new task, and half from the archive. The same network, the same loss, simply added.
>
> For that, the two have to fit together. The archive knows no base. So its two values are filled with zero: the robot is standing still. The archive has a fourth camera. It's left out.
>
> And the scale? Actions are usually normalised with their mean and their spread. Whose? They take those of the new task only. If you mixed the statistics, then the many zeros would shrink the spread of the base, and all its values would be blown up. A detail, but the kind that costs you a week.
>
> Then train. The archive says nothing about lifts. It only says: this is what it looks like when a gripper approaches an object, and closes at the right moment.

**On screen:** two streams, orange 50% and grey 50%, flow into the batch. The grey action vector gets two zeros added. Then the normalisation with the note "statistics: orange only".

```math
\min_\theta\ \mathbb E_{\mathcal D_{\text{mobile}}}\big[\mathcal L\big((a_{\text{arms}},a_{\text{base}}),\pi_\theta(o)\big)\big]+\mathbb E_{\mathcal D_{\text{static}}}\big[\mathcal L\big((a_{\text{arms}},[0,0]),\pi_\theta(o)\big)\big]
```

**Source:** Sec. 4. Our reason for the normalisation follows from the formula for the spread, see M2.

## 5. What it brings

> The wine: from fifty to ninety-five percent. The lift: from zero to ninety-five. The chairs: from zero to eighty. Rinsing the pan: zero to eighty.
>
> Where do these zeros come from? Many of the tasks are chains. For the lift, you have to press the button, drive in, turn round. If the first link holds in only a few percent of cases, the chain doesn't hold at all. The button is two centimetres wide. That's precision, and precision is what's in the archive.
>
> And it doesn't always help. The cupboard: eighty-five with, eighty-five without. The high five: the same. Where the arms don't have to do anything fine, the archive has nothing to offer.
>
> So the archive doesn't teach the task. It teaches the hand.

**On screen:** seven pairs of bars. Five jump, two stay. Beneath each task: "fine grasping? yes / no".

**Source:** Table 1 (20 trials per task, five for shrimp), Sec. 6.1. The reading "fine or not" is ours, close to the authors' explanation.

## 6. Why mix, and not one after the other?

> You could also do it differently. First train on the archive, then continue on the new task. That's how it's done with images: pretraining, then fine-tuning.
>
> They tried that. Forty percent for the wine. Worse than without the archive at all, fifty. Mixed: ninety-five.
>
> Why? In fine-tuning, nothing reminds the network of the old data. After a few thousand steps on fifty demonstrations, it's forgotten. It only remembers these fifty, and learns them by heart.
>
> When you mix, the archive stays there until the end. It works like a brake against memorising. Statisticians would say: a regulariser. Half of each gradient says: don't forget that you also have to be good over there.
>
> The proportion is uncritical, by the way. Thirty percent, fifty, seventy: ninety-five, ninety-five, ninety. That's good news, because it means you don't have to tune it.

**On screen:** two training paths in weight space. Fine-tuning: first to the archive valley, then off into a narrow hole. Mixed: a path that stays in the area where both are good.

**Source:** Tables 3 and 4 (Wipe Wine, ACT). "Forgetting" is the authors' and our interpretation.

## 7. The base is late

> Now a control problem. Arms and base don't respond equally fast. When you send a joint target, the arm follows almost immediately. When you send a speed to the base, it takes a while. Seventy-five kilograms need to get going.
>
> With chunks, there's a neat trick. The policy delivers, say, forty-five steps in advance. Suppose the base lags by d steps. Then send it, right now, the command that's meant for in d steps. The arms still get the current one.
>
> So you're shifting two columns of the prediction against each other. At the end, the arms are missing d entries, so you use only the first k minus d. That's all.
>
> If you've ever compensated for latency in a control loop: that's a prediction of the delay, except that no model is needed. The chunk already contains the future.

**On screen:** the chunk as a table, k rows, 14 + 2 columns. The two base columns slide up by d. The rows without a partner at the end are crossed out.

```math
\text{at step }i:\quad \big(a_{\text{arms}}[i],\ a_{\text{base}}[i+d]\big),\qquad i=0,\dots,k-d-1
```

**Source:** Sec. 6: the first k−d arm actions and the last k−d base actions are executed.

## 8. Which learner?

> They don't only try ACT. Diffusion Policy as well, and a method that looks up the nearest neighbours. For all of them, chunks are necessary, and for almost all, the archive helps.
>
> For the wine: ACT ninety-five, Diffusion Policy sixty-five. Why? Probably because of the amount of data. Diffusion Policy usually had more than two hundred demonstrations, and here there are fifty. For the simple chairs, both achieve a hundred.
>
> So don't conclude that one is better than the other. With little data, the simpler model wins. With more, it's often the other way round.
>
> And what kind of policy is it now? Unchanged. A chunk of sixteen numbers times forty-five steps, L one error, deterministic, without a log probability. Nothing in the learning rule is new. New is what it's fed with.

**On screen:** the table ACT / Diffusion / VINN × with / without archive. Then the formula from the ACT video, with only the data symbol changed.

**Source:** Table 2, Sec. 6.2. The Table 2 score for chairs covers fewer chairs than Table 1.

## 9. The larger thought

> The robot can't adjust its height. It can't reach a low oven. It's wide, and doesn't fit through every kitchen. For each task, there's a separate network.
>
> But the finding is bigger than the robot. Data from another robot, in another room, for another task, is worth something. Even if you do nothing cleverer than fill in zeros and mix.
>
> If that works with eight hundred demonstrations from the same laboratory, what happens with a million, from twenty laboratories? That's the question of Open X-Embodiment. We'll come to that in the next cluster.

**On screen:** the box "825 episodes" grows into a wall of boxes from many countries.

**Source:** Sec. 9; see [Open X-Embodiment](../vla-foundation-models/open-x-embodiment.md).

## Maths sheet

**M1. Co-training.** The gradient is ½(∇L_mobile + ∇L_static) with equal sampling. Weights per sample: 0.5/N_mobile and 0.5/N_static, so with 50 against 825 demonstrations, a new one is seen 16.5 times as often.

**M2. Normalisation.** Let the base's speed have the variance s² in the new data. With a share p of zeros mixed in and mean 0, the variance is (1 − p)s². For p = 825/875, the standard deviation is 0.24·s, and normalised commands are 4.2 times as large.

**M3. Chain.** P(all) = Π P(stage). At 0.95 for three stages: 0.86. At 0.5: 0.125.

**M4. Delay.** Shift by d = delay × rate. At 50 Hz, 0.2 s is 10 steps.

**M5. Policy.** As in ACT: deterministic with z = 0, no log π.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Action | 14 joint targets + linear and angular speed | Sec. 4 |
| Cameras | 3 × 480 × 640 (two wrists, one front) | Sec. 3 |
| Mixture | 50/50, batch 16 | Sec. 4, Table 5 |
| Normalisation | statistics of the mobile data only | Sec. 4 |
| Chunk | ACT 45, Diffusion Policy 64, VINN 100 | Tables 6, 7, 9 |
| Demonstrations | 50 per task, 20 for shrimp and high five | Table 1 |
| Computer | laptop with RTX 3070 Ti | Sec. 3 |
| d | **a number isn't given in our extraction** | measure it |

```python
stats = compute_stats(mobile)                          # not of the union!
def sample():
    ds = mobile if rand() < 0.5 else static
    o, a = ds.draw_chunk(45)
    if ds is static: a = concat(a, zeros(45, 2)); o = drop_front_camera(o)
    return o, (a - stats.mean) / stats.std

chunk = policy(o) * stats.std + stats.mean
for i in range(k - d): robot.send(arms=chunk[i, :14], base=chunk[i + d, 14:])
```

Be careful: after normalisation, the archive's zero speed isn't 0, but −mean/std. That's right, because it's undone later.

**Tests for the future code**
1. A batch of 10,000 draws contains 50 ± 1.5% of each dataset.
2. De-normalising the static data gives exactly 0 for the base.
3. M2 as a check: the statistics of the union are smaller by the predicted factor.
4. A simulated base with a dead time of 10 steps: the tracking error with the shift d = 10 is much smaller than with d = 0.
5. Measure d with a step input on the real robot. Don't guess.

**Start small.** A 2-D arm on a cart. The archive: only the arm. The new task: 20 demonstrations with the cart. Compare alone, pretrained, mixed.

## Check yourself
1. Would co-training help if the archive came from arms of a different length? What would you have to change?
2. How would you choose the mixture if the new task had 5,000 demonstrations?
3. Why isn't a delay simply learned by the policy from the data?
