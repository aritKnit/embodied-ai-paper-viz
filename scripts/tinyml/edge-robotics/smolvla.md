# SmolVLA: a robot brain from the hobby room

**Paper:** Shukor et al. (Hugging Face and others), 2025, [arXiv:2506.01844](https://arxiv.org/abs/2506.01844)
**The question:** can a model that you can train on a single graphics card keep up with ones that are ten times its size, and what do you do when it's thinking too slowly?
**By the end you can:** explain the action expert with flow matching, calculate when to ask for the next chunk, and judge community data.
**Assumed:** π0 in outline, flow matching from the foundations. **Built here:** cutting a VLM in half, asynchronous inference, queue thresholds. Watch [π0](../../embodied-ai/vla-foundation-models/pi0.md) and [TinyVLA](tinyvla.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Two arms from the printer

> There's a robot arm that you can print yourself. Six small motors, a few cables, a couple of hundred dollars for a pair. Hundreds of people have built one. In kitchens, in student flats, in schools.
>
> And they do what you do with a new toy. They try things out, record them, and put the recordings on the internet. "Put the Lego brick into the box." "Pick up the pen."
>
> That's a treasure. And a mess. Every table looks different. One calls the camera "top", the next one "cam underscore two". The description reads "task one", or "asdf".
>
> The big models come from companies with their own robot halls. This paper asks: could you make something from the kitchen recordings? A model for everybody, by everybody? Small enough that you can train it at home?

**On screen:** a wall of many small video windows, different kitchens, tables, light. Under them, labels: "top", "cam_2", "asdf". They flow together into a model.

**Source:** Secs. 1, 3.2 (SO-100 arm). The price is a rough figure of ours; check it before animating.

## 2. Tidying up is half of the work

> Before any learning, somebody has to tidy up. Four hundred and eighty-one data sets are left after sorting. Almost twenty-three thousand recordings. Ten and a half million pictures.
>
> For comparison: OpenVLA had almost a million recordings. That's forty times more.
>
> The descriptions are rewritten by another model. It looks at a few pictures, and formulates a clean sentence: "Pick up the cube, and place it in the box." The cameras are sorted by hand: from the top, from the wrist, from the side. Always in the same order.
>
> Does it help? They train once with and once without the kitchen recordings. Without: fifty-two percent success in real tasks. With: seventy-eight.
>
> So twenty-six points, from data that nobody had recorded for this purpose. Remember that, if you're about to throw away your old recordings.

**On screen:** the chaos of windows gets sorted, the labels turn into proper sentences. A bar rises from 51.7 to 78.3.

**Source:** Secs. 3.2, 4 (481 data sets, 22.9K episodes, 10.6M frames; ablation without pre-training on community data).

## 3. Half a head is enough

> The head's a small vision-language model. And then they save, in three places.
>
> First: the picture. The original cuts it up into many tiles, and turns it into very many tokens. Here, there's only one picture, and it's folded up until sixty-four tokens are left. Do you need every letter on a label in order to pick up a cube? No.
>
> Second: the depth. The language model has thirty-two layers. They take the first sixteen, and throw away the rest. The accuracy hardly changes: from eighty point three to seventy-eight and a half.
>
> Why does that work? The rear layers of a language model are there to choose the next word. The robot doesn't want to say a word. It wants to know where the cube is. And that's already in the middle.
>
> And third: freeze it. Nothing in the head's changed.

**On screen:** the picture folds up into 8 × 8 tokens. The stack of 32 layers is sawn through in the middle. The upper half falls off: "next word". The lower one gets ice crystals.

```math
512\times512\ \text{pixels}\to64\ \text{tokens}:\qquad 32\to16\ \text{layers}:\ 80.3\to78.5\%
```

**Source:** Sec. 3.1, ablation on layers (8/16/24/32: 75.0/78.5/79.5/80.3). The explanation about the rear layers is ours, in line with the authors' reasoning.

## 4. The expert next door

> Beside the frozen head, there's a second, narrower network. The action expert. A hundred million parameters. It's the only thing that learns.
>
> It looks over the head's shoulder. Layer by layer, it asks: what do you see? That's cross-attention. In between, it talks to itself: does step twenty of my movement fit with step nineteen? That's self-attention.
>
> The two alternate. Only asking: seventy-nine percent. Only talking to itself: seventy-four and a half. Both in turn: eighty-five and a half.
>
> And a detail that I like. In the conversation with itself, each step may only look at the earlier ones, not at the later ones. That was seven points better. A movement has a direction in time.
>
> As a mouth, it uses flow matching, just like pi zero. Start with noise. Ask ten times: in which direction? And take a small step each time. In the end, there are fifty actions, one and a half seconds of movement.

**On screen:** two stacks next to each other: the left one frozen, the right one glowing. Arrows alternate: across (asking), and within (talking to itself). Then noise, that flows into a trajectory in ten steps.

```math
x_\tau=\tau\,\epsilon+(1-\tau)\,A,\quad u=\epsilon-A,\qquad \mathcal L=\big\|v_\theta(x_\tau,\tau,o)-(\epsilon-A)\big\|^2,\qquad x_{\tau-0.1}=x_\tau-0.1\,v_\theta
```

**Source:** Sec. 3.1 (expert at 0.75 width, about 100M of 450M parameters; chunk of 50; 10 steps), ablations. The direction of τ is written in a consistent form here: τ = 1 is noise, τ = 0 the action. The paper prints x_τ = τA + (1 − τ)ε together with the target ε − A. With that x_τ, the derivative would be A − ε, so one of the two has a flipped sign or a flipped τ; check the released code.

## 5. The robot freezes

> Now the problem that every one of these models has. The robot calculates fifty steps. Then it executes them. Then it calculates again. And while it's calculating, it stands still.
>
> You can see that in many videos. Move. Freeze. Move. Freeze.
>
> And there's something worse than the freezing. While it's executing the fifty steps, it's blind. One and a half seconds. If someone nudges the cube in that time, it grabs at nothing.
>
> Of course, you could ask more often. After ten steps, for example. That makes it more attentive: in the test, eighty-two point eight instead of fifty-one point eight percent. But then it freezes five times as often.
>
> So attentive, or fluid? It seems that you have to choose. Unless you ask the question differently. Who actually says that thinking and moving have to take turns?

**On screen:** a timeline: blue blocks "move", grey blocks "think". In the grey ones, the arm stands still. Someone nudges the cube, the arm grabs at nothing.

```math
50\cdot33\ \text{ms}\approx1.65\ \text{s blind},\qquad \text{executed steps }50\to10:\ 51.8\to82.8\%
```

**Source:** Secs. 3.3, 4, ablation on the number of executed steps (1: 80.3, 10: 82.8, 30: 70.8, 50: 51.8).

## 6. Think while you're moving

> You do that yourself, all the time. While your hand's still moving towards the cup, you're already planning what comes next.
>
> So: two processes. One moves the arm, and always takes the next action from a queue. The other one looks and thinks. As soon as the queue's down to a certain level, the robot sends off a new picture. And goes on moving, with what it's still got.
>
> When does it have to ask? Before the queue's empty. If thinking takes three hundred milliseconds, and an action lasts thirty-three, then it uses up nine actions while waiting. So ask at the latest when there are nine left. Nine out of fifty: eighteen percent.
>
> Their example takes seventy. That means asking very early. That means that it often gets a fresh plan. When the new plan arrives, it overlaps with the old one. The overlapping steps are combined.
>
> You know this from kitchens: you put the next pot on before the first one's empty.

**On screen:** a queue of 50 little boxes, it shrinks from the left. At a mark, a question flies off to the computer. The arm goes on moving. The answer comes, and lands on the rest of the queue.

```math
g\ \ge\ \frac{\mathbb E[\ell]/\Delta t}{n}:\qquad \frac{0.3/0.033}{50}\approx0.18
```

**Source:** Sec. 3.3 (threshold g on the remaining queue, Δt = 33 ms, g = 0.7 is the paper's example; the value in the real runs isn't stated). The 300 ms are ours. A filter ignores new pictures that hardly differ from the last ones, unless the queue is empty.

## 7. What does it bring?

> The success hardly differs: seventy-three with the new way, seventy-eight with the old. The paper doesn't say how many attempts are behind that, so don't read too much into five points.
>
> But the time! Per task, nine point seven seconds instead of thirteen point seven five. In one minute, nineteen cubes instead of nine.
>
> The same model. The same computer. Not a single weight changed. Only the order. And there it is again, the thought of the entire domain. Patches in MCUNet version two. Gradients that are used immediately. And now a robot that thinks and moves at the same time.
>
> And there's one more gain. The thinking no longer has to happen on the robot. If it's allowed to take a moment, then the computer can be somewhere else in the house, connected by a network.

**On screen:** two robots next to each other, with a clock. The left one freezes again and again. The counters: 9 and 19 cubes.

**Source:** Sec. 4 (asynchronous against synchronous: 73.3 against 78.3%, with partial credit for grasping and placing; 9.7 against 13.75 s; 19 against 9 cubes).

## 8. How good is it, honestly?

> In reality, with three tasks on the printed arm: seventy-eight percent. Pi zero, with over three billion parameters: sixty-two. ACT, tiny, and trained only for each task: forty-eight.
>
> In simulation: with one well-known test, a touch better than pi zero. With the other one: fifty-seven against forty-eight.
>
> But look closely. The arm in the test is the arm from the training. Pi zero comes from other robots. On its home ground, everybody's strong.
>
> It's got a single type of robot in its head. The tasks are short: pick up, put down. And it only imitates. If all the demonstrators are clumsy, then it's clumsy as well.
>
> It's an existence proof, not a final result. With four hundred and fifty million parameters and kitchen recordings, you can play along. Two years earlier, hardly anybody would've believed that.

**On screen:** three bars: 78.3, 61.7, 48.3. Then a sign over the pitch: "home game". On the edge of the picture, three locked doors: "other robots", "long tasks", "reinforcement".

**Source:** Tables in Sec. 4 (real SO-100: 75/90/70 per task; LIBERO 87.3 against 86.0; Meta-World 57.3 against 47.9), Sec. 5 (limitations). The home-game remark is ours.

## 9. The circle closes

> This is the last film in the series. So let's look back for a moment.
>
> At the beginning, there were robots that learned a single movement from pixels. Then ones that understood sentences. Ones that dreamed, before they acted. Ones that stumbled in simulation, so that they'd be able to walk outside. And next to them, unnoticed by many, the people who squeezed networks into a quarter of a megabyte.
>
> Here, the two roads meet. A model that sees, reads and moves. That you can train at home. Whose best trick isn't a layer, but a queue.
>
> And it's still a thousand times too large for the chip in the drone. The space in between is empty. As it was in twenty eighteen, between the phone and the microcontroller.
>
> You know what usually happens to a space like that. Somebody sits down, and asks what of it is really necessary. Perhaps that's you.

**On screen:** the map of all the papers in the charter, as points in three colours. Lines run between them. The camera flies towards an empty spot between "SmolVLA" and "PULP-DroNet". It stays empty. A cursor blinks.

```math
\frac{450\ \text{MB (int8)}}{0.5\ \text{MB}}\approx900
```

**Source:** synthesis ours; map: [CHARTER.md](../../../CHARTER.md).

## Maths sheet

**M1. Flow matching.** x_τ = τε + (1 − τ)A, dx/dτ = ε − A. Backwards from τ = 1 to 0 with Euler: x ← x − Δτ·v. Derivation in [Policy maths](../../foundations/policy-math.md).

**M2. Threshold.** While waiting: ℓ/Δt actions consumed. No idling if g·n ≥ ℓ/Δt. With fluctuating ℓ, use a high quantile instead of the mean.

**M3. Age of the plan.** The picture on which an executed action is based is between ℓ and ℓ + (steps between two requests)·Δt old. A high g reduces the second part, never the first.

**M4. Overlap.** a = w·a_new + (1 − w)·a_old for the same point in time. For two different modes, this averages wrongly (left and right); then it's better to take the new one.

**M5. Is log π available?** As with every flow: only through the integral of the divergence. Not used here. Training: pure imitation.

**M6. Statistics.** Check the number of attempts before drawing conclusions from 73 against 78. With n = 60 per side: σ of the difference ≈ 7.8 points.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Head | SmolVLM-2, first 16 layers, frozen, 64 tokens per picture (512 × 512) | Sec. 3.1 |
| Expert | width 0.75, cross- and causal self-attention alternating, about 100M | Sec. 3.1 |
| Actions | chunk 50, 10 steps of flow matching | Secs. 3.1, 4 |
| Training | 200,000 steps, batch 256, AdamW (0.9, 0.95), 1e-4 → 2.5e-6 cosine, warm-up 100 | Sec. 4 |
| Computing | about 30,000 GPU hours for the project; the model itself can be trained on one GPU | Sec. 4 |
| Queue | Δt = 33 ms, g = 0.7 as an example; how overlapping steps are combined: **not stated** | Sec. 3.3 |

```python
def loss(model, o, A):
    tau, eps = beta_tau(len(A))[:, None, None], randn_like(A)
    return mse(model.expert(tau*eps + (1 - tau)*A, tau, model.vlm(o)), eps - A)

def robot_loop(server, g=0.7, n=50, dt=0.033):
    queue, t, pending = {}, 0, False                          # queue: time step -> action
    while running:
        for t0, chunk in server.poll():
            pending = False
            for i, a in enumerate(chunk):
                if t0 + i >= t: queue[t0 + i] = blend(queue.get(t0 + i), a)
        left = sum(k >= t for k in queue)
        if left / n < g and not pending: server.send(t, observe()); pending = True
        if t in queue: execute(queue.pop(t)); t += 1          # otherwise: idle, count it
        sleep_until_next(dt)
```

**Tests for the future code**
1. Flow matching: with a perfect v = ε − A, the starting noise ends up exactly at A after 10 steps.
2. The queue: ℓ = 0.3 s, n = 50. With g = 0.18, there's practically no idling, with g = 0.1, there is.
3. Actions whose time has already passed are never executed.
4. Synchronous against asynchronous with a moving target: compare the time and the error.
5. The expert's causal mask: changing step 20 doesn't affect the outputs of steps 1–19.

**Start small.** The queue without any model: a fake server with an adjustable delay, and a point that follows a moving target. This is an animation, a test, and later the real runtime.

## Check yourself
1. Your model needs 800 ms. What's the smallest g for n = 50, and how old are the pictures on which the actions are based?
2. Why does the first half of a language model suffice for the robot, but not for a chat?
3. What would be the first thing that you'd change in order to get this model onto a chip with 8 MB?
