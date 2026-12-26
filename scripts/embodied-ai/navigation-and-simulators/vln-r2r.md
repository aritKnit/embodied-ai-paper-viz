# Vision-and-Language Navigation: "past the piano, then left"

**Paper:** Anderson et al., CVPR 2018, [arXiv:1711.07280](https://arxiv.org/abs/1711.07280)
**The question:** can an agent follow a route description that a person wrote for another person?
**By the end you can:** set up navigation as sequence-to-sequence, explain why copying the expert fails, and train with student forcing.
**Assumed:** LSTMs, attention, cross-entropy. **Built here:** navigation graphs, teacher versus student forcing, DAgger. Watch [Habitat](habitat.md) first; [BC-Z](../imitation-learning/bc-z.md) uses the same remedy.

Lines starting with `>` are narration, spoken word for word.

## 1. How people explain a way

> You're visiting somebody. "The bathroom? Go up the stairs, past the piano, through the archway, and it's the second door on the left. Stop before the mirror."
>
> Notice what's in there. No metres. No degrees. No coordinates. Instead: things. A piano, an archway. And an order: first this, then that. And something to stop you.
>
> To follow this, you have to do three things at once. Understand the words. Recognise the things. And keep track of which part of the sentence you've already done.
>
> The agent from the last video finds every point in the house. But "past the piano" isn't a point. It's a relation between a sentence and what's in front of your eyes at the moment. That's called grounding: a word gets its meaning from the world.

**On screen:** the sentence as a ribbon. A person walks through a house, and with every section, the matching piece of the ribbon lights up. Metres and coordinates are crossed out.

**Source:** Sec. 1. The example is ours in the style of the dataset (average length 29 words: Sec. 4.3).

## 2. From one panorama to the next

> They need real buildings, so they use Matterport. Ninety buildings, more than ten thousand panoramic photos. On average, every two metres and a quarter, somebody's put up a camera and photographed in all directions.
>
> Between the photos, there's nothing. You can only stand where a camera stood. So the world's a graph. Nodes are places, edges are "you can walk over there". On average, each has four neighbours.
>
> That's a simplification, and an honest one. The agent doesn't have to steer around chairs. It jumps from photo to photo. In return, every picture is a real photo, without rendering errors.
>
> The actions: turn left, turn right, look up, look down, by thirty degrees. Forward, to the neighbour that's in the middle of the picture. And stop. Six in all.

**On screen:** a floor plan becomes a net of dots and lines. The view jumps from dot to dot. Six buttons below.

```math
W_{t+1}=\{v_t\}\cup\{v_i\in V\mid \langle v_t,v_i\rangle\in E\ \wedge\ v_i\in P_t\}\qquad(P_t:\text{field of view})
```

**Source:** Sec. 3 (10,800 panoramas, 90 buildings, 2.25 m on average; 117 nodes per graph, degree 4.1), Eq. 1.

## 3. Twenty-one thousand walks

> Then they need sentences. They choose seven thousand paths, about ten metres long, four to six edges. For each one, three people watch the path as a flight through the building, and write down: how would you explain it to a robot?
>
> Over four hundred people, sixteen hundred hours. In the end, twenty-one and a half thousand descriptions.
>
> And because three people describe the same path, you can see how free language is. One writes: "leave the bedroom, turn right". The next: "go past the bed towards the hallway". Both right. Hardly a word in common.
>
> And they do something that every dataset should do. They keep entire buildings back. Eighteen are only used for testing. And there are two validations. One in buildings that were seen in training, but with new paths. And one in unknown buildings. The difference between these two numbers will tell the story of the paper.

**On screen:** a path from above. Three speech bubbles with completely different wordings. Then the ninety buildings are divided up: 61 for training, 11 and 18 behind glass.

**Source:** Secs. 4.2–4.4 (7,189 paths, 21,567 instructions). The two wordings are ours.

## 4. A translation

> How would you build that in twenty eighteen? It looks like translation. A sentence goes in, a sequence comes out. Only that the target language has six words: left, right, up, down, forward, stop.
>
> So an L S T M reads the sentence, and writes a vector for each word. A second one acts. It gets the current picture, squeezed into a vector by a finished image network, and its own last action.
>
> And before each decision, it asks the sentence: which words matter now? That's attention. In the hallway, "past the piano" lights up. After the piano, "through the archway". The attention wanders along the sentence, and is its bookmark.
>
> At the end, six numbers, softmax, one probability per action. So this is a policy as we know it. Categorical, with an exact log probability. Conditioned on a sentence, a picture, and its own history.

**On screen:** the sentence at the top, the walk below. A lamp wanders over the words, in time with the walk. On the right, six bars.

```math
c_t=\sum_i\alpha_{ti}\,\bar h_i,\qquad \tilde h_t=\tanh(W_c[c_t;h'_t]),\qquad \pi(a_t\mid x,o_{1:t},a_{1:t-1})=\text{softmax}(\tilde h_t)
```

**Source:** Sec. 5.1 (global general alignment after Luong; ResNet-152 features, mean-pooled). We leave out an output matrix, as the paper's notation does.

## 5. The teacher who holds your hand

> And how is it trained? For each place, the correct next action is known: the first step of the shortest path. So cross-entropy. Make the correct one more probable.
>
> The first way is called teacher forcing. The agent's led along the correct path, always. At each step, it's asked: what would you do? Then it's graded, and led on, no matter what it said.
>
> That's comfortable. And it's a trap. Because in training, it's never standing in the wrong place. It learns: at the piano, turn left. But what it does if it's accidentally walked past the piano, and is standing in the kitchen? It's never seen the kitchen.
>
> In the test, nobody's holding its hand. It makes one mistake, stands somewhere it doesn't know, and from there it makes the next one.
>
> You know this problem. It's the covariate shift from the imitation cluster, only with words. With an error rate of five percent, six decisions in a row are right in seventy-four percent of cases. And after the first mistake, the training no longer applies.

**On screen:** a path on rails. The agent is pulled along. Then the rails disappear, it takes one step to the side, and everything around it turns grey: "never seen".

```math
\mathcal L=-\sum_t\log\pi_\theta(a^*_t\mid x,o^*_{1:t}),\qquad (1-0.05)^6\approx0.74
```

**Source:** Sec. 5.2. The five percent are ours; real paths need more decisions, because turning counts as well.

## 6. Let the student walk

> The second way. Let the student walk by itself. At each step, draw an action from its own distribution, and carry it out. Wherever it ends up, there's a correct answer there, too: the shortest path from here to the goal.
>
> So it's allowed to go wrong. And it's told each time how to get out again. It learns from its own mistakes. In the literature on imitation, that's called DAgger. Here, it's called student forcing.
>
> What does it need? An expert that you can ask anywhere, not only on the right path. In a graph, that's free. Compute the shortest paths once, done. With a human teacher, it'd be exhausting. They'd have to sit next to it for thousands of hours.
>
> Look closely at the formula. Only one thing has changed. Not the loss, not the target. Only who decides where you're standing when you're asked.

**On screen:** the same floor plan. The agent wanders off, and at every node, a small green arrow shows the way back. Then the two formulas on top of each other, with the only difference marked.

```math
\text{teacher: } o_{t+1}\sim T(o_t,a^*_t)\qquad\text{student: } o_{t+1}\sim T(o_t,a_t),\ a_t\sim\pi_\theta;\qquad \text{loss in both: }-\log\pi_\theta(a^*_t\mid\cdot)
```

**Source:** Sec. 5.2 (equivalent to an online version of DAgger with constant sampling).

## 7. The numbers

> A success is stopping less than three metres from the goal. Chance alone manages sixteen percent.
>
> In known buildings: hand-holding twenty-seven percent, walking by yourself thirty-nine. The idea works.
>
> And in unknown buildings? Twenty and twenty-two. Hardly above chance. The advantage has nearly gone.
>
> So it isn't the walking that's missing. It's the seeing. The agent has learned what this piano looks like, in this living room. Not what a piano is. With sixty-one buildings, there's too little variety for that. The loss on unknown buildings stops falling early, while it carries on getting better in the known ones. Overfitting, in its purest form.
>
> And humans? Eighty-six percent. With the same pictures, and the same six buttons. So the task can be solved. The gap is sixty-six points wide.

**On screen:** four bars in two groups, known and unknown. A dashed line at 16 for chance. Then, far above, the human at 86.

**Source:** Table 1 (seen 27.1 / 38.6; unseen 19.6 / 21.8; random 15.9 / 16.3; test: 20.4 against human 86.4), Fig. 7.

## 8. A look at the metric

> One more number, that says a lot. "Oracle success". It asks: did the agent get near the goal at some point, even if it walked past?
>
> In known buildings, fifty-three percent. Real success: thirty-nine. So in every seventh walk, it was there, and didn't notice. It didn't know that it should stop.
>
> Stopping is a decision like any other, and it's the most expensive one. In the cross-entropy, it appears once per walk, among a dozen others. The agent barely practises it. In Habitat, it was the same.
>
> And something the metric doesn't see. If you arrive, but by a completely different route from the one described, it still counts as a success. For a visitor, that's fine. As a measurement of understanding language, it's a gap. Later work closed it, by comparing the paths as well.

**On screen:** a walk that passes right through the goal circle, and out again. Two counters: oracle ✓, success ✗. Then a second path with a big detour, which also counts.

**Source:** Table 1 (38.6 against 52.9), Sec. 4.4. The remark on later metrics refers to work outside this paper (e.g. path-fidelity scores); cite before animating.

## 9. What became of it

> The paper hardly solves anything. It asks. It puts down a task in such a way that everybody can measure themselves against it. Language that nobody simplified. Real buildings. A locked-away test.
>
> And the answers came. Models that look at the whole panorama. Models that practise with descriptions they've written themselves. And in the end, large models that have already read what a piano is. The gap to the human's become small.
>
> Keep the core idea of the training, because you'll need it for every robot. Let the student walk, and correct it wherever it ends up. In B C Z, there was a person with their thumb on a button. In HIL-SERL, a joystick. Here, it's a shortest path. It's always the same sentence: learn from the places that your own mistakes take you to.
>
> And the agent still can't touch anything. "Go to the kitchen" works. "And heat up the soup" doesn't. One video's left.

**On screen:** three small scenes with the same diagram: thumb, joystick, shortest path. Then a pot on the stove, just out of reach.

**Source:** Sec. 6; see [ALFRED](alfred.md). The overview of later work is ours.

## Maths sheet

**M1. Sequence model.** Section 4. log π(a_{1:T}|x) = Σ log π(a_t|x, o_{≤t}, a_{<t}).

**M2. Error growth.** Copying: up to O(εT²) mistakes; with DAgger O(εT) (Ross et al. 2011), if the expert can recover cheaply.

**M3. Expert everywhere.** a*(v) = first action towards argmin over neighbours of [w(v, u) + d(u, v*)]. All d(·, v*) with one Dijkstra from the goal.

**M4. Mixture.** Scheduled sampling: teacher with probability β, student with 1 − β. β = 1 is teacher forcing, β = 0 student forcing. In the paper, β = 0 was the best.

**M5. Measures.** Error e = d(v_T, v*); success e < 3 m; oracle: min_t d(v_t, v*) < 3 m.

**M6. Uncertainty.** 21.8% on 2,349 instructions: ±0.9 points (one standard error), but the instructions share only 11 buildings, so the real one is larger.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Words | lower case, at least 5 occurrences, order reversed | Sec. 5.2 |
| Sizes | LSTM 512, words 256, actions 32 | Sec. 5.2 |
| Eye | ResNet-152 on ImageNet, frozen features | Sec. 5.1 |
| Image | 640 × 480, vertical field of view 60° | Sec. 5.2 |
| Training | Adam with weight decay, batch 100, dropout 0.5 | Sec. 5.2 |
| Splits | 14,025 / 1,020 (known) / 2,349 (unknown) / 4,173 (test) | Sec. 4.4 |
| Learning rate, number of iterations | **not in our extraction** | n/a |

```python
def episode(x, start, goal, mode):
    ctx, h = encoder(x);  v, a_prev, loss = start, BOS, 0
    for t in range(max_steps):
        h, att = decoder(cat(image_feat(v), emb(a_prev)), h, ctx)
        logits = out(att);  a_star = expert(v, goal)              # shortest path from HERE
        loss += F.cross_entropy(logits, a_star)
        a = {"teacher": a_star,
             "student": Categorical(logits=logits).sample(),
             "test":    logits.argmax()}[mode]
        if a == STOP: break
        v, a_prev = env.step(v, a), a
    return loss, dist(v, goal) < 3.0
```

"Forward" must be masked when no neighbour is in view.

**Tests for the future code**
1. The expert reaches the goal from any node, along the shortest path (100% success).
2. With "teacher", the walk is independent of the network's weights.
3. Replace the sentence with a random other one: success must fall. If it doesn't, the language isn't being used.
4. Replace the images with zeros. Same question for the eye.
5. Report known and unknown buildings separately, always.

**Start small.** A graph with 30 rooms, each with two random objects. Sentences from a template: "go past the {piano} to the {lamp}". Train both ways, and draw the error over the length of the path.

## Check yourself
1. Why does student forcing hardly help in unknown buildings?
2. What would an expert have to look like if you wanted to train student forcing on a real robot?
3. Construct a walk with success = 1 that has completely ignored the instruction.
