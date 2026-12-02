# Ergebnisse

## Erste Variante

Die Baseline verwendet `multichannel34.mat`. Das Originalnotebook zeigt ein Signal mit **3.390.912 Samples je Kanal** und drei Kanälen. Die Projektnotiz beschreibt vier Sprecher. Der VoiceEncoder erzeugte **2.223 partielle Embeddings mit je 256 Werten**. Ihre Ward-Gruppierung ergab **0,24258424** als Silhouette Score. Der Vergleich der daraus erzeugten Zeitintervalle und die Hörkontrolle führten zur Erprobung eines eigenen Schritts für die Sprachaktivität. [Notebook](../notebooks/baseline-cosine-distance.ipynb) · [Originalausgaben nach Zelle](../results/notebook-evidence.csv)

| Befund | Quelle und Einordnung |
|---|---|
| 29 Segmente | Gespeicherte `embiding_entrance.csv` mit 29 Zeilen. [CSV](../results/baseline/cosine-distance-segments.csv) |
| Score 0,24258424 | Originalzellen 43 und 47 im Notebook. Ward-Clustering und Bewertung auf den partiellen Embeddings. |
| Score 0,3758156800792052 | Originalzellen 66 bis 71 im selben Notebook. Die Zeilen der Kosinusdistanzmatrix werden bei Average-Linkage als Merkmalsvektoren behandelt. Das ist ein weiterer Versuch auf bereits abgeleiteten Segmenten. |
| Null-Dauern und überlagerte Stimmen | Qualitative Beobachtungen aus `Files to review/Results.docx`, Abschnitt zur ersten Segmentierung. Alle 29 Dauern der gespeicherten CSV sind positiv. Die kleinste Dauer auf der rekonstruierten Originalzeitachse beträgt 2,42 s. |
| Beispiel einer gleichen Start- und Endanzeige | Im separaten Export `result1.xlsx` steht für Kanal 1 und Cluster 3 jeweils `00:25`. Die Zeitfelder sind dort auf ganze Sekunden formatiert. [Tabellenexport](../results/archive/result1.csv) |

Die Berechnung der Segmentgrenzen über die Mittelpunkte des ersten und letzten Fensters kann bei einer Folge aus genau einem Fenster gleiche Start- und Endwerte liefern. Die Rückrechnung über STFT-Frames und die spätere Verwendung von Minuten- und Sekundenfeldern können Zeitfehler verstärken. Die 29-Zeilen-CSV und die früher dokumentierte Hörbeobachtung bleiben eigenständige Belege.

## Segmentierung mit Silero VAD

| Fall | Referenzzeilen | Erkannt | Pro Kanal in Reihenfolge | Ø Dauer laut archivierter CSV |
|---|---:|---:|---|---:|
| C2S3 | 25 | 41 | 22, 19 | 3,534 s |
| C3S4 | 39 | 65 | 18, 22, 25 | 3,598 s |
| C4S5 | 58 | 115 | 29, 28, 37, 21 | 3,260 s |
| C6S7 | 77 | 147 | 15, 35, 25, 27, 33, 12 | 7,15 s laut Bericht |

Die ersten drei Zeilen stammen aus den Segment- und Dauerdateien unter [`results/silero/`](../results/silero/). Alle drei überprüften Segmenttabellen sind nach Startzeit sortiert und enthalten positive Dauern. Die ersten drei Referenzzahlen sind die Zeilenzahlen der zugehörigen MATLAB-Referenzexporte. Für C6S7 stehen die Werte in der Bachelorarbeit *Sprechererkennung in mehrkanaligen Audiosignalen* von Hala Haj Hasan, Abschnitt 4.1. Die Anzahl für Kanal 6 steht im Fließtext des Berichts.

![Erkannte Silero-Segmente pro Kanal](figures/silero-segments-per-channel.png)

Die C3S4-Ausgabe `orgC3S4.mat` zeigt **3.932.677 Samples pro Kanal** im gespeicherten Notebook. Die Baseline und C3S4 weisen damit unterschiedliche Eingaben auf. Die [Zeitachsen](figures/segment-timelines.png) illustrieren die tatsächlich gespeicherten Ergebnisse. Eine über beide Varianten vergleichbare Fehlerquote lässt sich daraus nicht ableiten.

Der frühere Bericht beschreibt deutlicher unterscheidbare Silero-Segmente. Der Abschlussbericht dokumentiert zugleich verbleibende Überlappungen und Unterschiede gegenüber den Referenzgrenzen. Für C4S5 weist die archivierte CSV eine mittlere Dauer von **3,260 s** aus. Abschnitt 4.1 der Bachelorarbeit nennt **3,62 s**. Der niedrigere Archivwert bleibt hier mit seiner konkreten Quelldatei ausgewiesen.

In Tabelle 4.3 des Abschlussberichts sind zusätzliche Läufe mit anderen maximalen Segmentdauern dokumentiert. Die zugehörigen Ausgabedateien ließen sich in der bereitgestellten Kopie nicht eindeutig zuweisen.

| Fall | Maximaldauer im Bericht | Erkannte Segmente | Im Bericht als überlappend markierte Segmente vor / nach der Änderung |
|---|---:|---:|---:|
| C2S3 | 6,14 s | 41 | 6 / 6 |
| C3S4 | 6,30 s | 64 | 7 / 8 |
| C4S5 | 6,94 s | 111 | 12 / 9 |
| C6S7 | 6,61 s | 143 | 10 / 7 |

## Sprecherzuordnung nach Silero

**M2** berechnet die Ähnlichkeit der aufsummierten Dauer je Sprecher-Kanal-Paar. **M3** bewertet die Dauer des nächstliegenden zusammenhängenden Blocks pro Sprecher und Kanal. Die Kennzahlen entsprechen der historischen Auswertung. Codepfade und Grenzen beschreibt [Methoden](methods.md#auswertung).

| Fall | Zuordnungsverfahren | Silhouette | M2 | M3 |
|---|---|---:|---:|---:|
| C2S3 | VoiceEncoder + Ward | 0,29147226 | 90,13 % | 86,37 % |
| C2S3 | ECAPA + Average-Linkage | 0,26005504 | 90,13 % | 86,37 % |
| C2S3 | ECAPA-Verifikation | 0,23739552 | 91,86 % | 85,81 % |
| C2S3 | VoiceEncoder + Kosinus-Schwelle | 0,26005504 | 90,13 % | 86,37 % |
| C3S4 | VoiceEncoder + Ward | 0,3025161 | 87,91 % | 85,36 % |
| C3S4 | ECAPA + Average-Linkage | 0,28155425 | 87,18 % | 83,87 % |
| C3S4 | ECAPA-Verifikation | 0,23919332 | 80,20 % | 84,97 % |
| C3S4 | VoiceEncoder + Kosinus-Schwelle | 0,2715655 | 85,33 % | 83,99 % |
| C4S5 | VoiceEncoder + Ward | 0,28448722 | 83,42 % | 87,37 % |
| C4S5 | ECAPA + Average-Linkage | 0,26805383 | 55,21 % | 66,75 % |
| C4S5 | VoiceEncoder + Kosinus-Schwelle | 0,2861629 | 52,89 % | 76,43 % |
| C6S7 | VoiceEncoder + Ward | 0,27272838 | 89,71 % | 90,18 % |
| C6S7 | VoiceEncoder + Kosinus-Schwelle | 0,25128797 | 85,48 % | 87,80 % |

Die Werte für C2S3 stehen im [Notebook zur 28.09.-Variante](../notebooks/silero-c2s3.ipynb) und in Tabelle 4.17 der Bachelorarbeit. Beim C3S4-Notebook vom 06.10. sind alle acht Dauerwerte sowie die Silhouette-Scores der agglomerativen Verfahren gespeichert. Die Silhouette-Werte **0,23919332** und **0,2715655** entstammen Tabelle 4.18 der Bachelorarbeit. Die C4S5-Werte stammen aus den Notebooks [20.10.](../notebooks/archive/silero-c4s5-oct20.ipynb) und [24.10.](../notebooks/silero-c4s5-oct24.ipynb). Tabelle 4.19 rundet bzw. dokumentiert `0.28448725` und `0.28616294`. Die C6S7-Zeilen stammen aus Tabelle 4.20. [Kennzahlen mit Originalzellen](../results/notebook-evidence.csv) · [Ergebnistabelle als CSV](../results/reported-metrics.csv)

Für alle acht C2S3- und C3S4-Zeilen reproduziert [`analyze_results.py`](../scripts/analyze_results.py) beide Dauermetriken zur angezeigten Rundung aus den enthaltenen CSV-Dateien. Die Silhouette-Scores sind historische Werte. Ihre Neuberechnung benötigt die Embeddings des jeweiligen Modelllaufs.

- Die drei C2S3-Exporte für VoiceEncoder mit Ward, ECAPA mit Average-Linkage und die Kosinus-Schwelle sind bytegleich. Sie verweisen auf [eine gemeinsame archivierte Ergebnistabelle](../results/silero/c2s3/voiceencoder-ward.csv). Die Gleichheit der Exporte ist ein Befund zu diesen Dateien. Die Notebooks dokumentieren unterschiedliche Verfahren.
- Die vier C3S4-Exporte haben dieselben 65 Zeitintervalle und unterschiedliche Sprecherlabels. Die ECAPA-Verifikation überführte in der dokumentierten Ausgabe [zunächst sieben Gruppen in vier Gruppen](../notebooks/silero-c3s4.ipynb). Die Bezeichnungen sind `cluster1`, `cluster2`, `cluster3` und `cluster5`.
- Für C4S5 befindet sich die [ECAPA-Average-Segmenttabelle](../results/silero/c4s5/ecapa-average.csv) im Archiv. Die übrigen Werte stammen aus den dokumentierten Läufen. Das frühere [Dauerreferenz-CSV](../results/silero/c4s5/reference-durations-earlier.csv) enthält an einer Stelle die Kennung `4922`, die [zweite Fassung](../results/silero/c4s5/reference-durations.csv) an derselben Stelle `4992`. Der Versuchsbericht nennt Speicherbedarf als Einschränkung der C4S5-Auswertung mit paarweiser ECAPA-Verifikation.
- Für C6S7 steht als benannter Ordnerbeleg eine [unvollständige Texttabelle](../results/archive/silero-segmentation-with-time-28-9-2024/c6s7/c4s5.csv) mit dem Originalnamen `C6S7/C4S5.xlsx) zur Verfügung. Demgegenüber speichert das [C5S6-Testnotebook](../notebooks/archive/silero-c5s6-probe.ipynb) fünf Kanäle und 112 Segmente in einem separaten Versuch.

## Weitere archivierte Versuche

| Versuchsstand | Beleg |
|---|---|
| Acht-Cluster-Prototyp mit VoiceEncoder | Silhouette 0,1833366. [Notebook](../notebooks/archive/voiceencoder-eight-clusters.ipynb) · [91-Zeilen-Zeitexport](../results/archive/new-res.csv) |
| Kosinusdistanz mit Complete-Linkage und vorberechneter Matrix | [Variante 1](../notebooks/archive/cosine-complete-v1.ipynb) · [Variante 2](../notebooks/archive/cosine-complete-v2.ipynb) |
| Frühere dreikanalige Versuche vom 11. und 13.09. | Scores 0,24899192 und 0,39318734342559286, jeweils in den [Notebook-Ausgaben](../results/notebook-evidence.csv) dokumentiert. |
| Frühe ECAPA-Vergleiche auf partiellen Sprachfenstern | Gespeicherte paarweise Scores unter [`results/ecapa/archive/`](../results/ecapa/archive/). Die Notebook-Varianten enthalten unter anderem den Score 0,3129110968546421 für eine Ward-Gruppierung auf partiellen VoiceEncoder-Embeddings. |
| ECAPA-Vergleich mit Sequenzabstand | Gespeicherte Tabellen mit 3.538 Paaren für Abstand 15 und 3.533 Paaren für Abstand 20. [Abstand 15](../results/ecapa/sequential/output-file-final-15.csv) · [Abstand 20](../results/ecapa/sequential/output-file-final-20.csv) |
| Frühe und zwischengespeicherte Silero-Varianten | Unter anderem 0,2980385 für C3S4 und 0,29126918 für einen C2S3-Arbeitsstand. [Versuchsnotebooks](../notebooks/README.md) · [Quellzellen](../results/notebook-evidence.csv) |

Die Zuordnung aller Originalpfade zu den veröffentlichten Dateien ist in der [Dateiübersicht](source-map.csv) verzeichnet. Zum Datenstand gehören auch gemischte Notebook-Ausgaben aus mehreren Zellläufen. So zeigt einer der C2S3-Arbeitsstände sowohl eine 41-Segmente-Ausgabe als auch spätere 65-Zeilen-Ausgaben. Die Ergebnistabelle oben verwendet je Fall die zur Eingangskonfiguration passenden Exporte.
