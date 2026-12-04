# COMPARISON (every arm vs BASE_L on paired seeds)

Speculative modeling only. No clinical claims. All parameters are assumed analog values (ASSUMPTIONS.md). `*` = 95% CI excludes 0. `stuck` = significant with the same sign in both seed halves (even-k and odd-k). Paired contrasts use the same tanks (cancer x seed x sponge OFF/ON).

## Stage 1: core exit arms (E1 to E5, controls, sweeps)

240 paired tanks per arm (24 seeds per cancer type x 5 cancer types x sponge OFF/ON). Stop rule: budget.

| arm | P(overt) [95% CI] | d overt vs BASE_L | P(fully cleared) | d cleared vs BASE_L | d dormant per tank | cells exiting per tank | mobilised cells that became overt (risk) | months to last live cell | class vs BASE_L | stuck outcomes |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE_L | 0.167 [0.125, 0.219] | ref | 0.567 | ref | ref (0.721) | 0 | 0 | 76.2 | ref | |
| SSTAR_L | 0.000 [-0.000, 0.016] | -0.167 [-0.214, -0.119]* | 0.558 | -0.008 [-0.034, +0.018] | +0.208 [+0.049, +0.367]* | 0.000 | 0.000 | 77.8 | hide/contain: overt down, archive up | overt_any |
| CTRL_NOEXIT | 0.150 [0.110, 0.201] | -0.017 [-0.040, +0.006] | 0.592 | +0.025 [+0.005, +0.045]* | -0.062 [-0.138, +0.013] | 0.000 | 0.100 | 76.1 | purge only: archive down or clearance up, overt n.s. | none |
| CTRL_SSTAR | 0.000 [-0.000, 0.016] | -0.167 [-0.214, -0.119]* | 0.558 | -0.008 [-0.034, +0.018] | +0.208 [+0.049, +0.367]* | 0.000 | 0.000 | 77.8 | hide/contain: overt down, archive up | overt_any |
| WRONGWAY | 0.000 [-0.000, 0.016] | -0.167 [-0.214, -0.119]* | 0.596 | +0.029 [-0.002, +0.061] | -0.025 [-0.168, +0.118] | 1.488 | 0.000 | 71.7 | hide: overt down, archive flat | overt_any |
| E1 | 0.138 [0.100, 0.187] | -0.029 [-0.056, -0.002]* | 0.637 | +0.071 [+0.038, +0.103]* | -0.279 [-0.402, -0.156]* | 1.708 | 0.017 | 70.9 | purge: overt down, archive down, clearance up | eliminated, n_dormant, reservoir |
| E2 | 0.138 [0.100, 0.187] | -0.029 [-0.058, +0.000] | 0.596 | +0.029 [+0.008, +0.051]* | -0.125 [-0.218, -0.032]* | 0.000 | 0.050 | 76.0 | purge only: archive down or clearance up, overt n.s. | none |
| E3 | 0.129 [0.093, 0.178] | -0.037 [-0.064, -0.011]* | 0.625 | +0.058 [+0.029, +0.088]* | -0.333 [-0.469, -0.198]* | 0.433 | 0.004 | 75.9 | purge: overt down, archive down, clearance up | eliminated, n_dormant |
| E4 | 0.154 [0.114, 0.205] | -0.013 [-0.037, +0.012] | 0.592 | +0.025 [+0.005, +0.045]* | -0.113 [-0.191, -0.034]* | 0.000 | 0.096 | 76.1 | purge only: archive down or clearance up, overt n.s. | none |
| E5 | 0.200 [0.154, 0.255] | +0.033 [-0.001, +0.068] | 0.592 | +0.025 [+0.002, +0.048]* | -0.225 [-0.337, -0.113]* | 0.000 | 0.188 | 76.2 | purge only: archive down or clearance up, overt n.s. | n_dormant |
| E1E2 | 0.117 [0.082, 0.163] | -0.050 [-0.080, -0.020]* | 0.654 | +0.087 [+0.052, +0.123]* | -0.379 [-0.520, -0.238]* | 1.875 | 0.004 | 70.4 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E1E3E4 | 0.108 [0.075, 0.154] | -0.058 [-0.090, -0.026]* | 0.671 | +0.104 [+0.065, +0.143]* | -0.425 [-0.582, -0.268]* | 1.821 | 0.000 | 71.0 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E1E5 | 0.133 [0.096, 0.182] | -0.033 [-0.064, -0.003]* | 0.646 | +0.079 [+0.045, +0.113]* | -0.346 [-0.482, -0.209]* | 1.913 | 0.046 | 70.7 | purge: overt down, archive down, clearance up | eliminated, n_dormant, reservoir |
| FULL | 0.117 [0.082, 0.163] | -0.050 [-0.080, -0.020]* | 0.671 | +0.104 [+0.065, +0.143]* | -0.471 [-0.641, -0.301]* | 1.837 | 0.008 | 71.2 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| CTRL_F10 | 0.163 [0.121, 0.214] | -0.004 [-0.012, +0.004] | 0.575 | +0.008 [-0.003, +0.020] | -0.029 [-0.065, +0.006] | 0.000 | 0.029 | 76.2 | no detectable effect | none |
| CTRL_F100 | 0.129 [0.093, 0.178] | -0.037 [-0.069, -0.006]* | 0.604 | +0.037 [+0.013, +0.062]* | -0.100 [-0.170, -0.030]* | 0.000 | 0.167 | 75.8 | purge: overt down, archive down, clearance up | eliminated |
| E1E2_F10 | 0.163 [0.121, 0.214] | -0.004 [-0.018, +0.010] | 0.588 | +0.021 [-0.001, +0.042] | -0.096 [-0.163, -0.029]* | 0.433 | 0.000 | 74.6 | purge only: archive down or clearance up, overt n.s. | none |
| E1E2_F100 | 0.000 [-0.000, 0.016] | -0.167 [-0.214, -0.119]* | 0.875 | +0.308 [+0.250, +0.367]* | -0.688 [-0.929, -0.446]* | 3.608 | 0.000 | 55.6 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| FULL_F0 | 0.167 [0.125, 0.219] | +0.000 [+0.000, +0.000] | 0.567 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 0.000 | 0.000 | 76.2 | no detectable effect | none |
| FULL_F10 | 0.163 [0.121, 0.214] | -0.004 [-0.018, +0.010] | 0.600 | +0.033 [+0.011, +0.056]* | -0.154 [-0.228, -0.080]* | 0.425 | 0.008 | 74.2 | purge only: archive down or clearance up, overt n.s. | eliminated, n_dormant, reservoir |
| FULL_F100 | 0.000 [-0.000, 0.016] | -0.167 [-0.214, -0.119]* | 0.879 | +0.312 [+0.254, +0.371]* | -0.713 [-0.958, -0.467]* | 3.354 | 0.000 | 59.3 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E1E2_C10 | 0.129 [0.093, 0.178] | -0.037 [-0.067, -0.008]* | 0.633 | +0.067 [+0.035, +0.098]* | -0.292 [-0.417, -0.166]* | 1.179 | 0.029 | 74.1 | purge: overt down, archive down, clearance up | eliminated, n_dormant |
| E1E2_C30 | 0.121 [0.085, 0.168] | -0.046 [-0.075, -0.017]* | 0.654 | +0.087 [+0.052, +0.123]* | -0.346 [-0.480, -0.211]* | 1.654 | 0.008 | 71.6 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E1E2_C90 | 0.113 [0.078, 0.159] | -0.054 [-0.085, -0.023]* | 0.662 | +0.096 [+0.059, +0.133]* | -0.417 [-0.580, -0.254]* | 2.046 | 0.004 | 69.2 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |

### Stage 1: arms read against the drive-only control (CTRL_NOEXIT), where the arm has the drive on

| arm | d overt | d fully cleared | d dormant | d cells exiting | d seeding risk | class vs control |
|---|---|---|---|---|---|---|
| CTRL_SSTAR | -0.150 [-0.195, -0.105]* | -0.033 [-0.061, -0.005]* | +0.271 [+0.111, +0.431]* | +0.000 [+0.000, +0.000] | -0.100 [-0.168, -0.032]* | hide/contain: overt down, archive up |
| WRONGWAY | -0.150 [-0.195, -0.105]* | +0.004 [-0.030, +0.038] | +0.037 [-0.089, +0.164] | +1.488 [+1.166, +1.809]* | -0.100 [-0.168, -0.032]* | hide: overt down, archive flat |
| E1 | -0.013 [-0.031, +0.006] | +0.046 [+0.019, +0.072]* | -0.217 [-0.324, -0.110]* | +1.708 [+1.333, +2.084]* | -0.083 [-0.149, -0.018]* | purge only: archive down or clearance up, overt n.s. |
| E2 | -0.013 [-0.031, +0.006] | +0.004 [-0.004, +0.012] | -0.062 [-0.151, +0.026] | +0.000 [+0.000, +0.000] | -0.050 [-0.104, +0.004] | purge only: archive down or clearance up, overt n.s. |
| E3 | -0.021 [-0.042, +0.001] | +0.033 [+0.011, +0.056]* | -0.271 [-0.378, -0.164]* | +0.433 [+0.272, +0.595]* | -0.096 [-0.164, -0.028]* | purge only: archive down or clearance up, overt n.s. |
| E4 | +0.004 [-0.010, +0.018] | +0.000 [-0.012, +0.012] | -0.050 [-0.104, +0.004] | +0.000 [+0.000, +0.000] | -0.004 [-0.031, +0.023] | no detectable effect |
| E5 | +0.050 [+0.018, +0.082]* | +0.000 [-0.012, +0.012] | -0.163 [-0.234, -0.091]* | +0.000 [+0.000, +0.000] | +0.087 [+0.027, +0.148]* | expose/feed: overt or archive up |
| E1E2 | -0.033 [-0.059, -0.008]* | +0.062 [+0.032, +0.093]* | -0.317 [-0.436, -0.198]* | +1.875 [+1.450, +2.300]* | -0.096 [-0.165, -0.027]* | purge: overt down, archive down, clearance up |
| E1E3E4 | -0.042 [-0.070, -0.014]* | +0.079 [+0.045, +0.113]* | -0.362 [-0.492, -0.233]* | +1.821 [+1.392, +2.249]* | -0.100 [-0.168, -0.032]* | purge: overt down, archive down, clearance up |
| E1E5 | -0.017 [-0.047, +0.014] | +0.054 [+0.025, +0.083]* | -0.283 [-0.427, -0.140]* | +1.913 [+1.464, +2.361]* | -0.054 [-0.127, +0.018] | purge only: archive down or clearance up, overt n.s. |
| FULL | -0.033 [-0.061, -0.005]* | +0.079 [+0.045, +0.113]* | -0.408 [-0.555, -0.261]* | +1.837 [+1.403, +2.272]* | -0.092 [-0.161, -0.022]* | purge: overt down, archive down, clearance up |
| CTRL_F10 | +0.013 [-0.009, +0.034] | -0.017 [-0.033, -0.000]* | +0.033 [-0.026, +0.092] | +0.000 [+0.000, +0.000] | -0.071 [-0.125, -0.017]* | no detectable effect |
| CTRL_F100 | -0.021 [-0.042, +0.001] | +0.013 [-0.002, +0.027] | -0.037 [-0.102, +0.027] | +0.000 [+0.000, +0.000] | +0.067 [-0.009, +0.142] | purge only: archive down or clearance up, overt n.s. |
| E1E2_F10 | +0.013 [-0.012, +0.037] | -0.004 [-0.029, +0.020] | -0.033 [-0.137, +0.070] | +0.433 [+0.318, +0.548]* | -0.100 [-0.168, -0.032]* | purge only: archive down or clearance up, overt n.s. |
| E1E2_F100 | -0.150 [-0.195, -0.105]* | +0.283 [+0.226, +0.340]* | -0.625 [-0.836, -0.414]* | +3.608 [+2.856, +4.361]* | -0.100 [-0.168, -0.032]* | purge: overt down, archive down, clearance up |
| FULL_F10 | +0.013 [-0.012, +0.037] | +0.008 [-0.018, +0.034] | -0.092 [-0.204, +0.021] | +0.425 [+0.313, +0.537]* | -0.092 [-0.161, -0.022]* | purge only: archive down or clearance up, overt n.s. |
| FULL_F100 | -0.150 [-0.195, -0.105]* | +0.287 [+0.230, +0.345]* | -0.650 [-0.866, -0.434]* | +3.354 [+2.649, +4.059]* | -0.100 [-0.168, -0.032]* | purge: overt down, archive down, clearance up |
| E1E2_C10 | -0.021 [-0.042, +0.001] | +0.042 [+0.016, +0.067]* | -0.229 [-0.337, -0.121]* | +1.179 [+0.906, +1.452]* | -0.071 [-0.132, -0.010]* | purge only: archive down or clearance up, overt n.s. |
| E1E2_C30 | -0.029 [-0.053, -0.005]* | +0.062 [+0.032, +0.093]* | -0.283 [-0.393, -0.173]* | +1.654 [+1.284, +2.024]* | -0.092 [-0.159, -0.024]* | purge: overt down, archive down, clearance up |
| E1E2_C90 | -0.037 [-0.064, -0.011]* | +0.071 [+0.038, +0.103]* | -0.354 [-0.487, -0.221]* | +2.046 [+1.580, +2.512]* | -0.096 [-0.165, -0.027]* | purge: overt down, archive down, clearance up |

### Stage 1: Universal Decomposition (R(C) = sum R(Ci) + R(I)); reference = CTRL_NOEXIT

Parts are each single component's change versus the reference; the whole is the combined arm's change; R(I) is the remainder (all cross-component effects) with its paired 95% CI. The parts-sum check compares sum of parts + R(I) with the whole (max absolute difference over tanks).

**Outcome: eliminated**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| WRONGWAY | E1 +0.046; E2 +0.004; E3 +0.033; CTRL_SSTAR -0.033 | +0.050 | -0.046 [-0.083, -0.009]* | +0.004 | OK (max diff 0.0e+00) |
| E1E2 | E1 +0.046; E2 +0.004 | +0.050 | +0.013 [-0.002, +0.027] | +0.062 | OK (max diff 0.0e+00) |
| E1E3E4 | E1 +0.046; E3 +0.033; E4 +0.000 | +0.079 | +0.000 [-0.023, +0.023] | +0.079 | OK (max diff 0.0e+00) |
| E1E5 | E1 +0.046; E5 +0.000 | +0.046 | +0.008 [-0.003, +0.020] | +0.054 | OK (max diff 0.0e+00) |
| FULL | E1 +0.046; E2 +0.004; E3 +0.033; E4 +0.000; E5 +0.000 | +0.083 | -0.004 [-0.036, +0.028] | +0.079 | OK (max diff 0.0e+00) |

**Outcome: overt_any**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| WRONGWAY | E1 -0.013; E2 -0.013; E3 -0.021; CTRL_SSTAR -0.150 | -0.196 | +0.046 [-0.004, +0.095] | -0.150 | OK (max diff 0.0e+00) |
| E1E2 | E1 -0.013; E2 -0.013 | -0.025 | -0.008 [-0.028, +0.012] | -0.033 | OK (max diff 0.0e+00) |
| E1E3E4 | E1 -0.013; E3 -0.021; E4 +0.004 | -0.029 | -0.013 [-0.040, +0.015] | -0.042 | OK (max diff 0.0e+00) |
| E1E5 | E1 -0.013; E5 +0.050 | +0.037 | -0.054 [-0.085, -0.023]* | -0.017 | OK (max diff 0.0e+00) |
| FULL | E1 -0.013; E2 -0.013; E3 -0.021; E4 +0.004; E5 +0.050 | +0.008 | -0.042 [-0.097, +0.014] | -0.033 | OK (max diff 0.0e+00) |

**Outcome: n_dormant**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| WRONGWAY | E1 -0.217; E2 -0.062; E3 -0.271; CTRL_SSTAR +0.271 | -0.279 | +0.317 [+0.069, +0.564]* | +0.037 | OK (max diff 0.0e+00) |
| E1E2 | E1 -0.217; E2 -0.062 | -0.279 | -0.037 [-0.135, +0.060] | -0.317 | OK (max diff 0.0e+00) |
| E1E3E4 | E1 -0.217; E3 -0.271; E4 -0.050 | -0.537 | +0.175 [+0.043, +0.307]* | -0.362 | OK (max diff 0.0e+00) |
| E1E5 | E1 -0.217; E5 -0.163 | -0.379 | +0.096 [-0.011, +0.203] | -0.283 | OK (max diff 0.0e+00) |
| FULL | E1 -0.217; E2 -0.062; E3 -0.271; E4 -0.050; E5 -0.163 | -0.762 | +0.354 [+0.131, +0.578]* | -0.408 | OK (max diff 0.0e+00) |

**Outcome: cells_exiting**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| WRONGWAY | E1 +1.708; E2 +0.000; E3 +0.433; CTRL_SSTAR +0.000 | +2.142 | -0.654 [-0.882, -0.427]* | +1.488 | OK (max diff 0.0e+00) |
| E1E2 | E1 +1.708; E2 +0.000 | +1.708 | +0.167 [+0.084, +0.249]* | +1.875 | OK (max diff 0.0e+00) |
| E1E3E4 | E1 +1.708; E3 +0.433; E4 +0.000 | +2.142 | -0.321 [-0.447, -0.195]* | +1.821 | OK (max diff 0.0e+00) |
| E1E5 | E1 +1.708; E5 +0.000 | +1.708 | +0.204 [+0.079, +0.329]* | +1.913 | OK (max diff 0.0e+00) |
| FULL | E1 +1.708; E2 +0.000; E3 +0.433; E4 +0.000; E5 +0.000 | +2.142 | -0.304 [-0.436, -0.172]* | +1.837 | OK (max diff 0.0e+00) |

**Outcome: mob_seeded_overt**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| WRONGWAY | E1 -0.083; E2 -0.050; E3 -0.096; CTRL_SSTAR -0.100 | -0.329 | +0.229 [+0.051, +0.407]* | -0.100 | OK (max diff 0.0e+00) |
| E1E2 | E1 -0.083; E2 -0.050 | -0.133 | +0.037 [-0.015, +0.090] | -0.096 | OK (max diff 0.0e+00) |
| E1E3E4 | E1 -0.083; E3 -0.096; E4 -0.004 | -0.183 | +0.083 [-0.003, +0.169] | -0.100 | OK (max diff 0.0e+00) |
| E1E5 | E1 -0.083; E5 +0.087 | +0.004 | -0.058 [-0.111, -0.006]* | -0.054 | OK (max diff 0.0e+00) |
| FULL | E1 -0.083; E2 -0.050; E3 -0.096; E4 -0.004; E5 +0.087 | -0.146 | +0.054 [-0.111, +0.219] | -0.092 | OK (max diff 0.0e+00) |

### Per-arm route counts (mean per tank)

| arm | sink | drain | lure | swab | meeting | detect | seen venting | drive leaves | swab escapes | woken leave | woken colonise | vents | sab windows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BASE_L | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| SSTAR_L | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CTRL_NOEXIT | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.625 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CTRL_SSTAR | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| WRONGWAY | 1.488 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1 | 1.708 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.338 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.400 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E3 | 0.000 | 0.433 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.312 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.529 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.508 | 0.000 | 0.675 | 0.296 | 0.000 | 0.000 |
| E1E2 | 1.875 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E3E4 | 1.021 | 0.200 | 0.600 | 0.000 | 0.000 | 0.000 | 0.000 | 0.129 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E5 | 1.913 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.300 | 0.000 | 0.346 | 0.171 | 0.000 | 0.000 |
| FULL | 1.071 | 0.108 | 0.658 | 0.000 | 0.000 | 0.000 | 0.000 | 0.092 | 0.000 | 0.121 | 0.042 | 0.000 | 0.000 |
| CTRL_F10 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.117 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CTRL_F100 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1.179 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E2_F10 | 0.433 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.058 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E2_F100 | 3.608 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.233 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| FULL_F0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| FULL_F10 | 0.250 | 0.021 | 0.154 | 0.000 | 0.000 | 0.000 | 0.000 | 0.029 | 0.000 | 0.058 | 0.021 | 0.000 | 0.000 |
| FULL_F100 | 2.042 | 0.121 | 1.192 | 0.000 | 0.000 | 0.000 | 0.000 | 0.092 | 0.000 | 0.104 | 0.025 | 0.000 | 0.000 |
| E1E2_C10 | 1.179 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E2_C30 | 1.654 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.229 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1E2_C90 | 2.046 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.121 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Stage 2: E7 swab and Among-Us analogy arms

160 paired tanks per arm (16 seeds per cancer type x 5 cancer types x sponge OFF/ON). Stop rule: budget.

| arm | P(overt) [95% CI] | d overt vs BASE_L | P(fully cleared) | d cleared vs BASE_L | d dormant per tank | cells exiting per tank | mobilised cells that became overt (risk) | months to last live cell | class vs BASE_L | stuck outcomes |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE_L | 0.181 [0.129, 0.248] | ref | 0.544 | ref | ref (0.875) | 0 | 0 | 80.9 | ref | |
| SSTAR_L | 0.000 [-0.000, 0.023] | -0.181 [-0.241, -0.121]* | 0.531 | -0.013 [-0.037, +0.012] | +0.225 [+0.019, +0.431]* | 0.000 | 0.000 | 82.4 | hide/contain: overt down, archive up | overt_any |
| CTRL_NOEXIT | 0.163 [0.113, 0.227] | -0.019 [-0.046, +0.009] | 0.562 | +0.019 [-0.002, +0.040] | -0.087 [-0.192, +0.017] | 0.000 | 0.075 | 80.7 | purge only: archive down or clearance up, overt n.s. | none |
| CTRL_SSTAR | 0.000 [-0.000, 0.023] | -0.181 [-0.241, -0.121]* | 0.531 | -0.013 [-0.037, +0.012] | +0.225 [+0.019, +0.431]* | 0.000 | 0.000 | 82.4 | hide/contain: overt down, archive up | overt_any |
| E1 | 0.150 [0.103, 0.213] | -0.031 [-0.068, +0.005] | 0.625 | +0.081 [+0.039, +0.124]* | -0.325 [-0.495, -0.155]* | 1.969 | 0.019 | 73.3 | purge only: archive down or clearance up, overt n.s. | eliminated, n_dormant, reservoir |
| E2 | 0.144 [0.098, 0.206] | -0.037 [-0.076, +0.001] | 0.569 | +0.025 [+0.001, +0.049]* | -0.175 [-0.307, -0.043]* | 0.000 | 0.031 | 80.6 | purge only: archive down or clearance up, overt n.s. | none |
| E4 | 0.163 [0.113, 0.227] | -0.019 [-0.051, +0.014] | 0.562 | +0.019 [-0.002, +0.040] | -0.131 [-0.239, -0.024]* | 0.000 | 0.081 | 80.7 | purge only: archive down or clearance up, overt n.s. | none |
| E7 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.662 | +0.119 [+0.068, +0.169]* | -0.469 [-0.688, -0.250]* | 0.713 | 0.000 | 80.0 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_N1_C50 | 0.013 [0.003, 0.044] | -0.169 [-0.230, -0.108]* | 0.650 | +0.106 [+0.058, +0.154]* | -0.438 [-0.637, -0.238]* | 0.662 | 0.000 | 80.0 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_N4_C50 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.675 | +0.131 [+0.079, +0.184]* | -0.500 [-0.714, -0.286]* | 0.769 | 0.000 | 79.3 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_N2_C25 | 0.013 [0.003, 0.044] | -0.169 [-0.227, -0.111]* | 0.644 | +0.100 [+0.053, +0.147]* | -0.431 [-0.624, -0.238]* | 0.675 | 0.000 | 79.8 | purge: overt down, archive down, clearance up | overt_any, n_dormant |
| E7_N2_C100 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.650 | +0.106 [+0.058, +0.154]* | -0.481 [-0.696, -0.266]* | 0.725 | 0.000 | 79.9 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_N4_C100 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.675 | +0.131 [+0.079, +0.184]* | -0.500 [-0.716, -0.284]* | 0.769 | 0.000 | 79.3 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_E2 | 0.000 [-0.000, 0.023] | -0.181 [-0.241, -0.121]* | 0.719 | +0.175 [+0.116, +0.234]* | -0.694 [-0.977, -0.410]* | 2.444 | 0.000 | 70.5 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_E4 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.713 | +0.169 [+0.111, +0.227]* | -0.637 [-0.896, -0.379]* | 2.231 | 0.000 | 73.0 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| E7_E2E4 | 0.006 [0.001, 0.035] | -0.175 [-0.234, -0.116]* | 0.725 | +0.181 [+0.121, +0.241]* | -0.688 [-0.970, -0.405]* | 2.263 | 0.006 | 72.7 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| AU_VENT | 0.163 [0.113, 0.227] | -0.019 [-0.055, +0.018] | 0.588 | +0.044 [+0.012, +0.076]* | -0.281 [-0.420, -0.142]* | 0.000 | 0.044 | 80.2 | purge only: archive down or clearance up, overt n.s. | n_dormant |
| AU_DETECT | 0.138 [0.093, 0.199] | -0.044 [-0.084, -0.004]* | 0.613 | +0.069 [+0.026, +0.112]* | -0.325 [-0.512, -0.138]* | 0.000 | 0.006 | 77.9 | purge: overt down, archive down, clearance up | eliminated, n_dormant, reservoir |
| AU_TASKS | 0.169 [0.119, 0.234] | -0.013 [-0.043, +0.018] | 0.619 | +0.075 [+0.034, +0.116]* | -0.319 [-0.478, -0.159]* | 0.000 | 0.075 | 77.6 | purge only: archive down or clearance up, overt n.s. | eliminated, n_dormant, reservoir |
| AU_MEETING | 0.106 [0.067, 0.164] | -0.075 [-0.119, -0.031]* | 0.600 | +0.056 [+0.020, +0.092]* | -0.244 [-0.388, -0.100]* | 0.000 | 0.013 | 78.7 | purge: overt down, archive down, clearance up | eliminated, n_dormant, reservoir |
| AU_SABOTAGE | 0.156 [0.108, 0.220] | -0.025 [-0.055, +0.005] | 0.556 | +0.013 [-0.012, +0.037] | -0.075 [-0.173, +0.023] | 0.000 | 0.081 | 81.3 | no detectable effect | none |
| AU_GHOST | 0.163 [0.113, 0.227] | -0.019 [-0.046, +0.009] | 0.562 | +0.019 [-0.002, +0.040] | -0.087 [-0.192, +0.017] | 0.000 | 0.075 | 80.7 | purge only: archive down or clearance up, overt n.s. | none |
| AU_CAMERAS | 0.163 [0.113, 0.227] | -0.019 [-0.046, +0.009] | 0.562 | +0.019 [-0.002, +0.040] | -0.087 [-0.192, +0.017] | 0.000 | 0.075 | 80.7 | purge only: archive down or clearance up, overt n.s. | none |
| AU_VENT_E1 | 0.106 [0.067, 0.164] | -0.075 [-0.119, -0.031]* | 0.656 | +0.113 [+0.063, +0.162]* | -0.519 [-0.756, -0.281]* | 2.206 | 0.006 | 72.4 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| AU_GHOST_E1 | 0.150 [0.103, 0.213] | -0.031 [-0.068, +0.005] | 0.625 | +0.081 [+0.039, +0.124]* | -0.325 [-0.495, -0.155]* | 1.969 | 0.019 | 73.3 | purge only: archive down or clearance up, overt n.s. | eliminated, n_dormant, reservoir |
| AU_CREW | 0.050 [0.026, 0.096] | -0.131 [-0.187, -0.076]* | 0.675 | +0.131 [+0.079, +0.184]* | -0.494 [-0.730, -0.257]* | 0.000 | 0.000 | 73.7 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| AU_ALL | 0.025 [0.010, 0.063] | -0.156 [-0.213, -0.100]* | 0.700 | +0.156 [+0.100, +0.213]* | -0.631 [-0.925, -0.337]* | 1.856 | 0.000 | 68.4 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |
| AU_ALL_DOORS | 0.000 [-0.000, 0.023] | -0.181 [-0.241, -0.121]* | 0.650 | +0.106 [+0.052, +0.160]* | -0.400 [-0.651, -0.149]* | 1.462 | 0.000 | 71.2 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant |
| E7_AU_ALL | 0.000 [-0.000, 0.023] | -0.181 [-0.241, -0.121]* | 0.762 | +0.219 [+0.154, +0.283]* | -0.756 [-1.080, -0.433]* | 2.131 | 0.000 | 66.0 | purge: overt down, archive down, clearance up | overt_any, eliminated, n_dormant, reservoir |

### Stage 2: arms read against the drive-only control (CTRL_NOEXIT), where the arm has the drive on

| arm | d overt | d fully cleared | d dormant | d cells exiting | d seeding risk | class vs control |
|---|---|---|---|---|---|---|
| CTRL_SSTAR | -0.163 [-0.220, -0.105]* | -0.031 [-0.058, -0.004]* | +0.312 [+0.118, +0.507]* | +0.000 [+0.000, +0.000] | -0.075 [-0.139, -0.011]* | hide/contain: overt down, archive up |
| E1 | -0.013 [-0.037, +0.012] | +0.062 [+0.025, +0.100]* | -0.237 [-0.382, -0.093]* | +1.969 [+1.485, +2.453]* | -0.056 [-0.117, +0.005] | purge only: archive down or clearance up, overt n.s. |
| E2 | -0.019 [-0.046, +0.009] | +0.006 [-0.006, +0.018] | -0.087 [-0.213, +0.038] | +0.000 [+0.000, +0.000] | -0.044 [-0.110, +0.022] | purge only: archive down or clearance up, overt n.s. |
| E4 | +0.000 [-0.017, +0.017] | +0.000 [+0.000, +0.000] | -0.044 [-0.116, +0.029] | +0.000 [+0.000, +0.000] | +0.006 [-0.006, +0.018] | no detectable effect |
| E7 | -0.156 [-0.213, -0.100]* | +0.100 [+0.053, +0.147]* | -0.381 [-0.603, -0.159]* | +0.713 [+0.452, +0.973]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_N1_C50 | -0.150 [-0.208, -0.092]* | +0.087 [+0.044, +0.131]* | -0.350 [-0.548, -0.152]* | +0.662 [+0.413, +0.912]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_N4_C50 | -0.156 [-0.213, -0.100]* | +0.113 [+0.063, +0.162]* | -0.412 [-0.624, -0.201]* | +0.769 [+0.498, +1.040]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_N2_C25 | -0.150 [-0.206, -0.094]* | +0.081 [+0.039, +0.124]* | -0.344 [-0.537, -0.150]* | +0.675 [+0.425, +0.925]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_N2_C100 | -0.156 [-0.213, -0.100]* | +0.087 [+0.044, +0.131]* | -0.394 [-0.610, -0.177]* | +0.725 [+0.449, +1.001]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_N4_C100 | -0.156 [-0.213, -0.100]* | +0.113 [+0.063, +0.162]* | -0.412 [-0.631, -0.194]* | +0.769 [+0.491, +1.046]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_E2 | -0.163 [-0.220, -0.105]* | +0.156 [+0.100, +0.213]* | -0.606 [-0.848, -0.364]* | +2.444 [+1.814, +3.074]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_E4 | -0.156 [-0.213, -0.100]* | +0.150 [+0.094, +0.206]* | -0.550 [-0.771, -0.329]* | +2.231 [+1.645, +2.818]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_E2E4 | -0.156 [-0.213, -0.100]* | +0.163 [+0.105, +0.220]* | -0.600 [-0.839, -0.361]* | +2.263 [+1.669, +2.856]* | -0.069 [-0.134, -0.003]* | purge: overt down, archive down, clearance up |
| AU_VENT | +0.000 [-0.030, +0.030] | +0.025 [+0.001, +0.049]* | -0.194 [-0.334, -0.053]* | +0.000 [+0.000, +0.000] | -0.031 [-0.085, +0.022] | purge only: archive down or clearance up, overt n.s. |
| AU_DETECT | -0.025 [-0.055, +0.005] | +0.050 [+0.012, +0.088]* | -0.237 [-0.375, -0.100]* | +0.000 [+0.000, +0.000] | -0.069 [-0.132, -0.006]* | purge only: archive down or clearance up, overt n.s. |
| AU_TASKS | +0.006 [-0.006, +0.018] | +0.056 [+0.020, +0.092]* | -0.231 [-0.390, -0.073]* | +0.000 [+0.000, +0.000] | +0.000 [-0.017, +0.017] | purge only: archive down or clearance up, overt n.s. |
| AU_MEETING | -0.056 [-0.092, -0.020]* | +0.037 [+0.008, +0.067]* | -0.156 [-0.277, -0.035]* | +0.000 [+0.000, +0.000] | -0.062 [-0.124, -0.001]* | purge: overt down, archive down, clearance up |
| AU_SABOTAGE | -0.006 [-0.018, +0.006] | -0.006 [-0.018, +0.006] | +0.013 [-0.037, +0.062] | +0.000 [+0.000, +0.000] | +0.006 [-0.015, +0.028] | no detectable effect |
| AU_GHOST | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no detectable effect |
| AU_CAMERAS | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no detectable effect |
| AU_VENT_E1 | -0.056 [-0.096, -0.016]* | +0.094 [+0.048, +0.139]* | -0.431 [-0.621, -0.241]* | +2.206 [+1.644, +2.769]* | -0.069 [-0.129, -0.008]* | purge: overt down, archive down, clearance up |
| AU_GHOST_E1 | -0.013 [-0.037, +0.012] | +0.062 [+0.025, +0.100]* | -0.237 [-0.382, -0.093]* | +1.969 [+1.485, +2.453]* | -0.056 [-0.117, +0.005] | purge only: archive down or clearance up, overt n.s. |
| AU_CREW | -0.113 [-0.162, -0.063]* | +0.113 [+0.063, +0.162]* | -0.406 [-0.590, -0.222]* | +0.000 [+0.000, +0.000] | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| AU_ALL | -0.138 [-0.191, -0.084]* | +0.138 [+0.084, +0.191]* | -0.544 [-0.784, -0.304]* | +1.856 [+1.402, +2.310]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| AU_ALL_DOORS | -0.163 [-0.220, -0.105]* | +0.087 [+0.037, +0.138]* | -0.312 [-0.512, -0.113]* | +1.462 [+1.119, +1.806]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |
| E7_AU_ALL | -0.163 [-0.220, -0.105]* | +0.200 [+0.138, +0.262]* | -0.669 [-0.944, -0.393]* | +2.131 [+1.592, +2.671]* | -0.075 [-0.139, -0.011]* | purge: overt down, archive down, clearance up |

### Stage 2: Universal Decomposition (R(C) = sum R(Ci) + R(I)); reference = CTRL_NOEXIT

Parts are each single component's change versus the reference; the whole is the combined arm's change; R(I) is the remainder (all cross-component effects) with its paired 95% CI. The parts-sum check compares sum of parts + R(I) with the whole (max absolute difference over tanks).

**Outcome: eliminated**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| E7_E2 | E7 +0.100; E1 +0.062; E2 +0.006 | +0.169 | -0.013 [-0.047, +0.022] | +0.156 | OK (max diff 0.0e+00) |
| E7_E4 | E7 +0.100; E1 +0.062; E4 +0.000 | +0.163 | -0.013 [-0.047, +0.022] | +0.150 | OK (max diff 0.0e+00) |
| E7_E2E4 | E7 +0.100; E1 +0.062; E2 +0.006; E4 +0.000 | +0.169 | -0.006 [-0.043, +0.031] | +0.163 | OK (max diff 0.0e+00) |
| AU_VENT_E1 | E1 +0.062; AU_VENT +0.025 | +0.087 | +0.006 [-0.006, +0.018] | +0.094 | OK (max diff 0.0e+00) |
| AU_GHOST_E1 | E1 +0.062; AU_GHOST +0.000 | +0.062 | +0.000 [+0.000, +0.000] | +0.062 | OK (max diff 0.0e+00) |
| AU_CREW | AU_DETECT +0.050; AU_TASKS +0.056; AU_MEETING +0.037 | +0.144 | -0.031 [-0.079, +0.016] | +0.113 | OK (max diff 0.0e+00) |
| AU_ALL | E1 +0.062; AU_VENT +0.025; AU_GHOST +0.000; AU_DETECT +0.050; AU_TASKS +0.056; AU_MEETING +0.037; AU_SABOTAGE -0.006 | +0.225 | -0.087 [-0.162, -0.013]* | +0.138 | OK (max diff 0.0e+00) |
| AU_ALL_DOORS | E1 +0.062; AU_VENT +0.025; AU_GHOST +0.000; AU_DETECT +0.050; AU_TASKS +0.056; AU_MEETING +0.037; AU_SABOTAGE -0.006; CTRL_SSTAR -0.031 | +0.194 | -0.106 [-0.198, -0.015]* | +0.087 | OK (max diff 0.0e+00) |
| E7_AU_ALL | E7 +0.100; AU_ALL +0.138 | +0.237 | -0.037 [-0.076, +0.001] | +0.200 | OK (max diff 0.0e+00) |

**Outcome: overt_any**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| E7_E2 | E7 -0.156; E1 -0.013; E2 -0.019 | -0.188 | +0.025 [-0.021, +0.071] | -0.163 | OK (max diff 0.0e+00) |
| E7_E4 | E7 -0.156; E1 -0.013; E4 +0.000 | -0.169 | +0.013 [-0.022, +0.047] | -0.156 | OK (max diff 0.0e+00) |
| E7_E2E4 | E7 -0.156; E1 -0.013; E2 -0.019; E4 +0.000 | -0.188 | +0.031 [-0.027, +0.090] | -0.156 | OK (max diff 0.0e+00) |
| AU_VENT_E1 | E1 -0.013; AU_VENT +0.000 | -0.013 | -0.044 [-0.080, -0.008]* | -0.056 | OK (max diff 0.0e+00) |
| AU_GHOST_E1 | E1 -0.013; AU_GHOST +0.000 | -0.013 | +0.000 [+0.000, +0.000] | -0.013 | OK (max diff 0.0e+00) |
| AU_CREW | AU_DETECT -0.025; AU_TASKS +0.006; AU_MEETING -0.056 | -0.075 | -0.037 [-0.080, +0.005] | -0.113 | OK (max diff 0.0e+00) |
| AU_ALL | E1 -0.013; AU_VENT +0.000; AU_GHOST +0.000; AU_DETECT -0.025; AU_TASKS +0.006; AU_MEETING -0.056; AU_SABOTAGE -0.006 | -0.094 | -0.044 [-0.120, +0.033] | -0.138 | OK (max diff 0.0e+00) |
| AU_ALL_DOORS | E1 -0.013; AU_VENT +0.000; AU_GHOST +0.000; AU_DETECT -0.025; AU_TASKS +0.006; AU_MEETING -0.056; AU_SABOTAGE -0.006; CTRL_SSTAR -0.163 | -0.256 | +0.094 [+0.000, +0.187]* | -0.163 | OK (max diff 0.0e+00) |
| E7_AU_ALL | E7 -0.156; AU_ALL -0.138 | -0.294 | +0.131 [+0.079, +0.184]* | -0.163 | OK (max diff 0.0e+00) |

**Outcome: n_dormant**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| E7_E2 | E7 -0.381; E1 -0.237; E2 -0.087 | -0.706 | +0.100 [-0.239, +0.439] | -0.606 | OK (max diff 0.0e+00) |
| E7_E4 | E7 -0.381; E1 -0.237; E4 -0.044 | -0.662 | +0.113 [-0.175, +0.400] | -0.550 | OK (max diff 0.0e+00) |
| E7_E2E4 | E7 -0.381; E1 -0.237; E2 -0.087; E4 -0.044 | -0.750 | +0.150 [-0.248, +0.548] | -0.600 | OK (max diff 0.0e+00) |
| AU_VENT_E1 | E1 -0.237; AU_VENT -0.194 | -0.431 | +0.000 [-0.193, +0.193] | -0.431 | OK (max diff 0.0e+00) |
| AU_GHOST_E1 | E1 -0.237; AU_GHOST +0.000 | -0.237 | +0.000 [+0.000, +0.000] | -0.237 | OK (max diff 0.0e+00) |
| AU_CREW | AU_DETECT -0.237; AU_TASKS -0.231; AU_MEETING -0.156 | -0.625 | +0.219 [-0.065, +0.503] | -0.406 | OK (max diff 0.0e+00) |
| AU_ALL | E1 -0.237; AU_VENT -0.194; AU_GHOST +0.000; AU_DETECT -0.237; AU_TASKS -0.231; AU_MEETING -0.156; AU_SABOTAGE +0.013 | -1.044 | +0.500 [-0.040, +1.040] | -0.544 | OK (max diff 0.0e+00) |
| AU_ALL_DOORS | E1 -0.237; AU_VENT -0.194; AU_GHOST +0.000; AU_DETECT -0.237; AU_TASKS -0.231; AU_MEETING -0.156; AU_SABOTAGE +0.013; CTRL_SSTAR +0.312 | -0.731 | +0.419 [-0.184, +1.021] | -0.312 | OK (max diff 0.0e+00) |
| E7_AU_ALL | E7 -0.381; AU_ALL -0.544 | -0.925 | +0.256 [+0.069, +0.444]* | -0.669 | OK (max diff 0.0e+00) |

**Outcome: cells_exiting**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| E7_E2 | E7 +0.713; E1 +1.969; E2 +0.000 | +2.681 | -0.237 [-0.408, -0.067]* | +2.444 | OK (max diff 0.0e+00) |
| E7_E4 | E7 +0.713; E1 +1.969; E4 +0.000 | +2.681 | -0.450 [-0.645, -0.255]* | +2.231 | OK (max diff 0.0e+00) |
| E7_E2E4 | E7 +0.713; E1 +1.969; E2 +0.000; E4 +0.000 | +2.681 | -0.419 [-0.620, -0.217]* | +2.263 | OK (max diff 0.0e+00) |
| AU_VENT_E1 | E1 +1.969; AU_VENT +0.000 | +1.969 | +0.237 [+0.093, +0.382]* | +2.206 | OK (max diff 0.0e+00) |
| AU_GHOST_E1 | E1 +1.969; AU_GHOST +0.000 | +1.969 | +0.000 [+0.000, +0.000] | +1.969 | OK (max diff 0.0e+00) |
| AU_CREW | AU_DETECT +0.000; AU_TASKS +0.000; AU_MEETING +0.000 | +0.000 | +0.000 [+0.000, +0.000] | +0.000 | OK (max diff 0.0e+00) |
| AU_ALL | E1 +1.969; AU_VENT +0.000; AU_GHOST +0.000; AU_DETECT +0.000; AU_TASKS +0.000; AU_MEETING +0.000; AU_SABOTAGE +0.000 | +1.969 | -0.113 [-0.295, +0.070] | +1.856 | OK (max diff 0.0e+00) |
| AU_ALL_DOORS | E1 +1.969; AU_VENT +0.000; AU_GHOST +0.000; AU_DETECT +0.000; AU_TASKS +0.000; AU_MEETING +0.000; AU_SABOTAGE +0.000; CTRL_SSTAR +0.000 | +1.969 | -0.506 [-0.725, -0.288]* | +1.462 | OK (max diff 0.0e+00) |
| E7_AU_ALL | E7 +0.713; AU_ALL +1.856 | +2.569 | -0.438 [-0.601, -0.274]* | +2.131 | OK (max diff 0.0e+00) |

**Outcome: mob_seeded_overt**

| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |
|---|---|---|---|---|---|
| E7_E2 | E7 -0.075; E1 -0.056; E2 -0.044 | -0.175 | +0.100 [-0.019, +0.219] | -0.075 | OK (max diff 0.0e+00) |
| E7_E4 | E7 -0.075; E1 -0.056; E4 +0.006 | -0.125 | +0.050 [-0.015, +0.115] | -0.075 | OK (max diff 0.0e+00) |
| E7_E2E4 | E7 -0.075; E1 -0.056; E2 -0.044; E4 +0.006 | -0.169 | +0.100 [-0.024, +0.224] | -0.069 | OK (max diff 0.0e+00) |
| AU_VENT_E1 | E1 -0.056; AU_VENT -0.031 | -0.087 | +0.019 [-0.035, +0.072] | -0.069 | OK (max diff 0.0e+00) |
| AU_GHOST_E1 | E1 -0.056; AU_GHOST +0.000 | -0.056 | +0.000 [+0.000, +0.000] | -0.056 | OK (max diff 0.0e+00) |
| AU_CREW | AU_DETECT -0.069; AU_TASKS +0.000; AU_MEETING -0.062 | -0.131 | +0.056 [-0.016, +0.128] | -0.075 | OK (max diff 0.0e+00) |
| AU_ALL | E1 -0.056; AU_VENT -0.031; AU_GHOST +0.000; AU_DETECT -0.069; AU_TASKS +0.000; AU_MEETING -0.062; AU_SABOTAGE +0.006 | -0.212 | +0.138 [-0.042, +0.317] | -0.075 | OK (max diff 0.0e+00) |
| AU_ALL_DOORS | E1 -0.056; AU_VENT -0.031; AU_GHOST +0.000; AU_DETECT -0.069; AU_TASKS +0.000; AU_MEETING -0.062; AU_SABOTAGE +0.006; CTRL_SSTAR -0.075 | -0.287 | +0.212 [-0.029, +0.454] | -0.075 | OK (max diff 0.0e+00) |
| E7_AU_ALL | E7 -0.075; AU_ALL -0.075 | -0.150 | +0.075 [+0.011, +0.139]* | -0.075 | OK (max diff 0.0e+00) |

### Per-arm route counts (mean per tank)

| arm | sink | drain | lure | swab | meeting | detect | seen venting | drive leaves | swab escapes | woken leave | woken colonise | vents | sab windows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BASE_L | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| SSTAR_L | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CTRL_NOEXIT | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.650 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CTRL_SSTAR | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E1 | 1.969 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.369 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.375 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.569 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7 | 0.000 | 0.000 | 0.000 | 0.713 | 0.000 | 0.000 | 0.000 | 0.219 | 0.425 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_N1_C50 | 0.000 | 0.000 | 0.000 | 0.662 | 0.000 | 0.000 | 0.000 | 0.263 | 0.500 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_N4_C50 | 0.000 | 0.000 | 0.000 | 0.769 | 0.000 | 0.000 | 0.000 | 0.219 | 0.450 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_N2_C25 | 0.000 | 0.000 | 0.000 | 0.675 | 0.000 | 0.000 | 0.000 | 0.269 | 0.400 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_N2_C100 | 0.000 | 0.000 | 0.000 | 0.725 | 0.000 | 0.000 | 0.000 | 0.212 | 0.469 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_N4_C100 | 0.000 | 0.000 | 0.000 | 0.769 | 0.000 | 0.000 | 0.000 | 0.206 | 0.425 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_E2 | 2.050 | 0.000 | 0.000 | 0.394 | 0.000 | 0.000 | 0.000 | 0.106 | 0.312 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_E4 | 1.144 | 0.000 | 0.675 | 0.412 | 0.000 | 0.000 | 0.000 | 0.131 | 0.300 | 0.000 | 0.000 | 0.000 | 0.000 |
| E7_E2E4 | 1.150 | 0.000 | 0.738 | 0.375 | 0.000 | 0.000 | 0.000 | 0.100 | 0.281 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_VENT | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.269 | 0.281 | 0.000 | 0.000 | 0.000 | 1.944 | 0.000 |
| AU_DETECT | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1.238 | 0.000 | 0.356 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_TASKS | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.581 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_MEETING | 0.000 | 0.000 | 0.000 | 0.000 | 0.844 | 0.000 | 0.000 | 0.525 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_SABOTAGE | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.719 | 0.000 | 0.000 | 0.000 | 0.000 | 4.900 |
| AU_GHOST | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.650 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_CAMERAS | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.650 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_VENT_E1 | 2.206 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.069 | 0.100 | 0.000 | 0.000 | 0.000 | 0.637 | 0.000 |
| AU_GHOST_E1 | 1.969 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.369 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_CREW | 0.000 | 0.000 | 0.000 | 0.000 | 0.550 | 1.000 | 0.000 | 0.281 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AU_ALL | 1.856 | 0.000 | 0.000 | 0.000 | 0.438 | 0.263 | 0.050 | 0.094 | 0.000 | 0.000 | 0.000 | 0.506 | 4.900 |
| AU_ALL_DOORS | 1.462 | 0.000 | 0.000 | 0.000 | 0.406 | 0.425 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 4.900 |
| E7_AU_ALL | 1.800 | 0.000 | 0.000 | 0.331 | 0.350 | 0.250 | 0.025 | 0.056 | 0.212 | 0.000 | 0.000 | 0.263 | 4.900 |

