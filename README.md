# THE REGIME — Textured Hair Product Recommendation Engine

A content-based product recommendation engine built for textured hair care. Given a product, THE REGIME recommends similar products based on ingredient composition and product category — returning a percent match score for each recommendation.

## Overview

The textured hair care market is fragmented and hard to navigate. Consumers often don't know which products are genuinely similar to ones they already love. THE REGIME solves this by analyzing product ingredients and attributes to surface meaningful matches.

## How It Works

1. **Data Collection** — Built a Selenium-based web scraper to pull product data from Target's textured hair care catalog across 6 categories (leave-in conditioners, deep conditioners, shampoos, gels, curl enhancers, co-washes). Collected brand, product name, ingredients, price, and category for 379 products.

2. **Feature Engineering** — Cleaned and structured ingredient strings, encoded product categories as binary features, and built a combined feature matrix across all products.

3. **Recommendation Model** — Applied cosine similarity across the feature matrix to compute pairwise product similarity scores. Each recommendation returns a percent match based on ingredient and category overlap.

4. **Visualization** — Used t-SNE (via scikit-learn) to reduce the product feature space to 2D and visualize product clustering by category and ingredient profile.

5. **Deployment** — Built a Flask server to serve recommendations via API.

## Tech Stack

- **Scraping:** Python, Selenium, pandas
- **Modeling:** scikit-learn (cosine similarity, t-SNE), numpy
- **Visualization:** matplotlib
- **Deployment:** Flask

## Data

- 379 textured hair products scraped from Target
- 6 product categories
- Features: brand, ingredients, product type, price

## Built By

Co-founders: Yan Lawrence & Paula Wambi
Contributors: CoderLawe, Attahsosah (engineering interns)
