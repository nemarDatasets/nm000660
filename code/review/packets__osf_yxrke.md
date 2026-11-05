# Review packet: osf_yxrke

- cid: osf:yxrke | family: snirf | census format: snirf | device: NIRx | licence: CC-BY-4.0 | census hours 16.89 | census participants 14
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/osf_yxrke/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/e51079b965/scripts/fnirs_bids (commit e51079b965)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/e51079b965/scripts/fnirs_bids/configs/osf_yxrke.json

## Gate report
```json
{
 "id": "osf_yxrke",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 407,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 280,
   "warning:JSON_KEY_RECOMMENDED": 127
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 14,
  "ok": 14,
  "data_exact": 14,
  "n_times_ok": 14,
  "time_equal": 14,
  "mne_ok": 14
 },
 "events": {
  "expected": 1572,
  "tsv": 1572,
  "src_stim_rows": 1572,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 90,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 90,
 "bytes": 109108457,
 "subjects": 14,
 "hours": 16.894,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format snirf; formats seen {'snirf': 14, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 14; ok 14; fail 0; subjects 14 (census measured 14); hours 16.894; subject rules {'auto:folder': 14}
- errors: 0
- first and last recordings (of 14):
  - {"bids": "sub-Vpn01/nirs/sub-Vpn01_task-nback_nirs.snirf", "n_times_src": 46445, "n_times_out": 46445, "n_ch_src": 50, "data_exact": true, "time_equal": true, "events_src": 113, "events_tsv": 113, "events_from": "snirf_stim", "fs": 10.1725, "duration_s": 4565.73, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 50}}
  - {"bids": "sub-Vpn02/nirs/sub-Vpn02_task-nback_nirs.snirf", "n_times_src": 44627, "n_times_out": 44627, "n_ch_src": 50, "data_exact": true, "time_equal": true, "events_src": 112, "events_tsv": 112, "events_from": "snirf_stim", "fs": 10.1725, "duration_s": 4387.01, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 50}}
  - {"bids": "sub-Vpn03/nirs/sub-Vpn03_task-nback_nirs.snirf", "n_times_src": 45197, "n_times_out": 45197, "n_ch_src": 50, "data_exact": true, "time_equal": true, "events_src": 112, "events_tsv": 112, "events_from": "snirf_stim", "fs": 10.1725, "duration_s": 4443.05, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 50}}
  - {"bids": "sub-Vpn19/nirs/sub-Vpn19_task-nback_nirs.snirf", "n_times_src": 44867, "n_times_out": 44867, "n_ch_src": 50, "data_exact": true, "time_equal": true, "events_src": 112, "events_tsv": 112, "events_from": "snirf_stim", "fs": 10.1725, "duration_s": 4410.61, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 50}}
  - {"bids": "sub-Vpn20/nirs/sub-Vpn20_task-nback_nirs.snirf", "n_times_src": 40953, "n_times_out": 40953, "n_ch_src": 50, "data_exact": true, "time_equal": true, "events_src": 112, "events_tsv": 112, "events_from": "snirf_stim", "fs": 10.1725, "duration_s": 4025.84, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": [], "types": {"NIRSCWAMPLITUDE": 50}}
- aggregates over recordings: {'data_exact': 14, 'time_equal': 14, 'mne_ok': 14, 'optodes_differ_from_first_run': 0, 'pos_dim_3': 14, 'events_from_snirf_stim': 14}

## Tree (top level + first subject; tree total 90 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-Vpn01
- sub-Vpn02
- sub-Vpn03
- sub-Vpn04
- sub-Vpn05
- sub-Vpn06
- sub-Vpn08
- sub-Vpn11
- sub-Vpn14
- sub-Vpn16
- sub-Vpn17
- sub-Vpn18
- sub-Vpn19
- sub-Vpn20
- task-nback_events.json
- sub-Vpn01/nirs/sub-Vpn01_task-nback_events.tsv
- sub-Vpn01/nirs/sub-Vpn01_task-nback_channels.tsv
- sub-Vpn01/nirs/sub-Vpn01_coordsystem.json
- sub-Vpn01/nirs/sub-Vpn01_task-nback_nirs.snirf
- sub-Vpn01/nirs/sub-Vpn01_optodes.tsv

## dataset_description.json
```
{
  "Name": "Multimethod data on mental workload in pilots (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Rankova, Elena",
    "Carstengerdes, Nils",
    "Hamann, Anneke"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17605/osf.io/yxrke",
    "https://doi.org/10.3389/fphys.2026.1893570"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "e51079b965",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17605/osf.io/yxrke",
      "URL": "https://doi.org/10.17605/OSF.IO/YXRKE"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.3389/fphys.2026.1893570)."
}

```
## participants.tsv
```
participant_id	age
sub-Vpn01	34
sub-Vpn02	33
sub-Vpn03	37
sub-Vpn04	49
sub-Vpn05	34
sub-Vpn06	27
sub-Vpn08	28
sub-Vpn11	33
sub-Vpn14	38
sub-Vpn16	35
sub-Vpn17	43
sub-Vpn18	33
sub-Vpn19	43
sub-Vpn20	31

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  }
}

```
## README
```
# Multimethod data on mental workload in pilots (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Neurophysiological (EEG, fNIRS), eye-tracking, performance, subjective and demographic data for the publication "Examining physiological parameters of mental workload in the cockpit: A multimethod

## Source

- Repository: osf (osf:yxrke)
- Dataset DOI: https://doi.org/10.17605/osf.io/yxrke
- URL: https://doi.org/10.17605/OSF.IO/YXRKE
- Creators (repository metadata): Rankova, Elena; Carstengerdes, Nils; Hamann, Anneke
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.3389/fphys.2026.1893570 (Examining physiological parameters of mental workload in the cockpit: a multimethod approach) [paper link (confirmed, repo;reverse;title)]

## Contents of this copy

- Recordings converted: 14 of 14 selected (snirf files in the release); subjects: 14; total duration: 16.894 h.
- fNIRS recording files found by the census, by format: {'snirf': 14}. Only the snirf files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 16, 'vmrk': 16, 'eeg': 16, 'vhdr': 16, 'sav': 2, 'sps': 2, 'mat': 1, 'm': 1}. They stay available from the source repository.
- Raw EEG (BrainVision) for 16 participants, eye-tracking exports, demographic/performance/subjective tables and the authors' processed fNIRS MATLAB file stay in the source release.
- Tasks (BIDS task labels): nback.
- Device (census): NIRx.
- Wavelengths (census, nm): 760; 850.
- Signal type (census): raw CW intensity (SNIRF dataType 1).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 700}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 14 converted subjects. Columns age come from the source participants.tsv or the recording file headers (14 subjects).
- age is taken from the release table Demographics_Performance_Subjective.csv (column Alter). The paper reports that all participants were male; sex and handedness are coded numerically in the release table without a codebook and are not copied.
- Census value, population: Healthy (source: paper (gold)).

## Conversion

- SNIRF files were copied object by object (signals, time, probe, stimuli and auxiliary groups unchanged). Only /nirs/metaDataTags was rewritten: SubjectID set to the BIDS label, MeasurementDate reduced to year-month-01 (or set to unknown when the tag held no date), and tags outside a technical allow-list (units, manufacturer, model, software version, measurement time of day) dropped.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 14 of 14 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.

## Optode positions

- Positions stored in the source files were kept as they are (dimensions seen: [3]). The coordinate frame is not stated in the files, so coordsystem.json says Other.
- Census position class: (a) MNI / template 3D.

## Events

- 1572 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Condition labels found by the census: 1; 2; 8; 128.

## Known gaps

- The authors' file excluded_participants_and_blocks.txt asks to exclude block 1 of sub-Vpn01 and block 6 of sub-Vpn20 (a 2-back was performed instead of the first 3-back). Two further participants were excluded entirely by the authors and have no fNIRS file in the release..
- The release fNIRS readme states that the stimuli in the SNIRF files do not match those in the authors' processed fnirs_data.mat, because the stimuli were edited by hand..


```
## sample sub-Vpn01/nirs/sub-Vpn01_task-nback_nirs.json
```
{
  "TaskName": "nback",
  "SamplingFrequency": 10.1725,
  "NIRSChannelCount": 50,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 15,
  "RecordingDuration": 4565.73,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx Medizintechnik GmbH"
}

```
## sample sub-Vpn01/nirs/sub-Vpn01_task-nback_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D6 760	NIRSCWAMPLITUDE	S1	D6	760.0	n/a	good
S1_D8 760	NIRSCWAMPLITUDE	S1	D8	760.0	n/a	good
S2_D5 760	NIRSCWAMPLITUDE	S2	D5	760.0	n/a	good
S2_D6 760	NIRSCWAMPLITUDE	S2	D6	760.0	n/a	good
S2_D7 760	NIRSCWAMPLITUDE	S2	D7	760.0	n/a	good
S2_D9 760	NIRSCWAMPLITUDE	S2	D9	760.0	n/a	good
S3_D4 760	NIRSCWAMPLITUDE	S3	D4	760.0	n/a	good
S3_D6 760	NIRSCWAMPLITUDE	S3	D6	760.0	n/a	good
S3_D7 760	NIRSCWAMPLITUDE	S3	D7	760.0	n/a	good
S3_D10 760	NIRSCWAMPLITUDE	S3	D10	760.0	n/a	good
S4_D3 760	NIRSCWAMPLITUDE	S4	D3	760.0	n/a	good
S4_D4 760	NIRSCWAMPLITUDE	S4	D4	760.0	n/a	good
S4_D11 760	NIRSCWAMPLITUDE	S4	D11	760.0	n/a	good
S5_D2 760	NIRSCWAMPLITUDE	S5	D2	760.0	n/a	good
S5_D12 760	NIRSCWAMPLITUDE	S5	D12	760.0	n/a	good
S6_D1 760	NIRSCWAMPLITUDE	S6	D1	760.0	n/a	good
S6_D2 760	NIRSCWAMPLITUDE	S6	D2	760.0	n/a	good
S6_D3 760	NIRSCWAMPLITUDE	S6	D3	760.0	n/a	good
S6_D13 760	NIRSCWAMPLITUDE	S6	D13	760.0	n/a	good
S7_D2 760	NIRSCWAMPLITUDE	S7	D2	760.0	n/a	good
S7_D3 760	NIRSCWAMPLITUDE	S7	D3	760.0	n/a	good
S7_D14 760	NIRSCWAMPLITUDE	S7	D14	760.0	n/a	good
S8_D3 760	NIRSCWAMPLITUDE	S8	D3	760.0	n/a	good
S8_D15 760	NIRSCWAMPLITUDE	S8	D15	760.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S1_D6 850	NIRSCWAMPLITUDE	S1	D6	850.0	n/a	good
S1_D8 850	NIRSCWAMPLITUDE	S1	D8	850.0	n/a	good
S2_D5 850	NIRSCWAMPLITUDE	S2	D5	850.0	n/a	good
S2_D6 850	NIRSCWAMPLITUDE	S2	D6	850.0	n/a	good
S2_D7 850	NIRSCWAMPL
```
## sample sub-Vpn01/nirs/sub-Vpn01_task-nback_events.tsv
```
onset	duration	trial_type	value
59.62129067	10.0	1	1.0
757.6563627	10.0	1	1.0
780.6571093	10.0	2	1.0
806.694208	10.0	2	1.0
829.7114027	10.0	2	1.0
851.756544	10.0	2	1.0
875.7873493	10.0	2	1.0
895.8005973	10.0	2	1.0
917.821056	10.0	2	1.0
941.8471467	10.0	2	1.0
967.8572373	10.0	2	1.0
989.8880427	10.0	2	1.0
1013.919317	10.0	2	1.0
1035.936341	10.0	128	1.0
1064.072811	10.0	8	1.0
1233.209301	10.0	1	1.0
1257.226027	10.0	2	1.0
1280.277952	10.0	2	1.0
1307.282155	10.0	2	1.0
1335.29088	10.0	2	1.0
1358.338347	10.0	2	1.0
1383.365312	10.0	2	1.0
1405.395563	10.0	2	1.0
1429.426261	10.0	2	1.0
1455.436885	10.0	2	1.0
1480.464043	10.0	2	1.0
1501.484736	10.0	2	1.0
1523.509099	10.0	128	1.0
1546.60224	10.0	8	1.0
1702.30752	10.0	1	1.0
1720.316437	10.0	2	1.0
1748.364629	10.0	2	1.0
1772.387072	10.0	2	1.0
1798.393387	10.0	2	1.0
1819.407872	10.0	2	1.0
1843.419669	10.0	2	1.0
1869.429547	10.0	2	1.0
1896.447552	10.0	2	1.0
1921.448661	10.0	2	1.0
1941.452779	10.0	2	1.0
1965.499093	10.0	2	1.0
1990.50912	10.0	128	1.0
2019.658731	10.0	8	1.0
2169.855275	10.0	1	1.0
2188.853355	10.0	2	1.0
2209.853717	10.0	2	1.0
2236.863253	10.0	2	1.0
2259.879253	10.0	2	1.0
2286.917141	10.0	2	1.0
2304.914325	10.0	2	1.0
2325.920512	10.0	2	1.0
2343.923029	10.0	2	1.0
2364.916117	10.0	2	1.0
2386.916757	10.0	2	1.0
2411.928149	10.0	2	1.0
2437.944256	10.0	128	1.0
2467.095189	10.0	8	1.0
2615.685355	10.0	1	1.0
2644.691093	10.0	2	1.0
2663.694101	10.0	2	1.0
2686.695168	10.0	2	1.0
2713.700608	10.0	2	1.0
2733.699755	10.0	2	1.0
2757.714517	10.0	2
```
## sample sub-Vpn01/nirs/sub-Vpn01_optodes.tsv
```
name	type	x	y	z
S1	source	13.465	87.104	10.414
S2	source	50.512	66.33	16.939
S3	source	46.033	43.679	58.83
S4	source	-17.372	46.329	75.763
S5	source	-54.498	68.788	-18.293
S6	source	-35.639	71.263	36.361
S7	source	-66.426	37.778	30.883
S8	source	-54.139	8.021	73.087
D1	detector	-13.391	87.129	10.402
D2	detector	-51.04	65.913	16.492
D3	detector	-46.943	42.977	58.568
D4	detector	16.566	46.584	75.853
D5	detector	54.021	69.084	-17.587
D6	detector	35.093	71.531	36.589
D7	detector	65.664	38.792	31.348
D8	detector	20.6233	85.6198	10.4854
D9	detector	56.0233	59.9878	17.7212
D10	detector	51.3188	37.1982	58.6854
D11	detector	-10.327	49.8646	75.149
D12	detector	-48.5942	74.3908	-18.852
D13	detector	-29.0451	75.4567	35.4417
D14	detector	-62.7217	44.364	30.4999
D15	detector	-50.8447	14.6932	73.0419

```
## sample sub-Vpn01/nirs/sub-Vpn01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "mm",
  "NIRSCoordinateSystemDescription": "Optode positions as stored in the source file probe (3-D). The source file does not state the coordinate frame, so it is reported as Other; positions were not transformed or replaced by a template."
}

```
