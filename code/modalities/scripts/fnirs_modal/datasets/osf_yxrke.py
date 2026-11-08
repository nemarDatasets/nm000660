"""nm000660 / osf_yxrke (Hamann et al., mental workload in pilots): raw EEG (BrainVision) of the fNIRS participants.

Release: EEG/EEG_raw_data.zip with <nn>.vhdr/.vmrk/.eeg for 16 participants (Vpn<nn>); EEG/EEG_raw_data_readme.txt.
Labels: 'Vpn' + <nn> -> deposit label through the deposit's own sourcedata/subject_map.tsv (14 of 16: the authors
excluded Vpn12 and Vpn15 entirely, and they have no fNIRS file, so they are not in the deposit and are not added).
One EEG recording per participant = the deposit's single fNIRS run (task nback, no run label).
Files are copied by mne-bids (BrainVision), markers' 'New Segment' timestamp reduced by the deposit's date policy
(the SNIRF copies of this deposit keep year-month-01), comment dates in the .vhdr redacted.
"""
from __future__ import annotations

import os
import re
import zipfile

from .common import decide_line, eeg_item, line_noise, summarise, sync_sentence, write_deposit_report

TASK = 'nback'
ZIP = 'EEG/EEG_raw_data.zip'
RX = re.compile(r'^(\d+)\.(vhdr|vmrk|eeg)$')


def _fix_vhdr_refs(vhdr, stem):
    """Point DataFile/MarkerFile of the scratch .vhdr at the extracted <stem>.eeg/.vmrk (names in the zip)."""
    t = open(vhdr, 'rb').read().decode('latin-1')
    t2 = re.sub(r'(?m)^DataFile=.*?(\r?)$', lambda m: f'DataFile={stem}.eeg{m.group(1)}', t)
    t2 = re.sub(r'(?m)^MarkerFile=.*?(\r?)$', lambda m: f'MarkerFile={stem}.vmrk{m.group(1)}', t2)
    if t2 != t:
        open(vhdr, 'wb').write(t2.encode('latin-1'))
    vm = vhdr[:-5] + '.vmrk'
    t = open(vm, 'rb').read().decode('latin-1')
    t2 = re.sub(r'(?m)^DataFile=.*?(\r?)$', lambda m: f'DataFile={stem}.eeg{m.group(1)}', t)
    if t2 != t:
        open(vm, 'wb').write(t2.encode('latin-1'))
    return True


def convert(ctx):
    import mne
    mne.set_log_level('ERROR')
    zf = zipfile.ZipFile(os.path.join(ctx.release, ZIP))
    codes = sorted({RX.match(os.path.basename(i.filename)).group(1) for i in zf.infolist()
                    if RX.match(os.path.basename(i.filename))})
    ctx.report['source_files'] = len(codes)
    plan = []
    for c in codes:
        lab = ctx.submap.get('Vpn' + c)
        if lab is None:
            ctx.report['skipped'].append({'source': f'{ZIP}!{c}.vhdr', 'reason': 'participant not in the deposit (excluded '
                                          'entirely by the authors, no fNIRS file in the release)'})
            continue
        plan.append((c, lab))
    xdir = os.path.join(ctx.scratch, 'x')
    os.makedirs(xdir, exist_ok=True)

    def extract(c):
        for ext in ('vhdr', 'vmrk', 'eeg'):
            m = [i for i in zf.infolist() if os.path.basename(i.filename) == f'{c}.{ext}']
            if len(m) != 1:
                raise FileNotFoundError(f'{c}.{ext}: {len(m)} members')
            with zf.open(m[0]) as src, open(os.path.join(xdir, f'{c}.{ext}'), 'wb') as dst:
                while True:
                    b = src.read(16 << 20)
                    if not b:
                        break
                    dst.write(b)
        _fix_vhdr_refs(os.path.join(xdir, f'{c}.vhdr'), c)
        return os.path.join(xdir, f'{c}.vhdr')

    lf = []
    for c, lab in plan[:3]:   # mains frequency decided once from the data of the first three recordings
        raw = mne.io.read_raw_brainvision(extract(c), preload=False, verbose=False)
        lf.append(line_noise(raw))
        del raw
        for ext in ('vhdr', 'vmrk', 'eeg'):
            os.remove(os.path.join(xdir, f'{c}.{ext}'))
    line = decide_line(lf)
    ctx.report['line_noise_decision'] = {'value': line, 'per_recording': [n for _, n in lf]}
    acc = {f'{a}_dir': {'description': f'LiveAmp built-in accelerometer, {a} axis (header unit mg = 0.001 g)'}
           for a in 'xyz'}
    lost = {}
    for c, lab in plan:
        vh = extract(c)
        raw = mne.io.read_raw_brainvision(vh, preload=False, verbose=False)
        extra = {k: v for k, v in acc.items() if k in raw.ch_names}
        lost[lab] = sum(1 for d in raw.annotations.description if d.startswith('New Segment/LostSamples'))
        eeg_item(ctx, raw, lab, TASK, source=f'{ZIP}!{c}.vhdr', copy_of=os.path.join(xdir, f'{c}.eeg'),
                 channels_extra=extra, sidecar={'PowerLineFrequency': line if line else 'n/a', 'EEGReference': 'n/a'},
                 sync_filter=lambda tt: tt.startswith('Stimulus'))
        for ext in ('vhdr', 'vmrk', 'eeg'):
            os.remove(os.path.join(xdir, f'{c}.{ext}'))
    s = summarise(ctx)
    ctx.report['summary'] = s
    ctx.report['lost_samples_markers'] = lost
    nost = [i['sub'] for i in ctx.report['items'] if i['sync']['n_a'] == 0]
    part = [i['sub'] for i in ctx.report['items'] if i['sync']['verdict'] in ('partial', 'none') and i['sync']['n_a']]
    write_deposit_report(ctx, 'EEG', {'lost_samples_markers': lost})
    sync_txt = sync_sentence(s)
    section = f"""## EEG (added to this copy)

- {s['n']} raw EEG recordings (BrainVision) of {s['subjects']} subjects were added under sub-*/eeg/, one per subject, copied from the release file EEG/EEG_raw_data.zip (<nn>.vhdr/.vmrk/.eeg = sub-Vpn<nn>). Each belongs to the subject's single fNIRS run (task nback). Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz.
- The release holds EEG of 16 participants; the 2 participants whom the authors excluded entirely (no fNIRS file in the release, not in this copy) are not added. Their EEG stays in the source release.
- The .eeg signal files are the release's bytes (checked for all {s['copies_equal']} files). The header and marker files were rewritten only for the BIDS file names, the 'New Segment' timestamps (reduced to year-month-01, as in the fNIRS files of this copy) and date strings in the free-text comment section of the header.
- Channels (types as read by MNE from the headers, counts over all recordings): {s['types']}. The 3 MISC channels x_dir, y_dir, z_dir are the amplifier's built-in accelerometer (header unit mg).
- Units: microvolts as stated in the BrainVision headers (MNE reads volts). The amplifier recorded without a hardware high-pass (low cutoff DC in channels.tsv), so electrode offsets dominate the raw values: median absolute EEG value per recording {s['eeg_median_abs_uV_range'][0]}-{s['eeg_median_abs_uV_range'][1]} microvolts, while the median absolute deviation from the channel median is {s['eeg_median_abs_dev_uV_range'][0]}-{s['eeg_median_abs_dev_uV_range'][1]} microvolts and the median sample-to-sample change {s['eeg_median_abs_diff_uV_range'][0]}-{s['eeg_median_abs_diff_uV_range'][1]} microvolts (first 60 s). High-pass filter the data before analysis.
- Events: the BrainVision markers of each recording (events.tsv, one row per marker; trial_type = marker type/description as read by MNE). Markers 'New Segment/LostSamples: <n>' mark samples lost by the wireless amplifier (recordings with such markers: {sum(1 for v in lost.values() if v)}).
- Sync with the fNIRS runs (EEG 'Stimulus' marker onsets against the fNIRS events.tsv onsets, one constant offset per run, 0.1 s tolerance): {sync_txt}. Matched runs agree to about a millisecond with a clock drift of a few ppm. {('Recordings without Stimulus markers: ' + ', '.join('sub-' + x for x in nost) + '. ') if nost else ''}{('Runs matched only in part (lost samples shift the later markers, or the fNIRS stimuli were edited by hand as the release readme states): ' + ', '.join('sub-' + x for x in part) + '. ') if part else ''}Per-run offsets, matched events and drift are in code/modalities/eeg_report.json.
- PowerLineFrequency: {line if line else 'n/a'} ({'from the EEG spectrum, power at 50 vs 60 Hz in the first recordings' if line else 'the EEG spectrum of the first recordings did not settle it'}); EEGReference: not stated in the release (n/a).
"""
    replace = [("- Raw EEG (BrainVision) for 16 participants, eye-tracking exports, demographic/performance/subjective tables "
                "and the authors' processed fNIRS MATLAB file stay in the source release.",
                "- Eye-tracking exports, demographic/performance/subjective tables and the authors' processed fNIRS MATLAB file "
                f"stay in the source release. The raw EEG (BrainVision) of the {s['subjects']} subjects of this copy is included "
                "(section 'EEG (added to this copy)').")]
    changes = (f"- Added EEG: {s['n']} raw BrainVision recordings ({s['subjects']} subjects, one per fNIRS run) under "
               "sub-*/eeg/, copied from EEG/EEG_raw_data.zip with the marker timestamp reduced to year-month-01; events "
               "from the BrainVision markers; code/modalities/ (converter and per-run report); README section 'EEG (added to this copy)'; dataset_description GeneratedBy "
               "entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': 'EEG, fNIRS and physiology of mental workload in pilots (Hamann et al. 2026)'}
