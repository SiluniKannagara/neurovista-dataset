# Collection Methodology

## Overview

The NeuroVista dataset was collected using an automated pipeline that scraped 1,288 web pages and extracted approximately 30 structural, visual, and accessibility-related features per page. A cleaned version of the dataset containing 1,231 pages was later created for publication by removing duplicate and invalid entries.

## Pipeline Stages

### 1. URL Collection

* **Seed URLs:** 220 base URLs from diverse domains
* **Domains:** E-commerce, news, education, government, and entertainment
* **Selection criteria:** Popular websites with varying accessibility characteristics

### 2. Automated Scraping

* **Tool:** Puppeteer (headless Chrome)
* **Viewport:** 1920×1080
* **JavaScript:** Enabled (full page rendering)
* **Timeout:** 30 seconds per page
* **Retry mechanism:** Up to 3 attempts for failed pages

### 3. Feature Extraction

The automated pipeline extracted approximately 30 features representing:

* Typography (e.g., font size, variability)
* Color and contrast (e.g., WCAG violations, color diversity)
* Layout structure (e.g., element density, page height ratio)
* Interaction patterns (e.g., buttons, links, interactive ratio)
* Content characteristics (e.g., text density, text length)
* Readability indicators (e.g., poor readability count)

These features were designed to capture factors influencing cognitive load and accessibility.

### 4. Labeling Process

**Method:** Weak supervision using rule-based scoring

* Labels were generated using heuristic rules derived from accessibility guidelines (e.g., WCAG 2.1 AA)
* Additional rules were designed to approximate cognitive accessibility challenges for users with dyslexia and ADHD
* Scores were computed and mapped to categorical labels (Low, Medium, High)

**Note:**
Labels are automatically generated and do not represent clinical or expert-annotated ground truth.

### 5. Data Cleaning (for publication)

To improve dataset quality for public release:

* Duplicate entries were removed
* Invalid pages (e.g., very low element counts) were filtered
* Extreme outliers were excluded

This resulted in a cleaned dataset of 1,231 pages.

## Ethical Considerations

* Only publicly accessible websites were used
* No personal or user data was collected
* Automated requests followed rate limiting (~1 request/second)
* No interaction with authenticated or private content
