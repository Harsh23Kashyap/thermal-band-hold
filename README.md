# Band Hold

[Open the frequency review](https://harsh23kashyap.github.io/thermal-band-hold/).

A strong thermal-noise band can become a null after a small distance change. This study reconstructs released measurements from Ecola and colleagues’ 2026 PNAS paper, then tests a separate equal-time two-band policy using the paper’s analytical model.

On 13,312 modeled ±5 mm points, nominal single-band selection has 6,106 proxy outages; the pair with 1% assumed retuning cost has none. At calibration, the pair retains only 54.02% of the best single-band rate bound on average. At ±1 mm, the nominal single band also has no outages and a higher mean rate bound. Both the benefit and cost matter. This is a fixed ideal-channel sensitivity experiment, not measured goodput or a hardware reliability claim.

The site contains all 104 planning scenarios, both evaluation widths, 128 saved positions per width, all 33 frequency values, the stronger controls and source-bound review exports. The original 501 measurement rows, four original-mask exclusions and 1,000 capacity values are inspectable. Methods and caveats are disclosed below the workbench.

## Verify the saved release

```sh
python3 scripts/check_saved.py
node --check site/app.mjs
python3 scripts/build_site.py
python3 -m http.server 8000 --directory _site
```

The saved checker requires only Python’s standard library. It validates all 18 protected scientific files, exact browser projections and endpoint totals. It does not rerun the physical/numerical experiment. The Pages workflow performs these saved checks and publishes an explicit runtime allowlist.

## Reproduce the numerical work separately

Install requirements.txt in a virtual environment. In a disposable second checkout, acquire the pinned source repository at sources/upstream/ using its public HTTPS URL and check out be3ca1d50a81a0039fb7de71505d391b749d60d0. The complete external source is required by scripts/check_independent.py’s 146-file integrity check; only eleven selected unmodified source/data files are bundled under reference/. No decoder is executed.

Keep the published first results and analysis unchanged in the original checkout. In the disposable checkout, rename results/ and analysis/ to distinct saved directories, create an empty analysis/ directory, then run scripts/run_study.py, scripts/analyze.py and scripts/check_independent.py. The runner refuses an existing results directory. The analysis/checkers refuse existing output files. The frozen cohort is reused; no outcome-based retuning occurs. Machine metadata and floating-point details may differ across environments.

## Evidence and limits

PROTOCOL.md was frozen before outcomes. First-run metadata and terminal counts are in results/. The full study has 26,624 modeled evaluation points. The independent checker recomputes 940,368 frequency predictions through a separate scalar complex-phasor formulation, enumerates all 104 policy choices and checks source calibration and totals. A separate 256-node Gaussian integration checks 100 predetermined capacity values. It checks the same declared model, not its physical validity. First results and source hashes are preserved.

The matched-load released measurement curves reconstruct exactly; the declared plotting mask retains 497 of 501 rows. The capacity curve differs from the released values by up to 0.215 b/s; its cause is not established. There is no MATLAB execution, polar decoding, new RF measurement, voltage Monte Carlo reproduction, switching-energy result, ambient-interference test or population inference. Frequency-flat response, perfect-magnitude noise correlation and retuning overhead are explicit assumptions. The adaptive oracle has free perfect distance knowledge and is not a deployable policy.

## Interface checks

Native Chrome checks covered all 208 scenario/width views, 30 policy/overhead/width combinations on one scenario, all 128 test-point controls, note save/reload/clear/undo, an actual downloaded evidence export, editor cancellation and nine actual HTTP/checksum recovery paths. Phone at 390px, tablet at 820px and 200% text were checked. Twelve base text/figure palette combinations meet 4.5:1; two nonselected-bar combinations meet 3:1. Initial overhead-default, contrast and disabled-loading-action defects were repaired. Spoken screen-reader output, OS reduced-motion emulation, exhaustive all-state/toolbar contrast and full editor formatting/download remain manual gaps. No blanket accessibility compliance or performance score is claimed.

## Reading and attribution

The complete 23-page author manuscript and appendix were read, with selected figures inspected. Selected release scripts were read to EOF; external references, hardware datasheets and all dependency/decoder source were not fully audited. Read FINDINGS.md and NOTICE.md for source, license and scope details. All website figures are authored from the cited data or declared model rather than republished author artwork.
