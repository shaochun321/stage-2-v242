# Baseline Competition Variants Local Robustness Explanation v105

v105 asks a simple question: was v104 real, or was it only lucky at one exact competition setting?

The answer is that v104 was real but narrow.

- When nearby competition pressure stays between 0.24 and 0.30, the branch keeps two accepted windows and does not reintroduce semantic_miss.
- At 0.32, semantic collision comes back and the branch falls from bounded hard-wall acceptance to one-window partial rescue.
- Inside the accepted band, the remaining burden is not semantic confusion but support_exit.

So the practical reading is:
- semantic repair is locally robust
- support repair is still incomplete
- the next micro-branch should target support_exit shrink, not more separator tightening
