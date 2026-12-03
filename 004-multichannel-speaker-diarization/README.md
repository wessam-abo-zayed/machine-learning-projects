# multichannel speaker diarization

Mehrkanalige Sprecherdiarisierung mit Silero VAD, Resemblyzer und ECAPA-TDNN.

Das Projekt untersucht, wann auf welchem Audiokanal gesprochen wird und welche Sprachabschnitte zum selben Sprecher gehören. Silero VAD (Voice Activity Detection) markiert Zeitintervalle mit Sprache pro Kanal. Sprecher-Embeddings und Clustering ergänzen diese Intervalle um eine Sprecherkennung innerhalb der Aufnahme. In einem gespeicherten C3S4-Export liegt das erste Segment auf Kanal 2 zwischen **0,066 s** und **6,032 s**. Die VoiceEncoder-Variante ordnet es Cluster 1 zu. [Segmenttabelle C3S4](results/silero/c3s4/voiceencoder-ward.csv)

## Entwicklung und Ergebnisse

### Erste Variante mit VoiceEncoder und Cosine Distance

Die erste Variante kürzte Pausen anhand eines STFT-Betragsmaßes und extrahierte partielle VoiceEncoder-Embeddings aus dem Monosignal. Aufeinanderfolgende Fenster desselben Clusters wurden zu Segmenten zusammengefasst. Für die Aufnahme `multichannel34.mat` mit drei Kanälen und vier Sprechern sind **29 Segmente** gespeichert. Der **Silhouette Score von 0,24258424** gehört zum Ward-Clustering der partiellen Embeddings. Die im selben Notebook anschließende Untersuchung mit Kosinusdistanzen liefert einen weiteren Score auf einer anderen Eingabedarstellung. [Originalablauf](notebooks/baseline-cosine-distance.ipynb) · [Archivierte Segmente](results/baseline/cosine-distance-segments.csv)

Der Versuchsbericht beschreibt unpassende Grenzen, überlagerte Stimmen bei der Hörkontrolle und einzelne Null-Dauern. Die vorhandene 29-Zeilen-CSV enthält durchgehend positive Dauern. Ein anderer historischer Excel-Export enthält ein Segment mit `00:25` als Start- und Endanzeige. Diese sekundengenaue Anzeige erklärt, warum die Herkunft und Auflösung jedes Zeitfelds für die Bewertung wichtig sind. [Befunde zur ersten Variante](docs/results.md#erste-variante)

![Gespeichertes STFT-Spektrogramm zur frühen Vorverarbeitung](docs/figures/original/stft-spectrogram.png)

### Zweite Variante mit Silero VAD

Die zweite Variante bestimmt die Sprechaktivität direkt auf jedem Kanal. Sie teilt Sampleindizes durch die Abtastrate, sortiert die Segmente über alle Kanäle nach Startzeit und speichert sie als WAV-Dateien. Die Sprecherzuordnung arbeitet auf diesen Segmenten. Die archivierten Standardversuche verwenden **100 ms** Mindestsprachdauer, **6 s** maximale Segmentdauer und **200 ms** Mindeststille.

| Fall | Kanäle / Sprecher | Referenzsegmente | Silero-Segmente | Quelle |
|---|---:|---:|---:|---|
| C2S3 | 2 / 3 | 25 | 41 | [Segment-CSV](results/silero/c2s3/voiceencoder-ward.csv) |
| C3S4 | 3 / 4 | 39 | 65 | [Segment-CSV](results/silero/c3s4/voiceencoder-ward.csv) |
| C4S5 | 4 / 5 | 58 | 115 | [Segment-CSV](results/silero/c4s5/ecapa-average.csv) |
| C6S7 | 6 / 7 | 77 | 147 | [Projektdokumentation, Abschnitt 4.1](docs/results.md#segmentierung-mit-silero-vad) |

![Zeitachsen der ersten Variante und des Silero-Versuchs](docs/figures/segment-timelines.png)

Die Zeitachsen zeigen je die ersten 60 Sekunden zweier verschiedener gespeicherter Aufnahmen. Beide haben drei Kanäle und vier Sprecher. Ein direkter Qualitätsvergleich unter identischen Eingabebedingungen bleibt offen. Der [Ergebnisbericht](docs/results.md) enthält die Ergebnisse für vier Zuordnungsverfahren, die Kennzahlen der weiteren Versuche und die aus den Originaltabellen nachgerechneten Dauerwerte.

## Ablauf nach Silero

```mermaid
flowchart TD
    A["MAT-Datei mit Signal und Abtastrate"] --> B["Silero VAD je Kanal"]
    B --> C["Zeitlich sortierte WAV-Segmente"]
    C --> D["Resemblyzer-Embeddings"]
    C --> E["ECAPA-TDNN"]
    D --> F["Ward-Clustering"]
    D --> G["Kosinus-Schwelle"]
    E --> H["Average-Linkage"]
    E --> I["Paarweise Verifikation"]
    F --> J["Segmenttabelle mit Clusterlabels"]
    G --> J
    H --> J
    I --> J
```

Die beiden agglomerativen Varianten sind über [diarize.py](src/diarize.py) ausführbar. Die paarweise Verifikation und die Kosinus-Schwellenmethode sind in den [Versuchsnotebooks](notebooks/README.md) dokumentiert. Die Mitschnitte, Modellquellen und lokalen Datenpfade beschreibt die [Anleitung zu Daten und Einrichtung](docs/data-and-setup.md).

## Ergebnisse lokal prüfen

Im Stammverzeichnis des Repositorys lassen sich Segmentanzahlen, Dauern je Kanal und die zwei historischen Dauermetriken für C2S3 und C3S4 direkt aus den enthaltenen CSV-Dateien berechnen. Dafür genügt Python 3.11 oder neuer.

```bash
python scripts/analyze_results.py
```

Für einen neuen Modelllauf installiere die [Abhängigkeiten](requirements.txt) und lege die Originalaufnahme unter `data/mat/` ab. Das folgende Beispiel führt Silero und VoiceEncoder mit vier vorgegebenen Clustern aus. Die WAV-Segmente, die Segmenttabelle und der Silhouette Score landen im angegebenen Ausgabeordner.

```bash
python src/diarize.py data/mat/orgC3S4.mat --method voiceencoder --speakers 4 --output outputs/c3s4-voiceencoder
```

## Verzeichnisstruktur

| Pfad | Inhalt |
|---|---|
| [`src/`](src/) | Aufrufbare Silero- und Clustering-Pipeline |
| [`notebooks/`](notebooks/) | Erste Variante, Silero-Versuche und historische Modellvarianten |
| [`matlab/`](matlab/) | Erzeugung neuer Mehrkanalsignale aus einer LibriCSS-Sitzung |
| [`results/`](results/) | Archivierte Segmenttabellen, Versuchskennzahlen und Sitzungsstatistik |
| [`scripts/`](scripts/) | Neuberechnung der Tabellenstatistik und Ergebnisgrafiken |
| [`docs/`](docs/) | [Methoden](docs/methods.md), [Ergebnisse](docs/results.md), [Daten](docs/data-and-setup.md) und [Abbildungen](docs/figures.md) |

