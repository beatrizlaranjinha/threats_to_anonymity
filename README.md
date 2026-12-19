# Threats to Anonymity

Systems Privacy · Project 2 · NOVA FCT · December 2026  
Beatriz Morais Laranjinha (79262) and Rita Frazão de Oliveira Gomes (79418)

This project studies timing privacy in isolated Tor networks and the cost of cover traffic in threshold mixes. The report compares synthetic flows, ten sequential Docker sessions and twenty-client simulations with Shadow and tornettools.

## Read the results

- [Report](report/main.pdf) and [LaTeX source](report/main.tex)
- [DTW and score interpretation](DTW.md)
- [Padding strategies](PADDING.md) and [captured-trace measurements](results/capture_padding_evaluation.csv)
- [Mix defenses](mixnet/defense/README.md) and [measured outcomes](results/n1_defenses.txt)
- [Validation output](results/validation.txt) and [experiment notes](results.md)

## Local checks

With Rust 2024 edition support and Cargo installed, run `cargo test --release` in the project root. The recorded test run lists 98 passes and one ignored PCAP generator. Reading the supplied results and rebuilding the report require no running Tor network.

## Build the paper

Open `report/main.tex` in Overleaf with pdfLaTeX, or run `latexmk -pdf main.tex` from the report directory with the ACM class and BibTeX installed. The figures are included. The report uses the unmodified ACM sigconf layout. The limit is eight pages excluding references.
