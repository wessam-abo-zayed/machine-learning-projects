# Run Sound Project on Windows

These steps use **Windows Command Prompt (CMD)** and **Python 3.11**. Keep this guide next to the repository's `README.md`.

## 1. Open the project folder

1. Extract `sound-project-github.zip`.
2. Open the inner `multichannel-speaker-diarization` folder that contains `README.md`, `requirements.txt`, and `src`.
3. Click the File Explorer address bar, type `cmd`, and press **Enter**.

Check that Python 3.11 is available.

```bat
py -3.11 --version
```

## 2. Check the included results

Run this command to calculate statistics from the CSV files included in the repository. You can start here with just Python 3.11 and the extracted ZIP.

```bat
py -3.11 scripts\analyze_results.py
```

| Saved experiment | Expected segment count |
|---|---:|
| First experiment | 29 |
| Silero C2S3 | 41 |
| Silero C3S4 | 65 |
| Silero C4S5 | 115 |

## 3. Install the packages for a new run

Create the virtual environment and install the project requirements once. The second command activates the environment. Run it again whenever you open a new CMD window in this project folder.

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

After installation, check that the command-line entry point loads.

```bat
python src\diarize.py --help
```

## 4. Set the location of your original recordings

The original MATLAB recordings are in your local project. Set `SOUND_PROJECT_SOURCE` to that folder. The example uses the folder from the original Windows setup. Adjust the first line if you moved the files.

```bat
set "SOUND_PROJECT_SOURCE=%USERPROFILE%\Documents\ChatGPT\Sound Project\Sounds Project"
if not exist "data\mat" mkdir "data\mat"
```

## 5. Run the C3S4 recording

Copy the original recording into the repository.

```bat
copy "%SOUND_PROJECT_SOURCE%\Silero Segmentation with time 28-9-2024 (Source)\6-10-2024\C3S4\orgC3S4.mat" "data\mat\orgC3S4.mat"
```

Run **Silero VAD followed by VoiceEncoder and Ward clustering**. C3S4 has three channels and four speakers, so this run uses four speaker clusters.

```bat
python src\diarize.py data\mat\orgC3S4.mat --method voiceencoder --speakers 4 --output outputs\c3s4-voiceencoder
```

The other two modes use the same recording. The first detects speech intervals. The second uses ECAPA-TDNN for speaker embeddings and downloads its model on first use.

```bat
python src\diarize.py data\mat\orgC3S4.mat --method vad --output outputs\c3s4-vad
python src\diarize.py data\mat\orgC3S4.mat --method ecapa --speakers 4 --output outputs\c3s4-ecapa
```

Open the output directory from the command you ran.

| Output | Contents |
|---|---|
| `segments.csv` | Segment number, channel, start and end times in seconds. Clustering runs add the speaker cluster. |
| `segments\` | One WAV clip per detected speech segment. |
| `silhouette-score.txt` | Clustering score when there are more segments than speaker clusters. |

Use a fresh output directory for each run. For example, change the next VoiceEncoder run to `--output outputs\c3s4-voiceencoder-02`.

## 6. Run the first experiment in JupyterLab

In the activated CMD window, copy `multichannel34.mat` and start JupyterLab.

```bat
copy "%SOUND_PROJECT_SOURCE%\multichannel34.mat" "data\mat\multichannel34.mat"
python -m jupyterlab
```

1. Open `notebooks/baseline-cosine-distance.ipynb` in JupyterLab and run its setup cell.
2. Run the import, configuration, MATLAB loading, and activity-detection cells. When you reach the STFT plot that loads a WAV, leave it until after the WAV export.
3. Continue through the export cell that calls `sf.write(data_sound_file_name, wav_data, sample_rate)`. The STFT plot can now read the WAV.
4. Continue with the VoiceEncoder, Ward clustering, and CSV export cells. The later cells use that export for the Cosine Distance experiments.

Find the notebook's generated files under `outputs/notebooks/baseline-cosine-distance/`. See the repository's notebook guide for other experiments. [Notebook guide](notebooks/README.md)
