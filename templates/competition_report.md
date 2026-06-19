# Competition Report Template

## Competition

- Name:
- URL:
- Status: active / ended / playground
- Code-sharing rules:

## Problem

One paragraph describing the task, target, metric, and business/research meaning.

## Data

- Train rows:
- Test rows:
- Features:
- Target:
- Missing values:

## Validation Design

Describe the split. Explain why it matches the leaderboard or deployment setting.

## Leakage Audit

List target-derived, post-outcome, duplicate, temporal, or group leakage risks.

## Baseline

| Model | Seed | Local metric | Public LB | Notes |
|---|---:|---:|---:|---|
| | | | | |

## Final Submission

```bash
python src/train.py --config configs/baseline.yaml
python src/make_submission.py --checkpoint runs/baseline/model.pt --output submissions/baseline.csv
```

## Lessons

- What worked:
- What failed:
- Next step:

