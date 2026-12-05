# CIS 9557 – Individual Assignment 2

## Project overview

This project evaluates the effectiveness and profitability of a promotional offer for AAA Clothing. The Python program compares customers who were offered the promotion with customers who were not offered it, uses K-Means clustering to create customer segments, and evaluates whether the promotion should be offered to everyone or only to selected segments. It also estimates whether the value created by targeted promotion justifies the annual cost of external customer data.

The main program is `code/analysis.py`. Run this file from the project folder to perform the analysis and create the tables and charts in the `outputs/` folder.

## Project structure

```text
CIS9557_Assignment2/
├── README.md
├── code/
│   ├── analysis.py
│   └── build_report.py          # Optional; see note below
├── data/
│   ├── aaa_clothing_experiment_data.csv
│   └── [Excel workbook containing the outputs]
├── outputs/                     # Created/populated by analysis.py
└── AI_Use/
    ├── AI_Use_Statement.md
    ├── ChatGPT transcript(s)
    └── Gemini transcript(s)
```

The exact Excel workbook filename and transcript filenames may differ. The original CSV is the input dataset; the Excel workbook is included as a convenient way to review the results.

## How to read the program

Read `analysis.py` from top to bottom. The numbered comments (`Step 1`, `Step 2`, and so on) identify each operation, while the larger section headings show which assignment question the code addresses. Most steps follow the same pattern: define or select the data, calculate a statistic or result, print it for review, and/or save it as an output file.

### Section 1 – Promotional Effectiveness

This section determines whether sending the promotion changed the 30-day purchase rate and whether the overall offer was profitable. It calculates the treatment and control group sizes and purchase rates, the absolute treatment effect and relative lift, then tests the difference statistically and calculates a 95% confidence interval. Finally, it estimates monthly and annual incremental profit if the promotion were sent to the full eligible population and exports Exhibit 1.

### Section 2 – Customer Segmentation

This section groups customers using four characteristics: age, annual income, apparel website visits, and category spending. It examines the variables, standardizes them so that variables measured on different scales do not dominate the distance calculations, and compares K-Means solutions with two through six clusters using inertia and an elbow plot. The program selects four clusters, assigns every customer to a segment, and exports the segment profile table and comparison chart (Exhibits 2–4).

### Section 3 – Targeting Value and Recommendation

This section tests the promotion separately within each customer segment by comparing the treatment and control purchase rates. It calculates the incremental profit per customer offered in each segment and marks a segment for targeting only when that value is positive; it then projects each segment's share to the eligible population and exports Exhibit 5. The program compares no promotion, blanket promotion, and targeted promotion, annualizes the estimated profits, subtracts the annual data cost, and calculates the break-even data cost and maximum justifiable subscription fee (Exhibit 6).

### Section 4 – Concluding Remarks and Implementation Guidelines

This section creates a compact summary table of the main policy and financial findings from the analysis. It exports that table to the outputs folder so the key results can be referenced when writing the management conclusion. The values in the current `conclusion_summary` table are typed directly into the code, so update them if the underlying data or calculations change.

## Step-by-step guide

The summaries below group the numbered steps in blocks of five so that the program is easier to follow without explaining every individual line.

**Steps 1–5 – Set up the analysis and measure the initial promotion effect.** These steps import the required libraries, establish the project paths, load the CSV, and check that the important columns are present and valid. The data is then divided into treatment and control groups, and the program calculates each group's sample size and purchase rate. It finishes this block by measuring the absolute treatment effect and relative lift.

**Steps 6–10 – Test the result, estimate blanket profitability, and prepare segmentation.** These steps calculate the two-proportion z-test and its p-value, construct the 95% confidence interval, and estimate the monthly and annual profit or loss from offering the promotion to everyone. The program saves the overall experiment results as Exhibit 1. It then selects the four customer characteristics that will be used for clustering.

**Steps 11–15 – Examine the variables and choose the number of customer segments.** These steps summarize the four clustering variables, standardize them, and fit K-Means models for K values from 2 to 6. The program records each model's inertia and creates the elbow plot to compare the candidate cluster solutions. Based on the elbow assessment, the code sets the final number of clusters to four and assigns customers to those clusters.

**Steps 16–20 – Profile the clusters and prepare the segment-level analysis.** These steps calculate each cluster's customer count, share, and average values in the original units, then create a chart comparing the standardized profiles. The program next defines the financial and population assumptions used in the targeting analysis, creates a list for storing segment results, and identifies the cluster IDs to evaluate. Together, these steps turn the cluster labels into interpretable customer segments and prepare the next section.

**Steps 21–25 – Measure promotion performance within each segment.** These steps loop through the clusters and calculate separate treatment and control purchase rates for each one. They use those rates to estimate the incremental profit per customer offered, identify segments with positive expected profit, and project each segment's size to the 50,000 eligible customers. The resulting segment-level table is exported as Exhibit 5, and the program recalculates overall treatment and control rates for the policy comparison.

**Steps 26–30 – Compare policies and calculate the value of customer data.** These steps calculate monthly profits under blanket and targeted promotion, alongside the no-promotion baseline, and convert the estimates to annual values. The no-data benchmark is the better of no promotion and blanket promotion, so targeted promotion is compared with the strongest policy that does not require the external data. The program then subtracts annual data costs and calculates the break-even total data cost and maximum subscription fee.

**Steps 31–35 – Export the policy comparison and create the final summary.** These steps organize the policy profits and data-value calculations into Exhibit 6 and print a recommendation based on whether targeted promotion remains profitable after data costs. The final steps create and export a concise table of the assignment's main findings for use in the concluding discussion. This last summary is a reporting aid; its displayed values should be checked against the latest Exhibit 6 results before submission.

## Input data and outputs

The program expects the original dataset at:

```text
data/aaa_clothing_experiment_data.csv
```

When `code/analysis.py` runs successfully, it creates or updates the `outputs/` folder and writes the following files:

- `exhibit_1_overall_results.csv` – overall treatment/control results, statistical test, confidence interval, and blanket promotion profitability.
- `section_2_variable_summary.csv` – descriptive statistics for the four clustering variables.
- `exhibit_2_elbow_results.csv` – inertia values for the candidate K-Means solutions.
- `ehibit_2_elbow_plot.png` – elbow chart (the current script has a spelling error in this filename; see the pre-run checks below).
- `exhibit_3_segment_profiles.csv` – cluster sizes, shares, and average customer characteristics.
- `exhibit_4_segment_profiles.png` – standardized customer segment comparison chart.
- `exhibit_5_segment_effects_profit.csv` – segment-level treatment effects, profit estimates, and targeting decisions.
- `exhibit_6_policy_and_data_value.csv` – comparison of promotion policies and external data economics.
- `section_4_conclusion_summary.csv` – summary of the main findings.

For ease of reading, an Excel workbook containing the outputs has also been added to the `data/` folder. The workbook is a convenient way to review the results; the CSV files and chart images in `outputs/` are the files written by the Python program.

## Requirements and how to run

The program uses Python and the following external packages:

- `pandas`
- `numpy`
- `scipy`
- `scikit-learn`
- `matplotlib`

Install them from the VS Code terminal if they are not already available:

```bash
pip install pandas numpy scipy scikit-learn matplotlib
```

Open the project folder in VS Code, open the terminal, make sure the terminal is at the project root (the folder containing `code/` and `data/`), and run:

```bash
python code/analysis.py
```

The program uses `Path(__file__)` to locate the project folder, so keeping `analysis.py` inside the `code/` folder and the CSV inside `data/` is important. The `outputs/` folder is created automatically if it does not already exist.

## AI use documentation

AI tools were used as supplementary assistance during completion of this assignment. The `AI_Use/` folder should contain the AI-use statement and the complete, unedited transcripts of the relevant ChatGPT and Gemini conversations used for the assignment. The README is only a guide to those materials; it does not replace the declaration or the transcripts. Before submission, confirm that every relevant conversation is included and that the transcript files open correctly.

