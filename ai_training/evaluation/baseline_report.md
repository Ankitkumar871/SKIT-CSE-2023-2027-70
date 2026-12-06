
# Qwen3-4B Baseline Evaluation

## 1. Model Information
- Model: Qwen3-4B
- Runtime: Google Colab
- GPU: NVIDIA Tesla T4
- Evaluation type: Initial multilingual baseline

## 2. Test Dataset
Total questions: 9

- English: 3
- Hindi: 3
- Bhojpuri: 3

## 3. Evaluation Results

### English
- Water boiling point: Correct
- Moonlight: Correct
- Plant water absorption: Correct
- Assessment: Strong initial performance

### Hindi
- Water boiling point: Correct
- Moonlight: Contradictory and inaccurate answer
- Plant water absorption: Partially correct, but confusing explanation
- Assessment: Needs improvement

### Bhojpuri
- Water boiling point: Factually correct, but answer was mostly Hindi
- Moonlight: Incorrect and included irrelevant information
- Plant water absorption: Incorrect
- Assessment: Needs major improvement

## 4. Main Issues Identified
1. Inconsistent multilingual answer quality
2. Hallucinated or irrelevant information
3. Incomplete answers
4. Weak natural Bhojpuri generation
5. Inconsistent factual accuracy in Hindi

## 5. Planned Improvements
1. Expand the English, Hindi, and Bhojpuri datasets.
2. Review and verify answers before using them for training.
3. Add more general knowledge categories beyond science.
4. Compare other multilingual models.
5. Fine-tune the selected model using reviewed examples.
6. Repeat evaluation using held-out test questions.

## 6. Conclusion
Qwen3-4B demonstrates promising initial English performance, but its Hindi and Bhojpuri responses need improvement.

This is a preliminary evaluation based on only nine questions. It is not a measurement of overall model accuracy.

Further dataset development, model comparison, fine-tuning, and testing are required before selecting a final model for offline Android deployment.
