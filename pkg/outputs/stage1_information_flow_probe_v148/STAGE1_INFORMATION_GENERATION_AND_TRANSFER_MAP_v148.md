# STAGE1_INFORMATION_GENERATION_AND_TRANSFER_MAP_v148

This report is code-grounded and measurement-grounded. It re-runs the unified v125 baseline for selected cases and traces the path:

cell substrate -> foam mesh / tissue mechanics -> mechanical interface sampling -> process state -> external readout -> interface network -> mirror shell audit

## Stage code map
### cell_substrate
initialize cell-sphere body and aggregate geometry
- `src/cell_sphere_core/cells/state.py:make_cell_state`
- `src/cell_sphere_core/engine/main_loop.py:build_aggregate`

### foam_mesh_and_mechanics
propagate force, damping, radial-band tissue constraints, and vestibular stimulus
- `src/cell_sphere_core/mechanics/forces_internal.py:spring_damper_forces`
- `src/cell_sphere_core/tissue/foam_network.py:foam_network_forces`
- `src/cell_sphere_core/tissue/material_profiles.py:build_radial_band_material_profile`
- `src/cell_sphere_core/engine/main_loop.py:run_gravity`

### interface_sampling
sample band-level and node-level observables from the running body
- `src/cell_sphere_core/sensing/mechanical_interface.py:sample_mechanical_sensors`
- `src/cell_sphere_core/sensing/mechanical_interface.py:extract_node_sensor_frame`

### process_state
convert sampled node mechanics into motion-class / multipole process state
- `src/cell_sphere_core/analysis/process_state.py:compute_process_state_snapshot`
- `src/cell_sphere_core/analysis/process_state.py:enrich_process_state_trace`

### readout
convert process state into external shell-like readout channels
- `src/cell_sphere_core/analysis/readout.py:compute_external_readout_snapshot`
- `src/cell_sphere_core/analysis/readout.py:build_external_readout_trace`

### interface_network
build bundle and network tracks from node observables and process state
- `src/cell_sphere_core/analysis/interface_bundles.py:build_mirror_interface_trace`
- `src/cell_sphere_core/analysis/interface_network.py:build_interface_network_trace`

### shell_audit
window the interface network and ask whether shell-layer structure reads as static/translation/rotation
- `src/cell_sphere_core/analysis/mirror_shell_interface.py:build_mirror_shell_interface_trace_from_files`
- `src/cell_sphere_core/analysis/mirror_shell_interface.py:summarize_mirror_shell_interface_trace`

## Case: translation_x_pos
Representative sample: index 8 at t=0.0528

### Mechanical interface sample
- global_accel_norm = 9.197252
- band_force_density = [12.031118998430138, 15.779641889208301, 15.905668899841068]
- band_compression = [0.0, 0.0, 0.0]
- band_radial_speed = [0.40098780436365455, 0.3392632411393559, 0.33493629487831117]
- band_tangential_speed = [0.572335819980323, 0.11710916555417224, 0.08406210660521367]

### Process state
- motion_class = translation
- motion_confidence = 0.734631
- motion_index = 0.477970
- static_index = 0.348779
- dipole_ratio = 0.734631
- quadrupole_ratio = 0.265369
- dominant_axis = [-0.9981105750655908, 0.03766535856336399, 0.04854483192399586]
- transition_state = stimulus_active

### External readout
- readout_class = translation
- translation_channel = 0.315723
- rotation_channel = 0.114048
- static_channel = 0.186013
- channel_margin = 0.201675
- shell_responses = [{'shell': 'shell_0_reference', 'response': 0.15253081159059467, 'role': 'stable baseline / relative stillness'}, {'shell': 'shell_1_translation', 'response': 0.31572335928139617, 'role': 'dipole-like translation readout'}, {'shell': 'shell_2_rotation', 'response': 0.11404812679329514, 'role': 'quadrupole-like rotation readout'}, {'shell': 'shell_3_transition', 'response': 0.16681082366344474, 'role': 'onset / recovery event readout'}]

### Interface network (layered_coupling_track)
- global axial_flux = 0.377225
- global swirl_flux = 0.233901
- global polarity_projection = -0.023072
- global transfer_potential = 0.395042
- shell layer summaries:
  - shell 0: axial=0.395457, swirl=0.260096, polarity=0.012322, transfer=0.396608, coherence=0.958061, bundle_energy=0.430637
  - shell 1: axial=0.360813, swirl=0.224308, polarity=-0.018218, transfer=0.400400, coherence=0.978297, bundle_energy=0.392041
  - shell 2: axial=0.375404, swirl=0.217299, polarity=-0.063320, transfer=0.388119, coherence=0.976747, bundle_energy=0.369804

### Mirror shell audit window nearest representative sample
- phase = active
- upstream_dominant_mode = translation_like
- shell_dominant_mode = translation_like
- shell_dominant_axis = x
- stability_score = 1.000000
- mode_margin = 0.593685
  - shell 0: dominant=static_like, strength=0.132767, axial=0.144522, polarity=0.005300, axis_balance={}
  - shell 1: dominant=static_like, strength=0.124216, axial=0.122344, polarity=-0.006919, axis_balance={}
  - shell 2: dominant=static_like, strength=0.123487, axial=0.125346, polarity=-0.016524, axis_balance={}

## Case: translation_x_neg
Representative sample: index 6 at t=0.0396

### Mechanical interface sample
- global_accel_norm = 9.093457
- band_force_density = [21.497128372136125, 37.0631661827738, 41.57786558580576]
- band_compression = [0.0, 0.0, 0.0]
- band_radial_speed = [0.40918580124370946, 0.2227696515855744, 0.3152420396546142]
- band_tangential_speed = [0.6811494400225773, 0.1046870494609196, 0.08917010605180026]

### Process state
- motion_class = translation
- motion_confidence = 0.971235
- motion_index = 0.347960
- static_index = 0.390553
- dipole_ratio = 0.971235
- quadrupole_ratio = 0.028765
- dominant_axis = [0.9240835955565805, 0.37664397144437406, 0.06487547454802628]
- transition_state = stimulus_onset

### External readout
- readout_class = translation
- translation_channel = 0.334257
- rotation_channel = 0.009900
- static_channel = 0.241998
- channel_margin = 0.324357
- shell_responses = [{'shell': 'shell_0_reference', 'response': 0.19843873673317403, 'role': 'stable baseline / relative stillness'}, {'shell': 'shell_1_translation', 'response': 0.3342566793810694, 'role': 'dipole-like translation readout'}, {'shell': 'shell_2_rotation', 'response': 0.009899767688249843, 'role': 'quadrupole-like rotation readout'}, {'shell': 'shell_3_transition', 'response': 0.35071618027292406, 'role': 'onset / recovery event readout'}]

### Interface network (layered_coupling_track)
- global axial_flux = 0.370475
- global swirl_flux = 0.235928
- global polarity_projection = -0.012488
- global transfer_potential = 0.366508
- shell layer summaries:
  - shell 0: axial=0.314307, swirl=0.267649, polarity=-0.006397, transfer=0.340040, coherence=0.970383, bundle_energy=0.374814
  - shell 1: axial=0.384615, swirl=0.219449, polarity=0.015698, transfer=0.382782, coherence=0.983619, bundle_energy=0.364328
  - shell 2: axial=0.412503, swirl=0.220686, polarity=-0.046765, transfer=0.376702, coherence=0.996369, bundle_energy=0.354799

### Mirror shell audit window nearest representative sample
- phase = onset
- upstream_dominant_mode = translation_like
- shell_dominant_mode = translation_like
- shell_dominant_axis = x
- stability_score = 1.000000
- mode_margin = 0.562687
  - shell 0: dominant=static_like, strength=0.116067, axial=0.118528, polarity=-0.001737, axis_balance={}
  - shell 1: dominant=static_like, strength=0.122997, axial=0.135071, polarity=0.018808, axis_balance={}
  - shell 2: dominant=static_like, strength=0.125669, axial=0.146131, polarity=-0.000024, axis_balance={}

## Case: floating_static
Representative sample: index 0 at t=0.0000

### Mechanical interface sample
- global_accel_norm = 17.052483
- band_force_density = [0.3769670710882729, 324.605912499664, 419.2767051774112]
- band_compression = [1.3877787807814457e-17, 7.569702440626067e-17, 7.105427357601002e-17]
- band_radial_speed = [0.0, 0.0, 0.0]
- band_tangential_speed = [0.0, 0.0, 0.0]

### Process state
- motion_class = static
- motion_confidence = 1.000000
- motion_index = 0.000000
- static_index = 0.480000
- dipole_ratio = 0.000000
- quadrupole_ratio = 0.000000
- dominant_axis = [0.07977615185014034, 0.9552736628996795, -0.2847595381479134]
- transition_state = baseline

### External readout
- readout_class = static
- translation_channel = 0.000000
- rotation_channel = 0.000000
- static_channel = 0.374400
- channel_margin = 0.374400
- shell_responses = [{'shell': 'shell_0_reference', 'response': 0.307008, 'role': 'stable baseline / relative stillness'}, {'shell': 'shell_1_translation', 'response': 0.0, 'role': 'dipole-like translation readout'}, {'shell': 'shell_2_rotation', 'response': 0.0, 'role': 'quadrupole-like rotation readout'}, {'shell': 'shell_3_transition', 'response': 0.0, 'role': 'onset / recovery event readout'}]

### Interface network (layered_coupling_track)
- global axial_flux = 0.034070
- global swirl_flux = 0.040421
- global polarity_projection = 0.000003
- global transfer_potential = 0.169033
- shell layer summaries:
  - shell 0: axial=0.008922, swirl=0.006498, polarity=0.000007, transfer=0.076051, coherence=0.993868, bundle_energy=0.086991
  - shell 1: axial=0.046832, swirl=0.054277, polarity=0.000000, transfer=0.215391, coherence=0.993773, bundle_energy=0.233314
  - shell 2: axial=0.046456, swirl=0.060488, polarity=0.000001, transfer=0.215656, coherence=0.994254, bundle_energy=0.232771

### Mirror shell audit window nearest representative sample
- phase = baseline
- upstream_dominant_mode = static_like
- shell_dominant_mode = static_like
- shell_dominant_axis = none
- stability_score = 0.666667
- mode_margin = 0.162092
  - shell 0: dominant=static_like, strength=0.064557, axial=0.035920, polarity=0.010469, axis_balance={}
  - shell 1: dominant=static_like, strength=0.092838, axial=0.073090, polarity=0.024918, axis_balance={}
  - shell 2: dominant=static_like, strength=0.094287, axial=0.080028, polarity=0.023156, axis_balance={}

## translation_x_pos vs translation_x_neg comparison
- x_pos_process_dipole_ratio = 0.7346307735886546
- x_neg_process_dipole_ratio = 0.9712346876760503
- x_pos_translation_channel = 0.31572335928139617
- x_neg_translation_channel = 0.3342566793810694
- x_pos_shell_strengths = {0: 0.13276733272348382, 1: 0.12421577134260146, 2: 0.12348722819716378}
- x_neg_shell_strengths = {0: 0.11606672804471714, 1: 0.12299687861006314, 2: 0.1256690260142913}
- shell0_minus_shell1 = {'x_pos': 0.008551561380882353, 'x_neg': -0.006930150565346002}
- finding = In the unified v125 baseline, translation_x_neg does not show a dramatic shell0-only collapse in the protocol probe; shell0 strength is close to shell1/shell2 and x_neg remains translation-like end-to-end.

## Empirical finding
In the unified v125 baseline, translation_x_neg does not show a dramatic shell0-only collapse in the protocol probe; shell0 strength is close to shell1/shell2 and x_neg remains translation-like end-to-end.
