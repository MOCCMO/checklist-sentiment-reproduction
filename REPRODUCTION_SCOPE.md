# Reproduction scope

This project is a controlled **partial** reproduction of the English sentiment-analysis workflow in Ribeiro et al. (2020), not a reproduction of the complete paper.

| component | paper_original | current_reproduction | status | reason | evidence |
|---|---|---|---|---|---|
| Sentiment behavioral suite | Published CheckList sentiment suite | Load the official serialized suite without editing it | exact reproduction | The upstream artifact and metadata are retained | `environment/upstream_versions.json`, suite SHA-256 |
| Model under test | Several historical research and commercial systems | Pinned DistilBERT SST-2 classifier | adaptation | Historical/commercial systems are out of scope | `environment/model_manifest.json` |
| Conventional evaluation | Sentiment datasets used in the paper | Full GLUE SST-2 validation split | functional reproduction | Provides a reproducible accuracy comparison, but differs from the paper's model/data matrix | `results/sst2_baseline_metrics.json` |
| Behavioral execution | MFT, INV and DIR evaluation | Official cases evaluated through a modern compatibility runner | functional reproduction | Test semantics are preserved while prediction plumbing is modernized | `results/checklist_case_results.csv` |
| QQP and SQuAD | Paper tasks | Not run | unavailable component | Explicitly excluded | project protocol |
| Commercial APIs | Paper systems | Not run | unavailable component | Explicitly excluded and not reproducibly versioned | project protocol |
| User study | Paper study | Not run | unavailable component | Explicitly excluded | project protocol |
| Training/fine-tuning | Some original model workflows | Not performed | unavailable component | Inference-only resource gate | `logs/run_all.log` |

Statuses describe components, not a claim of full-paper reproduction.
