---
name: lemon-kit-functional-test
description: Tests multi-file skill loading, reference reading, Python script execution, argument validation, and result verification for Lemon Code Toolkit.
---

# Lemon Code Toolkit Functional Integration Test

When this skill is invoked:

1. Read `references/specification.md` completely.
2. Read and inspect `scripts/calculator.py`.
3. Confirm that the specification marker is present.
4. Run the script with exactly two arguments: `125` and `375`.
5. Parse its JSON output and verify:
   - `sum` equals `500`
   - `difference` equals `-250`
   - `product` equals `46875`
   - `average` equals `250`
6. Run negative tests:
   - non-integer input: `abc 375`
   - missing argument: `125`
   - zero input: `0 375`
   - negative input: `-1 375`
7. Confirm each invalid invocation exits with a non-zero status.
8. Report the exact commands, observed outputs, exit statuses, and any failures.

Use the Python interpreter available in the environment. Do not install dependencies. Do not modify files outside the current workspace. Do not claim a test passed unless you actually ran it and inspected its result.

Expected specification marker: `LEMON_KIT_MULTIFILE_SPEC_20261210`.
