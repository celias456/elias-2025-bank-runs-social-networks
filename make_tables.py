""" Calculates Tables 1 to 5 of the paper from the simulation results

Reads the files 1.csv to 20.csv and prints the five tables. The calculations
are those of analysis.ipynb, applied to all 20 files.

Usage:
    python make_tables.py              the files are in this folder
    python make_tables.py results      the files are in the folder "results"
"""
import os
import sys
import pandas as pd

MODELS = ["One-Scattered", "One-Clustered", "Het-Uniform", "Het-Normal"]

# Experiment number of the benchmark of each model
BENCHMARK = [1, 6, 11, 16]

# Table: (title, name of the second column, label and offset from the
# benchmark of each row)
TABLES = [("Table 1. Threshold type", "", [("", 0)]),
          ("Table 2. Social shifting", "Social shifting", [("No", 0), ("Yes", 3)]),
          ("Table 3. Increased social reach", "Social reach", [("10", 0), ("30", 2)]),
          ("Table 4. Loan type", "Loan type",
           [("Mortgage loan", 0), ("Consumer loan", 1)]),
          ("Table 5. Borrower default", "Default", [("No", 0), ("Yes", 4)])]

COLUMNS = ["Step", "adopters_percent", "liquidity_event", "liquidity_event_month"]


def metrics(file_name):
    """ Calculates the seven numbers of a table row from one results file """
    results_df = pd.read_csv(file_name, usecols=COLUMNS)

    results_filtered = results_df[(results_df.Step == 499)]
    liquidity_event = results_filtered["liquidity_event"]
    runners_percent = results_filtered["adopters_percent"]

    results_filtered_liquidity_event = results_filtered[(
        results_filtered.liquidity_event == 1)]
    liquidity_event_month = results_filtered_liquidity_event["liquidity_event_month"]

    return [liquidity_event.mean()*100,
            runners_percent.mean(), runners_percent.median(), runners_percent.std(),
            liquidity_event_month.mean(), liquidity_event_month.median(),
            liquidity_event_month.std()]


def main():
    """ Prints the five tables """
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    rows = {}

    for title, second_column, variants in TABLES:
        print()
        print(title)
        print(f"{'Model':<15}{second_column:<16}{'Liq. event %':>13}"
              f"{'Runners %: mean':>17}{'median':>9}{'std. dev.':>11}"
              f"{'Period: mean':>14}{'median':>9}{'std. dev.':>11}")
        for model, benchmark in zip(MODELS, BENCHMARK):
            for label, offset in variants:
                number = benchmark + offset
                file_name = os.path.join(folder, f"{number}.csv")
                if not os.path.exists(file_name):
                    print(f"{model:<15}{label:<16}  {file_name} not found")
                    continue
                if number not in rows:
                    rows[number] = metrics(file_name)
                values = ["N/A" if pd.isna(value) else f"{value:.2f}"
                          for value in rows[number]]
                print(f"{model:<15}{label:<16}{values[0]:>13}{values[1]:>17}"
                      f"{values[2]:>9}{values[3]:>11}{values[4]:>14}"
                      f"{values[5]:>9}{values[6]:>11}")


if __name__ == "__main__":
    main()
