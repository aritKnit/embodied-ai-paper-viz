# AI2-THOR: a house where things react

**Paper:** Kolve et al. (Allen Institute for AI), 2017, revised 2022, [arXiv:1712.05474](https://arxiv.org/abs/1712.05474)
**The question:** what does a simulated world need, so that an agent can learn to act in it and not only look at it?
**By the end you can:** describe an environment as a POMDP with an event API, choose the right level of abstraction for actions, and measure simulator speed honestly.
**Assumed:** Python, basic RL loop. **Built here:** simulators as transition functions, action abstraction, procedural worlds. The [policy maths](../../foundations/policy-math.md) script has the MDP.

Lines starting with `>` are narration, spoken word for word.

## 1. The photograph that you can't open

> Twenty seventeen. Computer vision is having its best years. A network looks at a photo and says: fridge. With ninety-something percent certainty.
>
> Now ask it: what's inside? It can't know. The photo shows a closed door. A person would walk over and open it. That takes two seconds.
>
> In a dataset of photos, there's no "walk over". Each picture is one glance, that somebody else has chosen. Nothing you do changes anything.
>
> But most of the questions that a robot has are of exactly this kind. Where's the cup? Perhaps in the cupboard. Is the stove hot? Is this drawer empty? You don't answer them by looking harder. You answer them by acting. So what we need isn't a larger pile of photos. We need a house.

**On screen:** a photo of a kitchen, with a label "fridge 0.97". A hand tries to open the door, and slides off the paper. Then the photo gets depth, and the door swings open.

**Source:** Sec. 1 (motivation); the fridge example is ours.

## 2. What a simulator really is

> Let's strip it down. What does a learning agent need from a world? Three functions.
>
> First, reset. Put me somewhere. Second, step. I give you an action, and you tell me what I see now. Third, somebody has to say how well I'm doing.
>
> You know this already. It's the decision process from the foundations. A state, an action, a next state. The simulator is the transition function, written as a programme instead of as a formula.
>
> And there's an important split. The programme knows everything. Where each cup is, whether the fridge is open, how full the mug is. The agent only gets a picture. The full state on one side, the observation on the other. That gap makes it a partially observable problem. And it's a gap on purpose: we could remove it, but then we'd be training an agent for a world that doesn't exist.

**On screen:** two rooms with a wall between them. On the left, the simulator with a long table of facts. On the right, the agent with a single image. Through a slot, an action goes one way, and a picture the other.

```math
s_{t+1}=T(s_t,a_t),\qquad o_t=\text{render}(s_t),\qquad \pi(a_t\mid o_{1:t})
```

**Source:** Secs. 2.1, 2.7. The paper calls the returned bundle an "Event": images plus metadata.

## 3. How big is an action?

> Now the most interesting decision. What should an action be?
>
> You could make it physical. Seven joint angles, thirty times a second. Then picking up a cup is several hundred decisions, and the agent will spend a year on learning to grasp. If your research question was "where do people keep cups?", you'll never get there.
>
> Or you make it abstract. "Pick up." One decision. The cup jumps into the hand, if it's visible and near enough. That's cheating, physically. But now you can study the planning.
>
> The authors decided not to decide. There are several layers. Abstract: open, pick up, put down, throw. An arm with joints, if you want to study reaching. And beneath it, plain forces.
>
> Remember this as a rule. The level of abstraction isn't a detail of the software. It decides which question you can ask.

**On screen:** one cup, three times. On the left: "Pickup", a single button. In the middle: an arm with sliders. On the right: arrows with newtons. Under each one, the number of decisions, 1, tens, hundreds.

**Source:** Secs. 2.3, 2.4, Fig. 6. The numbers of decisions are our orders of magnitude.

## 4. Things with a memory

> What makes a house a house? That things have a state, and that states affect each other.
>
> The mug is empty. Put it under the coffee machine, switch the machine on. Now it's full. Nobody has written a rule for the agent: "goal: full mug". It follows from the rules of the objects.
>
> The state changes are a short list. Open, cook, break, slice, switch on, fill, use up, get dirty. Every type of object knows which of these apply to it. An apple can be sliced. A television can break. A sofa can do nothing.
>
> And some are one-way streets. You can't unslice an apple. For learning, that's a big difference. In a maze, every mistake can be undone, you simply go back. Here, there are actions after which the task has become impossible. An agent that explores at random will discover this the hard way.

**On screen:** an apple with a little table: sliced: no, cooked: no. A knife comes, and "sliced" flips to yes, with a padlock. Then the chain mug → coffee machine → full.

```math
s=\{(\text{pose}_i,\ \text{open}_i,\ \text{sliced}_i,\ \text{filled}_i,\dots)\}_{i=1}^{N},\qquad \text{sliced}: 0\to1\ \text{only}
```

**Source:** Secs. 2.4, 2.6, 2.7. The list of states follows Sec. 2.4; irreversibility is our emphasis.

## 5. How many houses are enough?

> The first version had a hundred and twenty rooms, built by artists by hand. Kitchens, bathrooms, bedrooms, living rooms. Beautiful ones. So agents were trained in them. And they learned these hundred and twenty rooms by heart.
>
> We know this story from the robot dogs, and from the hand with the cube. If the world has too little variety, then the policy learns the world, instead of the task. The remedy there was to roll dice for the physics. Here, roll dice for the houses.
>
> So a programme that builds houses. Draw a floor plan, place doors, put furniture where it makes sense, scatter small things on top. Ten thousand houses. It could be more, it only costs computing time.
>
> And next to it, ten houses built by professionals, that nobody may train in. That's the exam. Never test in the same kind of world that you generated yourself. The generator has habits, and your agent will learn them.

**On screen:** the 120 rooms as a small grid. Then the floor plan generator: walls, doors, furniture, things, again and again, until the screen is full. In a corner, ten houses behind glass: "test only".

**Source:** Sec. 2.2 (iTHOR 120 rooms, RoboTHOR 89 flats, ProcTHOR-10K 10,000 houses, ArchitecTHOR 5 validation and 5 test houses).

## 6. The speed that counts

> Reinforcement learning is hungry. Millions of steps. So everybody advertises with frames per second. Be careful with these numbers.
>
> Suppose a simulator renders ten thousand images per second. Impressive. But your network needs time as well. And the houses have to be loaded, and that's slow. If one part takes a hundredth of the time of the others, then making it twice as fast brings nothing.
>
> The authors measure it differently. A complete training run, one million steps, with network, with loading, on the same computer with two graphics cards. Then it's about a hundred and seventy images per second for them. For Habitat, a simulator with a reputation for being hundreds of times faster, two hundred and thirty.
>
> So the difference shrinks to a third. That's Amdahl's law. A chain is as fast as its slowest link. When you read a speed, always ask: measured doing what?

**On screen:** three bars in a row: rendering, network, loading. The rendering bar shrinks to almost nothing, and the total hardly changes. Then the two measured values, 168 and 231.

```math
\text{speed-up}=\frac{1}{(1-f)+f/k}\ \xrightarrow{k\to\infty}\ \frac1{1-f},\qquad f=0.3:\ \text{at most }1.43
```

**Source:** Sec. 4, App. B (ObjectNav, 28 processes, two RTX 2080: 167.7 and 230.5 on average). The value f = 0.3 is ours.

## 7. The knowledge that you mustn't have

> There's a trap in every simulator, and it's called metadata. After each step, the programme can tell you everything. The position of every object. Whether it's visible. The shortest path to the goal.
>
> That's a gift, if you use it in the right place. For the reward: how much closer have I come? For an expert that shows the way, so that you can imitate it. For checking whether the task was fulfilled.
>
> And it's poison in the wrong place. If the policy gets the position of the cup as an input, then it solves the task with three lines of code. And in a real kitchen, it's helpless.
>
> We've got a name for the clean way of using it: privileged information. The teacher in the ANYmal video was allowed to see the ground. The student wasn't. In training, the knowledge may flow into the grade. Never into the eye.

**On screen:** the table of facts with two exits. One pipe goes to "reward" and "expert", with a green tick. The other one goes to "policy input", and a red barrier comes down.

**Source:** Sec. 2.7 (metadata is often withheld, and used for rewards, imitation and data sets); see [learning by cheating on ANYmal](../../robot-rl/sim-to-real/anymal-challenging-terrain.md).

## 8. A first policy

> Let's put an agent in there, in our heads. Task: find the apple. Actions: a quarter of a metre forward, turn thirty degrees, look up, look down, and "done".
>
> The policy gets the picture and the word "apple". It outputs one probability for each action. A categorical distribution, with a log probability. So all the algorithms from the first cluster work here. P P O, for example.
>
> The reward: how much shorter has the path to the apple become, minus a little for the time. At the end, ten points if it says "done" and the apple's in the picture.
>
> And why does it need a memory? Because it has to know which rooms it's already been in. The picture alone doesn't say that. So there's a recurrent network between the eye and the decision. This construction, picture, memory, five actions, is the standard for the entire cluster. You'll see it again in the next four videos.

**On screen:** the block diagram: image and word → encoder → memory → bars for the actions. A small figure walks through a floor plan, and leaves a trail of rooms it has already seen.

```math
r_t=(d_{t-1}-d_t)-0.01+10\cdot\mathbb 1[\text{success}],\qquad \pi_\theta(a\mid o_t,h_t)=\text{softmax}(f_\theta(o_t,h_t))
```

**Source:** Sec. 2.4 for the step sizes; the reward is a typical choice from the later papers in this cluster, not from this one.

## 9. What's left out

> The pictures are nearly realistic. Not quite. Whoever trains here still has to bridge the gap to a real camera. And the grip's a magic trick at the abstract level. A policy that says "pick up" has learned nothing about fingers.
>
> But look at what's come of it. More than a hundred and fifty papers. The task collection ALFRED, which comes at the end of this cluster. And the idea that worlds can be generated like data.
>
> The simulator is never the result. It's the place where a question can be asked a million times, without anything breaking. So before you choose one, write down your question. Then you'll know whether you need fingers, or only a button.

**On screen:** the house from above. The question "Where do people keep cups?" is attached to the button, "How do I grasp a cup?" to the arm. Then the way to the next video: a building made of photos.

**Source:** Secs. 1, 3; see [Habitat](habitat.md), [ALFRED](alfred.md).

## Maths sheet

**M1. POMDP.** (S, A, T, R, Ω, O, γ). S: all object states; O: the image. Here, T is deterministic for the abstract actions, apart from the physics.

**M2. Horizon.** With H decisions and b actions, there are b^H sequences. Abstract, b = 10 and H = 30: 10³⁰. With joint commands and H = 3,000, exploration without help is hopeless.

**M3. Irreversible.** If each random step makes the task impossible with probability q: chance of still being alive after H steps (1 − q)^H; q = 0.01, H = 100: 0.37.

**M4. Amdahl.** See section 6. For the comparison there: 230.5/167.7 = 1.37.

**M5. Generalisation.** Gap = success(training houses) − success(test houses). Report both.

**M6. Policy.** Categorical over discrete actions, log π exact. With the arm: Gaussian or discretised.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Scenes | 120 rooms; 89 flats; 10,000 generated houses; 10 test houses | Sec. 2.2 |
| Objects | 3,578 interactive ones | Sec. 2.6, Table 1 |
| Steps | 0.25 m forward, 30° turn, 30° look | Sec. 2.4 |
| Images | colour, depth, semantic and instance masks, normals | Sec. 2.5 |
| Architecture | Unity behind a local server, Python in front | Sec. 2.1, Fig. 2 |
| Speed test | 1M steps, 28 processes, rollout 128, 500 steps per episode | App. B |
| Physics parameters | **not in our extraction** | n/a |

```python
class World:
    def reset(self, house, seed): self.s = load(house); return self.observe()
    def step(self, action):
        ok = self.precondition(action)            # visible? near enough? openable?
        if ok: self.s = self.effect(self.s, action); self.s = self.causal_rules(self.s)
        return self.observe(), {"success": ok, "metadata": self.s}
    def observe(self): return render(self.s)

env = World(); o, h = env.reset(house=17, seed=0), None
while True:
    probs, h = policy(o, "apple", h)
    o, info = env.step(sample(probs))             # info only for reward and checking
```

This is our own miniature of the interface. The real library is installed with `pip install ai2thor`; check its current documentation for names and arguments.

**Tests for the future code**
1. The same seed and the same actions give the same images, bit for bit.
2. "Open" from three metres away fails, and the state is unchanged.
3. Slicing twice: the second time has no effect.
4. Replace the policy's image with a black one: success falls to that of a blind agent. If it doesn't, metadata is leaking.
5. Measure the images per second three times: rendering only, with the network, with loading.

**Start small.** A grid house with four rooms and ten objects in 200 lines of Python, with doors and one irreversible action. Then the same task in the real library.

## Check yourself
1. Your question is "How does an agent tidy up efficiently?" Which action level do you choose, and what do you lose by it?
2. Why should the test houses not come from the same generator as the training houses?
3. Name two uses of metadata that are fine, and one that spoils the result.
