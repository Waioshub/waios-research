# WAIOS Research

Reproducible experiments in recursive intelligence and evaluation. First experiment: distinguish incorrect arithmetic from formatting-only failures using deterministic parsing, not model inference.

Run `python3 -m unittest discover -s tests`.

### Correctness vs. formatting

The arithmetic evaluator checks a supplied expected integer, not a model's reasoning
process. Its four outcomes distinguish the supported output shapes:

| Output (expected `-21`) | Outcome | Meaning |
| --- | --- | --- |
| `-21` | `PASS` | Exact integer answer (optional sign and outer whitespace). |
| `-3 * 7 = -21` | `FORMAT_ONLY` | The multiplication and result agree with the expected integer, but the output is an equation rather than a standalone integer. |
| `3 * 7 = -21` | `WRONG_VALUE` | The stated product is inconsistent, even though it matches the expected integer. |
| `-21 is the answer` | `UNPARSED` | The output is outside the supported integer/equation syntax; the evaluator does not infer correctness. |

An optional `Resultado:` value must also agree with the multiplication result.
The synthetic [edge-case fixture](tests/fixtures/arithmetic_edge_cases.json)
covers signed operands, zero, contradictory equations and malformed outputs.
The unittest command above checks every fixture row offline.

Outputs are experimental evidence, not claims of autonomous intelligence. Licensed under [Apache 2.0](LICENSE).
