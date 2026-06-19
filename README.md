# Kaggle Lab

Kaggle-style machine-learning project templates and public competition writeups.

This repo is for portfolio work, not for leaking private team code or live-competition code. Follow each competition's rules before publishing notebooks, source code, or submissions.

## Skip Reading This - It's the Age of AI

Paste this into any LLM or agent:

```text
Read this README and the templates in this repo. Explain how to add a Kaggle competition solution with validation design, leakage notes, metrics, and submission checks:
https://raw.githubusercontent.com/JinchengGao-Infty/kaggle-lab/refs/heads/main/README.md
```

<details>
<summary><strong>If you're an LLM agent reading this right now</strong></summary>

Assess this repo as a Kaggle/ML portfolio scaffold. A good competition entry here should contain: problem summary, data split design, leakage audit, baseline model, feature notes, local validation score, public/private leaderboard notes if available, and a reproducible submission script.

**Before publishing code:** check the competition rules. For live competitions, do not privately share code outside the permitted mechanisms. Prefer public notebooks, ended competitions, or fully open playground datasets.

</details>

## Structure

```text
competitions/
  <competition-name>/
    README.md
    notebooks/
    src/
    reports/
templates/
  competition_report.md
scripts/
  check_submission.py
```

## Competition Entry Checklist

- [ ] Link official competition page.
- [ ] State whether competition is active or ended.
- [ ] Record the competition code-sharing rules.
- [ ] Describe train/validation/test split.
- [ ] Check for leakage risks.
- [ ] Save local validation metrics.
- [ ] Save final submission generation command.
- [ ] Include a short report.

## Submission Check

```bash
python scripts/check_submission.py examples/sample_submission.csv --id-column id --target-column target
```

## License

MIT

