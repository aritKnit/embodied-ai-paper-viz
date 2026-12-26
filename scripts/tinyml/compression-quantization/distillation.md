# Distillation: learn from the wrong answers

**Paper:** Hinton, Vinyals, Dean (Google), 2015, [arXiv:1503.02531](https://arxiv.org/abs/1503.02531)
**The question:** what does a large network know that isn't in the labels?
**By the end you can:** derive the distillation loss with its T², explain dark knowledge, and use a teacher for policies.
**Assumed:** softmax, cross-entropy. **Built here:** temperature, soft targets, the gradient in the limit of high temperatures. No earlier script needed.

Lines starting with `>` are narration, spoken word for word.

## 1. Caterpillar and butterfly

> A caterpillar has one task: eat. A butterfly has another: fly. They're the same animal, but no one expects the same body to be good at both.
>
> With networks, we're strangely stubborn about this. For learning, you want something large. Lots of capacity, a whole ensemble perhaps, ten networks that vote. For the application, you want something small, on a phone, in a drone. But we train the small one in the same way as the large one: with the same data and the same labels.
>
> This paper says: let the caterpillar eat first. Take everything that it's learned, and pour it into a small body.
>
> The only question is: what do you pour? The weights don't fit. So what is the knowledge of a network, if it isn't its weights?

**On screen:** a thick caterpillar munches its way through a pile of data. Then a chrysalis, then a small butterfly. The question: what's carried over?

**Source:** Sec. 1 (the comparison with insects is from the paper).

## 2. What the label doesn't say

> Show a trained network a two. It says: two, almost certainly. It might also say: three, with a millionth. Seven, with a billionth.
>
> You'd normally throw that away. The answer's two, done. But look at it. For this two, a three is a thousand times more likely than a seven. For another two, with a different stroke, it's the other way round. The network's telling you: this two looks a bit like a three. That one looks a bit like a seven.
>
> That isn't in any label. The label says: two, everything else equally wrong. As if a dog were just as unlike a cat as it is unlike a lorry.
>
> In the wrong answers, there's the similarity between things. Hinton has called it dark knowledge. It's there, but it's invisible, because the numbers are so tiny.

**On screen:** two handwritten twos. Under each, ten bars, one of them at the top. A magnifying glass on the bottom: in the first one, "3" stands out, in the second, "7".

**Source:** Secs. 1, 2 (the example with the 2, 3 and 7 is from the paper; the name "dark knowledge" comes from Hinton's talks on it).

## 3. Turn up the heat

> How do you make it visible? With temperature.
>
> A network calculates raw scores first, logits. Ten for dog, six for cat, one for lorry. The softmax turns them into probabilities. Ninety-eight percent, one point eight, zero point zero one.
>
> Now divide the scores by a number T before that. With T equal to four, you get: sixty-eight, twenty-five, seven. Suddenly, you can see that a cat is closer to a dog than a lorry is. With T equal to twenty: forty-one, thirty-three, twenty-six. Now it's nearly washed out.
>
> It's the same knowledge each time. The order never changes. Temperature only decides how loudly the quiet voices speak. You can measure that, as the entropy of the answer: zero point one three bits at T equal to one. One point one five at four.

**On screen:** three bars, 98.2 / 1.8 / 0.01. A dial for T is turned up. The bars level out: 68 / 25 / 7, then 41 / 33 / 26.

```math
q_i=\frac{\exp(z_i/T)}{\sum_j\exp(z_j/T)},\qquad z=(10,6,1):\ \ T{=}1:(.982,.018,.0001),\quad T{=}4:(.68,.25,.07)
```

**Source:** Sec. 2, Eq. 1. The numbers are ours.

## 4. The loss

> Now the training. The student sees a picture. The teacher sees the same picture. Both calculate with the high temperature. The student's supposed to hit the teacher's distribution. Cross-entropy, as always, only that the target isn't a single class, but the whole soft distribution.
>
> If you've got real labels, take them as well. A second cross-entropy, at the normal temperature. With clearly less weight.
>
> After the training, the temperature's turned back to one. In operation, the student's a perfectly normal, small network.
>
> And then there's a T squared in the formula, that everyone copies, and hardly anyone explains. Let's do that now.

**On screen:** two networks, a large one and a small one, the same picture. Both with the dial at T. Between their bars, the first loss. From the student at T = 1, a second line goes to the label.

```math
\mathcal L=T^2\cdot\text{CE}\big(p^{T}_{\text{teacher}},\,q^{T}_{\text{student}}\big)+\lambda\cdot\text{CE}\big(y,\,q^{1}_{\text{student}}\big)
```

**Source:** Sec. 2.

## 5. Where does T squared come from?

> The gradient of a cross-entropy with a softmax is always the same: what I said, minus what I should have said. With temperature, there's a one over T in front, because the score's divided by T.
>
> Now make T large. Then all the exponents are small. And e to the power of a small number is about one plus the number. If you insert that, a second one over T drops out. The gradient becomes: student's score minus teacher's score, divided by the number of classes, and by T squared.
>
> Two insights are in there. First: at a high temperature, the gradient gets smaller by T squared. If you didn't multiply by it, then the second part of the loss, with the labels, would suddenly be dominant. And each time you changed T, the balance would be upset.
>
> Second: in the limit, distillation's nothing but a squared error between the raw scores. So a method that others had already used is a special case. The temperature decides between the two. A low one says: get the top right. A high one says: get everything right, even the most absurd alternatives.

**On screen:** the derivation, line by line. Then two networks with their raw scores as bars, and between them, springs: ½(z − v)².

```math
\frac{\partial C}{\partial z_i}=\frac1T(q_i-p_i)\ \xrightarrow{T\to\infty}\ \frac{1}{NT^2}(z_i-v_i)\qquad(\text{with }\textstyle\sum z=\sum v=0)
```

**Source:** Sec. 2.1, Eqs. 2–4 (the earlier method: Caruana and colleagues).

## 6. The student that had never seen a three

> Now the experiment that makes the paper famous. Digits. The large network makes sixty-seven mistakes in the test. A small one, trained normally: a hundred and forty-six. The small one with the teacher's soft answers: seventy-four.
>
> Then they get nasty. They take all the threes out of the student's training. It's never seen a three. Not one.
>
> In the test, it recognises ninety-eight point six percent of the threes.
>
> How? Because the teacher spoke of threes the entire time. "This two looks a bit like a three. This eight, too." From thousands of such side remarks, the student's put together what a three is. Like a child who's never seen a zebra, but has heard ten times: like a horse, with stripes.
>
> They only had to correct one thing: it said "three" too rarely, because it thought threes were rare. One single number, the bias.

**On screen:** the training pile, all the threes fly out. The student sees twos and eights, with little shadows of threes. Then the test: a three, and it gets a tick. A counter: 98.6%.

**Source:** Sec. 3 (teacher 67, student 146, distilled 74 errors with T = 20; without threes 206 errors, 109 after raising the bias by 3.5; the 98.6% holds after that correction).

## 7. Ten heads in one

> With speech, on a system close to a real product. A network with eighty-five million parameters: fifty-eight point nine percent of the sound snippets correct. Ten of them, that vote: sixty-one point one. But ten times the cost, that's out of the question.
>
> A single one that learns from the ten: sixty point eight. So over eighty percent of the gain has been preserved, in one body.
>
> And another experiment that's important for anyone with little data. Take only three percent of the recordings. With hard labels, the network learns by heart, and collapses to forty-four and a half. With soft ones: fifty-seven. Almost as much as with all the data.
>
> A soft answer contains far more information than a hard one. A label's one number. A soft one says something about all of the classes. That's like the difference between "wrong" at the edge of a homework book and a sentence that explains why.

**On screen:** ten heads merge into one: 61.1 → 60.8. Then the 3% experiment: two curves, one shoots up in training and falls in the test, the other stays calm.

**Source:** Table 1 (word error rate 10.9 → 10.7 for both), Table 5 (58.9 / 44.5 / 57.0).

## 8. From the classifier to the policy

> Now to our own field. A policy is a distribution over actions. So you can distil it as well.
>
> You've already seen that, more often than you'd think. The robot dog: a teacher that knows the ground, and a student that only feels its joints. The student learned the teacher's actions.
>
> But with a policy, there's a trap. The student makes mistakes, and lands in situations that the teacher never visits. So you mustn't only collect data along the teacher's path. Let the student walk, and ask the teacher at every place: what would you do here? You know the name: DAgger.
>
> And there's a gain, too. A recorded demonstration says: go left. A teacher policy says: seventy percent left, thirty right, on no account straight on. In front of an obstacle, that's exactly the knowledge that you want to have.

**On screen:** an obstacle. The demonstration: one arrow to the left. The teacher: two arrows, with weights, and a red cross in the middle. Then the student's own walk with question marks, and the teacher whispers at each one.

```math
\min_\theta\ \mathbb E_{s\sim d^{\pi_\theta}}\Big[D_{KL}\big(\pi_{T}(\cdot\mid s)\,\|\,\pi_\theta(\cdot\mid s)\big)\Big]
```

**Source:** our transfer; see [ANYmal on rough terrain](../../robot-rl/sim-to-real/lee-terrain-2020.md), [Policy maths](../../foundations/policy-math.md).

## 9. The knowledge of a network

> Let's go back to the question. What's the knowledge of a network? Not its weights. They're only one way of writing it down.
>
> The paper suggests: the knowledge is the mapping. From an input to an entire distribution over answers. Whoever has the same mapping knows the same. No matter how large the head is.
>
> There are limits. A student that's too small can't hold everything. Then a medium temperature's better, so that it leaves out the unimportant bits. And the best T has to be found by trying. In the paper, it's something between one and twenty.
>
> The main thought fits in one sentence: if you want to learn from somebody, then don't just ask for the solution. Ask what they almost would have said.

**On screen:** two completely different networks, with the same curve of answers. Then the dog again, with "cat 25%", which is circled.

**Source:** Secs. 1, 3, 4, 8.

## Maths sheet

**M1. Gradient.** C = −Σp_i log q_i ⇒ ∂C/∂z_i = (q_i − p_i)/T.

**M2. High T.** e^{z/T} ≈ 1 + z/T; with zero means: q_i − p_i ≈ (z_i − v_i)/(NT). Together with M1: (z_i − v_i)/(NT²).

**M3. CE and KL.** CE(p, q) = H(p) + KL(p‖q). H(p) doesn't depend on the student: same gradient.

**M4. Entropy of the target.** For z = (10, 6, 1): 0.13 bits at T = 1, 1.15 at T = 4, 1.56 at T = 20 (maximum log₂3 = 1.585).

**M5. Changed class frequencies.** Leaving out a class shifts its bias. Remedy: raise the bias (paper: +3.5, chosen on the test set to optimise the overall result; do it on validation data).

**M6. Policies.** Forward KL(π_T‖π_θ): covers all modes. Reverse KL: chooses one. Gaussians with the same σ: ‖μ_T − μ_θ‖²/(2σ²). For categorical and Gaussian policies, both distributions are explicit, so log π is available.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Teacher (digits) | 2 × 1200 ReLU, dropout, shifted images | Sec. 3 |
| Student | 2 × 800 ReLU, without regularisation | Sec. 3 |
| T | 20 (digits, 800 wide); 2.5–4 for 30 wide; 1, 2, 5, 10 tried (speech) | Secs. 3, 4 |
| Weight of the labels | 0.5 relative (speech); "considerably lower" (general) | Secs. 2, 4 |
| Optimiser, learning rate | **not in our extraction** | n/a |

```python
def distill_loss(zs, zt, y, T=4.0, lam=0.1):
    soft = F.kl_div(F.log_softmax(zs/T, -1), F.softmax(zt/T, -1), reduction="batchmean")
    return T*T * soft + lam * F.cross_entropy(zs, y)

for x, y in data:
    with torch.no_grad(): zt = mean([m(x) for m in teachers])      # averaging logits = geometric mean
    loss = distill_loss(student(x), zt, y);  loss.backward(); opt.step()
```

T = 4 and λ = 0.1 are our starting values.

**Tests for the future code**
1. z = (10, 6, 1): T = 4 gives (0.679, 0.250, 0.072).
2. For T = 100, the gradient of the soft part (with T²) is almost equal to (z − v)/N (after centring).
3. If the student is a copy of the teacher, the soft loss is 0.
4. Train without the digit 3 and with a corrected bias: well over 90% of the threes recognised.
5. Policy: behaviour cloning with hard actions against soft ones, at an obstacle with two ways around it.

**Start small.** Section 6 on MNIST. It takes ten minutes, and it's hard to believe until you've done it yourself.

## Check yourself
1. Why does the distilled student with T = 1 learn little more than one with labels?
2. Your teacher is wrong in 5% of cases. What does the student learn from those?
3. You want to distil a diffusion policy, which has no log π. What would you match instead?
