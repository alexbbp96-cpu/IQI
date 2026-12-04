# IQI (IQ Quality Index)

A scoring system for evaluating profiles based on multiple criteria: knowledge, reasoning, creativity, accuracy, execution, and learning.

## Web Interface

The interactive web version is available in `index.html`. It provides a local analysis of your ChatGPT conversation export:

- Enter an email (optional identifier)
- Upload your ChatGPT `conversations.json` export
- Analyzes the history **entirely in your browser** (nothing is uploaded to any server)
- Calculates a provisional IQI score (0–1000) based on activity patterns
- Shows breakdown across six metrics
- Minimalist dark design, mobile-friendly

**Note:** There is no connected database or OpenAI API. Lookup is informational only. All processing is local.

### Live Site (GitHub Pages)

To publish the site:

1. Go to repository **Settings** → **Pages**
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**
3. Select branch **main** and folder **/ (root)**
4. Click **Save**

After a short deployment, the site will be available at:

**https://alexbbp96-cpu.github.io/IQI/**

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

## Python Implementation

See `iqi.py` for the core scoring logic.

```python
from iqi import Profile, classify_profile, evaluate_all_profiles

profile = Profile(profile_id="P003", name="Example", knowledge=80, reasoning=90, ...)
print(classify_profile(profile))
```
