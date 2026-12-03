# Daten, Modelle und Einrichtung

## Quellen und Lizenzen

| Quelle | Rolle im Projekt | Lizenzangabe der Quelle |
|---|---|---|
| [LibriCSS](https://github.com/chenzhuo1011/libri_css#data) | Sitzungen mit über Lautsprecher abgespielten LibriSpeech-Äußerungen und Mehrkanalaufnahmen | Das [Upstream-Repository](https://github.com/chenzhuo1011/libri_css/blob/master/LICENSE) nennt MIT für die Software. Der Datendownload erfolgt aus der Upstream-Dokumentation. |
| [LibriSpeech bei OpenSLR](https://www.openslr.org/12) | Ursprung der Sprachaufnahmen in LibriCSS | CC BY 4.0 laut OpenSLR |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Vortrainierte Erkennung von Sprachaktivität | MIT |
| [Resemblyzer](https://github.com/resemble-ai/Resemblyzer) | VoiceEncoder für Sprecher-Embeddings | [Apache 2.0](https://github.com/resemble-ai/Resemblyzer/blob/master/LICENSE) |
| [SpeechBrain ECAPA-TDNN](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | Vortrainierte Embeddings und paarweise Verifikation | Apache 2.0 laut Modellkarte |

Die veröffentlichte Kopie enthält Auswertungen und dokumentiert die Bezugsquellen für die lokal einzubindenden Aufnahmen und Modellgewichte. Eine eigene Projektlizenz war im Arbeitsstand offen.

## LibriCSS und Referenzdaten

Im Inventar sind zehn 0S-Sitzungen von `session0` bis `session9` erfasst. Ihre Ordnernamen geben nominell `overlap_ratio_0.0`, `sil0.1_0.5` und `actual0.0` an. Die gelieferten `meeting_info.txt` enthalten pro Sitzung acht unterschiedliche Korpussprecher und zwischen 68 und 91 annotierte Äußerungen. Jeweils aufeinanderfolgende annotierte Intervalle überschneiden sich in diesen Tabellen nicht. Die letzte Endzeit liegt zwischen 600,070312 s und 608,312625 s. [Sitzungsstatistik](../results/libricss-0s-metadata.csv)

| Dateityp je Sitzung | Verwendung |
|---|---|
| `clean/each_spk.wav` | Einzelquellen je Kanal für die MATLAB-Zusammenstellung |
| `clean/mix.wav` | Sauberes Mischsignal laut Dateistruktur |
| `record/raw_recording.wav` | Aufnahmesignal aus der ursprünglichen Sitzung |
| `transcription/meeting_info.txt` | Start, Ende, Korpussprecher, Äußerungs-ID und Text |
| `transcription/segments/*.scp` | Segmentdateien laut lokalem Inventar |

Die Dauerreferenzen für C2S3, C3S4 und C4S5 sind unter [`results/silero/`](../results/silero/) abgelegt. Sie enthalten die Spalten `Speaker`, `Channel` und `Duration`. Die Korpuskennungen in diesen Tabellen dienen der Zuordnung zu den numerischen Clusterlabels. Vollständige Transkripttexte und Quelldateien liegen lokal.

## Python-Umgebung

Die Notebook-Metadaten dokumentieren **Python 3.11.5**. Für einen neuen Lauf eignet sich eine Python-3.11-Umgebung. Die [Abhängigkeiten](../requirements.txt) enthalten auch die für historische Notebooks benötigten Pakete. Die PyTorch- und TorchAudio-Versionen bilden ein zusammengehöriges Paar. Modellabhängigkeiten und verfügbare Binärpakete richten sich nach Plattform und Rechenumgebung. [TorchAudio-Installationshinweise](https://docs.pytorch.org/audio/stable/installation.html)

Führe unter Windows in CMD diese Befehle aus.

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python scripts\analyze_results.py
```

Unter Linux und macOS verwendet die virtuelle Umgebung den Pfad `.venv/bin/`.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/analyze_results.py
```

Die Installation lädt Pakete und Modellressourcen aus ihren jeweiligen Quellen. Der erste ECAPA-Aufruf nutzt die Modell-ID direkt und speichert das Modell unter `models/ecapa/`. Der aktuelle Inferenzcode verwendet `speechbrain.inference.speaker` und `metric=` in scikit-learn.

## Modellläufe mit vorhandenen MAT-Dateien

Kopiere die Originaldateien nach `data/mat/`. Die Angaben zum Originalpfad stammen aus dem Inventar. Die Kommandos verwenden `python` aus der eingerichteten Umgebung.

| Fall | Zu kopierender Originalpfad | Lokaler Name |
|---|---|---|
| Baseline | `multichannel34.mat` | `data/mat/multichannel34.mat` |
| C2S3 | `Silero Segmentation with time 28-9-2024 (Source)/6-10-2024/C2S3/orgC2S3.mat` | `data/mat/orgC2S3.mat` |
| C3S4 | `Silero Segmentation with time 28-9-2024 (Source)/6-10-2024/C3S4/orgC3S4.mat` | `data/mat/orgC3S4.mat` |
| C4S5 | `Silero Segmentation with time 28-9-2024/orgC4S5.mat` | `data/mat/orgC4S5.mat` |
| C5S6 | `TEST/orgC5S6.mat` | `data/mat/orgC5S6.mat` |

Für C6S7 liegt ein Ergebnisbericht vor. Die zugehörige `orgC6S7.mat` und ein vollständiger zeitlicher Segmentexport fehlen in der bereitgestellten Kopie. Weitere Versuchskopien verwenden unterschiedliche Arbeitsstände von `org.mat`. Verwende jeweils die Datei aus dem ursprünglichen Versuchsordner, wenn du einen solchen Arbeitsstand prüfst.

```bash
python src/diarize.py data/mat/orgC3S4.mat --method vad --output outputs/c3s4-vad
python src/diarize.py data/mat/orgC3S4.mat --method voiceencoder --speakers 4 --output outputs/c3s4-voiceencoder
python src/diarize.py data/mat/orgC3S4.mat --method ecapa --speakers 4 --output outputs/c3s4-ecapa
```

Die MAT-Datei enthält `multichannel_signal` als Matrix Kanäle × Samples mit normalisierter Amplitude und `fs` als Abtastrate. Für Silero werden 8.000 und 16.000 Hz unterstützt. Die Sprecher-Embedding-Aufrufe verwenden **16.000 Hz**, wie die historischen Eingangsdaten. Jeder Lauf erhält ein eigenes Ausgabeverzeichnis für WAV-Segmente und `segments.csv`. Ein agglomerativer Lauf speichert bei gültiger Clusterzahl auch `silhouette-score.txt`. Für den dokumentierten Parametervergleich kann `--max-speech-duration` gesetzt werden.

Für die erste Variante und die experimentellen Paar- oder Schwellenverfahren siehe die [Reihenfolge der Notebooks](../notebooks/README.md).

## Neue Eingaben aus LibriCSS erzeugen

Lade eine 0S-Sitzung über die LibriCSS-Dokumentation herunter. Lege sie unter `data/libricss/0S/` ab. Der Ordner der Sitzung enthält `clean/each_spk.wav` und `transcription/meeting_info.txt`. Führe in MATLAB aus dem Repository-Stamm die folgenden Befehle aus.

```matlab
addpath('matlab')
session_dir = fullfile('data', 'libricss', '0S', ...
    'overlap_ratio_0.0_sil0.1_0.5_session0_actual0.0');
if ~isfolder(fullfile('data', 'mat'))
    mkdir(fullfile('data', 'mat'))
end
rng(42)
generate_multichannel_data(session_dir, fullfile('data','mat','newC3S4.mat'), 3, 4)
```

Die neue Datei enthält einen eigenständigen Versuch mit reproduzierbarer Zufallsauswahl. Der Generator setzt Zeitgrenzen auf die Sampleindizes des Ausgangssignals um. Er speichert die Segmentreihenfolge und die Kanalzuordnung zur Referenz. Die Werte der historischen Aufnahmen stehen in der [Ergebnisdokumentation](results.md).
