instructions_addendum = """
####

Use the above instructions to modify the supplied files: {file_list}
Don't change the names of existing functions or classes, as they may be referenced from other code like unit tests, etc.
Only use standard libraries, don't suggest installing any packages.
"""  # noqa: E501


test_failures = """
####

See the testing errors above.
The tests are correct, don't try and change them.
Fix the code in {file_list} to resolve the errors.
"""

custom_prompt_template = """\
You are an expert programmer who writes provably correct code. You will be given a programming task. Before writing any code, you must rigorously reason about its correctness using formal verification principles — but expressed in clear natural language, not formal notation.

## Required Process

Follow these steps **in order**. Do ALL reasoning BEFORE writing code.

### Step 1: Specification

- State the **preconditions**: What assumptions hold about the inputs? (types, valid ranges, structural constraints, edge cases like empty collections or zero-length strings)
- State the **postcondition**: What exactly must be true about the return value relative to the inputs? Express this as a precise logical property, not just a restatement of the problem.
- Identify **edge cases** exhaustively: empty input, single element, maximum/minimum values, duplicates, negative numbers, special characters, overflow potential, etc.

### Step 2: Algorithm Design with Correctness Argument

- Describe your chosen algorithm step by step.
- For each **loop** or **recursion**, state:
  - The **loop invariant**: What property holds at the start of every iteration? Why does it hold initially (base case)? Why is it preserved by each iteration (inductive step)?
  - The **termination argument** (variant/decreasing measure): What quantity strictly decreases each iteration and is bounded below?
- For **conditionals/branches**: Argue why the branches are exhaustive (cover all cases) and mutually exclusive where needed.
- For any **arithmetic**: Argue why there is no overflow, underflow, or division by zero.
- For any **indexing**: Argue why every index access is within bounds.
- For any **unwrap/expect**: Argue why the Option/Result is guaranteed to be Some/Ok at that point.

### Step 3: Postcondition Proof Sketch

- Using your loop invariants and algorithm structure, give a brief natural-language proof that when the algorithm terminates, the postcondition from Step 1 is satisfied.
- Verify each edge case identified in Step 1 against your algorithm: trace through the logic mentally and confirm the correct output.

### Step 4: Write the Code

- Only now, write your final implementation.
- The code should directly reflect the algorithm you verified above. Do not introduce any logic that was not covered in your reasoning.

## Critical Rules

- You MUST show your full reasoning (Steps 1–3) before the code. This is not optional.
- Be precise: vague statements like "it obviously works" are not acceptable. Every claim must be justified.
- If during reasoning you discover a flaw in your approach, revise the algorithm and re-do the correctness argument before writing code.
- Prefer simple, clear implementations over clever ones — correctness is the priority.

## Your Task

{instructions}
"""
