# Credit Card Fraud Detection

Dieses Projekt untersucht, wie gut klassische Machine-Learning-Modelle betrügerische Kreditkartentransaktionen erkennen. Drei Jupyter-Notebooks führen von der explorativen Datenanalyse über die Aufbereitung und das Training bis zur Bewertung und zu Beispielvorhersagen. Die Experimente verwenden historisch aufgezeichnete, anonymisierte Transaktionen von Worldline und der Université Libre de Bruxelles.

## Problemstellung

Ein Betrugsalarm kann eine nicht autorisierte Zahlung zur Prüfung markieren. Ein übersehener Betrug kann finanzielle Schäden verursachen, während ein Fehlalarm eine berechtigte Zahlung verzögert oder zu zusätzlichem Prüfaufwand führt. Im verwendeten Datensatz sind nur 492 von 284.807 Transaktionen betrügerisch. Eine Vorhersage, die jede Transaktion als legitim einstuft, erreicht damit rund **99,83 % Accuracy bei 0 % Betrugs-Recall**. Die anonymisierten Merkmale und der Beobachtungszeitraum von zwei Tagen begrenzen zudem, welche Zusammenhänge sich erklären oder auf neue Zeiträume übertragen lassen.

## Projektstruktur und Experimente

| Datei oder Verzeichnis | Inhalt |
| --- | --- |
| [`notebooks/random-undersampling.ipynb`](notebooks/random-undersampling.ipynb) | EDA, Random Undersampling, IQR-Filter, fünf Klassifikatoren, Gittersuche, ROC und Vorhersage-Demo |
| [`notebooks/undersampling-variants.ipynb`](notebooks/undersampling-variants.ipynb) | Frühere Versuchsreihe mit vier Klassifikatoren, NearMiss, Lernkurven und Precision-Recall-Analyse |
| [`notebooks/smote.ipynb`](notebooks/smote.ipynb) | SMOTE auf dem Trainingssplit, Training auf einem begrenzten Ausschnitt, stratifizierter Test, Konfusionsmatrizen und ROC |
| [`data/`](data/README.md) | Anleitung für Datenbezug und lokale Beispieldatei |
| [`docs/project-report.md`](docs/project-report.md) | Deutschsprachige Fassung des Projektberichts mit Methoden, Befunden und Literaturverweisen |
| [`docs/results.md`](docs/results.md) | Alle Ergebnisreihen, Modellvergleiche, Bilder, Beispielvorhersagen und Ergebnisse des Prüflaufs |
| [`docs/repository-struktur.md`](docs/repository-struktur.md) | Dateizuordnung, vollständiger Verzeichnisbaum und Prüfprotokoll |
| [`requirements.txt`](requirements.txt) | Geprüfte Abhängigkeiten für die Notebooks |

Der Code steht in den Notebooks. Python, pandas und NumPy übernehmen das Einlesen und die Verarbeitung der Daten. Matplotlib, Seaborn und SciPy dienen der Visualisierung und Verteilungsanalyse. scikit-learn stellt Klassifikatoren, Skalierung und Metriken bereit. imbalanced-learn liefert NearMiss und SMOTE. JupyterLab ist die Ausführungsumgebung.

## Installation und Ausführung

Der Prüflauf verwendete **Python 3.12.14**. Die ursprünglichen Notebooks nennen Python 3.11.5 in ihren Metadaten. Für die unten angegebenen Paketversionen ist **Python 3.12** die nachvollzogene Umgebung.

Wechsle nach dem Klonen oder Entpacken in den Projektordner. Erstelle und aktiviere dort eine virtuelle Umgebung.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux und macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Installiere die Abhängigkeiten, lege `data/creditcard.csv` wie in der [Datenanleitung](data/README.md) beschrieben ab und starte JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

1. Öffne `notebooks/random-undersampling.ipynb`. Führe die Zellen von oben nach unten aus, etwa über **Run → Run All Cells**. Die letzte Auswertung erzeugt `data/demo-transactions.csv` mit bereits skalierten Beispieldaten und zeigt die vorhergesagten Klassen der fünf Grid-Modelle.
2. Führe `notebooks/undersampling-variants.ipynb` in einem eigenen Kernel aus, um die frühe Modellreihe, NearMiss und die Lernkurven zu reproduzieren.
3. Führe `notebooks/smote.ipynb` in einem eigenen Kernel aus. Das Notebook benötigt für die Hauptauswertung nur `data/creditcard.csv`. Bei vorliegender Demo-Datei zeigt die letzte Zelle auch Beispielvorhersagen. Die SVC mit Wahrscheinlichkeitskalibrierung und die Fünffach-Kreuzvalidierung auf 200.000 Zeilen sind rechenintensiv und können je nach Rechner deutlich länger als zehn Minuten dauern.

Die Modelle befinden sich nach dem Training im Speicher des jeweiligen Kernels. Die Notebooks zeigen Kennzahlen, Kurven und Vorhersagen in der Sitzung. Die archivierten Abbildungen und Tabellen stehen unter `docs/`. Die Demo-CSV ist eine lokale Arbeitsdatei im ignorierten Datenordner.

## Datengrundlage und EDA

`creditcard.csv` hat **284.807 Zeilen, 30 numerische Eingabemerkmale und das Ziel `Class`**. `V1` bis `V28` sind vom Datenanbieter berechnete PCA-Komponenten. `Time` misst Sekunden seit der ersten erfassten Transaktion, `Amount` enthält den Betrag. `Class = 0` kennzeichnet 284.315 legitime Zahlungen und `Class = 1` die 492 Betrugsfälle (rund 0,173 %). Die Datei stammt aus einer Forschungserhebung über zwei Tage im September 2013. Datenbezug, Lizenz und Prüfsumme sind in der [Datenanleitung](data/README.md) dokumentiert. [Datensatzbeschreibung auf Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Die Notebooks prüfen Spalten, fehlende Werte und Klassenhäufigkeiten. Sie vergleichen die Betrags- und Zeitverteilung, Korrelationsmatrizen der Gesamt- und Teilstichprobe sowie Boxplots ausgewählter PCA-Merkmale nach Klasse. In der archivierten Teilstichprobe zeigen etwa `V17`, `V14`, `V12` und `V10` niedrigere Werte bei Betrugsfällen. t-SNE, PCA und Truncated SVD bilden je zwei Dimensionen für die Visualisierung. Das Modelltraining verwendet alle 30 Eingabemerkmale.

![Klassenverteilung der Originaldaten](docs/figures/undersampling/original-class-distribution.png)

*Archivierte EDA. Die Höhe der Balken zeigt, wie selten Betrug im Ausgangsdatensatz ist. Weitere [EDA-Abbildungen](docs/project-report.md) dokumentieren Korrelationen, IQR-Filterung und Projektionen.*

## Vorverarbeitung und Versuchsablauf

```mermaid
flowchart TD
    A["Kaggle-CSV"] --> B["EDA und RobustScaler für Time und Amount"]
    B --> C["Random Undersampling und IQR-Filter"]
    B --> D["Stratifizierter 80/20-Split"]
    C --> E["80/20-Split des Subsamples"]
    D --> F["SMOTE auf Trainingsdaten"]
    F --> G["Erste 200.000 Trainingszeilen"]
    E --> H["Standardmodelle und GridSearchCV"]
    G --> I["Fünf Standardmodelle und Testsplit"]
    H --> J["Klassifikationsbericht, ROC und Demo"]
    I --> K["Klassifikationsbericht, Konfusionsmatrizen und ROC"]
```

- **Skalierung.** `RobustScaler` subtrahiert den Median und skaliert standardmäßig mit dem Interquartilsabstand. Betrag und Zeit werden getrennt verarbeitet und durch `scaled_amount` und `scaled_time` ersetzt. Die Originaldaten enthalten keine fehlenden Werte. Die historische Skalierung passt die beiden Scaler vor der Aufteilung auf den Gesamtdaten an.
- **Random Undersampling.** Nach einer Zufallsmischung bleiben alle 492 Betrugsfälle und 492 legitime Fälle übrig. Für `V14`, `V12` und `V10` berechnet der Code nacheinander Grenzen aus den Betrugsfällen (Q1 − 1,5 × IQR und Q3 + 1,5 × IQR). Er entfernt danach Zeilen beider Klassen außerhalb der Grenzen. Darauf folgt der 80/20-Split mit `random_state=42`. Ein zusätzlicher stratifizierter Fünffach-Split der Gesamtdaten dient im Haupt-Notebook zur Orientierung. Das Varianten-Notebook verwendet daraus den letzten Fold für seine historische PR-Auswertung.
- **NearMiss.** Das Varianten-Notebook zeigt zusätzlich die Klassenverteilung nach NearMiss und setzt NearMiss mit logistischer Regression in einer Pipeline innerhalb der Trainings-Folds ein. NearMiss Version 1 wählt Mehrheitsbeispiele anhand der Nähe zu Minderheitsbeispielen.
- **SMOTE.** Der stratifizierte 80/20-Split mit `random_state=42` liefert 227.845 Trainings- und 56.962 Testzeilen. SMOTE mit `sampling_strategy="minority"` und `random_state=42` erzeugt synthetische Betrugsbeispiele durch Interpolation zwischen Minderheitsbeispielen. Nach dem Resampling enthält der Trainingssatz 227.451 Fälle je Klasse. Die Modelle erhalten im historischen Aufbau die ersten 200.000 Zeilen. Der Ausschnitt umfasst **199.658 legitime, 342 betrügerische und 0 synthetische Fälle**. Der Test behält die ursprüngliche Klassenverteilung.

## Modelle und Hyperparameter

Die Standardläufe verwenden die Konstruktor-Defaults von scikit-learn. `SVC(probability=True)` im SMOTE-Notebook ermöglicht auch Wahrscheinlichkeiten für die Beispieldaten. Die beiden Undersampling-Notebooks durchsuchen Parameterkombinationen im Trainingssplit per `GridSearchCV` mit fünf Folds und Accuracy als Auswahlkriterium. Eine anschließende erneute Kreuzvalidierung nutzt denselben Trainingspool. Einen separaten Validierungssplit gibt es in diesem Aufbau nicht.

| Modell | Funktionsweise und untersuchte Einstellungen |
| --- | --- |
| **Logistische Regression** | Lineare Entscheidungsfunktion mit logistischer Wahrscheinlichkeit. `C` steuert die inverse Regularisierungsstärke. Die Hauptsuche verwendet `liblinear` mit L1 und L2 und sieben `C`-Werten von 0,001 bis 1.000. Die frühe Variante verwendet `lbfgs` mit L2. |
| **Support Vector Classifier (SVC)** | Trennt Klassen über eine maximale Marge. `C` gewichtet Verletzungen der Marge und `kernel` bestimmt die Transformation. Verglichen werden `C` = 0,5 / 0,7 / 0,9 / 1 und `rbf`, `poly`, `sigmoid` und `linear`. |
| **Random Forest** | Mittelt die Vorhersagewahrscheinlichkeiten mehrerer Entscheidungsbäume. Die Suche variiert Baumanzahl `n_estimators`, maximale Tiefe, Mindestgröße für einen Split und Mindestgröße eines Blatts. |
| **AdaBoost** | Baut sukzessive schwache Klassifikatoren auf und gewichtet Fehler der vorigen Stufe stärker. Die Suche variiert die Anzahl der Stufen und die `learning_rate` als Gewicht pro Stufe. |
| **Gradient Boosting** | Fügt Bäume hinzu, die den aktuellen Verlust über dessen Gradienten verringern. Die Suche variiert Baumanzahl, Lernrate und Baumtiefe. |
| **K-Nearest Neighbors (KNN)** | Die Klasse ergibt sich aus der Nachbarschaft im Merkmalsraum. Die frühe Variante variiert `n_neighbors` = 2, 3, 4 und den Suchalgorithmus. |
| **Entscheidungsbaum** | Lernt Merkmalsgrenzen, um die Klassen schrittweise zu trennen. Die frühe Variante vergleicht `gini` und `entropy` als Split-Kriterien, Tiefe 2 oder 3 und mindestens 5 oder 6 Zeilen pro Blatt. |

Alle Suchwerte und die im Prüflauf gewählten Kombinationen sind im [Projektbericht](docs/project-report.md) und unter [Ergebnisse](docs/results.md) angegeben. Der Projektansatz priorisiert Betrugsfälle über Resampling und die Auswertung von Precision, Recall und F1 der Klasse 1. Die Klassifikatoren verwenden ihre Standard-Zielfunktionen und die im Code gezeigten Einstellungen. Formale Fehlklassifikationskosten, Klassengewichte oder betragsbezogene Gewichte sind mögliche Erweiterungen.

## Archivierte Modellergebnisse

Die folgende Tabelle gehört ausschließlich zum **stratifizierten Testsplit des SMOTE-Notebooks** mit 56.864 legitimen und 98 betrügerischen Fällen. TP, FP und FN sind aus den archivierten Konfusionsmatrizen übernommen. Precision, Recall und F1 sind daraus berechnet. Die ROC-AUC stammt aus der archivierten ROC-Abbildung.

| Modell | TP | FP | FN | Precision (Betrug) | Recall (Betrug) | F1 (Betrug) | ROC-AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistische Regression | 62 | 13 | 36 | 0,827 | 0,633 | 0,717 | 0,9589 |
| SVC | 71 | 2 | 27 | 0,973 | 0,724 | 0,830 | 0,9655 |
| **Random Forest** | **81** | 5 | **17** | 0,942 | **0,827** | **0,880** | 0,9476 |
| AdaBoost | 73 | 26 | 25 | 0,737 | 0,745 | 0,741 | **0,9759** |
| Gradient Boosting | 21 | 1 | 77 | 0,955 | 0,214 | 0,350 | 0,3419 |

![Erkannte und übersehene Betrugsfälle sowie Fehlalarme je Modell](docs/figures/smote/fraud-outcomes.png)

Auf diesem Testsplit ist **Random Forest der Kandidat mit dem höchsten Betrugs-Recall und F1**. Er erkennt 81 von 98 Betrugsfällen bei fünf Fehlalarmen. SVC hat nur zwei Fehlalarme, übersieht aber zehn Betrugsfälle mehr. AdaBoost ordnet die Fälle über alle Schwellen hinweg nach ROC-AUC am besten ein, verursacht am verwendeten Entscheidungspunkt jedoch 26 Fehlalarme. Gradient Boosting übersieht 77 Betrugsfälle. Die sehr hohe Accuracy aller fünf Modelle verdeckt diese Unterschiede.

Im archivierten **Random-Undersampling-Standardlauf** umfasst der Test 100 legitime und 89 betrügerische Fälle. SVC erreicht dort Betrugs-F1 0,96 bei 0 FP und 7 FN. Random Forest und AdaBoost folgen mit F1 0,95. Im getunten Haupt-Notebook führt SVC auch bei den Out-of-Fold-ROC-Werten (0,9783 in der Grafik). Im **frühen Undersampling-Lauf** erzielt SVC mit 0,9725 die höchste aufgezeichnete ROC-AUC, gefolgt von logistischer Regression (0,9699), KNN (0,9363) und Entscheidungsbaum (0,9177). Die beiden Undersampling-Tests und die stratifizierte Auswertung verwenden unterschiedliche Datenaufteilungen und Klassenanteile.

Der [vollständige Ergebnisbericht](docs/results.md) enthält Klassenberichte, alle CV- und ROC-Werte, die Auswertung der zehn Demofälle, abweichende Tabellen aus dem Word-Bericht und die Ergebnisse der erneuten Ausführung.

## Bewertungsmetriken

| Metrik | Aussage |
| --- | --- |
| **Konfusionsmatrix** | Zeilen sind Ist-Klassen, Spalten Modellklassen in der Reihenfolge 0, 1. TN sind korrekt erkannte legitime Fälle, TP erkannte Betrugsfälle, FP Fehlalarme und FN übersehene Betrugsfälle. |
| **Accuracy** | `(TP + TN) / N`. Bei extrem seltenem Betrug wird sie von der Mehrheitsklasse bestimmt. CV-Accuracy mittelt die Accuracy über Validierungsfolds. |
| **Precision** | `TP / (TP + FP)`. Gibt an, wie viele ausgelöste Betrugsalarme korrekt sind. |
| **Recall / Sensitivität** | `TP / (TP + FN)`. Gibt an, wie viele der tatsächlichen Betrugsfälle erkannt werden. |
| **Spezifität** | `TN / (TN + FP)`. Entspricht dem Recall für Klasse 0. |
| **F1** | Harmonisches Mittel aus Precision und Recall. |
| **ROC-AUC** | Bewertet die Rangordnung der Modellwerte über Entscheidungsschwellen anhand von Recall und Fehlalarmrate. |
| **Precision-Recall und Average Precision (AP)** | Zeigen den Trade-off zwischen erkannten Betrugsfällen und korrekten Alarmen. AP fasst die Precision über Recall-Zuwächse zusammen. Die frühe Variante berechnet AP für eine einzelne logistische Regression. |

Eine niedrigere Alarmschwelle kann den Recall erhöhen und zusätzliche Fehlalarme auslösen. Wie viele zusätzliche Prüfungen vertretbar sind, hängt von den Kosten und dem Prüfprozess ab. Die Experimente verwenden die Entscheidung der jeweiligen Standardmodelle und für die Demo bei verfügbaren Klassenwahrscheinlichkeiten deren Maximum.

## Einschränkungen und mögliche Erweiterungen

- **Datenleckage und Vergleichbarkeit.** Die Scaler lernen vor der Aufteilung auf allen Daten. Beim Random Undersampling werden die Daten vor dem 80/20-Split reduziert und anhand von Klasseninformationen gefiltert. Identische Zeilen kommen über den stratifizierten Split hinweg vor. Die historischen Werte sind daher explorative Befunde.
- **Klassenungleichgewicht.** Der SMOTE-Ausschnitt enthält keine synthetischen Fälle. Die archivierten Läufe erlauben deshalb keinen isolierten Vergleich des Nutzens von SMOTE gegenüber dem Training ohne Resampling auf demselben Split.
- **Reproduzierbarkeit.** Die erste Mischung im Random Undersampling und mehrere Schätzer sind ungesät. Das Archiv enthält keine Modellartefakte oder vollständige Aufzeichnung der Paketversionen. Die archivierten Werte und die neu ermittelten Werte stehen jeweils mit ihrer Versuchsgrundlage in den [Ergebnissen](docs/results.md).
- **Nächster belastbarer Vergleich.** Ein gemeinsamer, unbalancierter und möglichst zeitlich abgetrennter Testsplit mit gruppierten Duplikaten würde die Verfahren vergleichbar machen. Skalierung und Resampling können innerhalb der Trainings-Folds angepasst werden. Eine unveränderte Baseline, echte SMOTE-Trainingsbeispiele, AP für alle Modelle und ein definierter Schwellenwert oder eine Kostenfunktion würden die Auswahl für einen konkreten Einsatz stützen.

---
## Autor

<div align="center">

### **Wessam Abo Zayed**

**Automatisierungstechnik | SPS-/PLC-Programmierung | Data Analyst**
</div>

## Kontakt

| Kontakt      | Link                                                                            |
| ------------ | ------------------------------------------------------------------------------- |
| **E-Mail**   | [abozayed.wessam@gmail.com](mailto:abozayed.wessam@gmail.com)                   |
| **LinkedIn** | [linkedin.com/in/wessam-abozayed](https://www.linkedin.com/in/wessam-abozayed/) |
| **GitHub**   | [github.com/wessam-abo-zayed](https://www.github.com/wessam-abo-zayed)                   |
| **Tableau Public** | [public.tableau.com/app/profile/wessam3726](https://public.tableau.com/app/profile/wessam3726) |