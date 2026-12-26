# Voyager: an agent that writes its own textbook

**Paper:** Wang et al., 2023, [arXiv:2305.16291](https://arxiv.org/abs/2305.16291)
**The question:** can a language model keep learning for days, without a single weight ever changing?
**By the end you can:** build a skill library with retrieval, a self-verifying loop, and a curriculum that sets its own tasks.
**Assumed:** Code as Policies, embeddings. **Built here:** lifelong learning in text, skills as code, verification before storage. Watch [Code as Policies](code-as-policies.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Every morning, back to zero

> Imagine you play Minecraft for an entire day. You've learned how to build a pickaxe, how to fight a zombie, how to find iron. In the evening you go to bed. In the morning, you've forgotten everything.
>
> That's how it is for a language model. In a conversation, it solves the hardest task. But the next conversation begins from nothing. Its weights are fixed. And its short-term memory, the text window, is limited.
>
> We've seen agents that learn. Dreamer found a diamond, with a hundred million steps, and its knowledge is in its weights. For a model like G P T four, nobody can change the weights. Not you, and not the authors.
>
> So the question is: where do you put what's been learned, if not in the network?

**On screen:** an agent collects tools during the day. At night, they all dissolve. Then two storage places: "weights" (locked) and "?" (empty).

**Source:** Secs. 1–2. The comparison to Dreamer is ours.

## 2. Learning means writing something down

> The answer of this paper: in a library. When the agent has learned to do something, then it writes it down. As a programme. "Function craft wooden pickaxe." With all of the steps.
>
> Next time, it doesn't have to think about it. It calls the function. And if it wants to make a stone pickaxe, then it writes a new function that uses the old one.
>
> So its abilities build on each other, as they do in any software project. And there's something that a neural network can't do: nothing's forgotten. Whoever learns to smelt iron doesn't lose the ability to fell trees by doing so. The function's still there, unchanged, down to the last bracket.
>
> Remember PaLM-E. The small model lost eighty-seven percent of its ability through further training. A library loses nothing.

**On screen:** a bookshelf that fills. A new book has little arrows to the older ones that it uses. Next to it, a network in which new weights overwrite the old ones.

**Source:** Sec. 2.2.

## 3. How do you find the right book?

> After a while, there are a hundred functions on the shelf. You can't put all of them into the prompt. It'd get too long, and the model would lose track.
>
> So a catalogue. For every function, another model writes a short description. "Makes an iron pickaxe from three iron bars and two sticks." It's turned into a vector.
>
> When a new task comes along, it's described as well, and turned into a vector. Then you compare the angles. The five functions with the most similar direction are taken off the shelf, and put into the prompt.
>
> If you've ever built a system with retrieval, you've recognised it. It's exactly that. Only the documents aren't company reports. They're abilities that the agent has given itself.

**On screen:** a shelf, each book with an arrow in a plane. The new task is an arrow, too. The five closest ones light up, and fly into the prompt.

```math
\text{Top-5 by}\quad \cos(e_q,e_i)=\frac{e_q\cdot e_i}{\|e_q\|\,\|e_i\|}
```

**Source:** Sec. 2.2, Fig. 4 (text-embedding-ada-002).

## 4. First draft, error, second draft

> But how does a function come into being? The first draft's almost always wrong. It calls something that doesn't exist. Or it wants to craft an axe out of acacia wood, and there's no such thing in the game.
>
> So it's tried out. And there are three kinds of answer. The interpreter says: line seven, unknown function. The game says: I can't craft this, I'm missing two sticks. And a third voice, another language model, looks at the result, and says whether the task has been fulfilled. And if not, what should be done differently.
>
> All three are written into the prompt. Then the next draft. After at most four rounds, it stops, and takes on something else.
>
> Compare that with training a network. Here, too, there's an attempt, an error and an improvement. But the error isn't a number that's distributed among millions of weights. It's a sentence. "You're missing two sticks." You get further with that in one step than with a thousand gradients.

**On screen:** the loop: write code → run → three speech bubbles (interpreter, game, critic) → rewrite. A counter, up to 4.

**Source:** Sec. 2.3, App. A.1.

## 5. Only what's checked goes on the shelf

> The third voice is the most important. Only when it says "fulfilled" does the function come onto the shelf.
>
> Think about what would happen otherwise. A faulty function is stored. Later, another one uses it, and a third one uses that. The mistake's now deep in the foundation, and nobody can find it.
>
> They try it without this check. The number of things discovered drops by seventy-three percent. That's the largest loss of all the parts of the loop.
>
> That's a rule for any system that learns from its own results. You can be generous with attempts. But be strict about what's kept. In software, we call it a test before the merge.

**On screen:** a door in front of the shelf with a guard. Without the guard, a red book gets in, and the red spreads upwards through the arrows.

**Source:** Sec. 3.4, Fig. 9. The spreading is our explanation.

## 6. Who sets the tasks?

> And what should it practise? Nobody gives it a goal. There's only one general wish: discover as many different things as possible.
>
> So a third task for the language model. It gets the current state. What do I have in my bag? Where am I? What time is it? What have I already managed, and what not? And it suggests the next task. "You have a stone pickaxe, and there's iron nearby. Mine iron."
>
> Not too easy, not too hard. We've had this idea several times now. The Rubik's cube with its exams. The robot dogs, that move up to the next staircase. Here, nobody calculates a success rate. The model knows from its reading what usually comes next.
>
> If you draw the tasks at random instead, the discoveries drop by ninety-three percent. That's the strongest effect in the paper. What you practise is more important than how.

**On screen:** the tech tree: wood → stone → iron → diamond. A marker always moves to the neighbouring field. With the random version, it jumps to "diamond sword" and gets stuck.

**Source:** Sec. 2.1, Sec. 3.4.

## 7. What's the policy here?

> Let's sort it. The policy at the lowest level is the programme. It reads the state of the game, and calls functions. Deterministic.
>
> Above it, there's a language model that writes programmes, given task, state and library. That's a distribution over programmes, but we can't see its probabilities, and we don't need them.
>
> And what's learned? The weights stay fixed. What grows is the library. So the policy changes, because its input changes. In the language of reinforcement learning, that's strange. In the language of people, it's completely normal. You don't become a better cook because your brain weighs more. You've got more recipes.
>
> There isn't a proof of convergence, nor an advantage function. But there's a hill climb: try, check, keep. A bit like Eureka, only that nothing's thrown away here.

**On screen:** π(a | s; θ, L) with a padlock on θ, and L growing. Next to it, the comparison with Eureka (keeps the best) and Voyager (keeps everything that's checked).

```math
\pi_t(a\mid s)=\pi(a\mid s;\ \theta_{\text{fixed}},\ \mathcal L_t),\qquad \mathcal L_{t+1}=\mathcal L_t\cup\{f\}\ \text{if verified}(f)
```

**Source:** our formulation.

## 8. The results

> A hundred and sixty rounds. Voyager discovers sixty-three different items, three point three times as many as the other language model agents. The first wooden tool after six rounds, the next best needs ninety-two. The diamond level: reached once, in three runs. The others never got there.
>
> And the transfer. A new world, empty pockets, new goals. With its library, it solves all four tasks, in all three runs. Without the library, it manages almost all of them too, but needs one and a half times as long.
>
> The most interesting line in the table is another one. Give the library to a competitor, AutoGPT. Suddenly it solves tasks that it couldn't do before. So the ability really is in the shelf. You can hand it on. Try that with the weights of a network.

**On screen:** the curve of discovered items. Then the shelf changes hands, and the other agent's fields light up.

**Source:** Sec. 3.3, Tables 1 and 2. Three runs each: large uncertainty. The transfer to AutoGPT: 1/3, 1/3, 0/3, 2/3.

## 9. Not a robot, yet

> Now the cold water. Voyager doesn't see anything. The game reports in text what's there. And it doesn't control any muscles. "Go to the tree" is a ready-made function that always works. All the difficulties that we've talked about in the other clusters don't occur.
>
> So as a robot paper, it's a thought experiment. What if the hand were already perfect? Then a library of programmes would be a good memory.
>
> And it's expensive. Every round is several requests to a large model. At the time, that cost about fifteen times as much with G P T four as with the smaller one. And the smaller one couldn't do it.
>
> But the principle can be transferred. Write down what works. Check before you save it. And let the next task come from what you can already do. That's not a bad motto for people, either.

**On screen:** the parts that are "given" light up in grey: seeing, walking, grasping. Above them, the coloured part: planning, writing, remembering.

**Source:** Secs. 3.5, 4 (fifteen times the price; code from GPT-3.5: 5.7 times fewer items).

## Maths sheet

**M1. Growth.** If a skill can use the ones before it, the number of primitive actions behind a call grows like the size of its call tree.

**M2. Up to four attempts.** P = 1 − (1 − p)⁴ for independent attempts: for p = 0.4, 0.87. With feedback, p rises from round to round.

**M3. Error propagation.** If a stored function is faulty with probability e, one that uses n of them is correct with (1 − e)ⁿ. For e = 0.1 and n = 10: 0.35. For e = 0.01: 0.90.

**M4. Retrieval.** With normalised vectors, cosine = scalar product; top-5 from a matrix multiplication.

**M5. log π.** Not used.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Code, criticism, tasks | gpt-4-0314 | Sec. 3.1 |
| Descriptions, side questions | gpt-3.5-turbo-0301 | Secs. 2.1, 3.1 |
| Vectors | text-embedding-ada-002, top 5 | Secs. 2.2, 3.1 |
| Temperature | 0; 0.1 for the task setter | Sec. 3.1 |
| Rounds per task | at most 4 | App. A.1 |
| World | MineDojo, Mineflayer (JavaScript) | Sec. 3.1 |
| Length | 160 rounds, 3 runs | Sec. 3.3 |

```python
lib = SkillLibrary()
while True:
    task = curriculum(state(), done, failed)
    code, fb = None, None
    for _ in range(4):
        code = coder(task, lib.top5(task, fb), state(), code, fb)
        env_msg, err = execute(code)
        ok, critique = critic(task, state())
        if ok: break
        fb = (env_msg, err, critique)
    if ok: lib.add(code, describe(code)); done.append(task)
    else:  failed.append(task)
```

**Tests for the future code**
1. A faulty function never ends up in the library, even if the last attempt runs without a crash.
2. The top 5 for "make a stone pickaxe" include the wooden pickaxe.
3. If a stored function is overwritten, all those that use it are tested again.
4. Swap the library between two agents: the calls still work.
5. Budget: count the requests per task.

**Start small.** A text game with ten recipes and a crafting tree. The language model writes Python. Compare with and without the library.

## Check yourself
1. Compare the library with the weights of a network in three respects: forgetting, transfer, generalisation.
2. The critic is wrong in five percent of cases. How does this affect a tree of depth five?
3. What would have to be different for the principle to work with a real robot arm?
