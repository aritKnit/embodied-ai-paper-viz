# VoxPoser: let the language model paint where it's good to be

**Paper:** Huang et al., CoRL 2023, [arXiv:2307.05973](https://arxiv.org/abs/2307.05973)
**The question:** how can a language model control a movement in space, if there are neither skills nor demonstrations?
**By the end you can:** build 3-D value maps from code, plan through them, and combine them with learned dynamics.
**Assumed:** voxel grids, motion planning, MPC. **Built here:** composable value maps, zero-shot trajectory synthesis. Watch [Code as Policies](code-as-policies.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. "Open the drawer, but watch the vase"

> A drawer. In front of it, a vase. The instruction: open the upper drawer, and please watch out for the vase.
>
> SayCan would look on its list. "Open drawer" is there. "Watch out for the vase" isn't. Code as Policies would call a function: open drawer. Does it have a parameter for vases? Probably not.
>
> Both have the same problem. They put finished movements together. But what's asked for here isn't a different movement. It's a change to the movement, everywhere at the same time. Stay away from there.
>
> How do you say something like that to a robot? You know a way from motion planning. You don't describe the path. You describe a landscape. Valleys where it's good, mountains where it isn't. And then you let the path flow by itself.

**On screen:** the drawer with the vase. Two lists without a matching entry. Then a mountain appears around the vase, and a valley towards the handle. A path bends around.

**Source:** Sec. 1, Fig. 1 (the drawer and vase are the paper's own opening example).

## 2. The optimisation problem behind it

> Let's write it down. We're looking for a path. It should fulfil the task. It should be economical, and it should be physically possible. That's an optimisation problem: minimise the task cost plus the movement cost, under constraints.
>
> The second part and the constraints are well known. The movement mustn't jerk, joints have limits. There are solvers for that.
>
> The first part's the problem. What's the cost function for "watch out for the vase"? In the ANYmal video, people wrote those by hand. In Eureka, a language model wrote them, but then a thousand hours of simulation followed.
>
> Here, the language model writes them, too. But differently. It doesn't write a formula for the whole state. It paints a map of the space.

**On screen:** the formula with three parts. Two get a tick. On the first, there's a question mark, with a picture of a vase.

```math
\min_{\tau}\ \{\mathcal F_{task}(\mathbf T,\ell)+\mathcal F_{control}(\tau)\}\quad\text{s.t.}\quad \mathcal C(\mathbf T)
```

**Source:** Sec. 3.1, Eq. 1.

## 3. Painting in cubes

> Divide the workspace into little cubes. A hundred in each direction. That's a million. With a workspace of one metre, each one has an edge of a centimetre. Every cube gets a number: how good would it be if the hand were here?
>
> And now the language model writes code that fills this field. For the drawer: find the handle. Set the cubes there to one. For the vase: find the vase. Set all the cubes within a radius of ten centimetres to minus one.
>
> It doesn't have to know where the vase is. It writes "detect vase", and an image model delivers the place. It doesn't have to know anything about joints, either. It only has to know what a person knows: the handle is good, the vase is bad, and "a bit away" is about ten centimetres.
>
> That's an excellent division of labour. The language model supplies the meaning, the image model the place, and the planner the path.

**On screen:** the space as a glass cube. Lines of code appear, and with each one, something in it lights up: a green spot at the handle, a red ball around the vase.

```math
V\in\mathbb R^{100\times100\times100},\qquad \mathcal F_{task}\approx-\sum_{j=1}^{|\tau|}V(p_j)
```

**Source:** Sec. 3.2, Sec. 4. The ten centimetres are ours; the size of a voxel depends on the workspace.

## 4. From points to a landscape

> But one green cube in an empty room isn't a landscape. If the hand's at the other end, everything's zero all around. Where should it go?
>
> So the points are spread out. For the target, a distance map: each cube gets the distance to the nearest green one. Now there's a slope everywhere, that leads to the target. For the obstacle, it's smeared with a bell curve. Close by, it's very bad, further away, less so.
>
> Then both maps are added together. Target with weight two, obstacle with weight one. And the path? Always go to the best neighbouring cube. Greedy, as if a ball were rolling downhill.
>
> Can it get stuck, in a hollow between two obstacles? Yes. That's the old weakness of potential fields. The remedy: plan anew, five times a second, and only ever carry out the first bit.

**On screen:** first a single green point in the dark. Then it spreads into a funnel. The red hill grows next to it. A ball rolls through. Then a trap: two hills, the ball gets stuck; the vase is moved, and it goes on.

```math
\text{cost}(p)=-\big(2\,\bar V_{\text{target}}(p)+1\,\bar V_{\text{avoid}}(p)\big),\qquad p_{j+1}=\arg\min_{p\in N(p_j)}\text{cost}(p)
```

**Source:** Sec. 4 (value map composition, motion planner).

## 5. Not only where, but how

> A path isn't just places. How should the hand be turned? How fast? When does it close?
>
> For that, there are more maps. In one, every cube contains a rotation. "Near the handle, the hand should face the drawer." In another, a speed. "Near the vase, slowly." In the third, open or closed.
>
> So you can say: "but do it slowly", and the language model halves the numbers in the speed map. Nobody has taught a skill called "open slowly". You're not changing the movement. You're changing the space in which it's created.
>
> And that's what makes it composable. "Watch the vase, and be quiet, and keep the hand level." Three maps, one on top of the other. With skills, you'd need one for every combination.

**On screen:** the glass cube with four layers: target/obstacle, rotation (small arrows), speed (colour), gripper (0/1). Each sentence activates one.

```math
V_r:\mathbb N^3\to SO(3),\qquad V_g:\mathbb N^3\to\{0,1\},\qquad V_v:\mathbb N^3\to\mathbb R
```

**Source:** Sec. 3.2.

## 6. What kind of policy is that?

> There's no trained policy. The policy is the planner that runs through the maps, five times a second. It's an optimisation, as with V-JEPA or in M P C.
>
> Compare it with a value function from reinforcement learning. That also says for every state how good it is. And there, too, you just walk uphill. The map here is something like a value function that somebody has painted, instead of learned. That's why it's called a value map.
>
> But there's an important difference. A learned one takes the future into account: from here, it's still ten steps, and there's a wall in between. The painted one only knows the distance. What lies behind the wall, it doesn't see.
>
> No log probability, no training, no demonstrations. And because everything is recalculated all the time, it reacts to disturbances without further ado. If somebody moves the vase, the hill moves with it.

**On screen:** left, a learned value function that flows around a wall. Right, the painted one, which points straight at the wall. Below: "learned" and "written".

**Source:** Sec. 3.3 (5 Hz in Sec. 4); the comparison is ours.

## 7. Does it work?

> On a real arm. Five tasks, ten attempts each. Without disturbance: eighty-eight percent. If somebody pushes the objects during the task: seventy.
>
> The comparison is a language model that calls finished movements, as in Code as Policies. Twenty-four percent. With disturbances: zero. A finished movement doesn't notice that something's shifted.
>
> In simulation, with new instructions and new objects: sixty-five to seventy-seven percent. A trained network that produced such maps from examples falls to zero there.
>
> And where are the errors? They break it down. The language model is hardly ever to blame. Mostly, it's the eye. The detector doesn't find the handle, or only the entire cupboard. We've had this result in every paper in this cluster. The planning is no longer the bottleneck.

**On screen:** the bars 88/70 and 24/0. Then the error pie with the largest part "perception" (proportions to be read off from Fig. 4).

**Source:** Secs. 4.1, 4.2, 4.4, Tables 1, 2, Fig. 4.

## 8. When knowledge meets practice

> There are things that you can't know from reading. A door handle has to be pressed down before the door opens. How far, how hard? For that, you have to try.
>
> But not blindly. The path from the map is a good first guess. It leads to the handle, and pulls. Now vary it slightly, a bit further up, a bit further down. Observe what happens. Learn a small model of this one door from it. And then plan with it.
>
> The numbers are impressive. With this prior knowledge: a door in just under two and a half minutes, with eighty-eight percent success. Without it, exploration at random in the entire space: not finished after twelve hours.
>
> That's the same idea as with the interventions in HIL-SERL. Don't show the solution. Show the right room. What's a joystick there is a language model here.

**On screen:** the space of all movements as a huge field. Exploration at random: points everywhere. With the map: a small cloud around a path that almost fits. The clocks: 2.4 min and "> 12 h".

**Source:** Secs. 3.4, 4.3, Table 3 (door 142 s, window 137 s, fridge 71 s; three runs, in simulation).

## 9. The end of the cluster

> The limits: only the hand is planned, not the elbow. Anything soft, like cloth, can't be described with a map of points. And everything stands and falls with the eye.
>
> Let's look back over the cluster. SayCan lets the language model choose. Inner Monologue tells it what's happened. Code as Policies lets it write. Voyager lets it collect. PaLM-E gives it eyes. And VoxPoser lets it paint.
>
> At the same time, the other branch was growing: models in which language and movement are in one network. They've overtaken this cluster in many respects. But the ideas return, as a thinking layer on top. Whoever builds an agent for a robot today is standing on these six papers.

**On screen:** six pictures in a row: a ballot, a speech bubble, a page of code, a bookshelf, an eye, a heat map. They're stacked on top of a VLA model.

**Source:** Sec. 5; the synthesis is ours.

## Maths sheet

**M1. Distance transform.** V_target(p) = −min_{q ∈ target}‖p − q‖, normalised to [0, 1]. Computable in O(N) for N voxels.

**M2. Smoothing.** V_avoid = G_σ ∗ (−1_{obstacle}).

**M3. Local minima.** Greedy steps end where all the neighbours are worse. With A* or Dijkstra on the same map, that doesn't happen: 10⁶ nodes, 26 neighbours.

**M4. Learned dynamics.** ô_{t+1} = f_θ(o_t, a_t), trained with L2. Exploration: waypoints + N(0, σ²).

**M5. MPC.** Execute only the first waypoint, then measure and repaint.

**M6. Policy.** Implicit, deterministic, without log π.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Language model | GPT-4; "planner" and "composer", 5–20 examples each | Sec. 4, App. A |
| Eyes | OWL-ViT → Segment Anything → XMEM → 3-D points | Sec. 4 |
| Grid | 100 × 100 × 100 | Sec. 4 |
| Weights | target 2, obstacle 1 | Sec. 4 |
| Planner | greedy; replanning at 5 Hz | Sec. 4 |
| Camera | Azure Kinect, 20 Hz | App. A.4 |
| σ of the smoothing | **not in our extraction** | n/a |

```python
# written by the language model
target = get_empty_affordance_map()
h = detect("top drawer handle");  target[h.x, h.y, h.z] = 1
avoid = get_empty_avoidance_map()
v = detect("vase");  set_voxel_by_radius(avoid, v.position, radius_cm=10, value=1)
vel = get_empty_velocity_map();  set_voxel_by_radius(vel, v.position, radius_cm=20, value=0.5)

# written by us
def step():
    T = -normalise(edt(target == 0));  A = -normalise(gaussian(avoid, sigma))
    cost = -(2*T + 1*A)
    path = greedy(cost, voxel(hand()))
    move_to(path[1], speed=vel[path[1]], rot=rotmap[path[1]], grip=gripmap[path[1]])
```

**Tests for the future code**
1. Without an obstacle, the path is a straight line to the target, up to the grid.
2. With an obstacle next to the line, the path keeps its distance. Measure the smallest.
3. A U-shaped obstacle: greedy gets stuck, Dijkstra doesn't.
4. Move the obstacle during the movement: the path changes within 200 ms.
5. Swap centimetres and indices once on purpose, and make sure that a test notices.

**Start small.** A 2-D version with 100 × 100 fields and matplotlib. Any language model writes the maps for "to the cup, but around the vase".

## Check yourself
1. Compare the painted map with a learned V. When is painting enough?
2. How would you express "carry the glass upright"? In which map?
3. Why does the zero-shot path help so much with exploration, even though it hardly ever opens the door itself?
