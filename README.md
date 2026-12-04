# IQI (IQ Quality Index)

**Profile rating system for AI-CV / Agent repositories.**

Determine the rating of profiles based on their AI-CV and Agent repository activity.  
Database rates all profiles. Searcher allows finding users by rating.

## Concept

1. **Rating of AI-CV / Agent repository profiles**  
   Profiles are evaluated according to activity and quality in AI-related repositories.

2. **Database of rated profiles**  
   Central database that assigns and stores IQI scores for all profiles.

3. **Searcher of all users by rating**  
   Search and filter profiles by name, email, score or classification.

## Web Interface

- `index.html` — Profile lookup and self-assessment
- `rankings.html` — Visualization of ratings
- `searcher.html` — Search users by rating

### Live Site (GitHub Pages)

1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: main / Folder: / (root)
4. Save

Site: **https://alexbbp96-cpu.github.io/IQI/**

## Classification Levels

- **Exceptional**: 900+
- **Advanced**: 750–899
- **Developing**: 500–749
- **Basic**: 1–499
- **Unrated**: 0

## Python Implementation

See `iqi.py` for the core scoring logic.
