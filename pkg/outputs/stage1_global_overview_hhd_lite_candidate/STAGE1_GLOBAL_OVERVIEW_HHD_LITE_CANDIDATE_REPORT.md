# Stage-1 HHD-lite global overview candidate

This candidate upgrades the global overview layer from simple integrals + low-order moments to a field-decomposition-style overview proxy.

It is still not a full discrete HHD/HMF implementation. It is a low-cost divergence/curl/harmonic proxy built directly from current interface-bundle traces.

## Fixed keys

- gate keys: hhd_div_energy_peak_abs, hhd_div_to_curl_peak_abs, hhd_div_x_mean
- nontranslation keys: hhd_curl_energy_peak_abs
- sign keys: hhd_div_x_mean

## Results

- seen-scale overall: 0.717
- seen-scale translation: 0.639
- N160 overall: 0.950
- N160 translation: 1.000

## Remaining failure

Only one N160 baseline sample leaks into the translation branch. Translation semantics remain fully preserved on the current richer-profile panel.

## Interpretation

This is the first overview-first candidate that begins to look like a genuine field-decomposition route rather than another local-rescue patch. It strengthens the case for continuing toward HHD-lite / decomposition-style overview modules instead of returning to rescue-heavy local readout logic.
