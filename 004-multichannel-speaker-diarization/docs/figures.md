# Abbildungen

Die ersten beiden Abbildungen werden aus den archivierten Segmenttabellen erzeugt. Die übrigen Abbildungen stammen aus Projektordnern und wurden mit eindeutigen Namen übernommen. Für einzelne ältere Bilder lässt sich der Aufnahmefall nur anhand ihres Originalpfads einordnen. [Dateiübersicht](source-map.csv)

| Abbildung | Quelle |
|---|---|
| [Segment-Zeitachsen](figures/segment-timelines.png) | `start_orig`, `end_orig` und `channel` der [Baseline](../results/baseline/cosine-distance-segments.csv) sowie Startzeit, Endzeit und Kanal aus der [C3S4-Tabelle](../results/silero/c3s4/voiceencoder-ward.csv) |
| [Silero-Segmentanzahl pro Kanal](figures/silero-segments-per-channel.png) | Exporte für [C2S3](../results/silero/c2s3/voiceencoder-ward.csv), [C3S4](../results/silero/c3s4/voiceencoder-ward.csv) und [C4S5](../results/silero/c4s5/ecapa-average.csv) |
| [Kanalsignale der ersten Variante](figures/original/baseline-channel-01.png) | Drei Kanäle aus den archivierten Plotdateien im ursprünglichen Projektstamm |
| [Spektrogramm](figures/original/stft-spectrogram.png) | `STFT.png` im Projektstamm und in `Bilder/` |
| [Aktive Frames](figures/original/ste-active-frames.png) und [stille Frames](figures/original/ste-silent-frames.png) | Archivierte Aktivitätsschätzung der frühen Verarbeitung |
| [Partielle VoiceEncoder-Embeddings](figures/original/voiceencoder-features.png) | Archivierter Projektplot `Embeddings_Features.png` |
| [Signal vor und nach VAD](figures/original/voiceencoder-vad-waveforms.png) | Historischer `VAD.png`-Plot aus dem VoiceEncoder-Arbeitsstand |
| [Weitere Originalplots](figures/original/) | Einzelkanäle, überlagerte Kanäle und Vorverarbeitungsdiagramme |

Mit Matplotlib lassen sich die beiden neuen Abbildungen aus dem Repository-Stamm wieder erzeugen.

```bash
python scripts/analyze_results.py --figures docs/figures
```

![Aktive Frames und Schwelle im frühen Versuch](figures/original/ste-active-frames.png)

![Mehrkanalsignal aus einem historischen Arbeitsstand](figures/original/early-channels-overlay.png)
