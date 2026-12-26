# FDE in Practice: From Dirty Data and Mishaps to AI Agent Delivery - Code Listings

English | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | [Español](README.es.md)

## About This Book

AI projects often run fine in a demo environment but run into trouble on the customer site: dirty data cannot be ingested, Agent permissions are not locked down, results have no eval ruler to measure against, incidents cannot be rolled back, and handover leaves nothing but a pile of documents. Centered on this delivery chain and built on a skeleton of four companion lab repositories, this book's four volumes and 28 chapters turn dirty data ingestion, permissions and guardrails, eval and regression, and failure rollback and handover into acceptance-ready engineering step by step; each chapter provides an acceptance-ready deliverable and a set of before-and-after measured numbers from experiments.

This book is written for solutions engineers, delivery engineers, and AI application engineers who already deliver AI projects but lack engineering methods, as well as mid-to-senior backend and data engineers who want to move into FDE roles. The whole book centers on engineering delivery itself; role perception, job hunting, and compensation are outside its scope. All measured numbers come from the four companion lab repositories; synthetic data uses a fixed seed and can be rerun offline without external services or internet access.

After reading this book, you will walk away with a complete deliverable chain: an ingestion layer with contracts and alerts, a replayable privilege-escalation test suite, an eval ledger with coverage and interception-rate readings, rollback playbooks and runbooks, and finally sign-off item by item against a five-piece checklist of IaC, evals, MCP server, runbook, and trained owner.

## What Makes This Book Different

- Four companion lab repositories run through the whole book: each chapter's deliverable lands in a runnable repository, and measured readings can be rerun under a frozen tag (fde-dirty-data, fde-agent-sandbox, fde-eval-kit, fde-chaos-rollback).
- One acceptance-ready deliverable per chapter: a contract, authorization table, test case set, rollback playbook, runbook, or acceptance checklist; after reading, you have something executable in hand.
- Before-and-after readings for every chapter's experiments: miss rate, interception rate, recovery time, and pass rate are tabulated item by item; no assertion is made without numbers.
- Measurement discipline is consistent throughout the book: synthetic data is reproducible with fixed seed 20261219; every public claim is cited and presented in a separate column from lab readings; real wall-clock readings are noted as measured in that run and will vary on rerun.
- The two most often skipped steps get their own volume: building eval sets and generalizing lessons into reusable assets take a full volume (Chapters 15-21), on equal footing with ingestion and guardrails.
- The book closes with a delivery capability map: Chapters 27-28 perform a joint reconciliation across the four repositories, with Chapter 27 checking deliverables line by line, so readers can locate chapters to revisit based on their self-assessed gaps.

## Case Repositories

This repository contains chapter-by-chapter extracted code snippets; the complete runnable projects are in the four lab repositories below, and all deliverables in the book are subject to the frozen tags.

| Repository | Description |
| :--- | :--- |
| fde-dirty-data | Volume 1 dirty data ingestion (Chapters 1-7) lab repository, frozen tag v0.2.0-20261220, https://github.com/zcqiand/fde-dirty-data |
| fde-agent-sandbox | Volume 2 permissions and guardrails (Chapters 8-14) lab repository, frozen tag v0.2.0-20261220, https://github.com/zcqiand/fde-agent-sandbox |
| fde-eval-kit | Volume 3 eval and regression (Chapters 15-21) lab repository, frozen tag v0.2.1-20261220, https://github.com/zcqiand/fde-eval-kit |
| fde-chaos-rollback | Volume 4 failure, rollback, and handover (Chapters 22-26) lab repository, frozen tag v0.2.0-20261220, https://github.com/zcqiand/fde-chaos-rollback |

> Chapters 27-28 are joint summary chapters across the four repositories; readings are reconciled jointly from reports/summary.json in all four repositories.

## About the Code Listings

All code listings in this book are collected in this directory, corresponding to the "代码清单 N-M" (Listing N-M) heading blocks in the manuscript.

### Environment

```bash
- Python 3.11 or later (the four repositories were tested in 3.11.7).
- Runtime dependencies: pandas 2.3.3, numpy 2.4.6, pyarrow 26.0.1.
- Development dependencies: pytest 9.2.0, ruff 0.15.21, mypy 1.20.2; for development only, not part of the runtime.
- Offline rerun: run python scripts/make_reports.py in each repository to regenerate all readings, with fixed seed 20261219; no external services, no Docker, no internet, no API key.
- The Chapter 17 model-tier scoring readings come from offline replay of recorded fixtures (MiniMax-M3, OpenAI-compatible endpoint); reruns do not call a real model.
```

### Directory Structure

```
src/
├── 代码清单1-* … 代码清单27-*   # Chapters 1-27, 111 listing files in total (named 「代码清单N-M_ 描述.扩展名」, i.e. ListingN-M_description.ext)
└── extracted_code_manifest.json   # Index of all listings (title/lang/chapter_file/line/extracted_file/source)
```
