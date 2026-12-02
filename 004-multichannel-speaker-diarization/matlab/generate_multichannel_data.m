function generate_multichannel_data(session_directory, output_file, num_channel, num_speaker)
% Build a local multi-channel signal from a LibriCSS clean session.
% The speaker selection, segment order and channel assignment are random.

if nargin < 3
    num_channel = 3;
end
if nargin < 4
    num_speaker = 4;
end

transkript_info = readtable( ...
    fullfile(session_directory, 'transcription', 'meeting_info.txt'), ...
    'FileType', 'text', 'Delimiter', sprintf('\t'));
[audio_data, fs] = audioread(fullfile(session_directory, 'clean', 'each_spk.wav'));
speakers = unique(transkript_info.speaker);
if num_speaker > numel(speakers)
    error('Requested more speakers than are present in the selected session.');
end

selected = speakers(randperm(numel(speakers), num_speaker));
reference_utterances = cell(num_speaker, 1);
remaining = cell(num_speaker, 1);
for k = 1:num_speaker
    rows = transkript_info(transkript_info.speaker == selected(k), :);
    idx = randi(height(rows));
    reference_utterances{k} = clean_utterance(audio_data, rows(idx, :), fs);
    rows(idx, :) = [];
    remaining{k} = rows;
end

infos_combined = vertcat(remaining{:});
infos_combined = infos_combined(randperm(height(infos_combined)), :);
channel_idxs = randi(num_channel, height(infos_combined), 1);
chunks = cell(height(infos_combined), 1);
for k = 1:height(infos_combined)
    segment = clean_utterance(audio_data, infos_combined(k, :), fs);
    chunk = zeros(num_channel, numel(segment));
    chunk(channel_idxs(k), :) = segment.';
    chunks{k} = chunk;
end
multichannel_signal = horzcat(chunks{:});
save(output_file, 'multichannel_signal', 'fs', 'infos_combined', ...
    'channel_idxs', 'reference_utterances', '-v7');
end

function wave = clean_utterance(audio_data, row, fs)
first = round(row.start_time * fs) + 1;
last = round(row.end_time * fs);
segment = audio_data(first:last, :);
active = any(segment ~= 0, 1);
if nnz(active) ~= 1
    error('Expected exactly one active source channel in the reference interval.');
end
wave = segment(:, active);
end
