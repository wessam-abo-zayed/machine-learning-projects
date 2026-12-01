# Experimente und Ergebnisse

**Archiviert** bezeichnet Werte aus den gespeicherten Notebook-Ausgaben, Abbildungen oder Tabellen des Word-Berichts. **Berechnet** bezeichnet daraus hergeleitete Kennzahlen oder mit der Original-CSV verifizierte Mengen. **Prüflauf** bezeichnet Ergebnisse einer neuen Ausführung in der angegebenen Python-Umgebung. Die historischen Notebook-Zellnummern zählen alle Zellen der jeweiligen Originaldatei ab 1.

## Random Undersampling mit fünf Modellen

Quelle ist `Untitled.ipynb`, jetzt [`random-undersampling.ipynb`](../notebooks/random-undersampling.ipynb). Von 984 Zeilen nach dem Undersampling verbleiben in diesem archivierten Lauf **944 Zeilen** nach dem IQR-Filter. Der nachgelagerte 80/20-Split hat 755 Trainingszeilen und 189 Testzeilen (100 legitim, 89 Betrug). Die folgende Testauswertung verwendet die Standardkonstruktoren, die CV-Accuracy stammt aus fünf Folds des Trainingssplits.

### Standardmodelle

Die Angabe P / R / F1 steht für Precision, Recall und F1 in dieser Reihenfolge. Die Werte bis zur Test-Accuracy stammen aus dem archivierten Klassifikationsbericht beziehungsweise der gerundeten CV-Ausgabe (Zelle 50). Die absoluten Fehlerzahlen sind aus dem angegebenen Support und dem bei diesen Fallzahlen eindeutig gerundeten klassenweisen Recall berechnet.

| Modell | CV-Accuracy | Klasse 0 P / R / F1 | Klasse 1 P / R / F1 | Test-Accuracy, gerundet | TN | FP | FN | TP |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Logistische Regression | 94 % | 0,93 / 0,97 / 0,95 | 0,96 / 0,92 / 0,94 | 0,95 | 97 | 3 | 7 | 82 |
| SVC | 93 % | 0,93 / 1,00 / 0,97 | 1,00 / 0,92 / 0,96 | 0,96 | 100 | 0 | 7 | 82 |
| Random Forest | 94 % | 0,93 / 0,99 / 0,96 | 0,99 / 0,92 / 0,95 | 0,96 | 99 | 1 | 7 | 82 |
| AdaBoost | 92 % | 0,93 / 0,98 / 0,96 | 0,98 / 0,92 / 0,95 | 0,95 | 98 | 2 | 7 | 82 |
| Gradient Boosting | 93 % | 0,93 / 0,97 / 0,95 | 0,96 / 0,92 / 0,94 | 0,95 | 97 | 3 | 7 | 82 |

Archivierte Durchschnittswerte aus demselben Klassifikationsbericht.

| Modell | Makro P / R / F1 | Nach Klassenhäufigkeit gewichtet |
| --- | --- | --- |
| Logistische Regression | 0,95 / 0,95 / 0,95 | 0,95 / 0,95 / 0,95 |
| SVC | 0,97 / 0,96 / 0,96 | 0,97 / 0,96 / 0,96 |
| Random Forest | 0,96 / 0,96 / 0,96 | 0,96 / 0,96 / 0,96 |
| AdaBoost | 0,95 / 0,95 / 0,95 | 0,95 / 0,95 / 0,95 |
| Gradient Boosting | 0,95 / 0,95 / 0,95 | 0,95 / 0,95 / 0,95 |

Alle fünf Standardmodelle erkennen 82 von 89 Betrugsfällen. SVC entdeckt in diesem Subsample dieselbe Zahl an Betrugsfällen wie die anderen Modelle und verursacht die wenigsten Fehlalarme. Das Subsample enthält 47,09 % Betrug. Diese Precision-Werte hängen von der Klassenverteilung ab.

### Modelle nach GridSearchCV

Die CV-Accuracy in Zelle 52 und beide ROC-Ausgaben beziehen sich auf das Training der bereits ausgewählten Modellkonfigurationen in fünf Folds des Trainingspools. Die AUC-Spalte „Text“ stammt aus Zelle 62. Die AUC-Spalte „Grafik“ gibt die Legende von Zelle 63 wieder. Die Grafik berechnet die Out-of-Fold-Scores erneut. Damit können sich die Werte bei Schätzern ohne festen Seed unterscheiden.

| Modell | CV-Accuracy | ROC-AUC Text | ROC-AUC Grafik |
| --- | ---: | ---: | ---: |
| Logistische Regression | 93,91 % | 0,973441 | 0,9734 |
| SVC | 94,17 % | 0,978252 | 0,9783 |
| Random Forest | 93,51 % | 0,971537 | 0,9721 |
| AdaBoost | 92,85 % | 0,965865 | 0,9659 |
| Gradient Boosting | 93,38 % | 0,970509 | 0,9702 |

![Out-of-Fold-ROC für fünf Modelle nach der Suche im Random-Undersampling-Notebook](figures/undersampling/roc-curves.png)

Die historische ROC-Grafik erreicht für SVC den höchsten Wert. Die Auswertung nutzt dieselben Daten für Modellauswahl und nachgelagerte CV. Daraus folgt keine unabhängige Leistungsschätzung für das getunte Modell. Die geplante zusätzliche Konfusionsmatrix mit einer separat auf SMOTE trainierten logistischen Regression war wegen fehlender Variablen nicht ausführbar. Das Archiv enthält dafür weder eine gültige Matrix noch gültige Klassifikationsberichte.

## Frühe Undersampling-Variante mit NearMiss

Quelle ist `Untitled - Copy.ipynb`, jetzt [`undersampling-variants.ipynb`](../notebooks/undersampling-variants.ipynb). Der archivierte IQR-Filter belässt **948 Zeilen**. Der anschließende 80/20-Split ergibt daraus 758 Trainings- und 190 Testzeilen. Die Modellvergleiche in den gespeicherten Ausgaben verwenden den Trainingspool. Die Zahlen stammen aus den Zellen 47, 49 und 57.

| Modell | Standard-CV-Accuracy | Grid-CV-Accuracy | ROC-AUC nach Gittersuche | Eingang für ROC |
| --- | ---: | ---: | ---: | --- |
| Logistische Regression | 94 % | 93,93 % | 0,969937 | Entscheidungswerte |
| K-Nearest Neighbors | 94 % | 93,93 % | 0,936341 | Harte Klassenlabels |
| SVC | 93 % | 94,19 % | 0,972465 | Entscheidungswerte |
| Entscheidungsbaum | 92 % | 91,95 % | 0,917737 | Harte Klassenlabels |

Die archivierten Lernkurven in Zelle 53 verwenden `ShuffleSplit(n_splits=100, test_size=0.2, random_state=42)`, fünf Trainingsgrößen von 10 bis 100 % des Fold-Trainingspools und Accuracy. Die Streuungsbänder zeigen je eine Standardabweichung. Die überwiegend niedrigeren Validierungswerte zeigen in allen vier Kurven eine Generalisierungslücke. Insbesondere der Entscheidungsbaum hält über die gezeigten Trainingsgrößen einen Abstand zwischen Trainings- und Validierungsmittelwert. Die Kurven erlauben keine Aussage über Overfitting im unbalancierten Gesamtbestand.

![Archivierte Lernkurven der frühen Variante](figures/variants/learning-curves.png)

Weitere Grafiken dieser Serie sind die [vier ROC-Kurven](figures/variants/roc-curves.png), die [separate ROC-Kurve der logistischen Regression](figures/variants/logistic-regression-roc.png) und die [Precision-Recall-Kurve](figures/variants/precision-recall-curve.png).

### Historische NearMiss- und PR-Ausgabe

| Archivierter Versuch | Ausgegebenes Ergebnis | Einordnung |
| --- | --- | --- |
| NearMiss auf allen Daten, nur zur Demonstration (Zelle 51) | 492 legitime und 492 betrügerische Fälle | Klassenverteilung nach NearMiss |
| Logistische Regression auf dem ausgewogenen Training (Zelle 62) | Accuracy 0,67 · Precision 0,59 · Recall 0,97 · F1 0,74 | Die NearMiss-Pipeline hatte zuvor dieselbe Modellinstanz neu gefittet. Damit wurde ein anderer Fit auf dem ausgewogenen Trainingspool angewandt. |
| NearMiss mit logistischer Regression, CV (Zelle 62) | Accuracy 0,47 · Precision 0,00 · Recall 0,50 · F1 0,00 | Ursprünglicher Code verwendet Indexpositionen aus zwei verschieden geordneten Tabellen. Die Metriken beziehen sich dadurch auf falsch zugeordnete Labels. |
| Precision-Recall für logistische Regression (Zellen 63–64) | AP 0,01, gerundet | Der letzte NearMiss-Fit wurde auf dem früher abgelegten Fold aus den ungemischten Gesamtdaten bewertet. Beide Partitionen wurden unabhängig voneinander erstellt und können sich überschneiden. |

Die korrigierte NearMiss-Validierung verwendet Vorhersagen und Labels desselben Folds. Die unten aufgeführten neuen NearMiss-Kennzahlen stammen aus dieser Korrektur. KNN und Entscheidungsbaum liefern in der historischen ROC-Berechnung nur einen diskreten Entscheidungspunkt. Ihre AUC-Werte haben deshalb eine andere Aussagekraft als die der Modelle mit kontinuierlichen Scores.

## Stratifizierter Test im SMOTE-Notebook

Quelle ist `SMOTE.ipynb`, jetzt [`smote.ipynb`](../notebooks/smote.ipynb). Der archivierte 80/20-Split (Zellen 5–6) und die Prüfung des Modelltrainings ergeben folgende Verteilung.

| Stufe | Legitim | Betrug | Gesamt | Herkunft |
| --- | ---: | ---: | ---: | --- |
| Trainingssplit vor SMOTE | 227.451 | 394 | 227.845 | Archiviert |
| Trainingssplit nach SMOTE | 227.451 | 227.451 | 454.902 | Archiviert |
| Tatsächlicher Trainingsausschnitt | 199.658 | 342 | 200.000 | Mit der Original-CSV verifiziert |
| Unverändert stratifizierter Testsplit | 56.864 | 98 | 56.962 | Archiviert |

SMOTE erzeugt rechnerisch 227.057 zusätzliche Betrugsbeispiele. Der Code trainiert jedes Modell und seine Fünffach-CV auf dem Ausschnitt vor dem ersten synthetischen Beispiel. Die Prüfung bestätigte, dass Merkmale und Labels dieses Ausschnitts den ersten 200.000 Zeilen des ursprünglichen Trainingssplits entsprechen. Der historische Kommentar nennt 20.000 Zeilen. Der tatsächlich ausgeführte Code verwendet 200.000.

### Konfusionsmatrizen und Schwellenwerte

TN, FP, FN, TP und ROC-AUC sind aus den archivierten Grafiken übernommen (Zellen 20–21). Accuracy und Spezifität sind aus den absoluten Zahlen berechnet. Die fünf Klassifikatoren mit ihren Standardparametern nutzen denselben Testsplit. Für SVC ist `probability=True` gesetzt.

| Modell | TN | FP | FN | TP | Accuracy | Spezifität | ROC-AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistische Regression | 56.851 | 13 | 36 | 62 | 99,914 % | 99,977 % | 0,9589 |
| SVC | 56.862 | 2 | 27 | 71 | 99,949 % | 99,996 % | 0,9655 |
| Random Forest | 56.859 | 5 | 17 | 81 | 99,961 % | 99,991 % | 0,9476 |
| AdaBoost | 56.838 | 26 | 25 | 73 | 99,910 % | 99,954 % | 0,9759 |
| Gradient Boosting | 56.863 | 1 | 77 | 21 | 99,863 % | 99,998 % | 0,3419 |

[Archivierte Konfusionsmatrizen im Original](figures/smote/confusion-matrices.png) · [Vergleich der absoluten Fehlerzahlen](figures/smote/fraud-outcomes.png)

![Archivierte ROC-Kurven des stratifizierten Testlaufs](figures/smote/roc-curves.png)

Die archivierten Klassifikationsberichte (Zellen 11–15) geben jeweils **100 % gerundete CV-Accuracy** aus. Das Notebook rundet zuerst den Mittelwert als Bruch auf zwei Dezimalstellen. Auch die Test-Accuracy, alle drei Metriken für Klasse 0 und die gewichteten Mittelwerte erscheinen dadurch beziehungsweise durch die Formatierung des Klassifikationsberichts als 1,00. Die absolute Konfusionsmatrix zeigt die Unterschiede.

| Modell | Klasse 1 P / R / F1, archiviert | Makro P / R / F1, archiviert |
| --- | --- | --- |
| Logistische Regression | 0,83 / 0,63 / 0,72 | 0,91 / 0,82 / 0,86 |
| SVC | 0,97 / 0,72 / 0,83 | 0,99 / 0,86 / 0,92 |
| Random Forest | 0,94 / 0,83 / 0,88 | 0,97 / 0,91 / 0,94 |
| AdaBoost | 0,74 / 0,74 / 0,74 | 0,87 / 0,87 / 0,87 |
| Gradient Boosting | 0,95 / 0,21 / 0,35 | 0,98 / 0,61 / 0,67 |

Random Forest erreicht hier den besten Recall und F1 für Betrug. Gegenüber SVC erkennt er zehn zusätzliche Betrugsfälle bei drei zusätzlichen Fehlalarmen. AdaBoost hat die größte ROC-AUC, an der verwendeten Entscheidungsschwelle aber mehr Fehlalarme und weniger erkannte Betrugsfälle als Random Forest. Die logistische Regression ist gut interpretierbar, verfehlt in diesem Lauf jedoch 36 der 98 Betrugsfälle. Gradient Boosting meldet insgesamt wenig Betrug und übersieht 77 Fälle. Seine geringe ROC-AUC belegt eine schwache Rangordnung im archivierten Lauf. Eine Diagnose von Overfitting oder Underfitting würde darüber hinaus kontrollierte Trainings- und Validierungsvergleiche erfordern.

## Archivierte Zusatzwerte aus dem Word-Bericht

Die Tabellen für Random Undersampling im Word-Bericht enthalten abweichende Werte. Der genaue Split und die gewählten Hyperparameter sind für diese Tabelle nicht hinterlegt. Ihre CV-Accuracy und klassenweisen Metriken werden als eigene historische Berichtsreihe wiedergegeben.

| Modell | CV-Accuracy | Klasse 0 P / R / F1 | Klasse 1 P / R / F1 |
| --- | ---: | --- | --- |
| Logistische Regression | 92 % | 0,92 / 0,95 / 0,93 | 0,94 / 0,90 / 0,92 |
| SVC | 92 % | 0,90 / 0,97 / 0,93 | 0,96 / 0,88 / 0,92 |
| Random Forest | 93 % | 0,92 / 0,98 / 0,95 | 0,98 / 0,90 / 0,93 |
| AdaBoost | 92 % | 0,93 / 0,99 / 0,96 | 0,99 / 0,91 / 0,95 |
| Gradient Boosting | 92 % | 0,92 / 0,97 / 0,94 | 0,96 / 0,90 / 0,93 |

In der stratifizierten Reihe des Berichts steht für Random Forest **0,92 / 0,80 / 0,85** für Klasse 1, während die gespeicherte Notebook-Ausgabe **0,94 / 0,83 / 0,88** zeigt. Bei den übrigen vier Modellen entsprechen die Berichtszeilen den gerundeten Notebook-Werten. Für Klasse 0 und CV-Accuracy stehen im Bericht durchgängig 1,00 beziehungsweise 100 %. Der Bericht hat die Bildunterschriften der [stratifizierten ROC](figures/smote/roc-curves.png) und der [Undersampling-ROC](figures/undersampling/roc-curves.png) vertauscht. Hier richtet sich die Zuordnung nach dem Notebook, der Kurvenlegende und den ausgegebenen Werten.

| Historische Quelle | t-SNE | PCA | Truncated SVD |
| --- | ---: | ---: | ---: |
| Haupt-Notebook, Zelle 40 | 8,025 s | 0,06001 s | 0,008274 s |
| Frühes Notebook, Zelle 37 | 8,1 s | 0,038 s | 0,019 s |
| Word-Bericht, Abschnitt zur Dimensionalitätsreduktion | 10,37 s | 0,066 s | 0,011 s |

Das sind Zeiten der Projektion für die EDA. Für die archivierten Läufe liegen keine belastbaren Zeitmessungen für das Training oder die Vorhersage der Klassifikatoren vor. Ein Timing-Block im SMOTE-Notebook war auskommentiert. Der angefangene Timing-Block im Haupt-Notebook endete mit einem Fehler.

## Zehn archivierte Beispielvorhersagen

Die beiden folgenden Vorhersagespalten bündeln jeweils die Modellreihenfolge **logistische Regression / SVC / Random Forest / AdaBoost / Gradient Boosting**. Die Klassenwerte stammen aus `Untitled.ipynb` (Zelle 58), `SMOTE.ipynb` (Zelle 26) und den gleichen Tabellen im Word-Bericht. Die Fallnummer ist eine laufende Nummer für diese Tabelle.

| Fall | Tatsächliche Klasse | Random Undersampling, Grid-Modelle | SMOTE-Notebook, Standardmodelle |
| ---: | ---: | --- | --- |
| 1 | 1 | 1 / 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 / 0 |
| 2 | 1 | 1 / 1 / 1 / 1 / 1 | 1 / 1 / 1 / 0 / 1 |
| 3 | 1 | 1 / 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 / 0 |
| 4 | 1 | 1 / 1 / 1 / 1 / 1 | 0 / 1 / 1 / 1 / 0 |
| 5 | 0 | 1 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| 6 | 0 | 1 / 1 / 1 / 1 / 1 | 0 / 0 / 0 / 0 / 0 |
| 7 | 0 | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| 8 | 0 | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| 9 | 0 | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| 10 | 0 | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |

Berechnet aus den Vorhersagen. Die vier Betrugsfälle nach Random Undersampling werden von allen Grid-Modellen erkannt. Die logistische Regression erzeugt zwei Fehlalarme, die anderen Modelle jeweils einen. Im SMOTE-Notebook bleibt jede legitime Demozeile korrekt. SVC und Random Forest erkennen alle vier Betrugsfälle, die logistische Regression und AdaBoost jeweils drei und Gradient Boosting einen.

Der Originalbericht nennt im Fließtext neun neue Fälle. Die Tabellen und die CSV enthalten **zehn bestehende Zeilen aus dem Quelldatensatz**. Ein Abgleich der skalierten Merkmale und Labels fand fünf dieser Fälle im 200.000-Zeilen-Trainingsausschnitt des SMOTE-Notebooks und sechs in dessen Testsplit. Ein doppelt vorkommender Fall lässt sich beiden Mengen zuordnen. Damit sind die zehn Vorhersagen eine Funktionsdemo.

## Technische und methodische Prüfung

| Feststellung | Auswirkung auf die Interpretation |
| --- | --- |
| RobustScaler-Fit vor jedem Split | Verteilungsinformationen aus Testzeilen fließen in die Vorverarbeitung ein. |
| IQR-Grenzen aus Betrugsfällen beider späterer Partitionen des balancierten Subsamples | Das Undersampling-Testset ist bereits gefiltert und hat eine andere Ereignisrate als der Originalbestand. Ein Teil der schwierigen Betrugsfälle kann früh ausscheiden. |
| 1.081 Zeilen ab dem jeweils zweiten Auftreten vollständig identisch | Beim stratifizierten Split teilen sich Trainings- und Testteile identische Fälle. In der geprüften CSV haben 422 Trainingszeilen des 200.000er-Ausschnitts ein exaktes Gegenstück im Testset, darunter zehn Betrugszeilen. |
| Suchraum und spätere CV verwenden denselben Trainingspool | Die getunten CV- und Out-of-Fold-Werte erlauben einen internen Vergleich. Eine unabhängige Validierung würde ein separates Set oder verschachtelte CV benötigen. |
| SMOTE-Zuschnitt enthält 0 synthetische Fälle | Ein Effekt von synthetischem Oversampling lässt sich aus dieser Modellreihe nicht messen. Auch für die IQR-Filterung fehlt ein kontrollierter Vorher/Nachher-Vergleich. |
| Erste Zufallsmischung und mehrere Modelle ohne Seed | Teilstichproben, gefilterte Mengen, gewählte Hyperparameter und einige Kennzahlen ändern sich zwischen Läufen. |
| Rundungsreihenfolge und unterschiedliche Klassenverteilungen | Gerundete Accuracy ist kein Beleg für perfekte Vorhersagen. Precision bei einer fast ausgewogenen Stichprobe lässt sich nicht auf 0,173 % Betrugsanteil übertragen. |
| Historische Tabellen und Patchwork-Ausführung | Einzelne Ergebnisse stammen erkennbar aus anderen Läufen. Die Quellen der Werte sind deshalb pro Tabelle angegeben. |
| Historische NearMiss-Fehlausrichtung und wiederverwendeter Grid-Schätzer | Ursprüngliche Ergebnislisten und Bezeichnungen sind teilweise ungültig. Die bereinigten Zellen messen auf denselben Labels wie die Vorhersagen und verwenden pro Fold einen neuen Schätzer. |
| Konvergenzwarnungen bei der logistischen Regression | Im Prüflauf erreichten einzelne Fits, insbesondere bei schwacher Regularisierung, das ursprüngliche Iterationslimit. Optimierungsgrenzen und Parameter sind bei einem neuen Benchmark zu prüfen. |
| AP nur in der frühen Variante | Der berichtete AP-Wert kann wegen der möglichen Überlappung nicht als unabhängige Schätzung gelten. Ein AP-Vergleich der fünf Modelle auf einem gemeinsamen Testsplit wurde historisch nicht ausgeführt. |

## Ergebnisse des Prüflaufs

Python 3.12.14 und die Versionen aus [`requirements.txt`](../requirements.txt) wurden in einer frischen virtuellen Umgebung mit der gelieferten Original-CSV verwendet. Die Codezellen liefen in frischen IPython-Sitzungen in Notebook-Reihenfolge. Die [Ausführungsprüfung](repository-changes.md) beschreibt die Testumgebung. Die folgenden Werte stammen aus diesem Prüflauf.

### Random Undersampling

Nach dem IQR-Filter blieben 949 Zeilen. Der Split umfasste 759 Trainingszeilen und 190 Testzeilen (92 legitim, 98 Betrug).

| Modell (Standard) | CV-Accuracy, gerundet | TN | FP | FN | TP | Klasse 1 P / R / F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistische Regression | 94 % | 86 | 6 | 8 | 90 | 0,938 / 0,918 / 0,928 |
| SVC | 94 % | 89 | 3 | 10 | 88 | 0,967 / 0,898 / 0,931 |
| Random Forest | 93 % | 87 | 5 | 10 | 88 | 0,946 / 0,898 / 0,921 |
| AdaBoost | 92 % | 86 | 6 | 8 | 90 | 0,938 / 0,918 / 0,928 |
| Gradient Boosting | 94 % | 84 | 8 | 9 | 89 | 0,918 / 0,908 / 0,913 |

| Modell (Grid) | Gewählte Parameter | CV-Accuracy | ROC-AUC aus Textausgabe |
| --- | --- | ---: | ---: |
| Logistische Regression | `C=0.1`, `penalty="l1"`, `solver="liblinear"` | 94,07 % | 0,979373 |
| SVC | `C=0.5`, `kernel="linear"` | 93,67 % | 0,972444 |
| Random Forest | `n_estimators=50`, `max_depth=5`, `min_samples_split=5`, `min_samples_leaf=2` | 93,67 % | 0,974436 |
| AdaBoost | `n_estimators=100`, `learning_rate=1.5` | 94,20 % | 0,970954 |
| Gradient Boosting | `n_estimators=50`, `learning_rate=0.2`, `max_depth=3` | 94,20 % | 0,974847 |

Die lokale Demo-CSV enthielt sechs legitime und vier betrügerische Zeilen. Alle fünf Modelle sagten in diesem Lauf jeweils zehn der zehn Demo-Klassen korrekt voraus. Der Herkunftspool für diese Zeilen überschneidet sich mit der Datengrundlage des Trainings.

### Frühe Undersampling-Variante und NearMiss

Nach dem IQR-Filter verblieben 948 Zeilen. 758 gingen in den Trainingssplit und 190 in den Testsplit.

| Modell | Standard-CV-Accuracy | Gewählte Parameter | Grid-CV-Accuracy | ROC-AUC |
| --- | ---: | --- | ---: | ---: |
| Logistische Regression | 94 % | `C=1000` mit L2 und `lbfgs` | 93,53 % | 0,973326 |
| KNN | 93 % | `n_neighbors=4`, `algorithm="auto"` | 92,61 % | 0,924675 |
| SVC | 93 % | `C=0.7`, `kernel="linear"` | 93,27 % | 0,971186 |
| Entscheidungsbaum | 89 % | `criterion="entropy"`, `max_depth=2`, `min_samples_leaf=5` | 91,82 % | 0,916025 |

| Auswertung der logistischen Regression | Accuracy | Precision | Recall | F1 | ROC-AUC |
| --- | ---: | ---: | ---: | ---: | ---: |
| Grid-Modell auf dem eigenen ausgewogenen Trainingssplit | 0,9512 | 0,9768 | 0,9208 | 0,9480 |  |
| NearMiss-Pipeline, korrigiert, Mittel über fünf Folds | 0,5224 | 0,0034 | 0,9416 | 0,0069 | 0,7317 mit harten Labels |

Der hohe NearMiss-Recall geht mit einer Betrugs-Precision von etwa 0,34 % und vielen Fehlalarmen einher. Die AP der separat abgelegten historischen PR-Auswertung betrug in diesem Prüflauf 0,0089 (im Notebook gerundet 0,01). Das Überschneidungsrisiko zwischen den beiden Partitionierungen bleibt bei dieser AP-Auswertung bestehen.

### SMOTE-Notebook mit verkürztem Training als Funktionsprüfung

Für diese Prüfung wurde ausschließlich die 200.000-Zeilen-Grenze im Testprozess auf **10.000 Zeilen** gesetzt. Die geprüfte Repository-Datei behält die ursprüngliche Grenze. Alle fünf Modelle, die jeweilige Fünffach-CV, beide Diagramme und die Demo mit der privaten Original-Beispieldatei liefen durch. Im Ausschnitt lagen 9.979 legitime und 21 betrügerische Zeilen. Der Testsplit blieb bei 56.864 legitimen und 98 betrügerischen Fällen. Die fünf CV-Werte wurden auf 100 % gerundet.

| Modell | TN | FP | FN | TP | Klasse 1 P / R / F1 | ROC-AUC |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Logistische Regression | 56.851 | 13 | 45 | 53 | 0,803 / 0,541 / 0,646 | 0,8602 |
| SVC | 56.861 | 3 | 73 | 25 | 0,893 / 0,255 / 0,397 | 0,9577 |
| Random Forest | 56.857 | 7 | 34 | 64 | 0,901 / 0,653 / 0,757 | 0,9362 |
| AdaBoost | 56.856 | 8 | 51 | 47 | 0,855 / 0,480 / 0,614 | 0,9735 |
| Gradient Boosting | 56.808 | 56 | 43 | 55 | 0,495 / 0,561 / 0,526 | 0,8133 |

Die Zahlen gehören zur verkürzten Funktionsprüfung. Wegen der unterschiedlichen Trainingsmengen haben sie einen anderen Versuchsaufbau als die archivierten Werte.

### SMOTE-Notebook mit ursprünglichem 200.000-Zeilen-Ausschnitt

Die abgeschlossenen Modellprüfungen verwendeten denselben stratifizierten Split und das ursprüngliche Trainingspräfix. Die Spalte CV-Accuracy zeigt die gerundete Ausgabe.

| Modell | Prüfumfang | CV-Accuracy | TN | FP | FN | TP | Klasse 1 P / R / F1 | ROC-AUC |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Logistische Regression | Training und Fünffach-CV | 100 % | 56.851 | 13 | 36 | 62 | 0,827 / 0,633 / 0,717 | 0,9589 |
| AdaBoost | Training und Fünffach-CV | 100 % | 56.838 | 26 | 25 | 73 | 0,737 / 0,745 / 0,741 | 0,9759 |

Der sequenzielle Lauf mit 200.000 Zeilen stand bei Abschluss der Paketprüfung nach rund 20 Minuten im Block für SVC (Training und Kreuzvalidierung). Für SVC, Random Forest und Gradient Boosting lagen dabei keine vollständigen neuen Testkennzahlen bei ursprünglicher Stichprobengröße vor. Die archivierten Originalkennzahlen sind weiter oben dokumentiert.
