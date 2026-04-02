# NeuroVista: Cognitive-Specific Web Accessibility Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19389131.svg)](https://doi.org/10.5281/zenodo.19389131)

DOI: https://doi.org/10.5281/zenodo.19389131

## Overview

A dataset for cognitive-specific web accessibility assessment, focusing on neurodivergent user needs.

The dataset contains **1,231 cleaned web pages** (originally 1,288) labeled for accessibility across three cognitive profiles:

* **Dyslexia** — Reading and text processing challenges
* **ADHD** — Attention and focus-related challenges
* **Neurotypical** — General accessibility baseline

## Why This Dataset?

**Problem:** Most accessibility datasets focus on visual or motor impairments, with limited support for cognitive accessibility.

**Solution:** NeuroVista provides a feature-engineered dataset enabling machine learning research for neurodivergent-friendly web design.

---

## Dataset Statistics

* **Total Pages (cleaned):** 1,231
* **Original Pages (pre-cleaning):** 1,288
* **Features:** ~30 per page
* **Additional Attributes:** 3 accessibility scores
* **Labels:** Low / Medium / High (per cognitive profile)

---

## Label Distribution

| Profile          | Low       | Medium    | High      |
| ---------------- | --------- | --------- | --------- |
| **Dyslexia**     | 398 (31%) | 427 (33%) | 463 (36%) |
| **ADHD**         | 628 (49%) | 581 (45%) | 79 (6%)   |
| **Neurotypical** | 255 (20%) | 578 (45%) | 455 (35%) |

---

## Features

The dataset includes approximately 30 engineered features across:

* Typography
* Color and contrast
* Layout structure
* Interaction patterns
* Content characteristics
* Readability indicators

See `data/feature_descriptions.json` for full definitions.

---

## File Format

**CSV Structure:**

```
page_id,...,dyslexia_score,adhd_score,neurotypical_score,dyslexia,adhd,neurotypical
nv_000001,...,72,65,68,High,Medium,Medium
```

* **Rows:** 1,231 pages
* **Columns:** page_id + features + scores + labels

---

## Quick Start

```python
import pandas as pd

# Load dataset
df = pd.read_csv('data/neurovista_page_dataset.csv')

# Separate features and labels
label_cols = ['dyslexia', 'adhd', 'neurotypical']
score_cols = ['dyslexia_score', 'adhd_score', 'neurotypical_score']

features = [col for col in df.columns 
            if col not in label_cols + score_cols + ['page_id']]

X = df[features]
y_dyslexia = df['dyslexia']

print(f"Dataset: {len(df)} pages, {len(features)} features")
```

---

## Use Cases

* Train ML models for cognitive accessibility prediction
* Research patterns in neurodivergent UX
* Develop adaptive or personalized web interfaces
* Evaluate accessibility beyond standard WCAG compliance

---

## Methodology

### Collection

* 220 seed URLs from diverse domains
* Automated scraping using Puppeteer
* Feature extraction via custom pipeline

### Labeling

* Weak supervision using rule-based scoring
* Derived from accessibility guidelines (e.g., WCAG 2.1 AA)
* Mapped to categorical difficulty levels

### Data Cleaning

* Duplicate removal
* Invalid page filtering
* Outlier handling

See `collection_methodology/README.md` for details.

---

## Citation

```bibtex
@dataset{neurovista2026,
  author = {Kannangara, Siluni},
  title = {NeuroVista: Cognitive-Specific Web Accessibility Dataset},
  year = {2026},
  publisher = {Zenodo},
  doi     = {10.5281/zenodo.19389131},
  url     = {https://doi.org/10.5281/zenodo.19389131}
}
```

---

## License

Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## Contact

**Siluni Kannangara**
Informatics Institute of Technology (IIT)
Email: [slwkannangara@gmail.com](mailto:slwkannangara@gmail.com)
GitHub: https://github.com/SiluniKannagara

---

## Limitations

* Labels are generated using weak supervision (not manually annotated)
* No direct user study validation
* English-language websites only
* Static page snapshots

---

## Acknowledgments

WCAG Working Group, British Dyslexia Association, ADHD Foundation

---

**Version:** 1.0.1 (April 2026)
