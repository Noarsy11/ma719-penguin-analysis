# ma719-penguin-analysis
# MA719 Penguin Analysis

A small data analysis project for MA719. Using Python and pandas, I look at whether penguins on different islands differ in body mass, and whether that difference is really caused by the island.

## Question

**Do penguins on one island differ in body mass from those on another, and is that really an island effect?**

## Main finding

At first, penguins on Biscoe look about 1046 g heavier than those on Torgersen. But this is mostly because Gentoo, the heaviest species, only lives on Biscoe. When I compare only Adelie penguins (the one species found on all three islands), the difference drops to about 230 g, which is less than the normal variation within each island (standard deviation of about 500 g). So the difference comes mainly from the species, not the island.

## Files

| File | What it is |
|---|---|
| `ma719_penguin_analysis.ipynb` | The main notebook: loads and checks the data, cleans it, answers the question, and draws the chart |
| `penguins.csv` | The dataset used in the analysis |
| `functions.py` | My own functions: `mass_difference` and `largest_gap_between` |
| `test_functions.py` | Five pytest tests for my functions, including edge cases (a single value and an empty list) |
| `README.md` | This file |

## Data

The data is the penguin CSV file provided in the MA719 labs. It is a sample of the Palmer Penguins dataset, collected by researchers at Palmer Station, Antarctica, between 2007 and 2009. It has 140 rows (one per penguin) and 7 columns: species, island, bill length, flipper length, body mass, sex and year. Three rows with missing body mass were removed before the analysis, leaving 137.

## How to run it

1. Open `ma719_penguin_analysis.ipynb` in Google Colab or Jupyter.
2. Run all cells from top to bottom (Runtime → Run all). The notebook downloads `penguins.csv` from this repository and creates `functions.py` and `test_functions.py`.
3. The last code cell runs the tests with `python -m pytest test_functions.py -v`. All five should pass.
