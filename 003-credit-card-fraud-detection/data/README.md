# Datensatz und lokale Eingaben

## Originaldaten beziehen

1. Öffne [Credit Card Fraud Detection auf Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) und lade das Datensatzarchiv herunter.
2. Entpacke die Datei `creditcard.csv` und lege sie als `data/creditcard.csv` ab.
3. Starte die Notebooks wie in der [Projekt-README](../README.md) beschrieben.

Die Datei aus dem Projektarchiv hat **150.828.752 Bytes** (rund 144 MiB). Wer den Download mit dieser Kopie vergleichen möchte, kann den SHA-256-Wert prüfen.

```text
76274b691b16a6c49d3f159c883398e03ccd6d1ee12d9d8ee38f4b4b98551a89
```

| Spalte | Bedeutung |
| --- | --- |
| `Time` | Sekunden seit der ersten Transaktion im Datensatz |
| `V1` bis `V28` | Numerische Hauptkomponenten aus der PCA des Datenanbieters |
| `Amount` | Transaktionsbetrag |
| `Class` | Zielvariable, `0` für legitim und `1` für Betrug |

Die Forschungskooperation von **Worldline** und der **Machine Learning Group der Université Libre de Bruxelles (ULB)** erfasste 284.807 Transaktionen europäischer Karteninhaber über zwei Tage im September 2013. Die Projektkopie enthält 284.315 legitime und 492 betrügerische Transaktionen, 31 numerische Spalten und keine fehlenden Werte. Bei der Prüfung waren 1.081 Zeilen ab dem jeweils zweiten Auftreten vollständig identisch. [Datensatzbeschreibung und Lizenzmetadaten bei Kaggle](https://www.kaggle.com/api/v1/datasets/view/mlg-ulb/creditcardfraud)

Kaggle weist die **Open Database License (ODbL)** für die Datenbank und die **Database Contents License (DbCL)** für ihre Inhalte aus. Die Weitergabe ist unter den jeweiligen Lizenzbedingungen möglich, einschließlich Namensnennung und gegebenenfalls Weitergabe abgeleiteter Datenbanken unter gleichen Bedingungen. Die Projektkopie liegt über der regulären GitHub-Dateigrenze von 100 MiB. Deshalb wird der Datensatz direkt bei Kaggle bezogen. [ODbL](https://opendatacommons.org/licenses/odbl/1-0/) · [DbCL](https://opendatacommons.org/licenses/dbcl/1-0/) · [Dateigrenze bei GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)

## Optionaler Beispieldatensatz

[Random Undersampling](../notebooks/random-undersampling.ipynb) erzeugt beim Ausführen `data/demo-transactions.csv` aus vier betrügerischen und sechs legitimen Zeilen. Die Merkmale sind für die Modellvorhersage bereits skaliert. [SMOTE](../notebooks/smote.ipynb) liest diese Datei in seiner letzten Zelle, wenn sie vorliegt. Die Modellevaluation auf dem stratifizierten Testsplit ist davon unabhängig.

Wer das ursprüngliche Projektarchiv besitzt, kann dessen `df_test_class.csv` für die historische Beispielauswahl lokal als `data/demo-transactions.csv` ablegen. Ein erneuter Lauf des Undersampling-Notebooks erzeugt eine neue Auswahl und überschreibt diese Arbeitsdatei. Die [Ergebnistabellen](../docs/results.md) enthalten die archivierten Vorhersagen für alle zehn Fälle als Klassenwerte ohne Transaktionsmerkmale.
