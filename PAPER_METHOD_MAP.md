# Paper-to-method map

## Why aggregate accuracy is insufficient

An aggregate score averages unlike examples. A model can therefore score well while failing systematically on a rare but important linguistic construction. CheckList complements held-out accuracy with targeted, named expectations whose failures remain inspectable.

## Test types

* **MFT (Minimum Functionality Test):** a small set of inputs that isolates one expected behavior. Example: a plainly positive sentence should receive the positive label.
* **INV (Invariance Test):** a prediction should remain stable after a meaning-preserving edit. Example: replacing one city name with another should not flip sentiment.
* **DIR (Directional Expectation Test):** a controlled edit should move a score in a specified direction. Example: adding a positive phrase should increase positive sentiment confidence.

## Sentiment capabilities

The official suite probes vocabulary, named entities, temporal expressions, negation, semantic roles, sentence structure, robustness to edits, and combinations of positive, negative, neutral, or ambiguous language. The inventory actually loaded is recorded rather than inferred in `environment/upstream_versions.json` and the result CSVs.

## Differences from the paper

This run uses one pinned, contemporary Hugging Face DistilBERT checkpoint on CPU and GLUE SST-2 validation for conventional evaluation. It does not recreate all historical models, commercial APIs, tasks, training, or the user study. Loading the unmodified published suite is exact at the artifact level; the prediction adapter and current dependency environment are functional reproductions; the substituted model and conventional benchmark are adaptations. Any suite regeneration would be explicitly marked as adaptation and is never silent.
