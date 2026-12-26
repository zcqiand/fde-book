# FDE实战：从脏数据、翻车事故到 AI Agent 交付 - 代码清单

[English](README.md) | [日本語](README.ja.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | [Español](README.es.md)

## 关于本书

AI 项目在演示环境里跑通，进到客户现场常常出问题：脏数据接不住，Agent 的权限没收紧，效果没有 eval 尺子可量，出了事故退不回去，交接只剩下一堆文档。本书围绕这条交付链展开，以四个随书 lab 仓为骨架，四卷 28 章把脏数据接入、权限与护栏、eval 与回归、故障回滚与交接逐段做成可验收的工程，每章给出一个可验收交付物和一组实验前后对比实测数字。

本书写给已在做 AI 项目交付、缺工程化方法的解决方案工程师、交付工程师与 AI 应用工程师，也写给想转 FDE 方向的中高级后端与数据工程师。全书围绕工程交付本身展开，岗位认知、求职与薪酬不在本书范围内；全部实测数字来自随书四个 lab 仓，合成数据固定种子，无须外部服务与外网即可离线重跑。

读完本书，你能带走一条完整的交付物链：带契约与报警的接入层、可重放的越权测试集、带覆盖率与拦截率读数的 eval 台账、回滚剧本与 runbook，最终按 IaC、evals、MCP server、runbook 与受训 owner 五件套清单逐项签收。

## 本书特点

- 四个随书 lab 仓贯穿全书：每章交付物落在可运行仓上，实测读数可在冻结 tag 下重跑（fde-dirty-data、fde-agent-sandbox、fde-eval-kit、fde-chaos-rollback）。
- 每章一个可验收交付物：契约、授权表、用例集、回滚剧本、runbook 或验收清单，读完能拿出可执行的东西。
- 每章给实验前后对比读数：漏报率、拦截率、恢复耗时、通过率逐项落表，不写无数字的断言。
- 口径纪律全书统一：合成数据固定种子 20261219 可复现，公开论据逐处标出处并与 lab 读数分栏表述，真实墙钟读数注明当次实测、重跑会变。
- 最常被跳过的两步单独立卷：建 eval 集与泛化沉淀占整卷（第 15-21 章），与接入、护栏同等地位。
- 收口于交付能力地图：第 27-28 章四仓联合对账，27 章交付物逐行对照，读者按自评缺口定位回看对应章节。

## 案例仓库

本仓为按章拆分的章节代码摘录；完整可运行工程在下列四个 lab 仓，书内交付一律以冻结 tag 为准。

| 仓库名 | 说明 |
| :--- | :--- |
| fde-dirty-data | 卷 1 脏数据接入（第 1-7 章）实测仓，冻结 tag v0.2.0-20261220，https://github.com/zcqiand/fde-dirty-data |
| fde-agent-sandbox | 卷 2 权限与护栏（第 8-14 章）实测仓，冻结 tag v0.2.0-20261220，https://github.com/zcqiand/fde-agent-sandbox |
| fde-eval-kit | 卷 3 eval 与回归（第 15-21 章）实测仓，冻结 tag v0.2.1-20261220，https://github.com/zcqiand/fde-eval-kit |
| fde-chaos-rollback | 卷 4 故障、回滚与交接（第 22-26 章）实测仓，冻结 tag v0.2.0-20261220，https://github.com/zcqiand/fde-chaos-rollback |

> 第 27-28 章为四仓联合汇总章，读数取四仓 reports/summary.json 联合对账。

## 代码清单说明

本书所有代码清单均收录于本目录，对应书稿中「代码清单 N-M」标题块。

### 运行环境

```bash
- Python 3.11 及以上（四仓实测环境 3.11.7）。
- 运行时依赖：pandas 2.3.3、numpy 2.4.6、pyarrow 26.0.1。
- 开发期依赖：pytest 9.2.0、ruff 0.15.21、mypy 1.20.2，仅开发期使用，不进运行时。
- 离线重跑：各仓执行 python scripts/make_reports.py 即可重出全部读数，固定种子 20261219；无外部服务、无 Docker、无外网、无 API key。
- 第 17 章模型档评分读数来自录制 fixture 离线回放（MiniMax-M3，OpenAI 兼容端点），重跑不调用真实模型。
```

### 目录结构

```
src/
├── 代码清单1-* … 代码清单27-*   # 第 1-27 章，共 111 个清单文件（命名「代码清单N-M_ 描述.扩展名」）
└── extracted_code_manifest.json   # 全部清单索引（title/lang/chapter_file/line/extracted_file/source）
```
