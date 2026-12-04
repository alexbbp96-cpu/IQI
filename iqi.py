from dataclasses import dataclass, asdict

WEIGHTS = {
    "knowledge": 0.20,
    "reasoning": 0.25,
    "creativity": 0.15,
    "accuracy": 0.20,
    "execution": 0.10,
    "learning": 0.10
}

@dataclass
class Profile:
    profile_id: str
    name: str
    knowledge: float = 0
    reasoning: float = 0
    creativity: float = 0
    accuracy: float = 0
    execution: float = 0
    learning: float = 0

def calculate_iqi(profile):
    score = sum(
        getattr(profile, criterion) * weight
        for criterion, weight in WEIGHTS.items()
    )
    return round(score * 10, 2)

def classify_profile(profile):
    score = calculate_iqi(profile)

    if score >= 900:
        level = "Exceptional"
    elif score >= 750:
        level = "Advanced"
    elif score >= 500:
        level = "Developing"
    elif score > 0:
        level = "Basic"
    else:
        level = "Unrated"

    return {
        "profile": profile.name,
        "IQI": score,
        "classification": level
    }

# Initial reference profiles
profiles = [
    Profile(
        profile_id="P001",
        name="My Profile"
    ),
    Profile(
        profile_id="P002",
        name="New Profile"
    )
]

# Assigned reference scores
assigned_scores = {
    "P001": 1000,
    "P002": 0
}

for profile in profiles:
    result = classify_profile(profile)
    result["IQI"] = assigned_scores.get(
        profile.profile_id, result["IQI"]
    )
    print(result)

# Evaluate additional profiles
def evaluate_all_profiles(profile_list):
    return sorted(
        [classify_profile(p) for p in profile_list],
        key=lambda x: x["IQI"],
        reverse=True
    )
