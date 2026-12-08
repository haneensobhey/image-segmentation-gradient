# Testing Plan

## What is unit testing?
A unit test checks one small function in isolation using known inputs and expected properties. For image algorithms, synthetic arrays (flat fields, steps, squares) let us test behavior without downloading a dataset.

## Install and run
```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m pytest tests/test_sobel.py -v
```

## Test categories
- Valid input: function returns expected result.
- Shape/dtype: dimensions and NumPy types follow the contract.
- Invalid input: wrong dimensionality, dtype, or parameters raise clear errors.
- Mutation: original input is unchanged.
- Reproducibility: same random seed gives identical noisy output.
- Integration: modules accept one another's outputs without conversion surprises.

## Expected results
The starter test suite should pass when dependencies are installed. A test failure must be reported with the exact command, traceback, Python version, and OS. Do not delete a test merely because it fails; determine whether code or expectation is wrong.

## Manual GUI validation
Upload a small PNG/JPEG; confirm preview; run each detector; try each noise/filter/equalization action; save output; open saved file. Test no-image actions and invalid paths.

## Metrics
Precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = harmonic mean of precision and recall, IoU = TP/(TP+FP+FN). Zero denominators are defined as 0 in this starter. Ground truth must be spatially aligned and use nonzero for positive boundary pixels. Exact pixel metrics penalize slight edge shifts; state this limitation.
