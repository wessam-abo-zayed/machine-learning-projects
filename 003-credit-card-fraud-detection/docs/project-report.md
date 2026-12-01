# Projektbericht zur Kreditkartenbetrugserkennung

Der Bericht fasst die Projektarbeit vom 21. Juli 2025 auf Deutsch zusammen und gleicht ihre Implementierungs- und Ergebnisaussagen mit den Notebooks ab. Die [Ergebnistabellen](results.md) weisen abweichende Angaben aus dem Word-Bericht und aus den gespeicherten Notebook-Ausgaben einzeln aus.

## 1. Zielsetzung

Das Projekt untersucht, wie verschiedene Klassifikatoren betrügerische von legitimen Zahlungen unterscheiden. Entscheidend ist, wie viele seltene Betrugsfälle das Modell findet und wie viele legitime Zahlungen es irrtümlich zur Prüfung markiert. Dazu kombiniert die Arbeit explorative Datenanalyse, robuste Skalierung, Resampling, Modellvergleich und die Vorhersage von Beispielklassen.

Kreditkartenbetrug umfasst unautorisierte Zahlungen an der Kasse oder am Geldautomaten, über Ferntransaktionen und nach Übernahme eines Kontos. Die Eingabedatei kennzeichnet eine Transaktion als Betrug oder legitim. Sie enthält keine Beschriftung der einzelnen Betrugsart. Das Experiment ist deshalb eine binäre Klassifikation.

## 2. Einordnung in den Stand der Technik

| Ansatz | Einordnung für die Betrugserkennung |
| --- | --- |
| Regelbasierte Systeme | Fachregeln machen Alarme nachvollziehbar. Neue Verhaltensmuster erfordern aktualisierte Regeln, und harmlose Abweichungen können zusätzliche Prüfungen verursachen. |
| Überwachtes Lernen | Klassifikatoren lernen Zusammenhänge aus beschrifteten Beispielen. Das Projekt vergleicht lineare Modelle, eine Kernelmethode, Nachbarschaftsverfahren und Bäume beziehungsweise Baumensembles. |
| Unüberwachte Anomalieerkennung | Methoden wie Clustering oder Autoencoder modellieren häufige Muster und können atypische Fälle zur Prüfung markieren. Die zweidimensionalen Projektionen in den Notebooks dienen der Exploration. |
| Tiefe und sequenzielle Modelle | Der Literaturteil diskutiert CNNs für lokale Muster, LSTM und Transformer für zeitliche Abhängigkeiten sowie Autoencoder für Anomalien. Diese Verfahren gehören zum Literaturüberblick und kommen als Erweiterungen infrage. |

Zentrale Forschungsfragen sind seltene positive Fälle, verändertes Transaktionsverhalten über die Zeit (Concept Drift), die beschränkte Verfügbarkeit aussagekräftiger Merkmale, verständliche Warnungen und die Latenz bei der Vorhersage. Die im Bericht diskutierten Echtzeit-, Speicher- und Bereitstellungsoptionen sind Entwurfsideen. Die ausgeführten Modelle und Vorhersagen arbeiten innerhalb der Jupyter-Sitzungen. [Dal Pozzolo et al. zur realitätsnahen Modellierung](https://ieeexplore.ieee.org/document/8038008) · [Praktisches Handbuch der ULB](https://fraud-detection-handbook.github.io/fraud-detection-handbook/)

## 3. Daten und Vorverarbeitung

### Datenqualität und Exploration

Die [Datenanleitung](../data/README.md) beschreibt Herkunft, Spalten und Lizenz. Die Notebooks zeigen Zusammenfassungen mit `describe()`, prüfen Nullwerte und ermitteln die Häufigkeit beider Klassen. Der Originaldatensatz enthält 284.315 legitime und 492 betrügerische Zeilen. Beträge sind rechtsschief verteilt. Der Median beträgt 22 und der Mittelwert rund 88,35 in der Einheit der Quelldatei. `Time` beginnt bei null und reicht bis 172.792 Sekunden. Die Dichtegrafik zeigt über diesen Zeitraum mehrere Aktivitätsspitzen.

Der Code verwendet je einen Fit des `RobustScaler` für Betrag und Zeit. Median und Interquartilsabstand machen die Skalierung weniger empfindlich gegenüber extremen Werten. Die Skalierung ändert die Einheit und Größenordnung. Die Form einer rechtsschiefen Verteilung bleibt bei dieser linearen Transformation erhalten. `V1` bis `V28` liegen bereits als Komponenten der PCA des Datenanbieters vor. Eine zusätzliche Merkmalsauswahl für das Training ist im Notebook-Ablauf nicht vorgesehen.

### Random Undersampling und IQR

Beide Undersampling-Notebooks mischen die vollständige Tabelle, wählen alle 492 Betrugsfälle und die ersten 492 legitimen Fälle nach dem Mischen und mischen dieses Subsample erneut mit `random_state=42`. Ein Vergleich der Pearson-Korrelationen zeigt, wie sich Zusammenhänge bei einer anderen Klassenverteilung darstellen. Die Werte hängen von der jeweiligen Auswahl ab. Boxplots zeigen, dass `V17`, `V14`, `V12` und `V10` in der betrachteten Stichprobe tendenziell niedriger und `V11`, `V4`, `V2` und `V19` tendenziell höher liegen, wenn `Class = 1` ist.

Für den IQR-Filter bestimmt der Code erst `V14`, dann `V12` und schließlich `V10`. Pro Merkmal berechnet er das 25. und das 75. Perzentil der verbleibenden Betrugsfälle. Die Grenzen liegen bei `Q1 − 1,5 × (Q3 − Q1)` und `Q3 + 1,5 × (Q3 − Q1)`. Er verwirft danach sämtliche außerhalb liegenden Zeilen des Subsamples. Die gespeicherten Ausgaben zählen 4, 4 und 27 auffällige **Betrugsfälle** pro Schritt. Da auch legitime Fälle herausfallen können, verbleiben in den archivierten Versionen 944 beziehungsweise 948 von ursprünglich 984 Zeilen. Die Grafiken zeigen eine Veränderung der Verteilungen. Für die behauptete Leistungssteigerung durch den Filter fehlt ein kontrollierter Modellvergleich mit und ohne ihn.

### Dimensionalitätsreduktion

Nach dem Filter erstellen t-SNE, PCA und Truncated SVD zweidimensionale Projektionen. Alle drei Aufrufe verwenden `n_components=2` und `random_state=42`. SVD nutzt `algorithm="randomized"`. Die archivierten t-SNE-Projektionen zeigen in Teilen getrennte Gruppen, während PCA und SVD mehr Überlappung zeigen. Der Filter und die Auswahl der Zeilen beeinflussen diese Bilder. Die Projektionen dienen der Visualisierung. Für das Modelltraining nutzt der Code die skalierten Originalspalten und PCA-Komponenten der Quelle.

![Archivierte Visualisierung mit t-SNE, PCA und Truncated SVD](figures/undersampling/embedding-comparison.png)

| Explorative Abbildung | Haupt-Notebook | Frühes Notebook | Word-Bericht |
| --- | --- | --- | --- |
| Klassenverteilung der Gesamtdaten | [Grafik](figures/undersampling/original-class-distribution.png) | [Grafik](figures/variants/original-class-distribution.png) | [Grafik](figures/undersampling/original-class-distribution.png) |
| Betrags- und Zeitverteilung | [Grafik](figures/undersampling/amount-and-time-distributions.png) | [Grafik](figures/undersampling/amount-and-time-distributions.png) | [Grafik](figures/undersampling/amount-and-time-distributions.png) |
| Klasse 0 und 1 nach Random Undersampling | [Grafik](figures/undersampling/balanced-class-distribution.png) | [Grafik](figures/variants/balanced-class-distribution.png) | [Grafik](figures/undersampling/balanced-class-distribution.png) |
| Korrelationsmatrizen | [Grafik](figures/undersampling/correlation-heatmaps.png) | [Grafik](figures/variants/correlation-heatmaps.png) | [Grafik](figures/report/correlation-heatmaps.png) |
| Negativ korrelierte Merkmale | [Grafik](figures/undersampling/negative-correlation-boxplots.png) | [Grafik](figures/variants/negative-correlation-boxplots.png) | [Grafik](figures/report/negative-correlation-boxplots.png) |
| Positiv korrelierte Merkmale | [Grafik](figures/undersampling/positive-correlation-boxplots.png) | [Grafik](figures/variants/positive-correlation-boxplots.png) | [Grafik](figures/report/positive-correlation-boxplots.png) |
| Verteilungen von V14/V12/V10 bei Betrug | [Grafik](figures/undersampling/fraud-feature-distributions.png) | [Grafik](figures/undersampling/fraud-feature-distributions.png) | [Grafik](figures/undersampling/fraud-feature-distributions.png) |
| Boxplots nach IQR-Filter | [Grafik](figures/undersampling/iqr-filtered-boxplots.png) | [Grafik](figures/variants/iqr-filtered-boxplots.png) | [Grafik](figures/report/iqr-filtered-boxplots.png) |
| Zwei Dimensionen mit t-SNE/PCA/SVD | [Grafik](figures/undersampling/embedding-comparison.png) | [Grafik](figures/variants/embedding-comparison.png) | [Grafik](figures/report/embedding-comparison.png) |

### NearMiss und SMOTE

NearMiss Version 1 vergleicht für Mehrheitsbeispiele den mittleren Abstand zu den nächsten Minderheitsbeispielen (`n_neighbors=3`) und behält die nächstgelegenen Mehrheitsbeispiele. Die frühe Variante führt NearMiss einmal zu Demonstrationszwecken auf den Gesamtdaten aus. Sie arbeitet für die eigentliche Fünffach-Validierung mit `NearMiss(sampling_strategy="majority")` und logistischer Regression. Die Pipeline passt NearMiss pro Trainingsfold an. Der Validierungsfold behält seine Klassenverteilung.

SMOTE verwendet `sampling_strategy="minority"`, `random_state=42` und den Standard von fünf Nachbarn. Der Algorithmus interpoliert zwischen Minderheitsbeispielen. Die 227.845 ursprünglichen Trainingszeilen bleiben vor den neuen Zeilen in der Ergebnisreihenfolge. Der anschließende Zuschnitt auf 200.000 Zeilen endet vor dem ersten synthetischen Beispiel. Die archivierten Metriken des SMOTE-Notebooks dokumentieren daher ein Training auf einer unausgewogenen Teilmenge des ursprünglichen Trainingssplits.

## 4. Modelltraining und wiederholbare Konfiguration

Random Undersampling verwendet nach der Filterung einen 80/20-Split mit `random_state=42` und ohne explizite Stratifikation. Die Folgeauswertungen vergleichen Standardmodelle und Grid-Modelle im selben Trainingspool. Das SMOTE-Notebook verwendet einen stratifikationsbasierten 80/20-Split mit demselben Seed und fünf CV-Folds innerhalb des 200.000-Zeilen-Ausschnitts. Bei der Demo zeigt der Code die Klasse mit der größten Wahrscheinlichkeit, soweit das Modell `predict_proba` bereitstellt. Für den Standard-Testbericht verwendet er `predict`.

### Modelle und Suchräume

| Modell | Wichtige Defaults in der geprüften Umgebung | Variierte Parameter |
| --- | --- | --- |
| Logistische Regression | `C=1`, L2, `solver="lbfgs"`, `max_iter=100` | Haupt-Notebook mit `liblinear` und `penalty` ∈ {`l1`, `l2`}. `C` ∈ {0,001, 0,01, 0,1, 1, 10, 100, 1.000}. Frühe Variante mit `lbfgs` und demselben C-Gitter bei L2. |
| SVC | `C=1`, `kernel="rbf"`, `gamma="scale"`. SMOTE-Notebook setzt `probability=True`. | `C` ∈ {0,5, 0,7, 0,9, 1} und `kernel` ∈ {`rbf`, `poly`, `sigmoid`, `linear`}. |
| Random Forest | 100 Bäume, `max_features="sqrt"`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1` | `n_estimators` ∈ {50, 100, 200}, `max_depth` ∈ {`None`, 5, 10}, `min_samples_split` ∈ {2, 5}, `min_samples_leaf` ∈ {1, 2}. |
| AdaBoost | 50 Stufen, `learning_rate=1`, Entscheidungsstumpf als Standard-Basisschätzer | `n_estimators` ∈ {50, 100, 200}, `learning_rate` ∈ {0,5, 1,0, 1,5}. |
| Gradient Boosting | 100 Stufen, `learning_rate=0.1`, maximale Baumtiefe 3, `loss="log_loss"` | `n_estimators` ∈ {50, 100, 200}, `learning_rate` ∈ {0,05, 0,1, 0,2}, `max_depth` ∈ {3, 5, 7}. |
| K-Nearest Neighbors | 5 Nachbarn, `algorithm="auto"`, Metrik `minkowski` mit `p=2` | `n_neighbors` ∈ {2, 3, 4}, `algorithm` ∈ {`auto`, `ball_tree`, `kd_tree`, `brute`}. |
| Entscheidungsbaum | `criterion="gini"`, `max_depth=None`, `min_samples_leaf=1` | `criterion` ∈ {`gini`, `entropy`}, `max_depth` ∈ {2, 3}, `min_samples_leaf` ∈ {5, 6}. |

`C` steuert bei logistischer Regression die inverse Stärke der Regularisierung und bei SVC das Gewicht von Margenverletzungen. `min_samples_split` legt fest, ab wie vielen Zeilen ein Knoten geteilt werden darf. `min_samples_leaf` begrenzt die Mindestgröße eines Endknotens. `n_estimators` steuert die Anzahl der Bäume oder Boosting-Stufen. `learning_rate` skaliert den Beitrag einer neuen Boosting-Stufe. Der KNN-Suchalgorithmus beeinflusst die Suche nach Nachbarn, während `n_neighbors` die Größe der abstimmenden Nachbarschaft bestimmt.

Die Gittersuche wählt nach Accuracy mit fünf Folds. Die archivierten Notebooks speichern CV-Punktwerte, Kurven und Berichte. Für die historischen Kombinationen liegen keine exportierten `best_params_` oder trainierten Modelle vor. Die im Prüflauf gewählten Kombinationen sind unter [Ergebnisse](results.md) dokumentiert.

## 5. Bewertung und praktische Einordnung

Die [Ergebnisse](results.md) dokumentieren die archivierten Werte pro Setup. Im stratifizierten Notebook-Test erkennt Random Forest die meisten Betrugsfälle und erreicht das höchste F1. SVC erreicht eine höhere Betrugs-Precision bei niedrigerem Recall. Im Standardlauf auf dem ausgewogenen Undersampling-Subsample führt SVC beim F1, im abweichenden Word-Ergebnis liegt AdaBoost vorn. Die Auswertungen haben verschiedene Testverteilungen, und auch ROC-AUC und die Konfusionsmatrix messen unterschiedliche Eigenschaften.

Die Arbeit setzt den Schwerpunkt auf gefährdete Betrugsfälle über das Sampling und die Auswertung von Precision und Recall. Sie bestimmt im Training keine Geschäfts-Kosten pro Fehlklassifikation. Eine explizite Kostenmatrix oder ein durch Kosten ausgewählter Schwellenwert wäre ein eigener Versuch. Insbesondere wäre zu prüfen, ob der Verlust einer übersehenen Transaktion vom Betrag abhängt und welcher Prüfaufwand durch zusätzliche Fehlalarme entsteht.

## 6. Ausblick

Für einen kontrollierten Vergleich bieten sich ein gemeinsamer, realistischer und zeitlich abgetrennter Testsplit, gruppierte Duplikate, ein Basismodell ohne Resampling und Preprocessing in den Trainings-Folds an. SMOTE und NearMiss könnten dann mit identischen Splits und nach dem Modellfit gemessener AP verglichen werden. Eine separate Kalibrierung, ein an Geschäftsmetriken angepasster Entscheidungsschwellenwert, zusätzliche bestätigte Betrugsfälle und ein Monitoring für Concept Drift wären weitere Schritte. Der ursprüngliche Bericht nennt zudem Hybridverfahren wie SMOTE mit Tomek-Links oder Edited Nearest Neighbors und sequenzielle Modelle, sofern genügend zeitlich strukturierte Kontextdaten vorliegen.

## Literaturabbildungen des ursprünglichen Berichts

Die folgenden Quellen begleiten den theoretischen Teil. Die Abbildungen zu den im Projekt ausgeführten Experimenten sind oben und unter [Ergebnisse](results.md) eingebunden.

- Regelbasiertes Expertensystem. [Machine Learning for Expert Systems in Data Analysis](https://www.researchgate.net/publication/329564325_Machine_Learning_for_Expert_Systems_in_Data_Analysis)
- Random Forest und AdaBoost. [Im Original angegebene IEEE-Quelle](https://ieeexplore.ieee.org/abstract/document/9121114)
- Gradient Boosting. [Gradient Boosting Machines, Power in Ensembles](https://medium.com/@bengisuyapar/gradient-boosting-machines-power-in-ensembles-ee58689d9d90)
- CNN. [Im Original angegebene CNN-Abbildung](https://www.researchgate.net/publication/353049916_A_Deep_Transfer_Learning_Approach_to_Identifying_Glitch_Wave-form_in_Gravitational_Wave_Data)
- LSTM. [Improving Long-Horizon Forecasts with Expectation-Biased LSTM Networks](https://www.researchgate.net/publication/324600237_Improving_Long-Horizon_Forecasts_with_Expectation-Biased_LSTM_Networks)
- Neuronales Netz und Autoencoder. [Credit Card Fraud Detection using Deep Learning based on Auto-Encoder and Restricted Boltzmann Machine](https://www.researchgate.net/publication/322873549_Credit_Card_Fraud_Detection_using_Deep_Learning_based_on_Auto-Encoder_and_Restricted_Boltzmann_Machine)
- Transformer. [Im Original angegebene Transformer-Abbildung](https://www.researchgate.net/publication/357410305_Abusive_Bangla_comments_detection_on_Facebook_using_transformer-based_deep_learning_models)
