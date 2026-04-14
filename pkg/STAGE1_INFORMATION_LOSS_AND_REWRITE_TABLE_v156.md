# STAGE1_INFORMATION_LOSS_AND_REWRITE_TABLE_v156

| layer | input | math transform | output | origin sensitive | information lost | bias introduced |
|---|---|---|---|---|---|---|
| cell state | absolute positions, velocities, forces, masses | none | particle cloud | no | none | sampling finite-size bias |
| sensor projection | particle cloud + origin | relative-coordinate transform, radial/tangential decomposition | node-wise kinematic and force channels | yes | absolute-frame invariants hidden | origin-anchor bias |
| band aggregation | node-wise channels + radial bands | bucketed mean statistics | band compression/sag/speeds/forces | yes | within-band spatial detail | shell-boundary discontinuity |
| process state | node field + band stats | multipole compression, index mixing, thresholding | motion class + dipole/quadrupole ratios | yes | higher-order modes, local sign detail | dominant-mode prior |
| readout | process state | channel remapping and role assignment | translation/rotation/static channels + shell roles | yes | raw field geometry | hand-crafted semantic priors |
| interface bundle/network | node/frame + readout | sector projection, channel mixing, layer coupling, temporal persistence | shell-sector network channels | yes | exact particle lineage | sector and coupling priors |
| shell audit | network traces | windowed fusion, dominance margin, discrete shell attribution | shell-selective audit object | yes | continuous uncertainty | hard shell decision amplification |
