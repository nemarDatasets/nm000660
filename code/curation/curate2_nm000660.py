import glob, json, os, sys
ROOT = sys.argv[1]
def wj(p, o):
    with open(p, 'w', encoding='utf8') as f:
        json.dump(o, f, indent=2, ensure_ascii=False); f.write('\n')
# fNIRS events sidecars
nirs_ev = {
    'onset': {'Description': 'Onset of the stimulus in seconds from the first sample of the SNIRF time vector (SNIRF stimulus onset minus time[0])', 'Units': 's'},
    'duration': {'Description': 'Stimulus duration as stored in the SNIRF stim data; 10.0 s for all 1572 events of all 14 files; the release does not document it as an event length', 'Units': 's'},
    'trial_type': {'Description': 'Name of the SNIRF stim group, i.e. the trigger code recorded by the NIRx system. The release readme states that these stimuli were modified by hand and do not correspond to those in the authors\' MATLAB file; the meaning of the codes is not documented upstream',
                   'Levels': {c: 'trigger code %s as stored in the SNIRF file; meaning not documented upstream' % c for c in ('1', '2', '8', '128')}},
    'value': {'Description': 'Stimulus amplitude as stored in the SNIRF stim data (1.0 for all events)'},
}
for sub in sorted(glob.glob(ROOT + '/sub-*')):
    s = os.path.basename(sub)
    wj(f'{sub}/nirs/{s}_task-nback_events.json', nirs_ev)
# participants.json
pj = {
    'participant_id': {'Description': 'BIDS subject label; the participant code of the OSF release (Vpn followed by the two-digit number)'},
    'age': {'Description': 'Age in years at the time of the study, from column Alter of the release table Demographics_Performance_Subjective.csv', 'Units': 'year'},
    'sex': {'Description': 'Sex, from column Geschlecht of the release table, recoded with its SPSS value labels (0 = Weiblich, 1 = Männlich, 2 = Divers / Weitere)',
            'Levels': {'F': 'female', 'M': 'male', 'O': 'other'}},
    'handedness': {'Description': 'Handedness, from column Hand of the release table, recoded with its SPSS value labels (0 = Linkshändig, 1 = Rechtshändig, 2 = Beidhändig)',
                   'Levels': {'L': 'left', 'R': 'right', 'A': 'both hands'}},
}
wj(ROOT + '/participants.json', pj)
# dataset_description
p = ROOT + '/dataset_description.json'
d = json.load(open(p, encoding='utf8'))
d['DatasetVersion'] = '1.0.18'
d['Version'] = '1.0.18'
d['HowToAcknowledge'] = ('Please cite the OSF data release (Rankova, E., Carstengerdes, N., Hamann, A., Multimethod data on mental workload in pilots, '
                         'doi:10.17605/OSF.IO/YXRKE) and the associated paper (Hamann et al., 2026, Frontiers in Physiology 17:1893570, '
                         'doi:10.3389/fphys.2026.1893570).')
d['SourceDatasets'] = [{'DOI': 'doi:10.17605/osf.io/yxrke', 'URL': 'https://doi.org/10.17605/OSF.IO/YXRKE',
                        'Version': 'OSF project state retrieved 2026-11-04 (project last modified 2026-03-06; latest file upload 2025-07-25)'}]
d['GeneratedBy'] = d['GeneratedBy'] + [{
    'Name': 'manual curation pass', 'Version': '1.0.18',
    'CodeURL': 'https://github.com/nemarDatasets/nm000660/tree/main/code/curation',
    'Description': 'Sidecars, channel tables and events.tsv rewritten from the recordings\' own headers and markers; archives removed from sourcedata/.'}]
wj(p, d)
