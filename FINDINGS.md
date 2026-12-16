# Two bands after a distance change

This independent study reconstructs released thermal-noise measurements and evaluates a separate, prospectively specified frequency-diversity idea using Ecola, Zhang, Kahn and Kapetanovic’s analytical channel model. It does not reproduce their radio hardware or polar-code decoder.

The full23-page manuscript, including AppendixS1–S7, was read. Selected model, calibration and figure scripts were read to EOF at pinned commit be3ca1d50a81a0039fb7de71505d391b749d60d0. Code and data attribution must remain; the third-party polar decoder is excluded from redistribution pending a full licensing review.

## Reconstructed measurements and curves

All501raw matched-load measurement rows are retained. Applying the original calibration and explicit plotting mask retains497points and reconstructs both released measured-power curves exactly. The reconstructed log-log power-difference slope is−1.988149, consistent with the reported near inverse-square pattern. Four points excluded by the original plot mask remain available for inspection.

The1000-point binary-input Gaussian capacity/BER sweep is recomputed using a Python numerical port. BER differs from the released values by at most1.11e-16; the rate curve differs by at most0.214545b/s. The modulation axes differ at most2.91e-11b/s. No exact MATLAB-execution or byte-identical capacity reproduction is claimed. A separate256-node Gaussian quadrature checks100predeclared capacity values within the frozen tolerance. The source of the small rate discrepancy is not established.

## Authored extension and primary result

The paper calibrates to a high-contrast frequency and holds it during acquisition, noting that distance changes require retuning. The extension chooses two scan centers and alternates between them with equal receiver time. It maximizes the worst model rate-bound proxy over17declared planning offsets in±2mm. The primary comparison assumes1%retuning overhead and tests fresh, saved random offsets in±5mm, outside that planning radius.

There are104planning scenarios:26nominal ranges and four correlation phases. Each evaluation width has13,312modeled points. On the±5mm cases:

| Policy | Proxy outages | Mean rate-bound proxy |
|---|---:|---:|
| Nominal best single band | 6,106/13,312 (45.87%) | 488.87b/s |
| Robust single band | 6,194/13,312 (46.53%) | 468.37b/s |
| Two bands,1%overhead | 0/13,312 | 584.47b/s |
| Fixed center frequency | 4,771/13,312 (35.84%) | 526.34b/s |
| Perfect adaptive oracle | 0/13,312 | 1,194.42b/s |

The primary outage-fraction difference versus nominal single is−45.87percentage points:6,106fixes,0regressions and7,206ties. An outage is a declared proxy falling below25%of that scenario’s nominal best rate bound. It is not a measured packet failure or actual service-level requirement. The candidate also has zero such outages at0%and5%overhead on this fixed census; those are secondary observations, not a basis for selecting the overhead assumption.

## Cost and boundaries

At the calibrated distance, the candidate retains only54.02%of the best single-band rate-bound proxy on average. This nominal penalty must appear alongside the outage result. The perfectly adaptive oracle achieves a much higher mean proxy, so the result is not universal superiority. Full±1mm and all0/1/5%overhead results remain in first-analysis.json.

The frequency-flat gain, temperatures and correlation phase are assumptions. The model uses perfect magnitude-one noise correlation and no ambient interference. The study does not establish actual retuning latency, hardware energy, coding performance, field reliability or measured goodput. The output is an asymptotic information-rate bound used as a sensitivity proxy. Equal time sharing preserves observation time but does not prove a realizable radio implementation. A physical test should first measure the front-end frequency response and timing overhead, then freeze and evaluate distance perturbations not used for calibration.

## Checks

An independent scalar complex-phasor implementation checks940,368frequency predictions, including all878,592evaluation predictions, and independently enumerates all104planning policies. Source calibration and endpoint totals pass. All146pinned upstream files remain byte-identical. This verifies arithmetic consistency with the declared model; it does not independently validate its physics or constitute a new experiment.

## Outreach

The lab’s graduate contact page asks students to email after admission to Stanford. Record an outreach hold. No Gmail, message, form or application action was taken.
