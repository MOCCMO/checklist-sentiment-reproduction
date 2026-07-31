# Official sentiment suite legacy extraction audit

## Outcome

Portable export **did not occur**. The official pickle was retained byte-for-byte and no replacement cases were generated. Consequently, `data/official_suite/` is intentionally absent, test/case counts remain unknown, and model inference must not begin.

## Evidence and bounded attempts

The upstream artifact is from commit `4e6e5e33a26f30c20ed602b2050f6c73e123cc23`; its SHA-256 is `816d663795d6776be14ae2702570192e9f7dede5fa165f9ba997cef5d2fa2a0b`. Three combinations were attempted, matching the maximum allowed:

1. CPython 3.9.23, CheckList 0.0.11 source, dill 0.3.1.1, NumPy 1.19.5.
2. CPython 3.8.20, CheckList 0.0.11 source, dill 0.3.3, NumPy 1.19.5.
3. CPython 3.10.18, CheckList 0.0.11 source, dill 0.3.9, NumPy 1.23.5.

All environments used munch 2.5.0, pycountry 20.7.3, and setuptools 59.6.0. spaCy was not installed because the deserialized object graph imports only the CheckList test, expectation, NumPy, munch, and dill modules; the notebook viewer modules were replaced with inert import stubs. No environment contained torch, transformers, datasets, or matplotlib.

The Python 3.8 and 3.9 attempts raised `TypeError: an integer is required (got type bytes)`; Python 3.10 raised `TypeError: 'bytes' object cannot be interpreted as an integer`. This is evidence of a pickle containing a pre-Python-3.8 `CodeType` constructor signature. `uv` could not obtain Python 3.7, and no interpreter was compiled. The audit therefore stopped rather than attempting an unbounded series or rewriting pickle bytes.

## Resource-rule correction

Runtime and delivery sizes are now separate gates: a virtual environment may be at most 8 GB, free disk must remain at least 10 GB, and Git-tracked delivery content may be at most 100 MB. Virtual environments and caches remain ignored.

## Next stage

Model inference is **not ready**. A next phase may be proposed only after an upstream-provided neutral artifact or an authorized Python 3.7 runtime loads and exports this exact pickle, followed by standard-library-only verification under Python 3.12.
