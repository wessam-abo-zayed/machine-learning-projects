# Methoden

## Erzeugung der Mehrkanalsignale

Der MATLAB-Entwurf liest `clean/each_spk.wav` und die zugehörigen Intervalle aus `transcription/meeting_info.txt`. Er zieht Sprecher aus einer LibriCSS-0S-Sitzung, reserviert pro Sprecher eine Äußerung und mischt die Reihenfolge der verbleibenden Äußerungen. Für jedes Intervall wählt er einen Kanal, schreibt das Signal in diesen Kanal und füllt die übrigen Kanäle mit Nullen. Die Teilmatrizen werden in Zeitrichtung verkettet. So entsteht ein Signal mit der Form Kanäle × Samples. [MATLAB-Code](../matlab/generate_multichannel_data.m)

Die Bezeichnung `C3S4` steht für drei Kanäle und vier Sprecher. Das Schema ist im Auswertungsbericht und in den Fallnotebooks belegt. Ein neuer Aufruf des MATLAB-Codes erzeugt wegen der Zufallsauswahl einen neuen Versuch. Die gespeicherten Zuordnungen und der zeitliche Bezug müssen zusammen mit der ursprünglichen MAT-Datei erhalten bleiben, um historische Läufe zu wiederholen.

## Zeitgrenzen aus partiellen Embeddings

Im [Baseline-Notebook](../notebooks/baseline-cosine-distance.ipynb) werden die Kanäle für die Aktivitätsschätzung zu Mono zusammengeführt. Das Notebook berechnet pro Frame den mittleren STFT-Betrag mit einem Hop von 10 ms. Der Schwellwert liegt beim Mittelwert dieses Maßes geteilt durch 3,5. Es verkettet die als aktiv eingestuften Samples, bereitet das Monosignal mit `preprocess_wav` auf und extrahiert partielle Embeddings über `embed_utterance(..., return_partials=True, rate=12)`.

Vier Ward-Cluster werden aus diesen Embeddings gebildet. Bei einem Clusterwechsel endet ein Abschnitt. Die Zeitwerte werden aus den Mittelpunkten des jeweils ersten und letzten Fensters bestimmt. Der Kanal ergibt sich aus der größten aufsummierten absoluten Amplitude im betreffenden Ausschnitt. Die Liste der aktiven Frames dient der Rückrechnung auf das ursprüngliche Signal. Die historische Null-Dauer-Beobachtung ist in der [Auswertung](results.md#erste-variante) eingeordnet.

Anschließend werden für bereits gebildete Intervalle neue Embeddings und eine Kosinusdistanzmatrix berechnet. Die Average-Linkage-Zelle gruppiert die Zeilen der Matrix mit Kosinusmetrik. Die separaten Complete-Linkage-Notebooks demonstrieren die Variante mit `metric="precomputed"`. Bei der vorab berechneten Metrik interpretiert scikit-learn die Matrix als paarweise Distanzen. [Baseline](../notebooks/baseline-cosine-distance.ipynb) · [Complete-Linkage-Versuche](../notebooks/archive/cosine-complete-v2.ipynb)

## Sprachaktivität pro Kanal

Das [C3S4-Notebook](../notebooks/silero-c3s4.ipynb) liest das Signal und `fs` aus MATLAB und schreibt zur Weiterverarbeitung ein WAV. Die Silero-Verarbeitung ruft `get_speech_timestamps` für jeden Kanal separat auf. Die Eingabekanäle teilen sich die Samplezeitbasis des Signals. Für einen Bereich `[start, end)` werden `start/fs` und `end/fs` als Sekunden gespeichert. Die gemeinsame Sortierung nach Startsample bestimmt die lückenlose Nummerierung der Segmente.

| Parameter in den Standardnotebooks | Wert | Wirkung |
|---|---:|---|
| `min_speech_duration_ms` | 100 ms | Untergrenze der Segmentdauer |
| `max_speech_duration_s` | 6 s | Vorgabe für das Aufteilen langer Sprachabschnitte |
| `min_silence_duration_ms` | 200 ms | Stilledauer als Kriterium zum Beenden des Segments |

Die Standardzellen übergeben diese drei Parameter. Schwellwert und Padding stammen aus der jeweiligen installierten Silero-Version. Die historische Version ist in den Notebooks offen. [Silero VAD](https://github.com/snakers4/silero-vad)

## Sprecher-Embeddings und Zuordnung

| Methode | Verarbeitung und Zuordnung |
|---|---|
| Resemblyzer + Ward | `VoiceEncoder.embed_utterance` erzeugt pro Silero-Segment ein Embedding. Ward-Clustering nutzt den euklidischen Merkmalsraum. |
| ECAPA-TDNN + Average-Linkage | SpeechBrain lädt `speechbrain/spkrec-ecapa-voxceleb`. `encode_batch` liefert die Embeddings. Average-Linkage gruppiert sie mit Kosinusmetrik. |
| Paarweise ECAPA-Verifikation | `SpeakerRecognition.verify_files` liefert einen Ähnlichkeitsscore und eine Paarentscheidung. Die Notebooks bilden Gruppen über bestätigte Paarvergleiche und verteilen kleine Gruppen bei Bedarf auf die nach Ähnlichkeit passendsten Hauptgruppen. |
| Resemblyzer + Kosinus-Schwelle | Ab noch unzugeordneten Segmenten werden Gruppen über die Kosinusdistanz `< 0.3` gebildet. Die größten Gruppen werden beibehalten, weitere Segmente anhand der mittleren Distanz zu den Mitgliedern der Hauptgruppen zugeordnet. |

Die Zielzahl der Cluster stammt aus dem Versuchsaufbau. Im CLI wird sie explizit mit `--speakers` gesetzt. Die IDs sind Gruppenkennungen für die jeweilige Ausgabe. Die Zuordnung zu den Referenzsprechern erfolgt bei der Auswertung separat. Das ECAPA-Modell nutzt 80 Mel-Merkmale und erzeugt laut der archivierten Konfiguration 192-dimensionale Embeddings. [SpeechBrain-Modellkarte](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb)

Im früheren Ordner `One after each other way` wird ECAPA auf nummerierte partielle Fenster angewendet. Die gespeicherten Dateien vergleichen ein Fenster mit einem späteren Fenster im Abstand 15 oder 20 und führen sowohl die Modelldisposition als auch die Bedingung `score > 0.3` mit. Das ist eine eigene Probe zur Zuordnung von Fenstern vor den späteren Silero-Experimenten. [Sequentielle Probe](../notebooks/archive/ecapa-pairs-sequential-short.ipynb) · [Paarergebnisse](../results/ecapa/sequential/)

## Auswertung

Der Silhouette Score bewertet den Abstand eines Embeddings zu seiner Gruppe und zur nächstgelegenen anderen Gruppe. Die archivierten Aufrufe verwenden für den Score überwiegend die euklidische Standardmetrik auf der jeweils übergebenen Matrix. Modelle mit anderen Merkmalsräumen oder Eingaben haben entsprechend unterschiedliche Bewertungsgrundlagen.

Für die Dauervergleiche ist die Paarähnlichkeit `1 − abs(a − b) / max(a, b)`. Das Originalnotebook summiert in **M2** die Dauer je Sprecher-Kanal-Paar. **M3** fasst benachbarte Zeilen innerhalb desselben Paars zu Blöcken zusammen und sucht die jeweils nächste Blockdauer. Beide Verfahren mitteln über vorhandene Paarungen. M3 erlaubt die wiederholte Verwendung desselben Vorhersageblocks. Die reproduzierte Zuordnung in C2S3 und C3S4 koppelt die eindeutigen IDs beider Tabellen in ihrer Reihenfolge des ersten Auftretens. Weitere Varianten verwenden teils feste Mappings. [Rechenweg](../scripts/analyze_results.py)

Diese Kennzahlen quantifizieren die Ähnlichkeit der Dauern. Eine zeitgenaue Fehleranalyse würde ausgerichtete Referenzintervalle und eine definierte Sprecherzuordnung benötigen. In der vorliegenden Kopie gibt es dafür Dauerreferenzen, archivierte Segmentzeiten und Transkripte der Ausgangssitzungen. Die Zuordnung zwischen Ausgangssitzung und zufällig neu zusammengesetztem MAT-Signal ist für eine Diarization Error Rate offen.
