# Credit Card Fraud Detection – Repository-Struktur, Ausführungsprüfung und Veröffentlichungsprüfung


## Veröffentlichungsprüfung

| Geprüfter Bereich | Ergebnis |
| --- | --- |
| CSV-Schema und Werte | Beide CSVs enthalten ausschließlich numerische Spalten. Die Spalten haben keine direkten Felder für Karten- oder Kontonummern, Namen, externe Transaktionskennungen oder Kontaktdaten. Betrag und Zeit sind Transaktionsinformationen. Beide Rohdateien bleiben lokal. |
| Notebook-Code, Metadaten und Ausgaben | Die Veröffentlichungsfassung enthält saubere Zellen ohne gespeicherte Outputs. Entfernte Inhalte umfassen Einzelzeilen, Split-Indizes, lokale Pfade etwa im Modulausdruck der Lernkurve sowie Tracebacks. Kennzahlen liegen als aggregierte Tabellen vor. |
| Word-Dokument und Bilder | Dokumenttext, Beziehungen, Metadaten und eingebettete Bilder wurden geprüft. Zwei Screenshots mit Einzelzeilen sind ausgeschlossen. Neun Literaturabbildungen werden über ihre Quellen verlinkt, da das Archiv ihre Weiterveröffentlichungsrechte nicht ausweist. Relevante Projektgrafiken wurden ohne eingebettete Textmetadaten exportiert. |
| Zugangsdaten und Modelle | Im veröffentlichbaren Code, in der Dokumentation und in den geprüften Abbildungen wurden keine Zugangsdaten oder direkten personenbezogenen Kennungen erkannt. Das Originalarchiv enthält keine trainierten Modellartefakte oder separaten Logdateien. |
| Dateiablage | `.gitignore` schließt lokale Daten außer der Datenanleitung, die virtuelle Umgebung, Notebook-Checkpoints, Caches, temporäre Dateien und verbreitete Modellserialisierungen aus. |

## Verzeichnisbaum

```text
credit-card-fraud-detection/
├── data/
│   └── README.md
├── docs/
│   ├── figures/
│   │   ├── report/
│   │   │   ├── correlation-heatmaps.png
│   │   │   ├── embedding-comparison.png
│   │   │   ├── iqr-filtered-boxplots.png
│   │   │   ├── negative-correlation-boxplots.png
│   │   │   └── positive-correlation-boxplots.png
│   │   ├── smote/
│   │   │   ├── confusion-matrices.png
│   │   │   ├── fraud-outcomes.png
│   │   │   └── roc-curves.png
│   │   ├── undersampling/
│   │   │   ├── amount-and-time-distributions.png
│   │   │   ├── balanced-class-distribution.png
│   │   │   ├── correlation-heatmaps.png
│   │   │   ├── embedding-comparison.png
│   │   │   ├── fraud-feature-distributions.png
│   │   │   ├── iqr-filtered-boxplots.png
│   │   │   ├── negative-correlation-boxplots.png
│   │   │   ├── original-class-distribution.png
│   │   │   ├── positive-correlation-boxplots.png
│   │   │   └── roc-curves.png
│   │   └── variants/
│   │       ├── balanced-class-distribution.png
│   │       ├── correlation-heatmaps.png
│   │       ├── embedding-comparison.png
│   │       ├── iqr-filtered-boxplots.png
│   │       ├── learning-curves.png
│   │       ├── logistic-regression-roc.png
│   │       ├── negative-correlation-boxplots.png
│   │       ├── original-class-distribution.png
│   │       ├── positive-correlation-boxplots.png
│   │       ├── precision-recall-curve.png
│   │       └── roc-curves.png
│   ├── project-report.md
│   ├── repository-struktur.md
│   └── results.md
├── notebooks/
│   ├── random-undersampling.ipynb
│   ├── smote.ipynb
│   └── undersampling-variants.ipynb
├── .gitignore
├── README.md
└── requirements.txt
```

## Ausführungsprüfung

| Prüfung | Beobachtung |
| --- | --- |
| Abhängigkeiten | Neuinstallation in einer isolierten virtuellen Umgebung mit Python 3.12.14. Imports, JupyterLab-Version und `pip check` erfolgreich. |
| Notebook-Format | Alle drei Dateien mit dem Notebook-Schema validiert. Sämtliche Python-Zellen kompiliert. |
| Random Undersampling | Alle Codezellen mit Original-CSV erfolgreich ausgeführt. EDA, Standardmodelle, Gittersuchen, Kreuzvalidierung, ROC und Vorhersage-Demo geprüft. Die lokale Demo-Datei hatte die erwarteten 31 Spalten und zehn Zeilen. |
| Undersampling-Varianten | Alle Codezellen mit Original-CSV erfolgreich ausgeführt. NearMiss, Lernkurven und Precision-Recall inklusive. Einzelne Fits der logistischen Regression erreichten das Iterationslimit. |
| SMOTE und Dateipfade | Original-CSV erfolgreich aus dem Repository-Hauptordner und aus `notebooks/` geladen. Resampling sowie Gleichheit des 200.000-Zeilen-Ausschnitts mit dem unresampelten Präfix geprüft. Verständliche Fehlermeldung bei fehlender Rohdatei und überspringbare Demo bei fehlender Beispiel-CSV geprüft. |
| SMOTE-Modellläufe | Vollständige Funktionsprüfung mit 10.000 Zeilen einschließlich aller fünf Folds pro Modell, ROC, Konfusionsmatrizen und Demo. Der sequenzielle Lauf mit 200.000 Zeilen war bei Abschluss der Paketprüfung nach rund 20 Minuten noch im Block für SVC (Training und Kreuzvalidierung). Abgeschlossene Einzelprüfungen sind im Ergebnisbericht angegeben. |
| Ausführungsumgebung | Die Umgebung blockierte die lokalen Jupyter-Kernel-Sockets (TCP und IPC). Der Prüflauf führte den Code zellenweise in frischen IPython-Sitzungen aus. Der interaktive Browserbetrieb von JupyterLab wurde hier nicht geprüft. |
| Veröffentlichung | Alle relativen Links und Bildpfade geprüft. Die geprüften Daten- und Cache-Pfade werden in einem lokalen Testrepository von Git ignoriert. CSV-Dateien, Modelle, Caches und temporäre Ausgaben sind nicht im ZIP. |

Die Einzelwerte der erneuten Ausführung stehen in [Ergebnisse](results.md). Die Kürzung im SMOTE-Funktionstest gilt ausschließlich für diesen Prüflauf. Das Repository behält den im Original verwendeten Ausschnitt.
