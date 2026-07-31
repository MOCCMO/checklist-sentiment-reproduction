# ⚠️ ARCHIVED — CheckList Legacy Reproducibility Audit

> **This repository is archived. No further reproduction or model-evaluation work is planned.**
>
> **Outcome:** Legacy artifact reproducibility audit completed.  
> **Exact reproduction:** Failed.  
> **Functional reproduction:** Failed because test boundaries and expansion metadata cannot be recovered from the released artifacts.  
> **Model evaluation:** Not executed.  
> **Scientific integrity:** Preserved.

Evidence-first, controlled **partial** reproduction of the English sentiment workflow from Ribeiro et al. (2020), *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020).

## Final status

The official serialized suite could not be loaded in the bounded compatibility audit. A subsequent source-only audit identified 38 notebook test definitions, but the released flat text does not preserve the per-test boundaries, sampled case indexes, or expansion metadata needed for a defensible functional reconstruction. No synthetic cases, guessed boundaries, behavioral metrics, or model results replace the unavailable evidence.

## Historical audit commands

These commands document the historical audit workflow; they are **not an invitation to resume the archived project**.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --no-cache-dir --upgrade pip setuptools wheel
python -m pip install --no-cache-dir -r requirements.txt
bash run_all.sh 2>&1 | tee logs/run_all.log
python scripts/validate_results.py 2>&1 | tee logs/validation.log
```

The upstream checkout, virtual environment, caches, and model weights are intentionally ignored. This project does not train or tune a model and does not reproduce QQP, SQuAD, commercial APIs, the user study, or the paper's full historical model matrix.

## Legacy extraction follow-up

The bounded legacy audit tried Python 3.9, 3.8, and 3.10 with three historically motivated dill/NumPy combinations. All failed on the old serialized `CodeType` signature, so no portable JSONL was created and model inference remains blocked. See `LEGACY_EXTRACTION.md` and `environment/legacy_compatibility_matrix.csv`.

The subsequent source-only functional reconstruction audit also stopped: the notebook exposes 38 test definitions, but `tests_n500` does not contain the per-test boundaries and sampled case indexes needed to prove verbatim grouping and order. The project is therefore archived as a **Legacy artifact reproducibility audit**; no official predictions or modern model inference were run. See `FUNCTIONAL_RECONSTRUCTION.md`.
