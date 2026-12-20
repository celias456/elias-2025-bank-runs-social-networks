# Code for: Bank Runs via Social Networks

This repository contains the Python code for:

> Elias, Christopher J. (2025). "Bank Runs via Social Networks." *Journal of Economic Interaction and Coordination*, 20(4), 1045–1066. https://doi.org/10.1007/s11403-025-00452-4

The paper builds an agent-based model of a bank and 1000 households in which the decision to withdraw deposits spreads through the households' social networks. A household that withdraws is a "runner". A "liquidity event" occurs when withdrawals exhaust the bank's reserves. The paper simulates 20 variants of the model, 1000 replications of 500 months each, and reports for each variant the percentage of replications with a liquidity event, the percentage of runners and the month of the liquidity event.

## Requirements

Python with Mesa 2.3.0, NumPy, pandas, Matplotlib and Jupyter. The code is written for Mesa 2, not Mesa 3.

- `requirements.txt` lists the packages at the author's versions, for any operating system:

  ```
  python -m venv .venv
  .venv\Scripts\activate          (Windows; on macOS or Linux: source .venv/bin/activate)
  pip install -r requirements.txt
  ```

- `environment.yaml` is the export of the author's conda environment (Python 3.12, Windows only):

  ```
  conda env create -f environment.yaml
  conda activate bank_run_model
  ```

## Contents

| File | Purpose |
|---|---|
| `model.py` | The model: the classes `Households`, `Banks` and `BankRunModel`. `BankRunModel.step` is one month. |
| `banking_model_functions.py` | The banking part of the model: budgets, loans, repayments, defaults, deposits, withdrawals and the bank's balance sheet. |
| `threshold_model_functions.py` | The social network part of the model: social circles, thresholds, the first runners, social shifting and the spread of withdrawals. |
| `run_experiments.py` | Runs any of the 20 experiments of the paper with random number seeds. |
| `make_tables.py` | Prints Tables 1 to 5 from the 20 results files. |
| `analysis.ipynb` | The author's notebook: runs one experiment and calculates the numbers of one table row from a results file. |
| `plots.ipynb` | Draws Figures 3 to 7 from the results files. |

## How to run

**1. Run the experiments.**

```
python run_experiments.py
```

runs all 20 experiments and writes the results files `1.csv` to `20.csv` (about 130 MB each) in the folder of the code. `python run_experiments.py 1 6 11 16` runs only the four experiments of Table 1. Replication *i* of each experiment uses seed *i*, so the same command gives the same files every time. `python run_experiments.py --help` lists the options, including `--processes` for running replications in parallel and `--overwrite`.

The 20 experiments are four threshold types with five variants each:

| Files | `threshold` | Variant |
|---|---|---|
| `1.csv`, `6.csv`, `11.csv`, `16.csv` | `One-scattered`, `One-clustered`, `Heterogeneous-uniform`, `Heterogeneous-normal` | Benchmark (Table 1) |
| `2.csv`, `7.csv`, `12.csv`, `17.csv` | the same four | `loan_type = 'consumer loans'` (Table 4) |
| `3.csv`, `8.csv`, `13.csv`, `18.csv` | the same four | `social_reach = 30` (Table 3) |
| `4.csv`, `9.csv`, `14.csv`, `19.csv` | the same four | `social_shifting = 1` (Table 2) |
| `5.csv`, `10.csv`, `15.csv`, `20.csv` | the same four | `shock = 1`, borrowers default (Table 5) |

All other parameters have the default values in `BankRunModel.__init__`.

**2. Tables 1 to 5.**

```
python make_tables.py
```

prints the five tables from the 20 files (`python make_tables.py <folder>` if the files are in another folder). Each row gives the percentage of replications with a liquidity event; the mean, median and standard deviation of the percentage of runners; and the mean, median and standard deviation of the month of the liquidity event.

**3. Figures 3 to 7.** Run `plots.ipynb`. Each of its five code cells after the import cell draws one figure from the results files. The figures show single replications.

**Run time.** One replication takes between a fraction of a second and about 7 seconds, so an experiment of 1000 replications can take up to about two hours on one process. Many processes at once put a heavy, sustained load on the computer; choose `--processes` with that in mind.

## Notes

- The simulations of the paper were run without random number seeds, so a new run gives numbers and figures that are close to those in the paper but not equal to them. The 20 results files of the paper (2.6 GB) are not in the repository; they are available from the author on request.
- The cell of `analysis.ipynb` that runs the model writes a results file (as stored, `15.csv`) and replaces a file of that name without asking.
- The tag `v1.0.0` is the code as it was when the paper was published. Since then, `BankRunModel` got an optional `seed` argument (without it the model runs as before), and `run_experiments.py`, `make_tables.py` and `requirements.txt` were added.

## Citation and license

If you use this code, please cite the paper above; the details are in `CITATION.cff`. The code is released under the MIT License; see `LICENSE`.
