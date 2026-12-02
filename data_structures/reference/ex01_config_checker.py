"""Reference solution — Exercise 1, Config file checker.  SPOILER.

Pattern: **stack** (most recent unmatched opener).

Approach
    Walk the text once. Push each opener with its index. A closer must match the
    *newest* unclosed opener (the top of the stack); if the stack is empty or the
    top is a different bracket, that closer is the error. Strings are tracked with
    a single variable (where the open string started) because strings can't nest:
    while inside one, skip everything until the closing quote.
    At the end, an open string is the innermost item; otherwise the top of the
    stack is.

Complexity
    O(n) time, O(n) space in the worst case (all openers).
    A "remove innermost pair and repeat" approach is O(n^2).

Edge cases that commonly break submissions
    - Popping from an empty stack on a lone closer (IndexError instead of 0).
    - Forgetting to store indices, so you can't report the unclosed opener.
    - Checking brackets inside strings.
    - Reporting the *outermost* unclosed opener instead of the innermost.
    - A recursive parser: 50,000 levels of nesting exceeds Python's recursion limit.

What interviewers look for (junior)
    Spots the stack quickly, handles empty input and leftovers, explains O(n).

Follow-ups
    - Add escape sequences (\\" inside strings): when inside a string and you see a
      backslash, skip the next character.
    - Report *all* errors, not just the first: on a mismatch, record it and try to
      recover (e.g. pop until a matching opener is found).
    - Single-quoted strings too: track which quote opened the string.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = frozenset(PAIRS.values())


def first_error(text: str) -> int | None:
    stack: list[tuple[str, int]] = []  # (opener, index)
    string_start: int | None = None

    for i, ch in enumerate(text):
        if string_start is not None:  # inside a string: only a quote matters
            if ch == '"':
                string_start = None
            continue
        if ch == '"':
            string_start = i
        elif ch in OPENERS:
            stack.append((ch, i))
        elif ch in PAIRS:
            if not stack or stack[-1][0] != PAIRS[ch]:
                return i
            stack.pop()

    if string_start is not None:
        return string_start
    if stack:
        return stack[-1][1]
    return None
