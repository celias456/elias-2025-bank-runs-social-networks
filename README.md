# Replication package: Bank Runs via Social Networks

This repository contains the code for:

> Elias, Christopher J. (2025). "Bank Runs via Social Networks." *Journal of Economic Interaction and Coordination*, 20(4), 1045–1066. https://doi.org/10.1007/s11403-025-00452-4

The paper builds an agent-based model of a bank and 1000 households in which the decision to withdraw deposits spreads through the households' social networks. A household that withdraws is a "runner". A "liquidity event" occurs when withdrawals exhaust the bank's reserves. The paper simulates 20 variants of the model, 1000 replications of 500 months each, and reports for each variant the percentage of replications with a liquidity event, the percentage of runners and the month of the liquidity event.

## Requirements

- Python with Mesa 2.3.0, NumPy, pandas, Matplotlib and Jupyter.
- The code is written for Mesa 2 (it uses `mesa.time` and `mesa.batch_run` as they are in Mesa 2.3.0). It was not tested with Mesa 3.

The author's environment was Python 3.12.3 on Windows with Mesa 2.3.0, NumPy 1.26.4, pandas 2.2.2 and Matplotlib 3.9.0. Two files describe it:

- `environment.yaml` is the full export of the author's conda environment. It lists Windows builds of the packages, so it can be used on Windows only:

  ```
  conda env create -f environment.yaml
  conda activate bank_run_model
  ```

- `requirements.txt` lists the five packages that the code uses, at the author's versions, for any operating system. With Python 3.12:

  ```
  python -m venv .venv
  .venv\Scripts\activate          (Windows; on macOS or Linux: source .venv/bin/activate)
  pip install -r requirements.txt
  ```

This package was tested on Windows 11 with Python 3.13.11, Mesa 2.3.0, NumPy 2.5.5, pandas 3.1.2 and Matplotlib 3.11.2. Neither of the two installations above was tested as written. See [Verification](#verification).

## Contents

| File | Purpose |
|---|---|
| `model.py` | The model: the classes `Households`, `Banks` and `BankRunModel`. `BankRunModel.step` is one month. |
| `banking_model_functions.py` | The banking part of the model: budgets, savers, loans, repayments, defaults, deposits, withdrawals and the bank's balance sheet. |
| `threshold_model_functions.py` | The social network part of the model: social circles, thresholds, the choice of the first runners ("innovators"), social shifting and the spread of withdrawals. |
| `analysis.ipynb` | Runs one experiment (1000 replications) and calculates the numbers of one table row from a results file. |
| `plots.ipynb` | Draws Figures 3 to 7 from the results files. |
| `run_experiments.py` | Runs any of the 20 experiments with random number seeds. Added for this package. |
| `make_tables.py` | Prints Tables 1 to 5 from the 20 results files. Added for this package. |
| `environment.yaml`, `requirements.txt` | The Python environment; see [Requirements](#requirements). |

Figure 1 (the model space) and Figure 2 (the flow diagram) of the paper are drawings and are not produced by code.

## Data

The paper uses no outside data. Its results are calculated from the output of the simulations: 20 files, `1.csv` to `20.csv`, one for each experiment.

### The 20 experiments

The four threshold types are the values of the model parameter `threshold`. The other four parameters that the experiments change are `social_shifting` (0 or 1), `social_reach` (in cells), `loan_type` and `shock` (1 = borrowers default). All other parameters have the default values in `BankRunModel.__init__`.

| File | `threshold` | `social_shifting` | `social_reach` | `loan_type` | `shock` | Rows of the tables |
|---|---|---|---|---|---|---|
| `1.csv` | `One-scattered` | 0 | 10 | `mortgages` | 0 | Benchmark, One-Scattered: Table 1 and the first row of each pair in Tables 2 to 5 |
| `2.csv` | `One-scattered` | 0 | 10 | `consumer loans` | 0 | Table 4, consumer loan |
| `3.csv` | `One-scattered` | 0 | 30 | `mortgages` | 0 | Table 3, social reach 30 |
| `4.csv` | `One-scattered` | 1 | 10 | `mortgages` | 0 | Table 2, social shifting |
| `5.csv` | `One-scattered` | 0 | 10 | `mortgages` | 1 | Table 5, borrower default |
| `6.csv` to `10.csv` | `One-clustered` | | | | | The same five variants, in the same order |
| `11.csv` to `15.csv` | `Heterogeneous-uniform` | | | | | The same five variants, in the same order |
| `16.csv` to `20.csv` | `Heterogeneous-normal` | | | | | The same five variants, in the same order |

With `shock = 1`, one percent of the borrowers default in month 12 (`defaulters_percent = 1`, `shock_month = 12`). With `social_shifting = 1`, five percent of the households move by one cell each month (`social_shift_percent = 5`).

### The results files of the paper

The 20 files from which the tables and figures of the paper were calculated are archived on Harvard Dataverse: DATAVERSE_DOI_PENDING. They are 124 to 138 MB each, 2.6 GB together, and are not in this repository. `MANIFEST.csv` in the archive lists each file with its size, its SHA-256 checksum and its parameters.

**The simulations of the paper were run without random number seeds, so the code cannot produce these 20 files again.** A new run gives results that are close to those in the paper but not equal to them. The archived files are the record of the simulations of the paper; with them, the tables and figures are reproduced exactly.

### Layout of a results file

A file has one row for each replication and step: 1000 replications × 501 steps = 501,000 rows, and 46 columns.

| Column | Content |
|---|---|
| `RunId`, `iteration` | Number of the replication, 0 to 999. The two columns are equal. |
| `Step` | Step of the model, 0 to 500. Step 0 is month 1, so step 499 is month 500, the last of the 500 months of the paper. Step 500 is one more month, which Mesa runs after `max_steps`; the paper does not use it. |
| `threshold`, `social_shifting`, `social_reach`, `loan_type`, `shock` | The parameters of the experiment. |
| `Month` | Month of the model. |
| `adopters_percent` | Percentage of households that are runners. |
| `liquidity_event` | 1 from the month of a liquidity event, otherwise 0. After a liquidity event the model stops, and the remaining rows of the replication repeat the values of the month of the event. |
| `liquidity_event_month` | Month of the liquidity event; 0 if there was none. |
| `Deposits`, `Required_Liquidity` | The bank's deposits (millions of dollars) and reserves (thousands of dollars), the two series in the figures. |
| the other columns | Further variables of the bank and the households; they are defined in the `DataCollector` in `model.py`. |

A file made by `run_experiments.py` has one more column, `seed`, which is equal to `iteration`.

## How to replicate

### Step 1. The results files

There are three ways to get the files `1.csv` to `20.csv`. Put them in the folder of the code.

**(a) Download the files of the paper** from Harvard Dataverse (see [Data](#data)). This is the only way to get the numbers and figures of the paper exactly.

**(b) Run the experiments with seeds:**

```
python run_experiments.py
```

runs all 20 experiments, and `python run_experiments.py 1 6 11 16` runs the four of Table 1. Replication *i* of each experiment uses seed *i*, so the same command gives the same files every time and on any number of processes (`--processes`). The script does not replace a results file that exists unless `--overwrite` is given. `python run_experiments.py --help` lists the options.

**(c) Run an experiment as the author did**, without a seed: in `analysis.ipynb`, set the parameters and the name of the output file in the cell under "Run the model 1000 times with 500 steps for each run" and run it. As stored, that cell has the parameters of experiment 15 and writes `15.csv`. **It replaces a file of that name without asking**, so do not run it in a folder that holds the files of the paper.

### Step 2. Tables 1 to 5

```
python make_tables.py
```

prints the five tables from the 20 files (`python make_tables.py <folder>` if the files are in another folder). The first number of a row is the percentage of replications with a liquidity event, the next three are the mean, median and standard deviation of the percentage of runners over all replications, and the last three are the mean, median and standard deviation of the month of the liquidity event over the replications that had one.

The same numbers can be calculated for one file at a time with `analysis.ipynb`, as the author did: run the first cell, set the file name in the cell under "Read in a CSV" (stored: `20.csv`), and run that cell and the cell under "Calculate metrics". Skip the cell that runs the model.

All numbers are taken at step 499, the 500th month.

### Step 3. Figures 3 to 7

Run `plots.ipynb`. Each of its five code cells after the import cell draws one figure:

| Figure | Cell | Files and replications |
|---|---|---|
| 3. Threshold type | "Generate the threshold-type plot" | `1.csv`, `6.csv`, `11.csv`, `16.csv`, replication 0 of each |
| 4. Social shifting | "Generate the social shifting plot" | the four of Figure 3, and `4.csv` (replication 1), `9.csv` (2), `14.csv` (0), `19.csv` (0) |
| 5. Increased social reach | "Generate the social reach plot" | the four of Figure 3, and `3.csv` (0), `8.csv` (0), `13.csv` (0), `18.csv` (1) |
| 6. Loan type | "Generate the loan-type plot" | the four of Figure 3, and `2.csv`, `7.csv`, `12.csv`, `17.csv`, replication 0 of each |
| 7. Borrower default | "Generate the default plot" | the four of Figure 3, and `5.csv` (3), `10.csv` (0), `15.csv` (0), `20.csv` (0) |

Each figure shows single replications, so it is the figure of the paper only with the files of the paper. With files from a new run, the figures show other paths.

### Run time

Times are from the test machine (see [Verification](#verification)).

| Step | Time |
|---|---|
| One replication of 500 months | Between a fraction of a second and about 7 seconds. A replication with an early liquidity event is short, because the model stops at the event. |
| One experiment of 1000 replications with one process | Not timed. From the times of single replications, up to about two hours for an experiment with few liquidity events. |
| Experiment 1 with `run_experiments.py --processes 24` | 2 minutes |
| `make_tables.py` for the 20 files | 3 seconds |
| `plots.ipynb` | 16 seconds |

Many processes at once put a heavy, sustained load on the computer; choose `--processes` with that in mind.

## Verification

Checked on 19 December 2026 on Windows 11 with Python 3.13.11, Mesa 2.3.0, NumPy 2.5.5, pandas 3.1.2 and Matplotlib 3.11.2. The tables were read from the published article.

| Result | Status | How it was checked |
|---|---|---|
| Tables 1 to 5 | Reproduced exactly from the files of the paper: all 20 distinct rows, 140 values, including the nine "N/A" entries of Table 4 | `make_tables.py` on the 20 archived files. The calculation cells of `analysis.ipynb` were also run on `20.csv`, with the same result. |
| Figures 3 to 7 | `plots.ipynb` draws the five figures from the files of the paper without error. Figure 4 was compared by eye with the figure file that the author saved: the curves are the same. The other four were not compared. | `plots.ipynb` on the archived files |
| A new run without seeds | The model runs without error and gives files with the layout of the files of the paper | Two replications of experiment 15 with the call in `analysis.ipynb`; four replications each of experiments 3, 9 and 16 with the code of v1.0.0 |
| Runs with seeds repeat exactly | Confirmed for six replications of each of experiments 1, 4, 9, 16 and 20: the files from a run with one process and from a run with four processes are identical | `run_experiments.py` |
| Runs with seeds are close to the paper | Experiment 1, 1000 replications: 78.80, 28.05, 25.40, 11.27, 4.59, 4.00, 2.06, against 77.30, 28.77, 26.20, 11.51, 4.66, 4.00, 2.24 in the first row of Table 1 | `run_experiments.py 1`, then the calculation of `make_tables.py` |

**Not tested.**

- Experiments 2 to 20 with seeds at 1000 replications. How close a new run of these comes to the paper was not measured.
- A full experiment of 1000 replications without seeds.
- The author's package versions (Python 3.12.3, NumPy 1.26.4, pandas 2.2.2, Matplotlib 3.9.0), and the two installations in [Requirements](#requirements) as written.
- The code on macOS or Linux.

**Differences between the article and the code.** These are details of the code that the text of the article describes in other words:

- In the Heterogeneous-Uniform model the thresholds are whole numbers from 1 to 99 (`1 + random.randint(0, 98)`); the article says that they are uniformly distributed between 0 and 100 percent.
- In the Heterogeneous-Normal model a threshold is 1 plus a normal draw with mean 50 and standard deviation 50, rounded; a value below 0 or above 100 is replaced by 50 (the parameter `mean_threshold`). Footnote 8 of the article says that such a value is set to the arithmetic mean of all the thresholds.
- The article's data availability statement says that the data are available from the author on request. They are now archived as described under [Data](#data).

## Versions

- **v1.0.0** is the code as it was when the paper was published.
- Changes since v1.0.0:
  - Changed: `model.py` has a new optional argument `seed` of `BankRunModel`. If it is given, it seeds the three random number generators that the model draws from (Python's `random` module, NumPy, and Mesa's generator). Without it the model runs as in v1.0.0. No other line of the model was changed.
  - Changed: the line `prefix:` at the end of `environment.yaml`, which held a folder path on the author's computer, was removed.
  - Added: `run_experiments.py`, `make_tables.py`, `requirements.txt`, a license, a citation file and a `.gitignore` file. This README replaces the short one of v1.0.0.

## Citation

If you use this code, please cite the paper above. Citation metadata is in `CITATION.cff`.

## License

The code is released under the MIT License; see `LICENSE`.
