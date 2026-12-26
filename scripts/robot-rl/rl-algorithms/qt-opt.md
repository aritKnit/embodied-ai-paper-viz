# QT-Opt: grasping as a search over Q

**Paper:** Kalashnikov et al., CoRL 2018, [arXiv:1806.10293](https://arxiv.org/abs/1806.10293)
**The question:** can Q-learning run from camera images on real arms, without an actor network that hunts for the critic's mistakes?
**By the end you can:** write the cross-entropy action search, explain why a 0.05 penalty changed the results, and sketch the distributed learner.
**Assumed:** CNNs, Q-learning. **Built here:** the actor-free policy, CEM, closed-loop grasping as an MDP, a replay system at scale. Watch [DDPG](ddpg.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The grasp that slips

> A robot arm reaches into a bin. The classical pipeline looks once, computes a grasp pose, moves there, closes the fingers, and lifts.
>
> Now a block is wedged between two others. The fingers won't fit. There is no good grasp in this picture. There is only a good plan: push the neighbours aside first, and then grasp.
>
> A system that predicts the success of a single grasp can't express that. Pushing isn't a grasp. It has no success rate of its own. It's only valuable because of what becomes possible afterwards.
>
> Valuable because of what comes later. That's a sentence about reinforcement learning. So let's treat grasping as a sequence of decisions, look again after every move, and see what it takes to learn that on real hardware.

**On screen:** a wedged block. Open-loop: pose → close → miss. Then the sequence push, look, push, look, grasp, with value flowing backwards from the final lift.

**Source:** Secs. 1 and 6.2. The blocks puzzle is in App. A.

## 2. Writing it down as a decision problem

> The state is what the robot sees. One colour camera, looking over its shoulder: four hundred and seventy-two pixels square. Plus two numbers: is the gripper open, and how high is it.
>
> The action is one move. A displacement in three dimensions, a rotation about the vertical axis, a command to open or close the gripper, and one more choice: stop, I'm done. At most twenty moves.
>
> The reward is almost nothing. One, if an object is in the gripper at the end. Otherwise zero. And how does the robot know? It drops the object back, and compares the images before and after. No human labels. So the robots can practise day and night.
>
> Those two small numbers matter more than you'd expect. With the image alone, success was fifty-three percent. Add the gripper's status and its height, and it's seventy.

**On screen:** the camera view, with the action drawn as an arrow, a small arc, a gripper icon and a stop button. Then before and after images subtracted into a bright blob: reward 1.

**Source:** Sec. 5, App. D; state ablation in Table 2. The rotation is encoded as sine and cosine.

## 3. No actor

> We need the action with the highest Q. DDPG trained a second network to find it. But we saw what that actor becomes: a specialist in finding the critic's errors. And two networks that chase each other are hard to keep stable, especially at this scale.
>
> So what's the alternative? Search. At the moment you need an action, sample some, ask Q, and keep the best. The policy is not a network at all. It's a procedure, run on the critic.
>
> There's a second advantage. Q can have several peaks. Grasp the left handle, or the right one. A search handles that. It doesn't need to average, and it doesn't need to represent the shape of the peaks in advance.
>
> The price is paid at run time. So the search has to be cheap.

**On screen:** left: DDPG, two networks in a loop. Right: one network and a cloud of candidate actions, each with a score.

```math
\pi(s)=\arg\max_a Q_{\bar\theta_1}(s,a)
```

**Source:** Secs. 2, 4.1–4.2. The two-handle example is ours.

## 4. The cross-entropy method

> The search is called the cross-entropy method, and it's three lines. Draw sixty-four random actions from a Gaussian. Score them with Q, and keep the best six. Fit a new Gaussian to those six. Repeat once. Take the mean.
>
> Here's a run on a made-up Q with one input and two peaks: the higher at zero point six, the lower at minus zero point five. The first Gaussian is centred on zero, and wide. The best six land on both hills. So their mean is zero point three five, between them, and still wide. Not good yet. The second round, though, finds the taller hill, and all six are there. Mean: zero point six two.
>
> In two thousand repetitions it ended near the taller peak ninety-seven percent of the time. The others stopped somewhere worse. It's a heuristic.
>
> Is it better than just trying a hundred and twenty-eight random actions? In one dimension, no. Random is fine there. In six dimensions, on a smooth bump, random reaches sixty-nine percent of the peak, and this reaches ninety-four. The advantage appears with dimension, and a grasp has several.

**On screen:** the two-peak curve. Round 1: 64 dots, 6 in yellow, a wide refit at 0.35 ± 0.41. Round 2: dots gather, refit at 0.62 ± 0.02. Then two bars for six dimensions: 0.69 and 0.94.

```math
a^{(j)}\sim\mathcal N(\mu_i,\Sigma_i),\ j=1..64;\qquad (\mu_{i+1},\Sigma_{i+1})=\text{fit}\big(\text{top-6 by }Q(s,a^{(j)})\big);\qquad i=0,1
```

**Source:** Sec. 4.2 for 64, 6 and 2 iterations. The toy functions and statistics are ours.

## 5. The learning rule

> Now train Q. The label for a transition is the reward, plus the discounted value of the next state. And that value again needs a maximum over actions. So the search runs inside the training as well, for every label.
>
> The output of the network goes through a sigmoid. It's between zero and one, and you can read it almost as a probability of success. So instead of squared error, they use cross-entropy, as in a classifier.
>
> For stability they keep two older copies of the network. One is a slow average of the weights. The other is a version from about six thousand steps ago. Choose the action with the first, and take the lower of the two opinions about it. It's the same medicine as in SAC. Believe the pessimist. In their ablation, this change alone moved success from sixty-three to eighty-one percent.
>
> There's no policy gradient here, and no log probability. The policy's only parameters are the critic's.

**On screen:** the label being assembled: s′ enters the CEM, a′ comes out, and two ghost critics vote. The lower vote is stamped on the label.

```math
Q_T=r+\gamma V(s'),\quad V(s')=\min_{i=1,2}Q_{\bar\theta_i}\big(s',\ \arg\max_{a'}Q_{\bar\theta_1}(s',a')\big),\qquad \mathcal E=\mathbb E\big[\text{CE}(Q_\theta(s,a),Q_T)\big]
```

**Source:** Sec. 4.1, Eq. 1, App. F.4; Table 5 for the ablation (off-policy training).

## 6. The price of time

> The reward says one for success. It says nothing about hurrying. The discount factor does, a little: at zero point nine, a success at step ten is worth about zero point three nine.
>
> The authors tried a stronger hint. Subtract zero point zero five for each step before the end. Let's compute what that does. A grasp that ends at step five is worth zero point four eight. At step ten: zero point zero eight. At step twelve, slightly less than nothing. So a robot that isn't close to success has a reason to stop.
>
> The effect in their test: fifty-three percent without the penalty, sixty-three with it. And a lower discount, which sounds like the same hint, gave twenty-eight.
>
> Why such a difference? A low discount shrinks everything that lies in the future, including the benefit of a push that pays off five steps later. The penalty charges for time, but leaves distant success visible. That's our reading. The paper reports the numbers.

**On screen:** the value of a success against the step it happens at, with and without the penalty. The penalised curve crosses zero between 11 and 12.

```math
G(n)=\gamma^{\,n-1}-0.05\sum_{k=0}^{n-2}\gamma^k:\quad G(5)=0.484,\ G(10)=0.081,\ G(12)=-0.029
```

**Source:** App. C, Table 3 (off-policy). The curve is our calculation, with the penalty charged at every step before the last.

## 7. Seven arms, four months

> Now the data. Seven arms practised for about eight hundred robot-hours, spread over four months. Five hundred and eighty thousand grasp attempts.
>
> At the start, the learned policy is useless, and useless policies collect useless data. So they began with a script. Pick a random place, go down, close, lift. It succeeds fifteen to thirty percent of the time. When the learned policy reached about fifty, it took over, with some random actions mixed in.
>
> That mix matters. In a simulated test with the same amount of data, scripted grasps alone gave twenty percent. Exploration by the learned policy alone gave thirty-seven. Half and half: eighty-six. The critic has to see success, and it also has to see what failure looks like around it.
>
> And all of it stays useful, because the method is off-policy. That's the entire reason this experiment was possible.

**On screen:** seven arms and a growing library. The colour of new cards shifts from "scripted" to "learned". Then the bars 20, 37, 86.

**Source:** Sec. 5, App. B and F.2; Table 9 (simulation, 300k in total each). The paper also says "several weeks" at one point; the four months are from the main text.

## 8. The factory behind it

> Four terabytes of images don't fit on one machine. And computing labels, with a search inside each one, is more expensive than the gradient step itself. So they split the work.
>
> Some machines hold the replay memory. About a thousand others do nothing but compute labels: load a transition, run the search, write down the target. Ten GPUs read labelled examples and take gradient steps, about forty per second. The robots receive new weights every ten minutes.
>
> Everything is asynchronous. Labels are computed with slightly old weights. For an on-policy method that would be a bug. Here it's just another slow target network.
>
> The network itself is small. One point two million parameters. The image goes through seven convolutions, then the action is added in, then nine more. So for one image, the first part runs once, and only the rest is repeated for each of the candidate actions. That's what makes the search affordable.

**On screen:** the data flow: robots → log → replay → Bellman updaters → train buffer → GPUs → robots. Then the network with the image half lit once and the action half lit 64 times.

**Source:** Sec. 4.3, App. E and F (1,000 Bellman updaters, 10 P100 GPUs, 40 steps/s, 300k transitions in memory). Computing the image half once is our note on the architecture.

## 9. What came out

> The test uses objects that weren't in training. From the stored data alone, the policy succeeds eighty-seven percent of the time. After twenty-eight thousand more attempts of its own, ninety-six. The previous system, which was trained to predict single grasps on even more data, gets seventy-eight.
>
> The step from eighty-seven to ninety-six is worth a pause. It took only five percent more data. But this data came from the policy's own mistakes. It landed exactly where the critic was too optimistic.
>
> And the behaviour we asked for at the beginning appeared. It pushes blocks apart, to get a finger in. It grasps again after a slip. When somebody knocks the object out of the gripper, it goes after it. Nobody rewarded any of these.

**On screen:** bars: 78, 87, 96. Beneath, the data amounts: 900k, 580k, 580k + 28k. Then three labelled sketches: push, regrasp, chase.

**Source:** Table 1, Sec. 6.2. The scores are for this hardware and object set.

## 10. The limits

> Let's be careful. This is one skill, learned with a dedicated laboratory. It assumes one image tells you everything, so it has no memory, and it struggles when something is hidden. In heavy clutter it can repeat the same failing grasp.
>
> And nobody can tell this policy what to pick up. It takes whatever is easiest. For a useful robot, "grasp something" has to become "bring me the sponge". The same group went that way next, with language, demonstrations and transformers, and arrived at R T one.
>
> Two things to keep. If your critic is good, you may not need an actor at all: search is a policy. And when an experiment costs four months, choose the algorithm that never throws anything away.

**On screen:** the CEM cloud as a closing image, over a real bin. A text prompt appears beside it: "which one?"

**Source:** limits from Sec. 6.2 and Fig. 4. The link to RT-1 is ours.

## Maths sheet

**M1. The policy.** Deterministic given the CEM's random seed. There's no density, so no log π, and no policy gradient. PPO-style fine-tuning can't be applied directly.

**M2. Cross-entropy with soft labels.** CE(q, y) = −y log q − (1 − y) log(1 − q), with y in [0, 1]. The gradient with respect to the logit is q − y, the same form as squared error on the output but without the vanishing sigmoid slope.

**M3. Labels can leave [0, 1].** With the −0.05 penalty, y can be slightly negative. How this was handled is **not stated in the paper**. Clipping y to [0, 1] is the simple choice.

**M4. Clipped double Q.** V(s′) = min(Q̄₁(s′, a′), Q̄₂(s′, a′)) with a′ = argmax Q̄₁. It lowers the upward bias from the max (see DDPG, M6).

**M5. CEM cost.** 2 × 64 = 128 evaluations of the action half per decision, and one of the image half.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Image | 472×472 RGB, random crop in training, centre crop at test | App. D |
| Extra state | gripper open (binary), gripper height | Sec. 5 |
| Action | t ∈ ℝ³; rotation (sin, cos); gripper open/close one-hot; terminate flag | Sec. 5 |
| Reward | 1 on success; −0.05 per step before the end | Sec. 5 |
| Max steps | 20 | App. D |
| γ | 0.9 | App. F.4 |
| CEM | 64 samples, 6 elites, 2 iterations | Sec. 4.2 |
| Optimiser | SGD, momentum 0.9, lr 1e-4, batch 32 per GPU | App. E, F |
| Q̄₁, Q̄₂ | averaging constant 0.9999; Q̄₂ lags about 6,000 steps | Sec. 4.1 |
| Network | 7 conv, add action and state, 9 conv, 2 dense, batch norm, ReLU, sigmoid; 1.2M parameters | App. E |
| Exploration | ε = 0.2: 75% random pose change, 17% gripper toggle, 8% terminate | App. B |
| CEM initial mean and std, handling of the discrete parts | **not stated** in our extraction: check App. E and F before coding | n/a |

```python
def cem(feat, q_head, iters=2, n=64, m=6):         # feat: image half, computed once
    mu, std = mu0, std0
    for _ in range(iters):
        a = decode(mu + std * randn(n, D))         # clip ranges, threshold discrete parts
        idx = q_head(feat.expand(n), a).topk(m)
        mu, std = a[idx].mean(0), a[idx].std(0) + 1e-3
    return mu

def label(r, s2, terminal):
    a2 = cem(enc1(s2), head1)
    v  = minimum(Q1bar(s2, a2), Q2bar(s2, a2))
    return (r + 0.9 * (1 - terminal) * v).clamp(0, 1)

loss = bce_with_logits(Q_logit(s, a), label(r, s2, terminal))
```

**Tests for the future code**
1. G(5) = 0.484, G(10) = 0.081, G(12) = −0.029 (γ = 0.9, penalty 0.05).
2. The 1-D two-peak function 0.9·exp(−(a−0.6)²/0.045) + 0.6·exp(−(a+0.5)²/0.08), starting at N(0, 0.6²): the mean lands within 0.1 of 0.6 in about 97% of runs.
3. The image half runs once per decision, whatever the number of samples.
4. With terminal = 1, the label equals the reward exactly.
5. An overfitted Q on 10 transitions reproduces the labels to within 0.01.

**Start small.** A 2-D reach task with a rendered 64×64 image, one conv encoder, and the same CEM. It needs one GPU and no robot.

## Check yourself
1. The elites come from two peaks that are far apart. What does the fitted Gaussian look like, and how would you change the search?
2. Why does asynchronous label computation not break this method, when it would break PPO?
3. Your robot needs an action every 10 ms, and one evaluation of the action half takes 0.05 ms in a batch of 64. Does the search fit? What would you distil if it didn't?
