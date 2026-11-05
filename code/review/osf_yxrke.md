VERDICT: FIX

# QA review: osf_yxrke (mental workload in pilots, NIRx SNIRF, 14 subjects)

## Summary
Near-native SNIRF copy, one recording per subject, gates clean (14/14 round trip exact, 1572 events = source,
validator 0 errors, privacy 0); subject labels Vpn## match the release codes and the census (14). One P1: the README
says the release has no per-subject demographic table, but it has one with matching Vpn codes (age is usable).
Task label and the authors' own exclusion/stimulus notes are missing (P2). All fixable by config.

## Findings

### P1-1 README states there is no demographic table; the release has one (participants.tsv could carry age)
- Evidence: README "Participants": "The release has no per-subject demographic table, so only participant_id is
  given." The release has `Demographics_performance_subjective/Demographics_Performance_Subjective.zip!Demographics_Performance_Subjective.csv`
  (16 rows, id column `Vpn` with values `Vpn01`..`Vpn20`, the same codes as the BIDS labels; columns include `Alter`
  (age), `Geschlecht`, `Hand`, coded numerically without a codebook in the CSV, plus a free-text language column).
  14 of the 16 rows match converted subjects (the other two are the participants the authors excluded, F3).
- Fix (config `participants_csv`): path above, `id_col` `Vpn`, `id_regex` `(Vpn\d+)`, `cols` `{"Alter": "age"}`.
  Do not map `Geschlecht`/`Hand` (numeric codes; meaning not stated in the CSV) nor the free-text column. Add a
  `participants_note` that the paper reports all participants male. Re-run regenerates the README sentence.

### P2-2 Task label `unknown`; the release documents an n-back task
- Evidence: gate warning "task label unknown". `excluded_participants_and_blocks.txt` refers to blocks and "3-back" /
  "2-back"; the SPSS syntax in the demographics zip analyses `nback` levels 0-3 with two presentations each
  (RT_0b_1..RT_3b_2), which fits the 8 blocks per recording (8 events each of codes 8 and 128 per subject).
- Fix: `"task": "nback"`. Leave the code meanings (1, 2, 8, 128) undefined but say so in `events_note`.

### P2-3 Authors' exclusion and stimulus notes are not passed on
- Evidence: `excluded_participants_and_blocks.txt`: in Vpn01 block 1 and Vpn20 block 6 a 2-back was done instead of
  the first 3-back; two participants (initial sleepiness score 7) are to be excluded entirely (they have no fNIRS file
  in the release, so 14 recordings); two others lack eye-tracking only. `fNIRS/fNIRS_readme.txt`: the SNIRF stimuli do
  not match those in `fnirs_data.mat` because the stimuli were edited by hand. None of this is in the README or
  events sidecars. Events in sub-Vpn01 (113), sub-Vpn04 (113), sub-Vpn18 (114) differ from the usual 112.
- Fix: `known_gaps` and `events_note` (see PROPOSED_CONFIG).

### P3-4 Event durations of 10 s are the NIRx stim duration field
- Evidence: every stim group has column 2 = 10.0 (h5py, sub-Vpn18); events.tsv copies it. It is source data, not
  a guess, but events are block/stimulus markers about 20-25 s apart, so 10 s is probably a device default.
- Fix: say "duration as stored in the source SNIRF (NIRx default field)" in `events_note`.

### P3-5 README quotes are cut and one is off-topic
- Evidence: "Original description" ends "... A multimethod"; the "participants" quote is the sleepiness exclusion
  sentence cut at "two participa"; the age sentence is repeated under "age range" and "mean age". The paper sample
  (age 27-49) is after exclusion; the demographics CSV covers 16.
- Fix (code, dataset_text.py): cut at word/sentence boundary, do not repeat quotes. See NEEDS_CODE.

### P3-6 Not-converted list could name the simultaneous modalities
- Evidence: README lists generic counts {'csv': 16, 'vmrk': 16, 'eeg': 16, 'vhdr': 16, ...}. Those are raw EEG
  (BrainVision, 16 participants), eye-tracking CSV exports and the processed fNIRS `.mat` + MATLAB pipeline.
- Fix: `not_converted_note`: "Raw EEG (BrainVision) for 16 participants, eye-tracking exports, demographic/performance
  tables and the authors' processed fNIRS MATLAB file stay in the source release."

## Checks performed
- Gate report: validator 0 errors (warnings recommended keys only), round trip 14/14 data/time exact, MNE 14/14,
  events 1572 = source stim rows, privacy 0. The round trip compares output with the staged source file, not with itself
  (conversion_report has separate src/out counts).
- Census measure3 record: 14 snirf in `fNIRS/fNIRS_raw.zip`, one per `Vpn##` folder, conditions 1/2/8/128,
  event counts 112-114; folder code -> label `auto:folder` (subject_map: identity Vpn## -> Vpn##, plain codes).
- h5py on `sub-Vpn18_task-unknown_nirs.snirf`: metaDataTags SubjectID = label, MeasurementDate day 01, only
  unit/manufacturer/time-of-day tags; 4 stim groups (names 1, 2, 8, 128; 9/89/8/8 rows = events.tsv counts);
  50 channels, dataType 1, wavelengths 760/850, time starts at 0.
- Optodes: SNIRF probe equals the release `digpts.txt` (sources/detectors, same values) which also lists landmarks;
  values match the NIRx standard template layout. coordsystem "Other" with no frame invented: correct (the census
  "MNI/template" class is not stated by the source).
- Release files read: `excluded_participants_and_blocks.txt`, `fNIRS/fNIRS_readme.txt`, demographics CSV header and id
  column only (no values copied here), SPSS syntax header.
- dataset_description: Name, CC-BY-4.0 (SPDX), 3 Authors, ReferencesAndLinks (data DOI + paper), GeneratedBy,
  SourceDatasets: OK.
- Privacy: labels are study codes; source file names hold acquisition dates (not in the tree). No names seen.

## Not covered
- Paper text (protocol, code meanings), per-block mapping of codes 8/128; EEG/eye-tracking content.

## NEEDS_CODE
- dataset_text.py: truncate quotes at word/sentence boundary; avoid repeating one paper sentence under several labels;
  only quote a "participants" sentence that states a sample size.

## PROPOSED_CONFIG
```json
{
  "task": "nback",
  "participants_csv": {
    "path": "Demographics_performance_subjective/Demographics_Performance_Subjective.zip!Demographics_Performance_Subjective.csv",
    "id_col": "Vpn",
    "id_regex": "(Vpn\\d+)",
    "cols": {"Alter": "age"}
  },
  "participants_note": [
    "age is taken from the release table Demographics_Performance_Subjective.csv (column Alter). The paper reports that all participants were male; sex and handedness are coded numerically in the release table without a codebook and are not copied."
  ],
  "known_gaps": [
    "The authors' file excluded_participants_and_blocks.txt asks to exclude block 1 of sub-Vpn01 and block 6 of sub-Vpn20 (a 2-back was performed instead of the first 3-back). Two further participants were excluded entirely by the authors and have no fNIRS file in the release.",
    "The release fNIRS readme states that the stimuli in the SNIRF files do not match those in the authors' processed fnirs_data.mat, because the stimuli were edited by hand."
  ],
  "events_note": "trial_type is the NIRx trigger code stored in the source SNIRF (1, 2, 8, 128); the release does not define the codes. The recordings contain 8 n-back blocks (0- to 3-back, two presentations each). Durations are the 10 s stored in the SNIRF stim data, not measured block lengths.",
  "not_converted_note": "Raw EEG (BrainVision) for 16 participants, eye-tracking exports, demographic/performance/subjective tables and the authors' processed fNIRS MATLAB file stay in the source release."
}
```
