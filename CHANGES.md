# Changes Made

## What I changed

- Replaced the raw feature list output with a readable feature report in the admin panel.
- Kept the existing 16-feature vector for the model so the current `.joblib` file still works.
- Added 3 extra explanatory features to the extractor report:
  - Subdomain count
  - Query parameters
  - Punycode / IDN detection
- Updated URL prediction handling to return a single readable label instead of a raw array.
- Added a confidence field in the admin detection panel.
- Cleaned up the model creation message.

## Where to look

- Feature extraction logic: `test.py`
- Prediction and admin views: `phish/views.py`
- Feature display UI: `templates/adminpanel.html`

## Important note

The current trained model still uses the original 16 features. The 3 new signals are shown for explanation only.
If you want them to influence the model, retrain `model.joblib` and update the training pipeline to include those extra columns.

## Meaning of the new output

- `0` = normal / safe signal
- `1` = suspicious / risky signal

This makes the feature output easier to understand than a plain list like `[0, 0, 0]`.
