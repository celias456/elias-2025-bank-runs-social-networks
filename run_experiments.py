""" Runs the simulation experiments of the paper with random number seeds

Each experiment is one configuration of the model. Experiment k is written to
k.csv, the file name that analysis.ipynb, plots.ipynb and make_tables.py read.
The numbering of the experiments is in the README and in the function
experiment_parameters below.

Usage:
    python run_experiments.py                    all 20 experiments
    python run_experiments.py 1 6 11 16          the experiments of Table 1
    python run_experiments.py 1 --iterations 10  a short test of experiment 1
    python run_experiments.py --processes 8      use 8 processes

Replication i of an experiment uses the random number seed i (0, 1, 2, ...),
so a run can be repeated exactly. The simulations of the paper were run
without seeds (see the README), so the results of this script are close to
the numbers in the paper but not equal to them.
"""
import argparse
import os
import mesa
import pandas as pd
from model import BankRunModel

THRESHOLDS = ["One-scattered", "One-clustered",
              "Heterogeneous-uniform", "Heterogeneous-normal"]

# (social_shifting, social_reach, loan_type, shock)
VARIANTS = [(0, 10, "mortgages", 0),        # benchmark (Table 1)
            (0, 10, "consumer loans", 0),   # loan type (Table 4)
            (0, 30, "mortgages", 0),        # increased social reach (Table 3)
            (1, 10, "mortgages", 0),        # social shifting (Table 2)
            (0, 10, "mortgages", 1)]        # borrower default (Table 5)


def experiment_parameters(number):
    """ Returns the model parameters of experiment 1, 2, ..., 20 """
    threshold = THRESHOLDS[(number - 1) // 5]
    social_shifting, social_reach, loan_type, shock = VARIANTS[(number - 1) % 5]
    return {"threshold": threshold, "social_shifting": social_shifting,
            "social_reach": social_reach, "loan_type": loan_type, "shock": shock}


def run_experiment(number, iterations, max_steps, processes, output_folder):
    """ Runs one experiment and writes the results to a CSV file """
    params = experiment_parameters(number)
    params["seed"] = list(range(iterations))

    results = mesa.batch_run(
        BankRunModel,
        parameters=params,
        iterations=1,
        max_steps=max_steps,
        number_processes=processes,
        data_collection_period=1,
        display_progress=True,
    )

    results_df = pd.DataFrame(results)

    # There is one run for each seed. Number the replications by their seed, so
    # that the column "iteration" has the meaning it has in the files of the
    # paper, and put the rows in the same order for any number of processes.
    results_df["iteration"] = results_df["seed"]
    results_df = results_df.sort_values(["iteration", "Step"])
    results_df.to_csv(os.path.join(output_folder, f"{number}.csv"), index=False)


def main():
    """ Reads the command line and runs the experiments """
    parser = argparse.ArgumentParser(
        description="Run the simulation experiments of the paper with seeds.")
    parser.add_argument("experiments", nargs="*", type=int, default=list(range(1, 21)),
                        help="experiment numbers, 1 to 20 (default: all)")
    parser.add_argument("--iterations", type=int, default=1000,
                        help="replications per experiment (default: 1000)")
    parser.add_argument("--max-steps", type=int, default=500,
                        help="time periods per replication (default: 500)")
    parser.add_argument("--processes", type=int, default=1,
                        help="number of processes; 0 uses all cores (default: 1)")
    parser.add_argument("--output-folder", default=".",
                        help="folder for the CSV files (default: this folder)")
    parser.add_argument("--overwrite", action="store_true",
                        help="replace CSV files that already exist")
    args = parser.parse_args()

    processes = None if args.processes == 0 else args.processes

    for number in args.experiments:
        if not 1 <= number <= 20:
            parser.error(f"there is no experiment {number}; the numbers are 1 to 20")

    for number in args.experiments:
        file_name = os.path.join(args.output_folder, f"{number}.csv")
        if os.path.exists(file_name) and not args.overwrite:
            print(f"{file_name} exists and was left as it is (use --overwrite to replace it)")
            continue
        print(f"Experiment {number}: {experiment_parameters(number)}")
        run_experiment(number, args.iterations, args.max_steps, processes,
                       args.output_folder)


if __name__ == "__main__":
    main()
