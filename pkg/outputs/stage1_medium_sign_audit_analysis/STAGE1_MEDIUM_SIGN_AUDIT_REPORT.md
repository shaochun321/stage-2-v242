# Stage-1 medium/sign audit report

## Decision question

Does introducing stronger effective-medium damping improve 96-cell translation sign anchoring without collapsing within-scale separability?

## Profile: baseline

- within-scale accuracy: 0.833
- cross-scale projection accuracy: 0.833
- translation projection accuracy: 0.667
- translation mean margin: 2.485
- translation sign gap: -0.055

translation_x_pos distances -> pos64 11.945, neg64 13.258
translation_x_neg distances -> neg64 12.623, pos64 11.201

## Profile: medium_outer_shell

- within-scale accuracy: 0.917
- cross-scale projection accuracy: 0.750
- translation projection accuracy: 0.500
- translation mean margin: 2.606
- translation sign gap: 0.070

translation_x_pos distances -> pos64 12.485, neg64 16.704
translation_x_neg distances -> neg64 14.755, pos64 10.675

## Profile: medium_balanced

- within-scale accuracy: 0.833
- cross-scale projection accuracy: 0.750
- translation projection accuracy: 0.500
- translation mean margin: 2.688
- translation sign gap: -0.013

translation_x_pos distances -> pos64 12.287, neg64 16.358
translation_x_neg distances -> neg64 14.732, pos64 10.637

## Hard conclusion

Best profile by composite score: baseline

Treat the medium hypothesis as useful only if translation projection accuracy and sign gap improve without crushing within-scale classifiability.