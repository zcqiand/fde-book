# FDE實戰：從髒資料、翻車事故到 AI Agent 交付 - 程式碼清單

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | 繁體中文 | [Deutsch](README.de.md) | [Español](README.es.md)

## 關於本書

AI 專案在演示環境裡跑通，進到客戶現場常常出問題：髒資料接不住，Agent 的許可權沒收緊，效果沒有 eval 尺子可量，出了事故退不回去，交接只剩下一堆檔案。本書圍繞這條交付鏈展開，以四個隨書 lab 倉為骨架，四卷 28 章把髒資料接入、許可權與護欄、eval 與迴歸、故障回滾與交接逐段做成可驗收的工程，每章給出一個可驗收交付物和一組實驗前後對比實測數字。

本書寫給已在做 AI 專案交付、缺工程化方法的解決方案工程師、交付工程師與 AI 應用工程師，也寫給想轉 FDE 方向的中高階後端與資料工程師。全書圍繞工程交付本身展開，崗位認知、求職與薪酬不在本書範圍內；全部實測數字來自隨書四個 lab 倉，合成資料固定種子，無須外部服務與外網即可離線重跑。

讀完本書，你能帶走一條完整的交付物鏈：帶契約與報警的接入層、可重放的越權測試集、帶覆蓋率與攔截率讀數的 eval 臺賬、回滾劇本與 runbook，最終按 IaC、evals、MCP server、runbook 與受訓 owner 五件套清單逐項簽收。

## 本書特點

- 四個隨書 lab 倉貫穿全書：每章交付物落在可執行倉上，實測讀數可在凍結 tag 下重跑（fde-dirty-data、fde-agent-sandbox、fde-eval-kit、fde-chaos-rollback）。
- 每章一個可驗收交付物：契約、授權表、用例集、回滾劇本、runbook 或驗收清單，讀完能拿出可執行的東西。
- 每章給實驗前後對比讀數：漏報率、攔截率、恢復耗時、透過率逐項落表，不寫無數字的斷言。
- 口徑紀律全書統一：合成資料固定種子 20261219 可復現，公開論據逐處標出處並與 lab 讀數分欄表述，真實牆鍾讀數註明當次實測、重跑會變。
- 最常被跳過的兩步單獨立卷：建 eval 集與泛化沉澱佔整卷（第 15-21 章），與接入、護欄同等地位。
- 收口於交付能力地圖：第 27-28 章四倉聯合對賬，27 章交付物逐行對照，讀者按自評缺口定位回看對應章節。

## 案例倉庫

本倉為按章拆分的章節程式碼摘錄；完整可執行工程在下列四個 lab 倉，書內交付一律以凍結 tag 為準。

| 倉庫名 | 說明 |
| :--- | :--- |
| fde-dirty-data | 卷 1 髒資料接入（第 1-7 章）實測倉，凍結 tag v0.2.0-20261220，https://github.com/zcqiand/fde-dirty-data |
| fde-agent-sandbox | 卷 2 許可權與護欄（第 8-14 章）實測倉，凍結 tag v0.2.0-20261220，https://github.com/zcqiand/fde-agent-sandbox |
| fde-eval-kit | 卷 3 eval 與迴歸（第 15-21 章）實測倉，凍結 tag v0.2.1-20261220，https://github.com/zcqiand/fde-eval-kit |
| fde-chaos-rollback | 卷 4 故障、回滾與交接（第 22-26 章）實測倉，凍結 tag v0.2.0-20261220，https://github.com/zcqiand/fde-chaos-rollback |

> 第 27-28 章為四倉聯合彙總章，讀數取四倉 reports/summary.json 聯合對賬。

## 程式碼清單說明

本書所有程式碼清單均收錄於本目錄，對應書稿中「程式碼清單 N-M」標題塊。

### 執行環境

```bash
- Python 3.11 及以上（四仓实测环境 3.11.7）。
- 运行时依赖：pandas 2.3.3、numpy 2.4.6、pyarrow 26.0.1。
- 开发期依赖：pytest 9.2.0、ruff 0.15.21、mypy 1.20.2，仅开发期使用，不进运行时。
- 离线重跑：各仓执行 python scripts/make_reports.py 即可重出全部读数，固定种子 20261219；无外部服务、无 Docker、无外网、无 API key。
- 第 17 章模型档评分读数来自录制 fixture 离线回放（MiniMax-M3，OpenAI 兼容端点），重跑不调用真实模型。
```

### 目錄結構

```
src/
├── 代码清单1-* … 代码清单27-*   # 第 1-27 章，共 111 个清单文件（命名「代码清单N-M_ 描述.扩展名」）
└── extracted_code_manifest.json   # 全部清单索引（title/lang/chapter_file/line/extracted_file/source）
```
