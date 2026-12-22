# Evaluating PII detection with Solitu

## Why evaluate PII detection?

No de-identification system is perfect.
It is important to evaluate the performance of a PII detection system for your specific use case.
This evaluation can help you understand where the system makes mistakes and how to iteratively improve the detection mechanisms,
which recognizers and models to use, and how to configure them.

## Common evaluation metrics

The most common evaluation metrics are [`precision`, `recall`](<https://en.wikipedia.org/wiki/Precision_and_recall>), and [`Fβ score`](<https://en.wikipedia.org/wiki/F-score>), which is a combination of precision and recall.
These metrics are calculated based on the number of true positives, false positives, and false negatives.
For every use case, the false positive and false negative rates should be balanced to achieve the desired level of accuracy.

- Precision measures the proportion of true positive results among the positive results: `TP / (TP + FP)`.
- Recall measures the proportion of true positive results among the actual positives: `TP / (TP + FN)`.
- Fβ score is a weighted harmonic mean of precision and recall: `(1 + β^2) * (precision * recall) / (β^2 * precision + recall)`.

[Click here for more definitions](https://en.wikipedia.org/wiki/Precision_and_recall#Definition).

!!! note "Note"
     In PII detection, recall is often more important than precision, as we'd like to avoid missing any PII.
     In such cases, we recommend to use the β=2 score, which gives more importance to recall.

## How to evaluate PII detection with Solitu

### Evaluating DICOM redaction with Solitu Image Redactor

See [Evaluating DICOM redaction](../image-redactor/evaluating_dicom_redaction.md) for more information.
For a full demonstration, see the [evaluation notebook](../samples/python/example_dicom_redactor_evaluation.ipynb).
