# Two-band hold: prospective thermal-noise link study

17 December 2026. Freeze this protocol before computing reconstruction errors, selection decisions or extension outcomes. No fitting or threshold adjustment after seeing results.

## Paper and scope

Ecola, Zhang, Kahn and Kapetanovic, First-Principles Channel Model and Capacity-Achieving Transmission Scheme in Thermal Noise Backscatter Links, PNAS2026, DOI10.1073/pnas.2606732123; author-accepted arXiv2611.02562v1. All23pages/1252extractedlines, including the seven-section appendix, were text-read to EOF. Figure4 and AppendixS4 were visually inspected. External references and all dependency code were not fully read or independently verified.

Pinned source repository S4-Lab/first-principles-thermal-noise-backscatter at be3ca1d50a81a0039fb7de71505d391b749d60d0. Source scripts2cd,3de,3fg,4,5ab,5c,compute_capacity,integrand,decode_example,README,LICENSE and utils/readme read completely. Original code MIT; released datasets CC BY4.0 unless otherwise noted. Do not redistribute the third-party polar decoder whose complete licensing/source chain has not been audited. Paper figures/PDF remain private and citations retained.

A. Reconstruct the released matched-load measurement calibration for all501source points of rawFig2cd.npy using the original constants,20.6mm phase-center adjustment,982MHz bandwidth and mean50ohm calibration. Retain the upstream difference>1e-14 W mask explicitly; report all-point arrays, retained count, log-log slope on that declared mask and measured/theoretical difference comparison. Do not hide points removed by that original plotting mask. This is a reanalysis of released measurements, not a new RF experiment or Monte Carlo voltage reproduction.

B. Recompute Figure4d/e's1000point modulation-rate sweep100..200000b/s at50MHz noise bandwidth and contrast0.02. Port compute_capacity.m's heteroscedastic Gaussian mutual information to stable standardized-coordinate quadrature and compute Eq6 BER and Eq8 asymptotic rate bound. Compare all1000released Figure4d/e entries when their axes match; record discrepancies rather than tune constants. Independent Gauss-Hermite likelihood integration checks the capacity at100declared evenly spaced sweep indices, with an explicit numerical tolerance. Equal-prior mutual information is not a general optimized input distribution or an achieved coded rate.

## Authored deployment question

The paper calibrates by choosing the center frequency with maximum contrast, then holds it during acquisition. Its Discussion says range changes require reoptimization. Test whether equal-time use of two frequencies reduces modeled rate-bound outages under post-calibration distance uncertainty, while retaining its nominal-rate cost and strong controls. This is an authored ideal-channel sensitivity experiment, not a measurement of switching hardware, interference, packet decoding or actual goodput.

Use paper Eq5 for open/short states with phase difference pi. Define h2=G_TX_G_RX*(c/f)^2/(4*pi*r)^2. The common temperature is Tamb+Tfw+(Tbk-Tamb)*h2^2. The signed interference term is 2*sqrt(Tfw*Tbk)*h2*sinc(B*tau)*cos(psi-4*pi*f*r/c); open/short temperatures are common plus/minus that term. Contrast=abs(term/common). Tau=2*(r+0.42m)/c includes the released electrical-length correction. The sign of open/short ordering is allowed to reverse; contrast uses its magnitude. Rate proxy = contrast^2*B/(2*ln2), the paper's asymptotic information-rate bound. Never label it measured throughput, packet success or guaranteed capacity.

Constants c=3e8m/s, Tamb290K,Tfw99K,Tbk55K, combined antenna gain28.37dB, B50MHz, rho magnitude1. All are taken from released model code except the authored frequency/range/phase grids below. Assume frequency-flat noise temperatures, gains and correlation phase across the scan. This is a modeling assumption, not a measured front-end response.

104planning scenarios:26nominal physical ranges0.30..0.80m in0.02m steps,4correlation phases0,pi/2,pi,3pi/2. Frequency scan33equally spaced50MHz-band centers spanning11GHz±466MHz, fitting within982MHz total span. Planning offsets17equally spaced points in±2mm. This finite planning grid is distinct from the evaluation offsets; no held-out measured data claim.

Policies, all frozen before outcome inspection:
1. Nominal best single: maximize proxy at nominal distance.
2. Robust single: maximize minimum proxy over the17planning offsets.
3. Robust pair: choose two distinct scan centers whose equally weighted average proxy maximizes its minimum over the17planning offsets. Equal time and one50MHz receiver preserve the same total observation-time budget. Primary pair applies1percent total retuning overhead; secondary pair0and5percent overhead are retained without choosing the best after evaluation.
4. Fixed center:11GHz single-band reference.
5. Adaptive oracle: best single center separately at each actual evaluation distance, with free perfect distance knowledge/retuning. This is an optimistic unavailable-at-deployment control.

Deterministic ties select lowest index or lexicographically first pair. No outcome-selected frequency subset. All policies share the same physical test points.

For each planning scenario, use PCG64 seeds2026121700+scenarioindex to generate128independent Uniform[-1,1] offsets; scale the same draws by1mm (inside design radius) and5mm (outside design radius).26*4*2*128=26624modeled evaluation points. Save every33frequency proxy curve, chosen bands and all policy rates; no lossy selection of success cases.

## Endpoints

Primary: pair1percent-overhead minus nominal-single model-outage fraction for±5mm evaluation. An outage means the proxy falls below25percent of that scenario's best nominal single proxy. This is a declared relative service target, not an observed application requirement or packet-outage probability. Average the104scenario fractions equally; also report pooled counts (same per-scenario sample count), fixes/regressions/ties and no-run failures.

Required trade-offs: mean proxy rate, paired changes relative to robust single and fixed center, candidate nominal-distance penalty,0/1/5percent overhead sensitivity,±1mm results and the adaptive oracle. Lower outage alone is not universal superiority. Report empirical rates in this finite model census; do not attach population/device confidence intervals. The synthetic sampling law and fixed input grid do not establish behavior of real deployments. No modification after the first collected outcomes.

## Checks, budget and application

Before the run, freeze complete inputs, scalar model and policy implementation. Authored sanity checks cover zero correlation, phase swapping, equal-temperature matched link, pair bounds and deterministic ties, without using the104study scenarios to tune a rule. After one-shot terminal collection, independent math.fsum/complex-phasor calculations check all source calibration rows and all878592frequency predictions; independent policy enumeration on all104planning cases and endpoint totals. Independent100point capacity quadrature as above. Preserve first failures; do not rerun first results to make a check pass.

CPU only; no model/GPU use, MATLAB/Octave unavailable locally. Whole run30minutes and peak process budget2GiB. Archive a terminal failure rather than silently restart. No original polar decoder run or laboratory measurement claimed. Source decode-example file refers to a273MB release asset; acquisition/decoding is outside this study, with no claim it was executed. Static source observations are separate from tested contributions.

Application: a saved-result frequency/distance review desk with actual measured reconstruction, capacity/BER plots, a33-band scan, finite two-band explanation, selected-policy rates/outage trade-offs and source-bound note/export. All104planning scenarios/two evaluation widths and complete observations retained. UI/Unslop guidance, native responsive/keyboard/editor/error/retry/export checks; explicit manual gaps. Curated fresh public history, original code/data notices, actual Pagesartifact/local/hosted verification, private unsent outreach and tracker/Excel update. No Gmail or outreach send.
