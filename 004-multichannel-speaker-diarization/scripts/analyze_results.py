"""Recalculate the archived segment statistics and duration comparisons."""

import argparse
import csv
from collections import defaultdict
from itertools import groupby
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
SILERO = ROOT / "results" / "silero"
VOICE = "voiceencoder-ward"
ECAPA = "ecapa-average"
PAIRWISE = "ecapa-verification"
COSINE = "cosine-threshold"


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def duration_scores(reference, detected):
    """Match archive labels by first occurrence, as in the original notebooks."""
    truth = [(row["Speaker"], row["Channel"], float(row["Duration"])) for row in reference]
    truth_labels = dict.fromkeys(speaker for speaker, _, _ in truth)
    test_labels = dict.fromkeys(row["Speaker"] for row in detected)
    mapping = dict(zip(test_labels, truth_labels, strict=True))
    predicted = [
        (mapping[row["Speaker"]], row["Channel"], float(row["End Time"]) - float(row["Start Time"]))
        for row in detected
    ]

    def totals(rows):
        sums = defaultdict(float)
        for speaker, channel, duration in rows:
            sums[speaker, channel] += duration
        return sums

    def groups(rows):
        durations = defaultdict(list)
        for key, block in groupby(rows, key=lambda row: row[:2]):
            durations[key].append(sum(row[2] for row in block))
        return durations

    def similarity(a, b):
        return 1 - abs(a - b) / max(a, b)

    a, b = totals(truth), totals(predicted)
    keys = a.keys() & b.keys()
    total_score = mean(similarity(a[key], b[key]) for key in sorted(keys))
    a, b = groups(truth), groups(predicted)
    nearest_score = mean(
        similarity(duration, min(b[key], key=lambda value: abs(duration - value)))
        for key in sorted(keys)
        for duration in a[key]
    )
    return total_score * 100, nearest_score * 100, len(keys), len(a.keys() | b.keys())


def channel_statistics(rows):
    by_channel = defaultdict(list)
    for row in rows:
        by_channel[int(row["Channel"])].append(float(row["End Time"]) - float(row["Start Time"]))
    return [
        (channel, len(durations), sum(durations), mean(durations))
        for channel, durations in sorted(by_channel.items())
    ]


def draw_figures(baseline, cases, destination):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    destination.mkdir(parents=True, exist_ok=True)
    matplotlib.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#a7bdcd",
        "text.color": "#123349",
        "axes.labelcolor": "#123349",
        "xtick.color": "#305066",
        "ytick.color": "#305066",
        "figure.facecolor": "white",
    })
    fig, axes = plt.subplots(2, 1, figsize=(10.5, 5.4), sharex=True)
    for ax, rows, fields, title, fill in [
        (axes[0], baseline, ("channel", "start_orig", "end_orig"), "Erste Variante · 29 Segmente insgesamt", "#a85c09"),
        (axes[1], cases["C3S4"], ("Channel", "Start Time", "End Time"), "Silero VAD · 65 Segmente insgesamt", "#167d9a"),
    ]:
        channel, start, end = fields
        for row in rows:
            time = float(row[start])
            if time < 60 and float(row[end]) > 0:
                ax.broken_barh([(time, float(row[end]) - time)], (int(row[channel]) - .31, .62), facecolors=fill)
        ax.set_yticks([1, 2, 3], labels=["Kanal 1", "Kanal 2", "Kanal 3"])
        ax.set_ylim(.4, 3.6)
        ax.invert_yaxis()
        ax.set_xlim(0, 60)
        ax.xaxis.set_major_locator(MultipleLocator(10))
        ax.grid(axis="x", color="#dbe5ed")
        ax.set_axisbelow(True)
        ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=8)
    axes[1].set_xlabel("Zeit im jeweiligen Signal (s)")
    fig.text(.10, .94, "Segmentgrenzen in zwei archivierten Läufen", fontsize=18, fontweight="bold")
    fig.text(.10, .883, "Je drei Kanäle und vier Sprecher · die Ausgaben stammen aus verschiedenen Aufnahmen.", fontsize=10)
    fig.subplots_adjust(left=.10, right=.97, top=.80, bottom=.12, hspace=.45)
    fig.savefig(destination / "segment-timelines.png", dpi=170)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.8, 4.65))
    positions = [0, 1, 2, 3]
    palette = ["#187b9a", "#3560a5", "#6d5892"]
    for index, (case, rows) in enumerate(cases.items()):
        statistics = channel_statistics(rows)
        shift = (index - 1) * .24
        bars = ax.bar(
            [positions[channel - 1] + shift for channel, *_ in statistics],
            [count for _, count, *_ in statistics],
            width=.22,
            label=case,
            color=palette[index],
        )
        ax.bar_label(bars, padding=4, color="#123349", fontsize=10)
    ax.set_xticks(positions, [f"Kanal {index + 1}" for index in positions])
    ax.set_ylim(0, 44)
    ax.set_ylabel("Erkannte Segmente")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e2ebf1")
    ax.legend(loc="upper left", frameon=False, ncol=3, bbox_to_anchor=(-.015, 1.09))
    fig.text(.11, .937, "Silero-Segmente pro Kanal", fontsize=18, fontweight="bold")
    fig.text(.11, .877, "Aus den archivierten Segmenttabellen der drei verfügbaren Fälle berechnet.", fontsize=10)
    fig.subplots_adjust(left=.11, right=.98, bottom=.125, top=.76)
    fig.savefig(destination / "silero-segments-per-channel.png", dpi=170)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures", type=Path, help="directory for the two regenerated PNG figures")
    args = parser.parse_args()

    baseline = read_csv(ROOT / "results" / "baseline" / "cosine-distance-segments.csv")
    durations = [float(row["end_orig"]) - float(row["start_orig"]) for row in baseline]
    print(f"Baseline: {len(baseline)} segments, {sum(d <= 0 for d in durations)} nonpositive durations")
    files = {"C2S3": VOICE, "C3S4": VOICE, "C4S5": ECAPA}
    cases = {}
    for case, method in files.items():
        folder = SILERO / case.lower()
        rows = read_csv(folder / f"{method}.csv")
        cases[case] = rows
        print(f"\n{case}: {len(rows)} segments")
        for channel, count, total, average in channel_statistics(rows):
            print(f"  channel {channel}: {count}, total {total:.3f} s, mean {average:.3f} s")
        if case in ("C2S3", "C3S4"):
            reference = read_csv(folder / "reference-durations.csv")
            for clustering in (VOICE, ECAPA, PAIRWISE, COSINE):
                result_file = folder / f"{clustering}.csv"
                if case == "C2S3" and clustering in (ECAPA, COSINE):
                    result_file = folder / f"{VOICE}.csv"
                a, b, pairs, total_pairs = duration_scores(reference, read_csv(result_file))
                print(f"  {clustering}: {a:.2f}%, {b:.2f}%  ({pairs}/{total_pairs} speaker/channel pairs)")
    if args.figures is not None:
        draw_figures(baseline, cases, args.figures)


if __name__ == "__main__":
    main()
