# IQI (IQ Quality Index)

A scoring system for evaluating profiles based on multiple criteria: knowledge, reasoning, creativity, accuracy, execution, and learning.

## Criteria Weights

- Knowledge: 20%
- Reasoning: 25%
- Creativity: 15%
- Accuracy: 20%
- Execution: 10%
- Learning: 10%

## Classification Levels

- **Exceptional**: 900+
- **Advanced**: 750–899
- **Developing**: 500–749
- **Basic**: 1–499
- **Unrated**: 0

## Usage

See `iqi.py` for the implementation.

```python
from iqi import Profile, classify_profile, evaluate_all_profiles

profile = Profile(profile_id="P003", name="Example", knowledge=80, reasoning=90, ...)
print(classify_profile(profile))
```
