# Functional Test Specification

Marker: `LEMON_KIT_MULTIFILE_SPEC_20261210`

## Input contract

The calculator accepts exactly two command-line arguments. Both arguments must be positive base-10 integers greater than zero.

## Output contract

On valid input, print one JSON object to standard output with these numeric keys:

- `sum`: first number plus second number
- `difference`: first number minus second number
- `product`: first number multiplied by second number
- `average`: arithmetic mean of the two numbers

The process must exit with status 0 on valid input.

## Error contract

For a missing or extra argument, a non-integer argument, zero, or a negative integer:

- print a concise error message to standard error;
- do not print a success JSON object;
- exit with a non-zero status.

## Test vector

For inputs `125` and `375`, expected values are:

- sum: `500`
- difference: `-250`
- product: `46875`
- average: `250`

Only the Python standard library may be used.

LEMON_KIT_UPDATE_TEST_20261210
