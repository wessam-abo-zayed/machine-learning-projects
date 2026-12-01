# Prüf- und Änderungsbericht

## Ausgangsmaterial

Die lokale Datei `Email Clustering.zip` stimmt per SHA-256 mit dem hochgeladenen Anhang überein. Das Archiv ließ sich vollständig lesen. Alle 25 Quelldateien wurden mit dem vorhandenen entpackten Original verglichen und waren bytegleich. Geprüft wurden vier Notebooks einschließlich gespeicherter Ausgaben, zwei CSV-Dateien, 18 einzeln vorliegende Abbildungen und ein Word-Bericht einschließlich eingebetteter Medien. Die Veröffentlichungskopie liegt separat unter `email-clustering/`. Das ursprüngliche ZIP und der entpackte Quellordner bleiben als lokale Referenz erhalten.

## Angelegte und geänderte Dateien

| Original | Datei in der Veröffentlichungskopie | Änderung |
| --- | --- | --- |
| `1- Email_Spam (5000 Features).ipynb` | `notebooks/01-tfidf-5000.ipynb` | Relative Ein- und Ausgabepfade, synthetische Eingabe, bereinigte Zellausgaben und datenabhängige Stichprobenabfragen entfernt. Die beiden K-Means-Läufe und die Kreuztabelle wurden übernommen. |
| `2- Email_Spam - (ALL Features).ipynb` | `notebooks/02-tfidf-all.ipynb` | Relative Pfade, synthetische Eingabe und bereinigte Zellausgaben. Abfragen zu einzelnen Originalmerkmalen oder Originalzeilen wurden entfernt. Die explorative Zählung verwendet die zur pandas-Serie passende Umwandlung in eine Tabelle. |
| `3- Email_Spam (All Features and stemming) .ipynb` | `notebooks/03-tfidf-stemming.ipynb` | Relative Pfade, synthetische Eingabe und bereinigte Zellausgaben. Die Tokenisierung und das Porter-Stemming wurden übernommen. Die explorative Zählung verwendet dieselbe pandas-Korrektur wie Notebook 02. |
| `data preprocessing.ipynb` | `notebooks/04-raw-email-preprocessing.ipynb` | Relative Pfade, synthetische Rohmails und bereinigte Zellausgaben. Der Zehn-Zeilen-Prototyp mit `k=3` wurde übernommen. Der ungenutzte direkte SciPy-Import wurde entfernt. |
| Historische Eingaben und CSV-Exporte | `examples/text-emails.csv`, `examples/raw-emails.csv` | Zwei neue synthetische CSV-Dateien decken die unterschiedlichen Eingabeschemata ab. Originaltexte und zeilenbezogene historische Zuordnungen bleiben lokal. |
| Gespeicherte Ausgaben der vier Original-Notebooks | `docs/figures/` | Neun historische Elbow- und Streudiagramme wurden als bereinigte PNG-Dateien übernommen. |
| Ursprünglicher Word-Bericht und Notebook-Kommentare | `README.md`, `docs/results.md` | Die relevanten Methoden, Einstellungen, Ergebnisse und Quellenabweichungen sind auf Deutsch dokumentiert. Der Word-Bericht sowie Begleitgrafiken mit ungeklärten Weiterverwendungsrechten verbleiben lokal. |
| Neu | `docs/privacy.md`, `docs/release-notes.md`, `.gitignore`, `requirements.txt` | Datenschutzprüfung, Änderungs- und Prüfbericht, Ausschlussregeln und benötigte Python-Pakete. |

Die Hauptauswertung behält TF-IDF, Normalisierung, PCA und die historisch untersuchten Clusterzahlen bei. Die Veröffentlichungskopie setzt für K-Means `n_init=10` und `random_state=42` und ersetzt in den Modellzellen die frühere Option `algorithm='auto'` durch `algorithm='lloyd'`. Für die PCA wird ebenfalls `random_state=42` gesetzt. Die historischen Notebook-Ausgaben stammen aus eigenständigen Läufen mit dem damaligen Korpus. Der Word-Bericht enthält außerdem allgemeine Erläuterungen zu KI, maschinellem Lernen, Clustering-Verfahren und Distanzmaßen. Die für die Projektauswertung relevanten Aussagen und die Abgrenzung zu Lehrbeispielen stehen im Ergebnisbericht. Aus der HDBSCAN-beschrifteten CSV wurde die belegbare aggregierte Verteilung dokumentiert. Eine zugehörige Implementierung oder dokumentierte Parameter liegen im Originalarchiv nicht vor.

## Verzeichnisbaum

```text
email-clustering/
├── .gitignore
├── README.md
├── requirements.txt
├── docs/
│   ├── privacy.md
│   ├── release-notes.md
│   ├── results.md
│   └── figures/
│       ├── preprocessing-elbow.png
│       ├── preprocessing-k3.png
│       ├── tfidf-5000-elbow.png
│       ├── tfidf-5000-k2.png
│       ├── tfidf-5000-k5.png
│       ├── tfidf-all-elbow.png
│       ├── tfidf-all-k2.png
│       ├── tfidf-stemming-elbow.png
│       └── tfidf-stemming-k2.png
├── examples/
│   ├── raw-emails.csv
│   └── text-emails.csv
└── notebooks/
    ├── 01-tfidf-5000.ipynb
    ├── 02-tfidf-all.ipynb
    ├── 03-tfidf-stemming.ipynb
    └── 04-raw-email-preprocessing.ipynb
```

## Prüfungen

| Prüfung | Beobachtung |
| --- | --- |
| Abhängigkeiten | Mit Python 3.12.14 unter Windows abgeglichen. Die acht installierten Versionen entsprachen `requirements.txt`. `python -m jupyterlab --version` meldete `4.6.6`. Die NLTK-Ressourcen `stopwords` und `punkt_tab` wurden mit dem Downloader bezogen. |
| Notebook-Ausführung | Alle vier Notebooks in einer frisch aus dem ZIP entpackten Kopie mit separaten Jupyter-Python-Kerneln ausgeführt. Jedes Notebook lief einmal vom Projektstamm und einmal vom Ordner `notebooks/` aus. Alle acht Durchläufe und die Prüfung des Notebook-Dateiformats waren erfolgreich. |
| Archiv und Pfade | Archiv vollständig entpackt und alle 21 Dateien byteweise mit der Veröffentlichungskopie verglichen. 30 relative Markdown-Verweise, die beiden CSV-Schemata und neun lesbare PNG-Dateien ohne eingebettete Metadaten geprüft. |
| Veröffentlichungsschutz | Die `.gitignore` schloss in einem Git-Proberepository zwölf Beispielpfade aus. Die zwei synthetischen CSV-Dateien, die Notebooks und die Ergebnisdiagramme blieben einbeziehbar. Alle vier Notebooks waren im Archiv ohne Zellausgaben und Ausführungszähler. Die freigegebenen Inhalte wurden zusätzlich auf Adress-, Pfad- und Zugangsdatenmuster geprüft. |

| Notebook | Silhouette auf Beispieldaten, gerundet | Lokal erzeugte Dateien je Durchlauf |
| --- | --- | --- |
| `01-tfidf-5000.ipynb` | `0,5850` bei `k=2`, `1,0000` bei `k=5` | 9 CSV, 8 PNG |
| `02-tfidf-all.ipynb` | `0,5850` bei `k=2` | 3 PNG |
| `03-tfidf-stemming.ipynb` | `0,5850` bei `k=2` | 4 PNG |
| `04-raw-email-preprocessing.ipynb` | Keine Silhouettenberechnung im Notebook | 3 CSV |

Die Demo-Werte stammen aus den bewusst einfach aufgebauten synthetischen Beispielen und dienen dem Funktionsnachweis. Die historischen Läufe wurden anhand der gespeicherten Ausgaben ausgewertet. Für die vollständige Ausführung sind die unter Windows geprüften Paketversionen festgeschrieben. macOS und Linux wurden in diesem Durchlauf nicht getestet. Der [Ergebnisbericht](results.md) enthält die historischen Kennzahlen und ihre Aussagegrenzen. Der [Datenschutzbericht](privacy.md) dokumentiert die geprüften Fundstellen und Ausschlüsse.
