# TV1 final fixes (coverage / baselines / k-MR / meta-metrics)

| File | Change | Why |
|---|---|---|
| metrics/baselines/c_random.py | C_random / random_baseline = seeded U(0,1) per suite (seed = telemetry["random_seed"], default 0) | k/N was constant at fixed k, so tau was always 0 and it was not a random baseline (paper IV-A) |
| metrics/baselines/c_size.py (new) | C_size = k/N | keeps the old size proxy under an honest name |
| metrics/coverage/mt_coverage_suite.py (new) | MTcov_suite: geometric mean over the MRs present in the suite | MTcov (pool MRs) is 0 for every m < M suite, so Figure 2 is impossible with it; MTcov kept unchanged |
| metrics/fault/ms_mt_rel_strict.py (new) | MS_mt_rel_strict on kill & ~crash | the paper's ground truth (IV-C); MS_mt_rel is non-strict |
| meta_metrics/binary_outcome/per_fault.py (new) | per-fault point-/rank-biserial + suite_fault_matrix | Just et al. label each (suite, fault); the aggregate label is constant with many faults |
| metrics/coverage/c_branch.py | docstring fixed | cut-off text |
| tests/metrics/test_metrics.py | C_random test updated, C_size test added | behaviour change |
| tests/metrics/test_tv1_final.py (new) | tests for all of the above | |

Unchanged on purpose: C_line/C_branch/C_func, k-MR (faithful to Fu et al.), association and
size_control meta-metrics, mc_hit (artifact option, keep labelled "adapted").

Experiment-script rules (not library changes):
- Registered meta-metrics return 0.0 on degenerate input (constant score or ground truth).
  The experiment script must report those cells as NaN / "—", never as tau = 0.
- Delta-tau: mteval.meta_metrics.paired_delta_tau(score, cov_line, gt) (suites resampled jointly).
- Partial Kendall given cov_line: partial_kendall(score, gt, cov_line).
- Set telemetry["random_seed"] = experiment seed before scoring C_random.
- Ground truth: MS_mt_rel_strict (main), MS_mt_min and MS_mt as checks.
