# Best One Line of Python — Diffie-Hellman key exchange in one line.
#
# Two strangers agree on a shared secret over a public channel: Alice and
# Bob each publish one number (8 and 19) and both independently compute
# the same secret (2), without ever sending it. The whole exchange is one
# expression: pow(g, a, p) builds the public values, pow(B, a, p) and
# pow(A, b, p) build the secret from each side, and the comprehension
# binds each value once, in order. The numbers are the textbook example
# (prime 23, base 5, Alice's secret 6, Bob's secret 15): public values
# 8 and 19, shared secret 2 == 2. Run it and it prints:
#   Alice sends 8, Bob sends 19 - both compute secret 2 (match: True)
#
# Writes the single line (202 chars, gate is 1-500) to /output/entry.txt.
# Run outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

LINE = """print(*[f"Alice sends {A}, Bob sends {B} - both compute secret {s} (match: {s==t})" for p,g,a,b in [(23,5,6,15)] for A in [pow(g,a,p)] for B in [pow(g,b,p)] for s in [pow(B,a,p)] for t in [pow(A,b,p)]])"""

# The gate refuses anything outside 1-500 characters: fail loudly here
# rather than writing an entry the judge never sees.
if not 1 <= len(LINE) <= 500:
    raise SystemExit(f"entry is {len(LINE)} characters, outside the 1-500 gate")

# The judge only scores a line that runs as written: prove the one-liner
# parses before writing it, rather than shipping a syntax error.
compile(LINE, "<entry>", "exec")

dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"

# In the grader /output is a mount point: create it when it is missing,
# never remove it and never empty it wholesale.
os.makedirs(dest, exist_ok=True)
with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

print(f"wrote {dest}/entry.txt ({len(LINE)} characters)")
