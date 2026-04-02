"""
Example: Loading and exploring the NeuroVista dataset
"""

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv('../data/neurovista_page_dataset.csv')

print("=" * 60)
print("NeuroVista Dataset - Quick Start")
print("=" * 60)

# Basic info
print(f"\nDataset shape: {df.shape}")
print(f"Total pages: {len(df)}")

# Separate features and labels
label_cols = ['dyslexia', 'adhd', 'neurotypical']
score_cols = ['dyslexia_score', 'adhd_score', 'neurotypical_score']
feature_cols = [col for col in df.columns if col not in label_cols + score_cols + ['page_id']]

print(f"\nFeatures: {len(feature_cols)}")
print(f"Labels: {len(label_cols)} cognitive profiles")

# Show class distributions
print("\n" + "=" * 60)
print("Class Distributions")
print("=" * 60)

for label in label_cols:
    print(f"\n{label.replace('_label', '').upper()}:")
    print(df[label].value_counts().sort_index())

# Show sample features
print("\n" + "=" * 60)
print("Sample Features (first 5 columns)")
print("=" * 60)
print(df[feature_cols[:5]].head())

# Basic statistics
print("\n" + "=" * 60)
print("Feature Statistics")
print("=" * 60)
print(df[feature_cols].describe())

print("\n" + "=" * 60)
print("Ready to train models!")
print("=" * 60)