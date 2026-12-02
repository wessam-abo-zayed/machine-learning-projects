# Versuchsnotebooks

Starte JupyterLab aus der eingerichteten [Projektumgebung](../docs/data-and-setup.md#python-umgebung) und öffne das Projektverzeichnis. Die Setup-Zelle jedes historischen Notebooks findet den Repository-Stamm und legt Ausgaben unter `outputs/notebooks/` ab. Dort bleiben WAV-Dateien und Zwischentabellen eines Arbeitsstands beisammen. Die Originaldaten gehören nach `data/mat/`.

```bash
python -m jupyterlab
```

| Notebook | Relevante Schritte |
|---|---|
| [Erste Variante](baseline-cosine-distance.ipynb) | `multichannel34.mat` laden. Die Zellen zur Aktivitätsschätzung ausführen. Die WAV-Datei vor der STFT-Grafik erstellen. Danach partielle VoiceEncoder-Embeddings, Ward-Cluster und Segmenttabelle berechnen. Die letzten Zellen verwenden den Segmentexport für weitere Kosinusversuche. |
| [Silero C2S3](silero-c2s3.ipynb) | `orgC2S3.mat` laden und das Signal exportieren. Silero je Kanal ausführen und die VAD-Ausgabe anschließend in einer der vier Zuordnungsvarianten verwenden. Die Bewertungsfunktionen vor den jeweiligen Auswertungszellen laden. |
| [Silero C3S4](silero-c3s4.ipynb) | Mit `orgC3S4.mat` und dem C3S4-Dauerexport verfahren. Mehrere Abschnitte verwenden Variablen aus den vorherigen Segmentierungs- und Modellzellen. |
| [Silero C4S5](silero-c4s5-oct24.ipynb) | `orgC4S5.mat` laden. Der [20.10.-Versuch](archive/silero-c4s5-oct20.ipynb) ergänzt die Ergebnisse zur Kosinus-Schwelle. |
| [Sequentielle ECAPA-Paarvergleiche](archive/ecapa-pairs-sequential-short.ipynb) | Aufeinanderfolgende partielle Fenster aus `org.mat` bilden. Den Abstand für die Paarverifikation prüfen. Für spätere Zellen sind die jeweils vorgelagerten Fensterlisten und CSV-Exporte erforderlich. |
| [Weitere Arbeitsstände](archive/) | Frühere Modelle, Kopien mit eigenständiger Versuchslogik, alternative Zuordnungen und gespeicherte Fehlerfälle. |

Die Notebooks bewahren die historische Zellstruktur und die experimentellen Schritte. Sie enthalten explorative Zellen, deren Ausführungsreihenfolge aus den Abhängigkeiten im jeweiligen Versuch folgt. Wer einen neuen Silero-Lauf oder die beiden agglomerativen Varianten ausführen möchte, nutzt dafür den [portablen Einstieg](../src/diarize.py). Die [Notebook-Belege](../results/notebook-evidence.csv) referenzieren Originalzellen. Die hinzugefügten Startzellen führen zu einer Verschiebung der Anzeige im portierten Notebook. [Original- und Zielpfade](../docs/source-map.csv)
