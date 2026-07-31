# 情感测试功能性重建审计（已停止）

## 结论

本阶段未完成逐字文本对齐，项目按严格停止条件归档为 **Legacy artifact reproducibility audit**。本阶段没有使用 pickle 或 dill，没有尝试新 Python 版本，没有下载模型，也没有运行 SST-2 或官方预测评价。

这项审计仅属于 **adaptation**。由于未恢复每项测试的边界、抽样索引和展开顺序，不把任何内容标记为 exact reproduction，也不声称已经完成 functional reproduction。

## 官方材料

* 情感 notebook：`notebooks/Sentiment.ipynb`，SHA-256 `8c591244736ef5d719866c6d95fdad704fc1169ad8cdb4ade23f078eea7e65d9`。
* 展平文本：`release_data/sentiment/tests_n500`，逻辑文本行数 87,470，SHA-256 `8c8820b6031c78278cc6fddcf122e4c1975576e74ff31f9866f4241b12c805ab`。
* 官方 BERT predictions：`release_data/sentiment/predictions/bert`，逻辑行数 87,470，SHA-256 `e8d623077eb03130aa67f61ba54867a9920d11244c6f31cbb4e935a568a19690`。
* 上游 commit：`4e6e5e33a26f30c20ed602b2050f6c73e123cc23`。

Notebook 源码审计识别出 38 项测试定义：20 MFT、13 INV、5 DIR。逐测试的名称、capability、类型、notebook cell、expectation 来源与人工解释标记见 `results/reconstruction_manifest.csv`。

## 无法通过的边界与顺序证明

Notebook cell 90 调用 `suite.to_raw_file('/tmp/temp2', n=500, seed=1)`。上游 `TestSuite.create_raw_example_list` 按 suite 中的测试顺序调用每个测试的 `to_raw_examples`；`AbstractTest.example_list_and_indices` 再针对每项测试独立抽样，并把一组 INV/DIR 案例展开为多条文本。

但发布的 `tests_n500` 只有文本，没有测试名称、边界或 case index。边界所需的 `test_ranges`、`run_idxs` 和 `result_indexes` 只保存在当时的 suite 运行状态。Notebook 还从开发者本地绝对路径读取未随仓库发布的 `Tweets.csv`，并依赖历史 spaCy parsing、BERT replacement 和 NumPy 随机状态生成部分测试。

因此，虽然能从 notebook 静态识别测试定义，却无法证明 87,470 条文本分别属于哪项测试，也无法从源材料逐字重放原有抽样顺序。强行按行数、预测变化或模糊文本匹配猜测边界会违反停止条件。

## 未执行阶段

* 没有使用官方 BERT predictions 计算 MFT、INV、DIR 或 capability 失败率。
* 没有生成 `official_bert_reconstructed_summary.csv` 或声称评价器得到验证。
* 没有下载 DistilBERT。
* 没有运行 SST-2 或行为测试。
* 没有处理 neutral 测试，因为模型阶段未开始。

## 可支持与不可支持的结论

当前证据只支持：官方文本与官方 prediction 的逻辑行数一致，notebook 中存在 MFT、INV 和 DIR 定义，并可静态审计出 38 个测试名称。它不支持测试边界、逐案例 expectation、失败率、官方评价器复现或任何现代模型行为结论。
