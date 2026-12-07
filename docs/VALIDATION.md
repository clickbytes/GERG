# Validation

**Status: proposal.** How a model of this programme earns a claim. The core is the Synthetic Observer: observe a region whose truth is known, from the distance of M31, with the limits of real instruments, and measure what each model recovers.

## 1. The Synthetic Observer

1. **Reference.** A model of the solar neighbourhood (SOL-R, docs/SOL-R.md) from Milky Way data, with its own uncertainty: Gaia (S-0004) and the dust map (S-0001) are themselves incomplete.
2. **Synthetic observation.** Place the reference at the distance of M31, at several inclinations, and observe it with the PSF, LSF, sensitivity, selection, extinction, crowding and noise of a named instrument.
3. **Reconstruction.** Run M0 to M8 on the synthetic data without access to the truth during fitting.
4. **Comparison.** Recovered masses, age distributions, velocities, spatial features, chemistry and environment class against the truth.
5. **Holdouts.** Other regions of the Milky Way and independent simulations, so that nothing is tuned to SOL-500 alone.
6. **Only then M31.** Real data enter after the frozen tests, and the result may be a map of similarity with its limits, not a full 3D reconstruction.

## 2. Inverse crime

A solver tested on data made by its own forward operator is tested against itself: modelling errors cancel and the result looks better than it is. Therefore:

- the generator of synthetic scenes and observations is separate code from the `observer` used in fitting, written from the specification, not from the solver's source;
- where possible the generator is a different program altogether (an independent simulation; BABE's engine is the candidate for dynamically evolved scenes, docs/UPSTREAM.md);
- a test reports which generator made its data.

## 3. Preregistration

Before any test is run, the iteration record (section *Prediction, written before the result*) and a manifest under `analysis/<question-id>/` fix and commit:

- the frozen test set and its checksum;
- the metric, the threshold of improvement and the baseline it is measured against;
- the negative controls and what each must show;
- the rule for stopping.

A result that misses its threshold is recorded as negative. A threshold is not moved after a result without a decision saying so.

## 4. Metrics

| Aspect | Measures |
| --- | --- |
| error | MAE, RMSE, bias, per feature and per region |
| uncertainty | coverage of the 50, 90 and 95 percent intervals; calibration curves; log score |
| classification | precision, recall, for environment classes |
| ranking | rank correlation of recovered against true similarity |
| identifiability | posterior against prior, per feature; the limit where they stop differing (the width of the posterior of the offset over its prior in the depth line, C-0052, C-0062, C-0064) |
| cost | wall time, memory, energy where measured, on a named machine (NATIVE.md) |

## 5. Negative controls

Each experiment carries at least one control that must come out negative:

- **identical PPV, different PPP** (Q-0002): no model may report a depth that separates them;
- **different environments, similar spectra**: the classifier must not separate them beyond chance unless an added observable does;
- **missing lines**: a model must widen its intervals, not keep them;
- **wrong prior**: the posterior must move with the data, or the feature is reported as prior-dominated;
- **changed resolution**: recovered features must degrade as predicted, not improve;
- **a swap of layers invisible to H**: no change in any reported posterior.

## 6. What is reported

Each report states what works, what does not, what remains unknown, the actual metrics with their denominators and dates, the gates of implementation and of validation counted apart (ROADMAP.md), the commits of everything that ran, the commands to reproduce, and the next step.
