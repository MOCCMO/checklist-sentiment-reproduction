import json
from common import ROOT
v=json.loads((ROOT/'results/validation_report.json').read_text())
u=json.loads((ROOT/'environment/upstream_versions.json').read_text())
text=f'''# CheckList 英文情感分析受控部分复现报告

## 结论摘要

本项目**不是整篇论文复现**。本次运行在资源门禁及官方套件兼容阶段停止，因此不报告虚构指标。官方文件得到原样保存与哈希，但没有成功反序列化。

## 论文问题与方法

总体准确率会平均掉少见但系统性的错误。MFT 检查最小功能，INV 检查意义保持编辑下预测是否稳定，DIR 检查受控编辑后分数是否按预期方向变化。

## 范围与证据等级

官方 artifact 获取和哈希属于 exact reproduction；现代模型适配器设计属于 functional reproduction；DistilBERT 与 SST-2 替代原论文完整模型矩阵属于 adaptation；QQP、SQuAD、商业 API、用户研究、训练均为 unavailable component。

## 实际失败阶段

官方上游 commit 为 `{u.get('commit')}`，套件 SHA-256 为 `{u.get('suite_sha256')}`。原样加载先因未安装被禁止的 Jupyter/ipywidgets 失败；最小 viewer stub 后又因旧 dill 中 Python code object 与 Python 3.11/3.12 不兼容失败。完整堆栈位于 `logs/`。此外，PyPI 解析出的 Linux PyTorch 环境实际为 5,287,697,642 bytes，超过 4 GB 门限，故停止模型与数据步骤。

## 未产生的结果

SST-2 accuracy、macro F1、MFT/INV/DIR 失败率、capability 排名和 20 个失败案例均不可用。没有重新生成、删除或伪造案例。

## 能与不能支持的结论

证据支持“发布 artifact 在本环境存在现代序列化兼容障碍”和“当前解析环境超过门限”。它不能支持任何模型行为、模型理解机制或完整论文复现结论。

## 向英汉翻译评价迁移

框架思想值得迁移：可设计最小翻译功能、实体/数字不变性及礼貌程度等方向性测试。但应先建立经人工审校的双语期望、指标和错误分类；本次没有行为结果，因而只建议小规模可行性研究，不建议直接扩大。

## 验证

状态计数：{v['counts']}。下一步应制作不执行任意旧 code object 的官方套件数据转换器，或由上游发布安全、版本中立的 JSON artifact，并采用可获得的 CPU-only PyTorch wheel。
'''
(ROOT/'report/reproduction_report.md').write_text(text)
