# Skill 迭代评测与回归指南（Evals）

本目录用于对 `.agents/skills/harmony-ui-design/` 进行**可量化、可回归、可对比的持续迭代测试**。

## 评测闭环工作流

```text
1. 修订 SKILL.md / references / tokens
         │
         ▼
2. 静态完整性门禁: python scripts/validate_skill.py
         │
         ▼
3. 知识覆盖回归:   python scripts/run_eval.py --check-skill --save-baseline v1.0
         │
         ▼
4. 导出实战评测包: python scripts/run_eval.py --export-prompts evals/runs/v1.0-prompts
   (用目标模型 + 本 Skill 逐题生成输出，保存为 HUI-01.md .. HUI-12.md)
         │
         ▼
5. 自动打分与对比: python scripts/run_eval.py --score evals/runs/v1.0-outputs --save-baseline v1.0-live
                   python scripts/run_eval.py --diff evals/baselines/v1.0-live.json evals/baselines/v1.1-live.json
```

## 目录说明
- [`rubric.md`](./rubric.md)：7 维度 100 分制评分量表与 7 条零容忍致命红线（Fatal Flags）。
- [`cases.json`](./cases.json)：覆盖 **React、KMP、KuiklyUI、ArkTS、Flutter** 五大 UI 库 × **手机、双/阔折叠、平板、PC、智能座舱、穿戴、智慧屏** 全设备 × **沉浸光感、对抗性反模式、元服务、RTL 全球化与隐私**的 12 道标准评测题。
- `baselines/`：每次迭代沉淀的结构化 JSON 评测报告与版本基线。
