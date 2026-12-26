# FDE in der Praxis: Von schmutzigen Daten und Pannen bis zur Auslieferung von KI-Agenten - Codelistings

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | Deutsch | [Español](README.es.md)

## Über dieses Buch

KI-Projekte laufen in der Demo-Umgebung oft problemlos, doch beim Kunden vor Ort treten regelmäßig Probleme auf: Schmutzige Daten werden nicht abgefangen, die Berechtigungen der Agenten sind nicht eingeschränkt, die Ergebnisse lassen sich an keinem Eval-Maßstab messen, nach einem Vorfall gibt es kein Zurückrollen, und bei der Übergabe bleibt nur ein Stapel Dokumente. Dieses Buch folgt dieser Auslieferungskette und nutzt vier begleitende Lab-Repositories als Skelett; in vier Bänden und 28 Kapiteln werden Datenaufnahme, Berechtigungen und Guardrails, Eval und Regression sowie Fehler-Rollback und Übergabe Schritt für Schritt zu abnahmefähiger Technik ausgearbeitet. Jedes Kapitel liefert ein abnahmefähiges Ergebnis und eine Reihe von Vorher-Nachher-Messwerten aus Experimenten.

Dieses Buch richtet sich an Solutions Engineers, Delivery Engineers und KI-Anwendungsentwickler, die bereits KI-Projekte ausliefern, aber methodische Werkzeuge vermissen, sowie an erfahrene Backend- und Datenentwickler, die in eine FDE-Rolle wechseln möchten. Das gesamte Buch konzentriert sich auf die technische Auslieferung selbst; Rollenverständnis, Jobsuche und Vergütung liegen außerhalb seines Umfangs. Alle Messwerte stammen aus den vier begleitenden Lab-Repositories; die synthetischen Daten verwenden einen festen Seed und können ohne externe Dienste und ohne Internetzugang offline erneut ausgeführt werden.

Nach dem Lesen nehmen Sie eine vollständige Ergebnis-Kette mit: eine Aufnahmeschicht mit Verträgen und Alarmen, eine wiederspielbare Testsuite für Rechteüberschreitungen, ein Eval-Journal mit Coverage- und Abfangquoten-Werten, Rollback-Drehbücher und Runbooks und schließlich die punktuelle Abnahme anhand einer Fünf-Punkte-Checkliste aus IaC, Evals, MCP-Server, Runbook und geschultem Owner.

## Merkmale dieses Buchs

- Vier begleitende Lab-Repositories ziehen sich durch das ganze Buch: Das Ergebnis jedes Kapitels landet in einem ausführbaren Repository, und die Messwerte lassen sich unter einem eingefrorenen Tag erneut ausführen (fde-dirty-data, fde-agent-sandbox, fde-eval-kit, fde-chaos-rollback).
- Ein abnahmefähiges Ergebnis pro Kapitel: ein Vertrag, eine Berechtigungstabelle, ein Testfallset, ein Rollback-Drehbuch, ein Runbook oder eine Abnahmecheckliste; nach dem Lesen haben Sie etwas Ausführbares in der Hand.
- Vorher-Nachher-Messwerte pro Kapitel: Verpassquote, Abfangquote, Wiederherstellungsdauer und Bestehensquote werden Punkt für Punkt tabelliert; es gibt keine Aussage ohne Zahlen.
- Einheitliche Messdisziplin im ganzen Buch: Synthetische Daten sind mit festem Seed 20261219 reproduzierbar; öffentliche Belege werden an jeder Stelle zitiert und in einer eigenen Spalte von den Lab-Messwerten getrennt dargestellt; reale Wanduhr-Messwerte sind als bei diesem Lauf gemessen gekennzeichnet und ändern sich bei erneutem Lauf.
- Die beiden am häufigsten übersprungenen Schritte erhalten einen eigenen Band: Eval-Sets aufbauen und Verallgemeinerung festhalten füllen einen ganzen Band (Kapitel 15-21) und stehen gleichrangig neben Aufnahme und Guardrails.
- Den Abschluss bildet eine Auslieferungsfähigkeitskarte: Kapitel 27-28 gleichen die vier Repositories gemeinsam ab, Kapitel 27 stellt die Ergebnisse Zeile für Zeile gegenüber, und Leser verorten anhand ihrer selbst eingeschätzten Lücken die passenden Kapitel zum Nachlesen.

## Fall-Repositories

Dieses Repository enthält kapitelweise ausgelagerte Codeauszüge; die vollständigen ausführbaren Projekte liegen in den folgenden vier Lab-Repositories, und für alle Ergebnisse im Buch gilt der eingefrorene Tag.

| Repository | Beschreibung |
| :--- | :--- |
| fde-dirty-data | Band 1 Datenaufnahme (Kapitel 1-7), Mess-Repository, eingefrorener Tag v0.2.0-20261220, https://github.com/zcqiand/fde-dirty-data |
| fde-agent-sandbox | Band 2 Berechtigungen und Guardrails (Kapitel 8-14), Mess-Repository, eingefrorener Tag v0.2.0-20261220, https://github.com/zcqiand/fde-agent-sandbox |
| fde-eval-kit | Band 3 Eval und Regression (Kapitel 15-21), Mess-Repository, eingefrorener Tag v0.2.1-20261220, https://github.com/zcqiand/fde-eval-kit |
| fde-chaos-rollback | Band 4 Fehler, Rollback und Übergabe (Kapitel 22-26), Mess-Repository, eingefrorener Tag v0.2.0-20261220, https://github.com/zcqiand/fde-chaos-rollback |

> Kapitel 27-28 sind gemeinsame Sammelkapitel über alle vier Repositories; die Messwerte stammen aus dem gemeinsamen Abgleich der reports/summary.json aller vier Repositories.

## Zu den Codelistings

Alle Codelistings dieses Buchs sind in diesem Verzeichnis gesammelt und entsprechen den Überschriftenblöcken "代码清单 N-M" (Listing N-M) im Manuskript.

### Laufzeitumgebung

```bash
- Python 3.11 oder neuer (die vier Repositories wurden in 3.11.7 gemessen).
- Laufzeitabhängigkeiten: pandas 2.3.3, numpy 2.4.6, pyarrow 26.0.1.
- Entwicklungsabhängigkeiten: pytest 9.2.0, ruff 0.15.21, mypy 1.20.2, nur für die Entwicklung und nicht zur Laufzeit.
- Offline-Wiederholung: In jedem Repository erzeugt python scripts/make_reports.py alle Messwerte neu, fester Seed 20261219; keine externen Dienste, kein Docker, kein Internet, kein API-Key.
- Die Modellstufen-Bewertungswerte aus Kapitel 17 stammen aus der Offline-Wiedergabe aufgezeichneter Fixtures (MiniMax-M3, OpenAI-kompatibler Endpunkt); bei erneutem Lauf wird kein echtes Modell aufgerufen.
```

### Verzeichnisstruktur

```
src/
├── 代码清单1-* … 代码清单27-*   # Kapitel 1-27, insgesamt 111 Listing-Dateien (Benennung 「代码清单N-M_ 描述.扩展名」, d. h. ListingN-M_description.ext)
└── extracted_code_manifest.json   # Index aller Listings (title/lang/chapter_file/line/extracted_file/source)
```
