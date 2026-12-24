# Premier League Kits Analysis (1999–2026)

An exploratory data analysis and image-processing notebook examining **1,512 Premier League football kits** (seasons `99-00` through `25-26`, filtered to kits with more than 20 ratings).

Built to practice `pandas`, `numpy`, `matplotlib`/`seaborn`, image processing with `Pillow`, and clustering/dimensionality reduction with `scikit-learn`.

## Key Findings

- **Ratings are remarkably flat:** Across kit types (Home/Away/Third), designs, color counts, and KMeans visual clusters, average ratings sit steadily around **3.5 / 5**.
- **Minimal nostalgia effect:** Across the 12 clubs with the most seasons, rating slopes average roughly **−0.005 points per year** — older kits score slightly higher, but barely.
- **Kits are getting visually busier:** Both `ratio_1` (dominant color share) and `ratio_1 + ratio_2` trend downward over the seasons, pointing to less plain, more multi-colored designs over time.
- **Brighter primary colors skew lower:** In the bottom 10% of rated kits, a bright dominant color (`is_bright_1`) appears about **24 percentage points more often** than in the top 10%.
- **Human labels vs. KMeans colors:** Exact word overlap between human `primary_color` labels and XKCD names mapped from KMeans centroids is noisy, largely because synonyms (e.g., _red_ vs. _strawberry_) sit closer in LAB color space than word matches (e.g., _yellow_ vs. _orangey yellow_).

## Example Plots

![Ratio of dominant color over time](images/ratio_over_time.png)
![Top 10 Highest Rated Kits](images/top_10_dashboard.png)

All charts and custom Top 10 / Worst 10 dashboards are embedded directly inside [`notebooks/analysis.ipynb`](notebooks/analysis.ipynb).

## What's Inside

1. **Data cleaning** — removing missing/low-vote rows (`> 20` votes), handling carry-over seasons, generating `kit_id`.
2. **Tabular EDA** — brand share, primary colors, ratings by brand/type/design, trends & nostalgia slopes.
3. **Image processing** — center-cropping, KMeans dominant color extraction (`k=4`), mapping to XKCD color names in LAB space.
4. **Color & rating analysis** — human labels vs. extracted colors, dominance ratios vs. ratings and time.
5. **Clustering** — KMeans (`k=3`) on color ratios and brightness, visualized with PCA and t-SNE.
6. **Top 10 / Worst 10 dashboards** — custom matplotlib leaderboards and kit grids.
7. **Top vs. bottom 10% comparison** — simplicity, brightness, and color distributions.

## Data

1. Football kits data was scraped from [`https://www.footballkitarchive.com/`](https://www.footballkitarchive.com/)
2. XKCD color list (`rgb.txt`) from [the XKCD color survey](https://xkcd.com/color/rgb.txt)
