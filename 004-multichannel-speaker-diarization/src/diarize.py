"""Reproduce the channel-wise Silero and agglomerative notebook workflows."""

import argparse
import csv
import io
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.io import loadmat


MODEL_ID = "speechbrain/spkrec-ecapa-voxceleb"
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("Segment Number", "Channel", "Start Time", "End Time")


def read_recording(path):
    variables = loadmat(path, variable_names=("multichannel_signal", "fs"))
    if "multichannel_signal" not in variables or "fs" not in variables:
        raise ValueError("The MAT file must contain 'multichannel_signal' and 'fs'.")

    recording = np.asarray(variables["multichannel_signal"])
    if recording.ndim != 2 or not recording.size or not np.isrealobj(recording):
        raise ValueError("'multichannel_signal' must contain finite channels by samples.")
    recording = recording.astype(np.float64, copy=False)
    if not np.isfinite(recording).all():
        raise ValueError("'multichannel_signal' must contain finite channels by samples.")

    rate = np.asarray(variables["fs"]).squeeze()
    if rate.ndim != 0 or rate.item() not in (8000, 16000):
        raise ValueError("'fs' must be 8000 or 16000 Hz for Silero VAD.")
    return recording, int(rate)


def find_segments(recording, sample_rate, max_speech_duration):
    from silero_vad import get_speech_timestamps, load_silero_vad

    model = load_silero_vad()
    segments = []
    for channel, samples in enumerate(recording, start=1):
        timestamps = get_speech_timestamps(
            samples,
            model,
            sampling_rate=sample_rate,
            min_speech_duration_ms=100,
            max_speech_duration_s=max_speech_duration,
            min_silence_duration_ms=200,
        )
        segments.extend((channel, item["start"], item["end"]) for item in timestamps)
    return sorted(segments, key=lambda segment: (segment[1], segment[0]))


def assign_clusters(method, count, snippets, model_directory):
    from sklearn.cluster import AgglomerativeClustering
    from sklearn.metrics import silhouette_score

    if len(snippets) < count:
        raise ValueError(f"{count} clusters require at least {count} detected segments.")
    if method == "voiceencoder":
        from resemblyzer import VoiceEncoder

        model = VoiceEncoder("cpu")
        embeddings = np.stack([model.embed_utterance(wave) for wave in snippets])
        options = {"metric": "euclidean", "linkage": "ward"}
    else:
        import torch
        from speechbrain.inference.speaker import SpeakerRecognition

        model = SpeakerRecognition.from_hparams(
            source=MODEL_ID, savedir=str(model_directory)
        )
        with torch.inference_mode():
            embeddings = np.stack([
                model.encode_batch(torch.from_numpy(wave).unsqueeze(0))
                .cpu().numpy().reshape(-1)
                for wave in snippets
            ])
        options = {"metric": "cosine", "linkage": "average"}

    labels = AgglomerativeClustering(n_clusters=count, **options).fit_predict(embeddings)
    score = None
    if 1 < count < len(labels):
        score = float(silhouette_score(embeddings, labels))
    return labels + 1, score


def run(args):
    import soundfile as sf

    output = args.output.resolve()
    if output.exists():
        raise FileExistsError(f"Choose a new output directory: {output}")

    recording, rate = read_recording(args.input)
    if rate != 16000 and args.method != "vad":
        raise ValueError("The speaker-embedding workflows use a 16000 Hz recording.")

    # The original notebooks pass the MATLAB samples through a PCM-16 WAV.
    with io.BytesIO() as intermediate_wav:
        sf.write(intermediate_wav, recording.T, rate, format="WAV", subtype="PCM_16")
        intermediate_wav.seek(0)
        samples, _ = sf.read(intermediate_wav, dtype="float32", always_2d=True)
    samples = samples.T
    segments = find_segments(samples, rate, args.max_speech_duration)
    snippets = [samples[channel - 1, start:end] for channel, start, end in segments]

    labels = None
    score = None
    if args.method != "vad":
        labels, score = assign_clusters(args.method, args.speakers, snippets, args.model_directory)

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".sound-project-", dir=output.parent) as temp:
        staging = Path(temp) / "run"
        audio_dir = staging / "segments"
        audio_dir.mkdir(parents=True)
        fields = (*FIELDS, "Speaker") if labels is not None else FIELDS
        with (staging / "segments.csv").open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(fields)
            for index, (channel, start, end) in enumerate(segments, 1):
                start_time, end_time = start / rate, end / rate
                row = [index, channel, start_time, end_time]
                if labels is not None:
                    row.append(int(labels[index - 1]))
                writer.writerow(row)
                name = f"segment_{index:03d}_Channel_{channel}_StartTime_{start_time}_EndTime_{end_time}.wav"
                sf.write(audio_dir / name, samples[channel - 1, start:end], rate, subtype="PCM_16")
        if score is not None:
            (staging / "silhouette-score.txt").write_text(f"{score}\n", encoding="utf-8")
        staging.rename(output)

    print(f"{len(segments)} segments: {output / 'segments.csv'}")
    if score is not None:
        print(f"Silhouette Score: {score:.8f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="MAT file with multichannel_signal and fs")
    parser.add_argument("--output", type=Path, required=True, help="new directory for this run")
    parser.add_argument("--method", choices=("vad", "voiceencoder", "ecapa"), default="vad")
    parser.add_argument("--speakers", type=int, help="known speaker count for clustering")
    parser.add_argument("--max-speech-duration", type=float, default=6.0, metavar="SECONDS")
    parser.add_argument("--model-directory", type=Path, default=ROOT / "models" / "ecapa")
    args = parser.parse_args()
    if args.method != "vad" and (args.speakers is None or args.speakers < 2):
        parser.error("--speakers must be at least 2 for voiceencoder and ecapa")
    if not math.isfinite(args.max_speech_duration) or args.max_speech_duration <= 0:
        parser.error("--max-speech-duration must be finite and positive")
    try:
        run(args)
    except (OSError, ValueError, ImportError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
