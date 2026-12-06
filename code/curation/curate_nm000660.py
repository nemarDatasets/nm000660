"""Curation pass for nm000660 (2026-12-06): sidecar and events fixes, written from the recordings' own headers and markers.
Usage: python curate.py <dataset root>. Re-running is safe (it rewrites the same files from the recordings)."""
import csv, glob, json, os, re, sys
import h5py
import numpy as np

ROOT = sys.argv[1]
SF = 500.0
UNMOUNTED = ['FT9', 'T7', 'TP9', 'TP10', 'T8', 'FT10']
NA = 'n/a'

TASK_DESC = ("Simulated cruise flight in the high-fidelity A320 cockpit simulator AVES (DLR Braunschweig); the pilot sat in the "
             "right seat (First Officer). The flight simulation lasted about 60 minutes and consisted of 8 task blocks of about "
             "5 minutes. In each block two parallel cognitive tasks were performed: an adapted n-back task and a monitoring task. "
             "In the adapted n-back task the pilot set the aircraft heading according to auditory heading commands and the n-back "
             "level (0-back to 3-back; 13 heading commands per block, inter-stimulus interval mean 22 s, SD 3 s); the n-back level "
             "stayed constant within a block and levels were presented pseudo-randomized (each level twice, the same level never in "
             "two consecutive blocks). In the monitoring task the pilot monitored and maintained the altitude of the aircraft "
             "(initially 20,000 ft) and corrected deviations larger than 40 ft that the experimenter triggered. "
             "Description taken from the associated paper (doi:10.3389/fphys.2026.1893570, section 2.2).")


def write_json(path, obj):
    with open(path, 'w', encoding='utf8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write('\n')


def parse_vmrk(path):
    rows = []
    for line in open(path, encoding='utf8'):
        m = re.match(r'Mk(\d+)=([^,]*),([^,]*),(\d+),(\d+),(\d+)', line.strip())
        if m:
            rows.append((int(m.group(1)), m.group(2), m.group(3), int(m.group(4)), int(m.group(5))))
    return rows


def eeg_events(sub_dir, sub):
    vmrk = f'{sub_dir}/eeg/{sub}_task-nback_eeg.vmrk'
    rows = parse_vmrk(vmrk)
    out = []
    for n, typ, desc, pos, size in rows:
        if typ == 'New Segment' and desc == '':
            continue  # the recording's opening segment marker at sample 1
        tt = f'{typ}/{desc}' if desc else typ
        m = re.fullmatch(r'[SR]\s*(\d+)', desc) if typ in ('Stimulus', 'Response') else None
        out.append(((pos - 1) / SF, size / SF, tt, int(m.group(1)) if m else NA, pos - 1))
    path = f'{sub_dir}/eeg/{sub}_task-nback_events.tsv'
    with open(path, 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['onset', 'duration', 'trial_type', 'value', 'sample'])
        for on, du, tt, va, sa in out:
            w.writerow([f'{on:.3f}', f'{du:.3f}', tt, va, sa])
    levels = {}
    for _, _, tt, _, _ in out:
        if tt.startswith('Stimulus/'):
            levels[tt] = f'Stimulus marker "{tt.split("/",1)[1]}" as recorded by BrainVision Recorder; the meaning of this code is not documented upstream'
        elif tt.startswith('Response/'):
            levels[tt] = f'Response marker "{tt.split("/",1)[1]}" as recorded by BrainVision Recorder; the meaning of this code is not documented upstream'
        elif tt.startswith('Comment/'):
            levels[tt] = f'Comment marker with the text "{tt.split("/",1)[1]}" as recorded by BrainVision Recorder; not documented upstream'
        elif tt.startswith('New Segment/'):
            levels[tt] = f'BrainVision "New Segment" marker with the description "{tt.split("/",1)[1]}" as recorded; not documented upstream'
        else:
            levels[tt] = 'not documented upstream'
    ev = {
        'onset': {'Description': 'Onset of the marker, (BrainVision position - 1) / sampling frequency, counted from the first data point of the .eeg file', 'Units': 's'},
        'duration': {'Description': 'Marker size in data points divided by the sampling frequency (all markers have size 1)', 'Units': 's'},
        'trial_type': {'Description': 'BrainVision marker type and description as recorded in the .vmrk file, joined by "/" (marker types: Stimulus, Response, Comment, New Segment)', 'Levels': dict(sorted(levels.items()))},
        'value': {'Description': 'Integer after the letter S or R in the description of Stimulus and Response markers, as recorded; n/a for other markers'},
        'sample': {'Description': 'Zero-based index of the marker data point in the .eeg file (BrainVision position minus 1)'},
    }
    write_json(f'{sub_dir}/eeg/{sub}_task-nback_events.json', ev)
    return len(out)


def eeg_sidecars(sub_dir, sub):
    names = []
    for line in open(f'{sub_dir}/eeg/{sub}_task-nback_eeg.vhdr', encoding='utf8'):
        m = re.match(r'Ch(\d+)=([^,]*),([^,]*),([^,]*),(.*)', line.strip())
        if m:
            names.append((m.group(2), m.group(4), m.group(5)))
    assert len(names) == 35, len(names)
    out = []
    for name, res, unit in names:
        if name in ('x_dir', 'y_dir', 'z_dir'):
            ax = name[0]
            out.append([name, 'MISC', NA, NA, NA,
                        f'LiveAmp built-in accelerometer, {ax} axis (unit in the BrainVision header: mg, 0.001 g)', SF, 'good', NA])
        else:
            assert unit == 'µV', unit
            if name in UNMOUNTED:
                st = 'bad'
                sd = ('Electrode not mounted: the paper states that six electrodes around the ears were left out to account for the '
                      'eye-tracking glasses (26 of the 32 channels were used). The paper does not name them; these six channels were '
                      'identified from the data, because in all 14 recordings their first differences are nearly identical to one another '
                      '(median correlation over eight 20-s windows 0.78 to 1.00 per recording, against 0.03 to 0.23 among the 26 other channels).')
            else:
                st, sd = 'good', NA
            out.append([name, 'EEG', 'µV', NA, NA, 'ElectroEncephaloGram', SF, st, sd])
    with open(f'{sub_dir}/eeg/{sub}_task-nback_channels.tsv', 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['name', 'type', 'units', 'low_cutoff', 'high_cutoff', 'description', 'sampling_frequency', 'status', 'status_description'])
        w.writerows(out)
    jp = f'{sub_dir}/eeg/{sub}_task-nback_eeg.json'
    j = json.load(open(jp, encoding='utf8'))
    j = {
        'TaskName': 'nback',
        'TaskDescription': TASK_DESC,
        'Manufacturer': 'Brain Products',
        'ManufacturersModelName': 'LiveAmp-32',
        'SoftwareVersions': 'BrainVision Recorder 1.25',
        'PowerLineFrequency': 50,
        'SamplingFrequency': SF,
        'SoftwareFilters': 'n/a',
        'HardwareFilters': 'n/a',
        'RecordingDuration': j['RecordingDuration'],
        'RecordingType': 'continuous',
        'EEGReference': 'FCz',
        'EEGGround': 'n/a',
        'EEGPlacementScheme': '10-20 system',
        'EEGChannelCount': 32,
        'EOGChannelCount': 0,
        'ECGChannelCount': 0,
        'EMGChannelCount': 0,
        'MiscChannelCount': 3,
        'TriggerChannelCount': 0,
    }
    write_json(jp, j)


def nirs_sidecars(sub_dir, sub):
    snirf = f'{sub_dir}/nirs/{sub}_task-nback_nirs.snirf'
    h = h5py.File(snirf, 'r')
    x = h['nirs/data1/dataTimeSeries'][:]
    mean = x.mean(0)
    cp = f'{sub_dir}/nirs/{sub}_task-nback_channels.tsv'
    rows = list(csv.DictReader(open(cp, encoding='utf8'), delimiter='\t'))
    opt = {r['name']: np.array([float(r['x']), float(r['y']), float(r['z'])])
           for r in csv.DictReader(open(f'{sub_dir}/nirs/{sub}_optodes.tsv', encoding='utf8'), delimiter='\t')}
    out, nshort, nbad = [], 0, 0
    for i, r in enumerate(rows):
        d = float(np.linalg.norm(opt[r['source']] - opt[r['detector']]))
        short = d < 15.0
        nshort += int(short)
        bad = mean[i] < 1e-3
        nbad += int(bad)
        out.append([r['name'], r['type'], r['source'], r['detector'], r['wavelength_nominal'], 'V', 'true' if short else 'false',
                    'bad' if bad else 'good',
                    'Mean raw intensity over the recording below 0.001 (V): practically no light detected at this source-detector pair' if bad else NA])
    with open(cp, 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['name', 'type', 'source', 'detector', 'wavelength_nominal', 'units', 'short_channel', 'status', 'status_description'])
        w.writerows(out)
    jp = f'{sub_dir}/nirs/{sub}_task-nback_nirs.json'
    j = json.load(open(jp, encoding='utf8'))
    j['TaskDescription'] = TASK_DESC
    j['SoftwareVersions'] = 'Aurora 2021.9'
    j['ShortChannelCount'] = int(nshort)
    j['SoftwareFilters'] = 'n/a'
    j['HardwareFilters'] = 'n/a'
    order = ['TaskName', 'TaskDescription', 'SamplingFrequency', 'NIRSChannelCount', 'NIRSSourceOptodeCount', 'NIRSDetectorOptodeCount',
             'ShortChannelCount', 'RecordingDuration', 'RecordingType', 'Manufacturer', 'ManufacturersModelName', 'SoftwareVersions',
             'SoftwareFilters', 'HardwareFilters']
    write_json(jp, {k: j[k] for k in order})
    return nshort, nbad


def main():
    subs = sorted(os.path.basename(p) for p in glob.glob(f'{ROOT}/sub-*') if os.path.isdir(p))
    summary = {}
    for sub in subs:
        sd = f'{ROOT}/{sub}'
        n_ev = eeg_events(sd, sub)
        eeg_sidecars(sd, sub)
        ns, nb = nirs_sidecars(sd, sub)
        summary[sub] = dict(eeg_events=int(n_ev), nirs_short=int(ns), nirs_bad=int(nb))
    print(json.dumps(summary))


main()
