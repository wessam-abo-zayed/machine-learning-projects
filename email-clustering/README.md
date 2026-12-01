# Email Clustering

Dieses Projekt untersucht, wie sich englischsprachige E-Mails anhand ihres Textes mit K-Means gruppieren lassen. Drei Experimente vergleichen die Wahl der TF-IDF-Merkmale und den Einfluss von Stemming. Ein viertes Notebook zeigt den Weg von einer Rohmail bis zum Clustering. Ziel ist es, Ähnlichkeiten ohne vorgegebene Kategorien sichtbar zu machen und zu prüfen, wie sich die Einstellungen auf die Cluster auswirken.

Die mitgelieferten CSV-Dateien bestehen aus synthetischen Beispielen und reichen für einen vollständigen Durchlauf. Historische Kennzahlen werden im [Ergebnisbericht](docs/results.md) mit ihren Originalquellen dokumentiert. Die historischen E-Mail-Texte bleiben außerhalb des Repositorys. Der [Datenschutzbericht](docs/privacy.md) beschreibt den Prüf- und Bereinigungsumfang.

## Experimente

| Notebook | Eingabe und Merkmale | K-Means |
| --- | --- | --- |
| [`01-tfidf-5000.ipynb`](notebooks/01-tfidf-5000.ipynb) | Vorbereiteter Text, TF-IDF mit höchstens 5.000 Merkmalen | `k=2` und `k=5`, Vergleich der Gruppenzuordnungen |
| [`02-tfidf-all.ipynb`](notebooks/02-tfidf-all.ipynb) | Vorbereiteter Text, TF-IDF ohne `max_features` | `k=2` |
| [`03-tfidf-stemming.ipynb`](notebooks/03-tfidf-stemming.ipynb) | Vorbereiteter Text, NLTK-Tokenisierung und Porter-Stemming vor TF-IDF ohne `max_features` | `k=2` |
| [`04-raw-email-preprocessing.ipynb`](notebooks/04-raw-email-preprocessing.ipynb) | Bis zu zehn Rohmails, reguläre Ausdrücke zur Textbereinigung, TF-IDF mit höchstens 5.000 Merkmalen | `k=3` |

Python und JupyterLab bilden die Arbeitsumgebung. pandas liest CSV-Dateien und organisiert Tabellen, NumPy verarbeitet Merkmalsmatrizen. NLTK stellt englische Stoppwörter, die Tokenisierung und den Porter-Stemmer bereit. scikit-learn berechnet TF-IDF, Normalisierung, PCA, K-Means und den Silhouettenwert. Matplotlib, seaborn und WordCloud erzeugen Diagramme und Wortwolken. Der Parser für Rohmails stammt aus der Python-Standardbibliothek.

## Installation und Start

Vorausgesetzt wird Python 3.12. Entpacke das ZIP und wechsle in den Ordner `email-clustering`. Erstelle und aktiviere dort eine virtuelle Python-Umgebung.

**Windows mit PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS oder Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Installiere die Pakete und lade die NLTK-Daten. Für die Einrichtung ist eine Internetverbindung erforderlich.

```text
python -m pip install -r requirements.txt
python -m nltk.downloader -d .nltk_data stopwords punkt_tab
python -m jupyterlab
```

Öffne in JupyterLab das gewünschte Notebook unter `notebooks/`, wähle den Python-Kernel der Umgebung und führe alle Zellen von oben nach unten aus. Die Notebooks finden ihre Eingaben vom Repository-Stamm oder vom Ordner `notebooks/` aus. Sie schreiben gespeicherte CSV- und PNG-Ergebnisse nach `outputs/<notebook-name>/`. Jupyter kann weitere Tabellen und Diagramme direkt im Notebook speichern. Der [Prüf- und Änderungsbericht](docs/release-notes.md) enthält den dokumentierten Testlauf und den vollständigen Verzeichnisbaum.

## Eingabedaten

| Datei | Pflichtfelder | Vorbereitung |
| --- | --- | --- |
| [`examples/text-emails.csv`](examples/text-emails.csv) | `text` | 30 synthetische Nachrichten, jeweils eine Zeile mit vorbereitetem englischem Text. Die Notebooks versuchen UTF-8 und bei einem Dekodierfehler Latin-1. Leere Textwerte werden als leere Zeichenketten behandelt. |
| [`examples/raw-emails.csv`](examples/raw-emails.csv) | `file`, `message` | Zehn synthetische Rohmails. `file` enthält einen mit `/` getrennten Beispielpfad. `message` enthält die vollständige mehrzeilige Nachricht mit Kopfzeilen im Internet-Mail-Format und einem `text/plain`-Teil. Das Prototyp-Notebook erwartet unter anderem `Date` und `Subject`. |

Für einen eigenen Lauf setze in der Pfadzelle `input_path` auf die lokale CSV-Datei. Verwende mindestens sechs Nachrichten mit genügend unterschiedlichen, nach der Vorverarbeitung verbleibenden Wörtern und Datenpunkten. Das Rohmail-Notebook begrenzt die Stichprobe auf die ersten zehn Zeilen. Halte reale Daten, Wortwolken, Merkmalslisten und ausgeführte Notebooks mit solchen Daten lokal. Auch einzelne Merkmale können Rückschlüsse auf Nachrichten zulassen. [Datenschutz und Umgang mit eigenen Daten](docs/privacy.md)

## Verarbeitung und Auswertung

1. **Texte vorbereiten.** Die ersten drei Notebooks lesen `text` direkt. Das Rohmail-Notebook extrahiert Kopfzeilen und `text/plain`-Teile, leitet `user` aus dem ersten Segment von `file` ab, liest Datumsangaben als UTC und bereinigt Betreff und Nachrichtentext mit regulären Ausdrücken. Der bereinigte Betreff dient der Wortwolke. Der bereinigte Nachrichtentext fließt in das Clustering ein. Im Stemming-Experiment werden kleingeschriebene Wörter vor der Vektorisierung auf ihre Stämme reduziert.
2. **Merkmale bilden.** TF-IDF gewichtet Wörter nach ihrer Häufigkeit in einer Nachricht und ihrer Verbreitung im Korpus. Die Notebooks nutzen englische NLTK-Stoppwörter und zusätzliche projektspezifische Ausschlusswörter. `max_features=5000` begrenzt das Vokabular auf die nach Häufigkeit im Korpus führenden Wörter. Die TF-IDF-Matrix wird zeilenweise L2-normalisiert und vor der PCA dicht gespeichert. Die uneingeschränkten Varianten untersuchen zusätzlich Spalten mit weniger als 100 verschiedenen TF-IDF-Werten. Die PCA erhält in beiden Varianten die vollständige Merkmalsmatrix vor diesem explorativen Filterschritt.
3. **Dimensionen reduzieren und gruppieren.** Die PCA bildet die Merkmalsmatrix auf die zwei Richtungen mit der höchsten Varianz ab. K-Means arbeitet auf diesen beiden Koordinaten und minimiert die Summe der quadrierten Abstände zu den zugeordneten Zentren. `algorithm='lloyd'` wechselt zwischen der Zuordnung zum nächstgelegenen Zentrum und der Neuberechnung der Zentren. `n_init=10` erprobt zehn Initialisierungen, `max_iter=600` begrenzt die Iterationen je Lauf und `random_state=42` fixiert den Zufallsstart. Die Elbow-Diagramme vergleichen die Trägheit, also die Summe der quadrierten Abstände innerhalb der Cluster, für `k=1` bis `k=6`.
4. **Cluster auswerten.** Die Silhouette misst den relativen Abstand zu Punkten im eigenen und im benachbarten Cluster im zweidimensionalen PCA-Raum. Werte nahe `1` stehen für gut abgegrenzte Gruppen, Werte um `0` für Überlappung und negative Werte für potenziell ungünstige Zuordnungen. Clustergrößen zeigen die Balance. Für die inhaltliche Interpretation werden mittlere TF-IDF-Gewichte innerhalb der Cluster ausgewertet. Das Notebook mit höchstens 5.000 Merkmalen stellt Zuordnungen für `k=2` und `k=5` in einer Kreuztabelle gegenüber.

Der höchste der vier historisch gespeicherten Silhouettenwerte beträgt rund `0,7751` und stammt aus der Variante ohne Merkmalslimit mit `k=2`. Dieses Modell teilt die 2.433 Beobachtungen sehr ungleich in 2.359 und 74 auf. Innerhalb der 5.000-Merkmale-Variante steigt die Silhouette von `0,4310` bei `k=2` auf `0,4607` bei `k=5`. Der [Ergebnisbericht](docs/results.md) enthält die vollständige Gegenüberstellung einschließlich der gezeigten Elbow-Kurven, des Rohmail-Prototyps und der separat vorgefundenen HDBSCAN-beschrifteten Exportdatei.

![Historischer K-Means-Lauf mit fünf Clustern und höchstens 5.000 TF-IDF-Merkmalen. Dargestellt sind die Punkte in den beiden Hauptkomponenten und die fünf Clusterzentren.](docs/figures/tfidf-5000-k5.png)

## Grenzen und mögliche Erweiterungen

- Die Cluster-IDs sind Gruppennummern. Aussagen zur Spam-Erkennung benötigen geprüfte Soll-Labels. Für die historischen Läufe sind keine belegten Werte für Accuracy, Precision, Recall oder F1 verfügbar.
- Die Silhouette beschreibt die Geometrie im zweidimensionalen PCA-Raum. Sie hängt von der jeweiligen Merkmalsdarstellung ab, kann bei kleinen isolierten Gruppen hoch ausfallen und misst weder fachliche Trennschärfe noch Stabilität über Stichproben hinweg.
- Die dichte Darstellung erhöht den Speicherbedarf bei großen Korpora. Eine Prüfung im sparsamen Merkmalsraum oder mit `TruncatedSVD` könnte zeigen, wie stark die zweidimensionale PCA das Ergebnis prägt.
- Der Rohmail-Prototyp setzt auf einfache Textregeln und `text/plain`. Ein Ausbau könnte robuste MIME- und Zeichensatzbehandlung, HTML-Bereinigung und Prüfungen auf mehrsprachigen Korpora umfassen.
- Weitere sinnvolle Vergleiche wären wiederholte Läufe auf unterschiedlichen Stichproben und Seeds sowie ein Vergleich mit korrekt dokumentierten dichtebasierten Verfahren, sobald ein freigegebener Korpus vorliegt.

---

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
