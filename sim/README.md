# Counting trials
Run python sim/bincount_sim.py from root (optional --quick halves GIF frame rate), then python sim/error.py. Each trial draws normal part masses with the original sample retained. Convert tare, teach and total through a linear bridge with assumed 500 g dead load, independent Gaussian input noise, signed 24-bit clipping and eight conversions per window at 10 Hz. Reject unstable windows. Count uses the ratio so calibration slope cancels. The animation illustrates one nominal lot with a rolling mean and simplified stability cue. The CSV uses raw window spread. See results.csv for 10,000 trials per CV. Codes/g agree with docs/03 within rounding.

## Not modeled
ADC digital filter memory, drift, quantization of reference masses, corner loading, contact bounce, temperature, battery ripple and operator errors. Results do not establish physical accuracy.

Animation starts after calibration. Each tick contributes one ADC conversion. Run python sim/media.py with ffmpeg installed to regenerate video, still and performance chart.

## Reproducibility
`sim/repro.yaml` lists the deterministic commands and the text outputs they must regenerate byte for byte (`sim/results.csv` from the seeded Monte Carlo, `cad/out/fits.json` from the CAD fit measurement). `python tools/gate_check.py --slow` and CI rerun them in a copy of the repo and diff.
