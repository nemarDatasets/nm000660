[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000660-blue)](https://doi.org/10.82901/nemar.nm000660)

# Multimethod data on mental workload in pilots

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25.

This BIDS dataset contains the raw simultaneous EEG and fNIRS recordings from the OSF release “Multimethod data on mental workload in pilots” (Rankova, Carstengerdes and Hamann; https://doi.org/10.17605/OSF.IO/YXRKE). The associated paper is Hamann et al. (2026), https://doi.org/10.3389/fphys.2026.1893570.

## Participants and recordings

There are 14 subjects and 0 sessions: `sub-Vpn01`, `02`, `03`, `04`, `05`, `06`, `08`, `11`, `14`, `16`, `17`, `18`, `19`, and `20`. The dataset contains 28 recordings total: 14 EEG BrainVision recordings (`.vhdr`, `.vmrk`, `.eeg`) and 14 fNIRS SNIRF recordings (`.snirf`), one EEG and one fNIRS recording per subject.

Every EEG recording has 35 channels (32 `EEG` + 3 `MISC`) and a sampling rate of 500 Hz. Every fNIRS recording has 50 `NIRSCWAMPLITUDE` channels in `channels.tsv` and `*_nirs.json` (the SNIRF files hold the same 50 and no auxiliary streams) at a sampling rate of 10.1725 Hz (10.17 Hz). Channel counts are stated by the per-recording `channels.tsv` files and sidecars.

The task label is `nback`. EEG and fNIRS were recorded simultaneously during an adapted n-back task and an altitude-monitoring task in a flight simulator. The recordings are raw: no filtering, resampling, cropping, or signal scaling was applied. The source notes exclude block 1 of Vpn01 and block 6 of Vpn20 from analysis; the deposited recordings remain complete.

## Source and licence

The source is the OSF project yxrke (https://doi.org/10.17605/OSF.IO/YXRKE), licensed CC-BY-4.0; see LICENSE. This copy contains its raw EEG and fNIRS recordings. The original archives and the eye-tracking, performance and subjective data of the project are not included; see the OSF record.

## Data notes

The EEG BrainVision marker files retain marker positions and descriptions. Recording-date timestamps were removed from `New Segment` markers to avoid date leakage while preserving valid marker structure. The SNIRF recordings retain their recorded signals, time vectors, probe information, and stimulus groups. `participants.tsv` contains the participant information included in this release.

## fNIRS channel quality

In the fNIRS `channels.tsv` files, 17 of the 700 channel entries are marked `bad`, with the reason in `status_description`: 15 have a mean intensity below 0.001 V (2 in `sub-Vpn03`, 11 in `sub-Vpn14`, 2 in `sub-Vpn16`), and S2_D5 in `sub-Vpn16` gets practically no light at both wavelengths. S2_D5 stays below 0.1% of the typical light (the median over the channels of the recording) in 98.4% of the one-second windows, and no heartbeat is visible in its spectrum.

S2_D7 in `sub-Vpn01` and S6_D3 in `sub-Vpn16` get less than 1% of the typical light in more than half of the windows, but a heartbeat is visible at both wavelengths. They are still marked `good`. Check them before computing HbO and HbR.

## Directory layout

The on-disk layout is:

```
.
├── .bidsignore
├── .gitattributes
├── .gitignore
├── .github/workflows/{bids-validation.yml,pr-merge.yml,version-check.yml}
├── .nemar/metadata.json
├── CHANGES
├── LICENSE
├── README
├── dataset_description.json
├── participants.json
├── participants.tsv
├── code/
│   ├── README
│   ├── conversion/
│   │   ├── inputs/plan_row.json
│   │   ├── reproduce.py
│   │   ├── requirements.txt
│   │   ├── run.sh
│   │   └── scripts/
│   │       ├── fnirs500/{census.py,census_build.py,census_curation.py,census_fields.py,census_meta.py,census_positions.py,classify.py,common.py,containers_report.py,download.py,figshare_details.py,harvest_sources.py,literature500.py,manifest.py,merge_extra.py,next_wave.py,open_containers.py,osf_children.py,papers_collect.py,papers_exa.py,papers_extract.py,papers_lib.py,papers_link.py,report.py,resolve_urls.py,verify.py,zenodo_harvest.py,zenodo_probe.py,zenodo_report.py}
│   │       └── fnirs_bids/{__init__.py,bids_writer.py,configs/osf_yxrke.json,convert.py,dataset_text.py,gate.py,model.py,packet.py,privacy.py,readers.py,readers_table.py,readers_vendor.py,snirf_io.py,stage.py}
│   ├── curation/{curate2_nm000660.py,curate_nm000660.py}
│   ├── modalities/
│   │   ├── README.md
│   │   ├── eeg_report.json
│   │   └── scripts/fnirs_modal/{__init__.py,anon.py,basetree.py,build.py,sync.py,text.py,verify.py,datasets/{__init__.py,common.py,osf_yxrke.py},writers.py}
│   └── processing/{README,config.py,fnirs_pipeline.py}
├── derivatives/
│   ├── fnirs-montage/
│   │   ├── README.md
│   │   ├── dataset_description.json
│   │   ├── montage_recordings.tsv
│   │   ├── montages.tsv
│   │   ├── montages/{channels.json,mb6ffe49b83802bf1_channels.tsv,mb6ffe49b83802bf1_optodes.tsv}
│   │   └── sub-Vpn{01,02,03,04,05,06,08,11,14,16,17,18,19,20}/nirs/{sub-Vpn*_space-fsaverage_coordsystem.json,sub-Vpn*_space-fsaverage_optodes.tsv}
│   └── neuralreport/{README.md,dataset_description.json,report.html,summary.json}
└── sub-Vpn{01,02,03,04,05,06,08,11,14,16,17,18,19,20}/
    ├── eeg/{sub-Vpn*_task-nback_eeg.vhdr,sub-Vpn*_task-nback_eeg.vmrk,sub-Vpn*_task-nback_eeg.eeg,sub-Vpn*_task-nback_eeg.json,sub-Vpn*_task-nback_channels.tsv,sub-Vpn*_task-nback_events.tsv,sub-Vpn*_task-nback_events.json}
    └── nirs/{sub-Vpn*_task-nback_nirs.snirf,sub-Vpn*_task-nback_nirs.json,sub-Vpn*_task-nback_channels.tsv,sub-Vpn*_task-nback_events.tsv,sub-Vpn*_task-nback_events.json,sub-Vpn*_coordsystem.json,sub-Vpn*_optodes.tsv}
```

Here `sub-Vpn*` expands to the 14 included participants `01`–`06`, `08`, `11`, `14`, and `16`–`20`; excluded IDs `07`, `09`, `10`, `12`, `13`, and `15` are not present. The `*` portions in the tree above are the corresponding participant ID and the literal `task-nback` stem shown by the files on disk.
