# Results

Dataset: seed 0, 10,000 problems, id `377d9883` (first 8 hex digits of the SHA-256 of `dataset.jsonl`).

## qwen3:0.6b-fp16, thinking off

Ollama 0.40.19, RTX 2060 6 GB, `--max-tokens 2048`, 4,096-token context. Problems run: 9,997 of 10,000.
The first 100 were run one request at a time and the rest with 4 parallel requests.

| Metric | Score |
|---|---|
| Problems fully correct | 17 / 9,997 (0.17%) |
| Quantities correct | 195 / 18,263 (1.07%) |
| Replies with no parsable answer | 864 (8.6%) |
| Replies cut off at the token limit | 9 |
| Problems left unanswered after retries (server errors) | 3 |

A quantity can be marked correct by a lucky guess within the 2% tolerance, for instance on answers that take
few distinct values. Here 76 of the 195 correct quantities come from `seismic_instrument`, where the recorded
amplitude is often within 2% of the input amplitude, so copying a number from the question scores. Read scores this low as a floor, not as evidence of skill. A model this small does not show
how well the benchmark separates stronger models.

## By subject

| Subject | Problems | Fully correct | Quantities correct |
|---|---|---|---|
| vibration | 3,977 | 5 (0.1%) | 120 / 7,139 (1.7%) |
| machine_design | 6,020 | 12 (0.2%) | 75 / 11,124 (0.7%) |

## By difficulty

| Difficulty | Problems | Fully correct | Quantities correct |
|---|---|---|---|
| easy | 1,943 | 8 (0.4%) | 54 / 3,170 (1.7%) |
| medium | 5,725 | 8 (0.1%) | 121 / 10,744 (1.1%) |
| hard | 2,329 | 1 (0.0%) | 20 / 4,349 (0.5%) |

## By topic

| Topic | Problems | Fully correct | Quantities correct |
|---|---|---|---|
| vib_instruments | 102 | 0 (0.0%) | 76 / 204 (37.3%) |
| limits_fits | 103 | 0 (0.0%) | 16 / 206 (7.8%) |
| riveted_joints | 106 | 4 (3.8%) | 4 / 106 (3.8%) |
| statistics | 183 | 1 (0.5%) | 5 / 285 (1.8%) |
| manufacturing | 102 | 0 (0.0%) | 3 / 204 (1.5%) |
| vib_free | 917 | 4 (0.4%) | 19 / 1,427 (1.3%) |
| spur_gears | 308 | 0 (0.0%) | 9 / 719 (1.3%) |
| vib_transient | 204 | 0 (0.0%) | 5 / 408 (1.2%) |
| vib_forced | 408 | 0 (0.0%) | 8 / 816 (1.0%) |
| keys_couplings | 308 | 2 (0.6%) | 4 / 410 (1.0%) |
| pressure_vessels | 288 | 1 (0.3%) | 3 / 390 (0.8%) |
| threaded_joints | 307 | 1 (0.3%) | 5 / 717 (0.7%) |
| springs | 410 | 0 (0.0%) | 6 / 923 (0.7%) |
| vib_torsional | 306 | 1 (0.3%) | 3 / 510 (0.6%) |
| static_failure | 410 | 0 (0.0%) | 4 / 717 (0.6%) |
| worm_gears | 182 | 0 (0.0%) | 2 / 364 (0.5%) |
| flywheel | 204 | 0 (0.0%) | 2 / 408 (0.5%) |
| vib_balancing | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| chain_drives | 103 | 0 (0.0%) | 1 / 206 (0.5%) |
| power_screws | 205 | 0 (0.0%) | 2 / 513 (0.4%) |
| shafts | 308 | 0 (0.0%) | 2 / 513 (0.4%) |
| vib_absorber | 102 | 0 (0.0%) | 1 / 306 (0.3%) |
| vib_damped | 510 | 0 (0.0%) | 4 / 1,224 (0.3%) |
| welded_joints | 308 | 1 (0.3%) | 1 / 308 (0.3%) |
| vib_isolation | 408 | 0 (0.0%) | 2 / 816 (0.2%) |
| vib_two_dof | 204 | 0 (0.0%) | 1 / 510 (0.2%) |
| clutches | 307 | 1 (0.3%) | 1 / 512 (0.2%) |
| sliding_bearings | 205 | 0 (0.0%) | 1 / 513 (0.2%) |
| belt_drives | 307 | 0 (0.0%) | 1 / 614 (0.2%) |
| rolling_bearings | 410 | 1 (0.2%) | 1 / 615 (0.2%) |
| brakes | 308 | 0 (0.0%) | 1 / 616 (0.2%) |
| fatigue | 442 | 0 (0.0%) | 1 / 647 (0.2%) |
| bevel_gears | 103 | 0 (0.0%) | 0 / 309 (0.0%) |
| helical_gears | 103 | 0 (0.0%) | 0 / 309 (0.0%) |
| vib_approximate | 204 | 0 (0.0%) | 0 / 204 (0.0%) |
| vib_continuous | 306 | 0 (0.0%) | 0 / 306 (0.0%) |
| vib_critical_speed | 204 | 0 (0.0%) | 0 / 204 (0.0%) |

## By problem type

| Template | Problems | Fully correct | Quantities correct |
|---|---|---|---|
| seismic_instrument | 102 | 0 (0.0%) | 76 / 204 (37.3%) |
| fit_clearance | 103 | 0 (0.0%) | 16 / 206 (7.8%) |
| initial_conditions | 102 | 0 (0.0%) | 15 / 306 (4.9%) |
| eccentric_rivets | 100 | 4 (4.0%) | 4 / 100 (4.0%) |
| resonance_peak | 102 | 0 (0.0%) | 6 / 204 (2.9%) |
| static_deflection | 101 | 2 (2.0%) | 2 / 101 (2.0%) |
| pendulum | 102 | 2 (2.0%) | 2 / 102 (2.0%) |
| stress_concentration | 102 | 0 (0.0%) | 4 / 204 (2.0%) |
| tolerance_stack | 102 | 0 (0.0%) | 4 / 204 (2.0%) |
| spur_forces | 103 | 0 (0.0%) | 6 / 309 (1.9%) |
| interference_fit | 102 | 0 (0.0%) | 3 / 204 (1.5%) |
| step_response | 102 | 0 (0.0%) | 3 / 204 (1.5%) |
| gear_strength | 103 | 0 (0.0%) | 3 / 206 (1.5%) |
| worm_efficiency | 80 | 0 (0.0%) | 2 / 160 (1.2%) |
| interference | 81 | 1 (1.2%) | 1 / 81 (1.2%) |
| bolt_circle_pressure | 102 | 0 (0.0%) | 3 / 306 (1.0%) |
| concentric_springs | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| cone_clutch | 102 | 1 (1.0%) | 1 / 102 (1.0%) |
| critical_recoil | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| eyebolt | 102 | 1 (1.0%) | 1 / 102 (1.0%) |
| flywheel | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| geared_system | 102 | 1 (1.0%) | 1 / 102 (1.0%) |
| impulse | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| muff_coupling | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| press_fit | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| spring_design_load | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| thin_cylinder | 102 | 1 (1.0%) | 1 / 102 (1.0%) |
| two_rotor | 102 | 0 (0.0%) | 2 / 204 (1.0%) |
| bearing_reliability | 103 | 1 (1.0%) | 1 / 103 (1.0%) |
| flange_coupling | 103 | 1 (1.0%) | 1 / 103 (1.0%) |
| flat_key | 103 | 1 (1.0%) | 1 / 103 (1.0%) |
| parallel_fillet | 103 | 1 (1.0%) | 1 / 103 (1.0%) |
| acme_screw | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| belt_length | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| block_brake | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| damped_parameters | 102 | 0 (0.0%) | 2 / 408 (0.5%) |
| half_power | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| marin | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| road_profile | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| static_balance | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| torsion_stiffness | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| transmissibility | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| unbalance | 102 | 0 (0.0%) | 1 / 204 (0.5%) |
| chain_drive | 103 | 0 (0.0%) | 1 / 206 (0.5%) |
| hollow_shaft | 103 | 0 (0.0%) | 1 / 206 (0.5%) |
| leaf_spring | 103 | 0 (0.0%) | 1 / 206 (0.5%) |
| absorber | 102 | 0 (0.0%) | 1 / 306 (0.3%) |
| two_dof_chain | 102 | 0 (0.0%) | 1 / 306 (0.3%) |
| bolted_preload | 103 | 0 (0.0%) | 1 / 309 (0.3%) |
| helical_spring | 103 | 0 (0.0%) | 1 / 309 (0.3%) |
| petroff | 103 | 0 (0.0%) | 1 / 309 (0.3%) |
| square_screw | 103 | 0 (0.0%) | 1 / 309 (0.3%) |
| ball_life | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| band_brake | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| bar_longitudinal | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| base_excitation | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| beam_bending | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| bearing_heat | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| bevel_geometry | 103 | 0 (0.0%) | 0 / 309 (0.0%) |
| brake_energy | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| cantilever_mass | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| circular_weld_torsion | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| combined_theories | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| coulomb | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| critical_speed | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| disc_on_shaft | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| dunkerley | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| eccentric_weld | 103 | 0 (0.0%) | 0 / 103 (0.0%) |
| finite_life | 103 | 0 (0.0%) | 0 / 103 (0.0%) |
| flat_belt | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| flywheel_punch | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| gear_wear | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| goodman | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| harmonic_force | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| helical_forces | 103 | 0 (0.0%) | 0 / 309 (0.0%) |
| isolator_design | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| lap_joint | 6 | 0 (0.0%) | 0 / 6 (0.0%) |
| log_decrement | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| miner | 32 | 0 (0.0%) | 0 / 32 (0.0%) |
| multiplate_clutch | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| natural_frequency | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| overshoot | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| plate_clutch | 103 | 0 (0.0%) | 0 / 206 (0.0%) |
| pulley_mass | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| rayleigh | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| rod_tension | 103 | 0 (0.0%) | 0 / 103 (0.0%) |
| roller_selection | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| rolling_cylinder | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| shaft_equivalent | 103 | 0 (0.0%) | 0 / 103 (0.0%) |
| shaft_von_mises | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| soderberg_diameter | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| spring_with_mass | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| springs_combination | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| string | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| thick_cylinder | 84 | 0 (0.0%) | 0 / 84 (0.0%) |
| two_dof_three_springs | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| variable_load | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| vbelt | 102 | 0 (0.0%) | 0 / 204 (0.0%) |
| whirl_amplitude | 102 | 0 (0.0%) | 0 / 102 (0.0%) |
| worm_geometry | 102 | 0 (0.0%) | 0 / 204 (0.0%) |

Raw replies and per-quantity marks: `qwen3_0.6b-fp16-nothink-377d9883.jsonl`.
