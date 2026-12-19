# Dynamic Time Warping

[Implementation](src/correlation.rs) · [Evaluation](report/sections/evaluation.tex) · [Validation](results/validation.txt)

DTW compares two ordered sequences while allowing local differences in alignment. The project applies it to inter-packet arrival times from controlled experiments. A useful example is a long pause that appears at different positions because one observation contains more packets than the other. A global shift may align one pause while leaving the others out of step.

## Definition used in the report

The Rust function `dtw_similarity` accepts two nonempty sequences of integer gaps in microseconds. The local cost is the absolute gap difference divided by the larger of the two gaps and one. Equal gaps have zero cost, including two zero gaps. The minimum cumulative cost D follows an order-preserving alignment. The final score is `1 / (1 + D / max(n, m))`, where n and m are the input lengths. Normalization uses the longer input length, which can differ from the length of the alignment path.

The implementation takes O(nm) time and O(m) working space for a second sequence of length m. A score of one indicates a zero-cost alignment. Repeated values can allow different sequences to achieve that score. Scores do not represent probabilities. Thresholds must be interpreted within each dataset and method.

## Evidence and limits

The recorded independent NumPy comparison agrees with the Rust DTW scores across the five capture sets. The paper reports Top-1 ranking alongside true and false positive rates because a correct ranking may have only a small margin. The ten sequential Docker sessions and the concurrent simulations represent different workloads. Their results should be interpreted separately.

## Origin

H. Sakoe and S. Chiba (1978). [Dynamic Programming Algorithm Optimization for Spoken Word Recognition](https://doi.org/10.1109/TASSP.1978.1163055). IEEE Transactions on Acoustics, Speech, and Signal Processing 26(1), 43–49. The paper provides the alignment framework. The local cost and score normalization above describe this project's implementation.
