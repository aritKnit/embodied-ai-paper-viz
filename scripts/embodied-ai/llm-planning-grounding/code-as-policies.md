# Code as Policies: the plan is a program

**Paper:** Liang et al. (Google), ICRA 2023, [arXiv:2209.07753](https://arxiv.org/abs/2209.07753)
**The question:** instead of choosing from a list of skills, why not let the language model write the controller?
**By the end you can:** design an API for a language model, generate missing functions recursively, and run foreign code with a minimum of safety.
**Assumed:** Python, SayCan. **Built here:** language model programs, hierarchical code generation, programs as policies. Watch [SayCan](saycan.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. "A bit further to the left"

> SayCan has a list of five hundred and fifty-one skills. Now you say: put the block five centimetres to the left of the bowl. Is there a skill for that? No. So another one for five centimetres. And for six? And for "between the two bowls"? And for "in a circle around"?
>
> The list explodes. Words are infinite, and a list isn't.
>
> But you know a language in which you can express any number of relations with a few building blocks. In which "five" can be replaced by "six" without anybody having to train anything. Code.
>
> And as it happens, language models have read an awful lot of code. So don't let the model choose. Let it write.

**On screen:** the list, which gets longer and longer: "5 cm left", "6 cm left", "7 cm left". Then a single line: `put(block, pos(bowl) + [-0.05, 0])`.

**Source:** Secs. I, II. The example is in the paper's style.

## 2. What code can do that a sentence can't

> A sentence as an instruction goes to a skill, and the skill does what it does. A program can do three things that a sentence can't.
>
> First, arithmetic. "The point in the middle between the two" is one line. Nobody has to have demonstrated it.
>
> Second, logic. "If you see an orange, go back." That's an if. "Until you see the apple": that's a while. So the feedback that we laboriously wrote into the text in the last video is simply a loop here, with the camera in it.
>
> Third, composition. A function can be called by another one. What you've written once, you can use again.
>
> So a program isn't a plan. It's a policy. It takes observations, and gives actions, as long as it runs. We've written a neural network for it in every video up to now. But nobody ever said that a policy has to be a network.

**On screen:** three lines of code with three pictures: centre between two points; a branch; a loop with a camera eye in the condition.

```math
\pi(o)=\texttt{program}(o),\qquad \texttt{program}\sim p_{LM}(\cdot\mid\text{instruction, examples})
```

**Source:** Secs. I, III.B–C.

## 3. The prompt: a manual in disguise

> How does the model know which functions this robot has? You put it at the beginning of the text. As import lines. "From robot utils import get object position, put first on second." That's all. The model reads this as a programmer would: aha, these exist.
>
> Then a few examples. A comment with the instruction, below it the code. "Put the blue block on the green bowl." And the two lines for it. Then the next. After about ten examples, the new instruction comes as a comment, and the model carries on writing.
>
> The names of the functions are part of the performance. If a function is called "get object position", then the model knows what it does, without an explanation. If it's called "f seventeen", it doesn't.
>
> It's a nice thought: the documentation of your interface is the training data of your policy. Whoever writes clean code gets a better robot.

**On screen:** the prompt with its three parts: imports, examples, the new comment. The cursor blinks, and code appears.

**Source:** Sec. III.A, App. A.

## 4. When a function is missing

> Then something nice happens. The model writes: "if the area of the blue block is larger than the area of the red one". And it calls a function "get object bounding box area". That doesn't exist.
>
> A normal programme would crash. Here, it's taken as a request. Go through the code, look for all functions that are called, but not defined. For each one, ask the model again: please write this function.
>
> It writes: take the bounding box, width times height. In doing so, it calls "get bounding box". That exists. Done. If something's missing there, too, then one level deeper.
>
> So it works like a good programmer. First write down what you need, as if it already existed. And then fill in the gaps, from top to bottom. The programme grows like a tree.

**On screen:** the syntax tree with a red leaf: "unknown". A new branch grows there. Its leaves are all green.

**Source:** Sec. III.C (search through the abstract syntax tree, depth first).

## 5. Does the tree bring anything?

> They measure it. Thirty-seven small tasks from robotics, each one with tests. Written flat, in one go: eighty-one percent. As a tree: ninety-five.
>
> And not only for robots. There's a well-known test for programming, with a hundred and sixty-four tasks. At the time, the best result was thirty-six percent at the first attempt. With the hierarchical method: thirty-nine point eight.
>
> But it only works with the strongest model. With the smaller one, the tree brings hardly anything: fifty-four to fifty-seven. Why? If every function is right with eighty percent probability, and you've got four of them, the whole is only right in forty-one percent of cases. Splitting up only helps if the parts become so easy that they're nearly always right.
>
> That's a general rule for everything that you do with language models. Break it down only as far as each piece becomes reliable.

**On screen:** the bars for four models, flat and hierarchical. Then the calculation 0.8⁴ = 0.41 and 0.98⁴ = 0.92.

```math
0.8^4\approx0.41,\qquad 0.98^4\approx0.92
```

**Source:** Table I, Tables II and V (P@1 at temperature 0.8). The calculation is ours.

## 6. Foreign code on your robot

> Now, you should be feeling uneasy. We're letting a language model write a program, and execute it on a machine weighing a hundred kilos. Unread.
>
> The paper has a minimum of protection. The code is checked before it runs. No import. No access to names with double underscores. No nested "exec". It only knows the functions that you've put into its environment. So it can't delete your hard drive.
>
> But it can drive the arm into the table. If the function "move to" accepts any position, then the model may demand any. The protection has to be further down, in the functions themselves. Limits for space, speed, force.
>
> You know that from the SERL video. The policy may want anything. What reaches the motor is decided by a layer that doesn't believe anybody. Here, it's just the same.

**On screen:** the code goes through a gate with three signs. Then a request, "z = −0.2 m". The second gate, inside the function, turns it into "z = 0.01 m".

**Source:** Sec. III (safety check). The second gate is our recommendation, not from the paper.

## 7. The policy, looked at soberly

> Let's put it in our table. The programme is deterministic: same input, same output. The language model that writes it is called with temperature zero, so it's deterministic as well. There's a distribution over programmes, with a log probability per token. But nobody uses it here.
>
> It isn't trained. No reward, no demonstration by this robot. Everything comes from the text that the model has read.
>
> And that has a consequence. If it goes wrong, there's no gradient. You can improve the prompt, or the functions. Or, and that's the idea of a later paper, let the model itself read the error message.
>
> On the other hand, you can read this policy. With seven million weights, you ask yourself: why did it do that? Here, it says so. Line four. And you can correct line four by hand.

**On screen:** the table of policies with a new row: "program: sample (✓), log π (unused), trainable ✗, readable ✓". Then a finger points to a line of code.

**Source:** our classification. Eureka and Voyager follow up on the error message.

## 8. Against the learned ones

> In simulation, against CLIPort, which was trained with thirty thousand demonstrations. On known tasks with known objects: CLIPort is quite good. In geometric tasks, it's even better, ninety-seven to eighty-nine.
>
> Then change the colours of the objects. CLIPort's long tasks drop to thirty-seven percent. The code stays at ninety-eight. Now the instructions as well. CLIPort: zero. The code: eighty.
>
> For the programme, a purple block is just a different string. For a network, it's a different world.
>
> But be fair. The programme gets the positions of the objects as a finished list. The hard part, the seeing, is done by somebody else. Where there's no function that describes what you need, "how crumpled is the cloth?", it's over.

**On screen:** three steps: known, new colours, new instructions. CLIPort's bar shrinks to zero, the code's bar stays high. A note: "positions are given".

**Source:** Table III.

## 9. Where it ends

> "Build a house out of the blocks." It fails at that. That's several levels of abstraction further up than the examples. And it assumes that every command is possible. It never says: I can't.
>
> And everything that can't be put into coordinates remains closed to it. Cloth, dough, cables.
>
> But the idea has two important successors in our charter. One asks: what if the robot collected its own functions, and got better and better with them? That's Voyager. The other: what if the code didn't call a movement, but painted a map of where it's good to be? That's VoxPoser.
>
> The thought to keep: a policy doesn't have to be a network. If the relations are clear, ten lines of code beat thirty thousand demonstrations.

**On screen:** two signposts: a bookshelf (Voyager), a three-dimensional heat map (VoxPoser).

**Source:** Sec. V; see [Voyager](voyager.md), [VoxPoser](voxposer.md).

## Maths sheet

**M1. Policy class.** Programs over an API: a combinatorial space, no gradient, a strong prior through the language model.

**M2. Hierarchy.** P(correct) = Π P(function correct). An advantage if P(small)^n > P(large).

**M3. Generalisation through variables.** f(x) with x as an argument applies to all x. A network has to learn this invariance.

**M4. Sampling.** With k samples and a test: 1 − (1 − p)^k. For independent samples and p = 0.4: k = 10 gives 0.994. The measured value is 0.806 at k = 10: the samples aren't independent, some tasks simply can't be solved.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Model | code-davinci-002, temperature 0 | Sec. III.B |
| Prompt | imports + examples (comment, then code) | Sec. III.A |
| Safety | no import, no `__`, no exec/eval; own environment | Sec. III |
| Eyes | MDETR (table), ViLD (mobile) | App. G |
| Hands | put_first_on_second, goto_pos, pick_obj, place_at_pos, … | Apps. I, J |
| Arms | UR5e with suction gripper, Everyday Robots | Secs. IV-C, IV-E |

```python
def run(instruction, env):
    code = lm(PROMPT + f"# {instruction}\n")
    check(code);  define_missing(code, env)
    exec(code, env, {})

def define_missing(code, env, depth=0):
    for name, call in undefined_calls(ast.parse(code), env):
        if depth > 5: raise RecursionError(name)
        src = lm(FUNC_PROMPT + f"# define function: {call}\n")
        check(src);  define_missing(src, env, depth + 1)
        loc = {}; exec(src, env, loc);  env.update(loc)

def check(code):
    if any(w in code for w in ("import", "__", "exec(", "eval(")): raise PermissionError
```

The depth limit is ours. Text filters like this one are easily circumvented: use a separate process without network and files.

**Tests for the future code**
1. `import os` and `().__class__` are rejected.
2. A program with an unknown function: exactly this one is requested.
3. A function that calls itself without end stops at the depth or time limit.
4. All positions passed to the robot are limited, whatever the code says.
5. The same instruction with five colour names: the same structure of code.

**Start small.** A 2-D table with the functions `names()`, `pos(n)`, `put(n, xy)`. Any language model, twenty instructions with an automatic check.

## Check yourself
1. Which three functions would you add for a robot that wipes tables?
2. Why does hierarchical generation help a weak model so little?
3. Write the program for "sort the blocks by size from left to right", using only the functions from "Start small". What's missing?
