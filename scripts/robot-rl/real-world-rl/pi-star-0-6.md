# π*0.6: teach a large model with one extra word

**Paper:** Physical Intelligence, 2025, [arXiv:2511.14759](https://arxiv.org/abs/2511.14759)
**The question:** a model with billions of weights and no usable log-probability has to learn from its own mistakes. How?
**By the end you can:** build a distributional value function for robot episodes, turn advantages into a text token, and sharpen a flow policy with guidance.
**Assumed:** flow matching, vision-language models, advantages. **Built here:** advantage-conditioned policies (RECAP). The [π0](../../embodied-ai/vla-foundation-models/pi0.md) and [Decision Transformer](../offline-rl/decision-transformer.md) scripts help.

Lines starting with `>` are narration, spoken word for word.

## 1. The model that never gets better

> A large robot model has seen thousands of hours of demonstrations. It can fold laundry, build boxes, make coffee. Seven times out of ten.
>
> Then it runs for a day in a café. It makes a hundred mistakes. In the evening, it's exactly as good as in the morning. It will make the same mistakes tomorrow.
>
> The usual answer is: more demonstrations. But a person who demonstrates never gets into the situations that the robot gets itself into. And the model can never become faster than the people that it imitates.
>
> We know what's missing. Reinforcement learning, from its own experience. We've seen it work wonderfully in this cluster, with small networks. So why not simply take PPO?

**On screen:** the café from morning to evening: a strip of successes and failures, and a flat line for the model's quality. Next to it, the small network from HIL-SERL with its steep curve.

**Source:** Sec. I. The "seven out of ten" and the café day are our illustration.

## 2. Why the normal tools don't fit

> PPO needs the probability of an action. Under the new policy, divided by the old one. But this model produces its actions with flow matching. It starts with noise, and transforms it step by step into a movement. You can sample from it. The probability of a given movement is very expensive to compute. We had this in the Diffusion Policy film: an X in the table.
>
> There are approximations. The authors tried one. To keep it stable, they had to allow it only tiny steps, and then hardly anything happened.
>
> Second attempt: weighted imitation, as in I Q L. Copy good actions loudly and bad ones quietly. That works with any model. But with it, most of the data has almost no weight. You've collected it with a lot of effort, and then you ignore it. And the result was slow. It learned careful movements.
>
> So we need something that uses all of the data, the bad as well, and doesn't need a probability.

**On screen:** the table with "sample ✓, train ✓, probability ✗". PPO bounces off it. Then the weights of AWR: a few large dots, many invisible ones.

**Source:** Secs. IV-B, VI-C.3, App. D, Fig. 11. The PPO variant needed a trust region of 0.01.

## 3. One extra word

> Here's the idea. Don't leave out the bad actions. Label them. During training, the model gets one more line of text as input. "Advantage: positive", or "Advantage: negative".
>
> Then it learns two things. What does it look like when somebody does this well? And what does it look like when somebody does it badly? Both from ordinary imitation, with the ordinary loss. When it's running, you always write: positive.
>
> You know the idea. It's Decision Transformer. There, we asked for a desired total return. And we saw the weakness: a high return may just have been luck.
>
> Here the label is different. It isn't about the whole attempt. It's about the advantage: was this particular second better than what usually happens from this situation? That's a much fairer question. A brilliant move in an attempt that failed later still gets "positive".

**On screen:** the prompt "fold the t-shirt" + "Advantage: positive". Then an attempt as a line with green and red sections, in the middle of a failed episode a green one.

**Source:** Sec. IV-B, V-B. The comparison with return conditioning is ours; the method is in the same family.

## 4. The judge

> For this, you need a judge. A value function that watches the camera images, and says how far along you are.
>
> The reward is as simple as possible. Minus one for each step, until it's done. Zero at the end, if it worked. A large penalty, if it didn't. So the value is: minus the time that's still needed. Scaled so that it lies between minus one and zero.
>
> The judge doesn't output a number, but a distribution. Two hundred and one little boxes between minus one and zero. Why? Think of a t-shirt that's just slipping. Either it's all right and takes ten more seconds, or it fails. One number would have to say: something in between. The boxes can say: either this or that. That's our old topic, two possible outcomes, and no average in the training target.
>
> It's trained as a classifier. For each image, we know how the attempt ended. Put a cross in the right box. Cross-entropy. The judge itself is a vision-language model with six hundred and seventy million parameters.

**On screen:** a video of a folding with the value curve below it: it rises towards 0, and drops when the shirt slips. Next to it, the 201 bars, with two humps at the moment of slipping.

```math
\min_\phi\ \mathbb E\Big[\sum_{t}H\big(R^B_t(\tau),\,p_\phi(V\mid o_t,\ell)\big)\Big],\qquad V(o_t)=\sum_{b=1}^{201}p_\phi(b\mid o_t)\,v(b)
```

**Source:** Eq. 1, Eq. 5, Secs. IV-A, V-C.

## 5. The advantage, in numbers

> Now compute the advantage of one second. That's fifty steps, at fifty hertz.
>
> Say the longest allowed episode is ten minutes. Thirty thousand steps. After scaling, each step costs one thirty-thousandth. So one second costs zero point zero zero one seven.
>
> If the value rises in this second by exactly that amount, then the advantage is zero. The robot needed a second, and came a second closer. Average. If it came two seconds closer, the advantage is plus zero point zero zero one seven. If it fumbled, and the value stays the same, it's minus zero point zero zero one seven.
>
> So the advantage measures time gained. That explains something in the results. The robot doesn't only get more reliable. It also gets faster, because every wasted second carries the label "negative".
>
> Then a threshold. At the start, about thirty percent of the data counts as positive. Later about forty. Corrections by a person always count as positive.

**On screen:** the value curve with a one-second window. The slope against the reference slope "one second per second": steeper = green, flatter = red.

```math
A=\sum_{t'=t}^{t+N-1}r_{t'}+V(o_{t+N})-V(o_t),\ N=50;\qquad I_t=\mathbb 1\big[A(o_t,a_t,\ell)>\epsilon_\ell\big]
```

**Source:** Secs. III, IV-B, V-D, App. F. The ten-minute example is ours.

## 6. Why conditioning is an improvement

> Does this really make the policy better, or does it only sound like it? Use Bayes' rule.
>
> The model learns: the distribution of actions, given "positive". That's the old policy, times the probability that this action gets a "positive". So actions that are often better than average become more likely. It's a step in the right direction, without ever having calculated a gradient of the reward.
>
> An example. In a situation there are two ways to grasp. The policy takes the first in eighty percent of cases. But the second is better more often. Under "positive", it's fifty-fifty.
>
> You can turn that up. Take the ratio of the two distributions, and raise it to a power, for example two. Then the good grasp is at eighty percent. In image generation, that's called classifier-free guidance. There, you use it to make the picture match the text more closely. Here, you use it to make the movement better. But only moderately. If you push too hard, you end up at the edge of what's in the data, and the movements become jerky.

**On screen:** two bars: 80/20 → 50/50 → 20/80, with a slider β at 0, 1 and 2.

```math
\hat\pi(a|o)\propto\pi(a|o)\Big(\frac{\pi(a|I,o)}{\pi(a|o)}\Big)^{\beta}:\quad 0.8\Big(\tfrac{0.5}{0.8}\Big)^2:0.2\Big(\tfrac{0.5}{0.2}\Big)^2=0.2:0.8
```

**Source:** Eq. 2, App. E (moderate range β = 1.5–2.5). The numbers are ours.

## 7. Training it, with flow matching

> What does that look like for a flow model? There's no division of probabilities. But there's a direction. For each noisy action, the network outputs a velocity: that way to the clean movement.
>
> During training, the extra word is left out in thirty percent of cases. So one and the same network can do both: with the word, and without it. When it's running, you ask it twice. The difference between the two answers is the direction "better". Add it, a bit more strongly than normal.
>
> The training loss is the one from the Diffusion Policy film and from pi zero. Mix action and noise, predict the difference, squared error. The only thing that changed is one more line of text in the input.
>
> That's the elegance of it. All the reinforcement learning sits in the data preparation. The training loop of the big model stays as it was.

**On screen:** two velocity arrows from the same noisy point: "without" and "positive". The difference arrow, extended. The path bends towards the better mode.

```math
v_\beta=v(a^\eta,o)+\beta\big(v(a^\eta,o,I)-v(a^\eta,o)\big),\qquad \mathcal L=\mathbb E\big[\|v_\theta(a^\eta,o,I)-u\|^2\big]
```

**Source:** Sec. V-B, Eqs. 4, 9, 13, App. F. The notation is simplified; the full loss also has discrete action tokens and text.

## 8. The cycle in practice

> First, the general model is trained in this way on all the demonstrations. Then a task. Let it run, a few hundred attempts, sometimes with corrections by a person. Label successes and failures. Retrain the judge. Compute the advantages. Retrain the policy. Once, twice.
>
> The numbers: for the hardest laundry and for the espresso, the throughput more than doubles. That's successes per hour. The error rate about halves. More than ninety percent success for all tasks, except for the mixed laundry. The espresso robot ran for thirteen hours in one go.
>
> And one targeted test. There was one t-shirt with a stubborn mistake: the collar on the wrong side. Two rounds with six hundred attempts each, and it was right in ninety-seven percent of cases.
>
> Compare the two ways of learning. The corrections show how to get out of a mess. They don't make it faster, because the person isn't faster. The speed comes from its own experience, with the advantage as the judge.

**On screen:** the cycle with counters. Then throughput bars before and after. Then the collar: 97%.

**Source:** Sec. VI-C, Figs. 7–12, App. F for the amounts of data. The exact bars are in the figures; we only quote the text.

## 9. What's still human

> It isn't independent yet. People press the button for success or failure. People tidy up. People correct. And the robot hardly explores: it varies what it can already do. It won't invent a completely new way of folding.
>
> The judge has a limit, too. It estimates how the previous policy performed, on average, over whole attempts. It doesn't stitch, as I Q L does. If no attempt was ever good in the second half, it doesn't know that it's possible.
>
> But look at how the series comes together here. The flow model from imitation. The advantage from the foundations. The conditioning from the sequence models. The correcting hand from the last video. Not one of these was new. That they fit together in a model with billions of parameters, that's the step.

**On screen:** four threads from earlier videos, with their symbols, are tied into a knot: noise → action, Â, the condition token, the orange hand.

**Source:** Sec. VII and our synthesis.

## Maths sheet

**M1. Return.** r = −1 per step, 0 at a successful end, −C_fail at a failed one, scaled by the maximum length to (−1, 0).

**M2. Policy improvement by conditioning.** π(a | I = 1, o) = π(a | o)·P(I = 1 | o, a)/P(I = 1 | o). If I is a function of (o, a), this restricts π to the actions with A > ε, and its value is at least that of π.

**M3. With exponent.** π̂ ∝ π(a|o)·P(I|o, a)^β. β = 0 is the old policy, β = 1 is conditioning.

**M4. Score version.** ∇log π̂ = ∇log π(a|o) + β(∇log π(a|I, o) − ∇log π(a|o)). For flow models, the same combination is applied to the velocities.

**M5. Discretised target.** The return R falls into one of 201 bins (one-hot, or split between the two neighbours). Monte Carlo: no bootstrapping, so no overestimation, but no stitching.

**M6. Is log π available?** Practically not for the flow part. That's why there's no PPO ratio.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Policy | VLM (Gemma 3 4B) plus an action expert with 860M parameters, 50 Hz | Sec. V-A |
| Value function | 670M-parameter VLM, 201 bins, co-trained with web data | Sec. V-C |
| N | 50 steps in fine-tuning; whole episode in pretraining | App. F |
| Threshold ε | about 30% positive (pretraining), about 40% (fine-tuning), about 10% for the simple laundry task | App. F |
| Word dropped | 30% of the training examples | App. F |
| β | moderate, 1.5–2.5 | App. E |
| Corrections | always "positive" | Sec. IV-B |
| Data per round | 300 (t-shirts), 600 + 360 with corrections (boxes), 414 + 429 (espresso) | App. F |
| Start of each round | from the pretrained model, not from the last round | Sec. V-D |
| C_fail, learning rates | **not in our extraction** | n/a |

```python
# 1. value: classification of Monte Carlo returns
R = returns_normalised(ep)                               # in (-1, 0)
v_opt.step(cross_entropy(value_net(o, lang), to_bins(R, 201)))

# 2. labels
A = R_n[t] + V(o[t+50]) - V(o[t])                        # R_n: sum of the 50 scaled rewards
I = (A > eps[task]) | is_correction

# 3. policy: ordinary flow matching with one more line of text
txt = lang + ("" if rand() < 0.3 else f" Advantage: {'positive' if I else 'negative'}")
eta = sample_eta(); a_eta = eta * a + (1 - eta) * noise
pi_opt.step(mse(net(o, txt, a_eta, eta), a - noise))

# 4. inference
v = net(o, lang, a, eta); vp = net(o, lang + " Advantage: positive", a, eta)
a = a + d_eta * (v + beta * (vp - v))
```

**Tests for the future code**
1. Two-action example: (0.8, 0.2) and (0.5, 0.5) with β = 2 gives (0.2, 0.8).
2. A robot that progresses exactly on average gets A = 0.
3. Toy: 1-D flow policy with two modes, reward only for the rarer one. After labelling and conditioning, its share must rise. Compare with M2.
4. With β = 1, the unconditional pass has no influence.
5. The value curve of a successful episode ends at 0, and that of a failed one in the lowest bin.

**Start small.** Test 3 in full: a two-mode 1-D flow model, 1,000 samples, a table as the "value function". It's 100 lines, and it contains the whole idea.

## Check yourself
1. What would happen if you labelled whole episodes with "success" and "failure", instead of using the advantage?
2. Why do the corrections get "positive" without asking the value function? When is that wrong?
3. All your data has A < ε. What does the model do if you then ask for "positive"?
