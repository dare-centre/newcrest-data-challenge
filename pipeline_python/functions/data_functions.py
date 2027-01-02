"""
Data-loading utilities for the DARE-Newcrest flotation plant data challenge.

Provides functions for loading raw process data and preprocessed hourly
training and test datasets.
"""

import os

import pandas as pd

###############################################################################
###############################################################################


def _get_data_directory(relative_path="../data"):
    """
    Resolve a target data directory from a child or grandchild directory.
    """
    if os.path.isdir(relative_path):
        return relative_path

    # Accommodate data access from one level down the directory tree.
    current_directory = os.path.dirname(os.path.abspath(__file__))
    parent_directory = os.path.dirname(current_directory)
    return os.path.join(parent_directory, relative_path)


###############################################################################
###############################################################################


def load_raw_data():
    """
    Load the data from the root directory
    """

    target_directory = _get_data_directory("../data/raw_data")
    raw_data = pd.DataFrame()

    try:
        # Attempt data import.
        target_filepath = os.path.join(
            target_directory, "MiningProcess_Flotation_Plant_Database.csv"
        )
        raw_data = pd.read_csv(
            target_filepath, decimal=",", index_col=0, parse_dates=True
        )

    except FileNotFoundError:
        # Handle missing files.
        print(f"Error. Missing file: {target_filepath}.")

    except pd.errors.EmptyDataError:
        # Handle accessible, but empty files.
        print(f"Warning. Empty file: {target_filepath}.")

    return raw_data


###############################################################################
###############################################################################


def load_hourly_data():
    """
    Load the hourly data.
    """

    target_directory = _get_data_directory("../data")

    # Manage Pandas data imports via a dictionary.
    dict_import = {
        "train_data": pd.DataFrame(),
        "test_data": pd.DataFrame(),
    }

    for target_file in dict_import:
        try:
            # Attempt data import.
            target_filepath = os.path.join(
                target_directory, f"hourly_{target_file}.csv"
            )
            dict_import[target_file] = pd.read_csv(
                target_filepath, index_col=0, parse_dates=True
            )

        except FileNotFoundError:
            # Handle missing files.
            print(f"Error. Missing file: {target_filepath}.")

        except pd.errors.EmptyDataError:
            # Handle accessible, but empty files.
            print(f"Warning. Empty file: {target_filepath}.")

    train_x = dict_import["train_data"].drop("% Silica Concentrate", axis=1)
    train_y = dict_import["train_data"]["% Silica Concentrate"].to_frame()
    test_x = dict_import["test_data"].drop("% Silica Concentrate", axis=1)
    test_y = dict_import["test_data"]["% Silica Concentrate"].to_frame()

    return train_x, train_y, test_x, test_y


###############################################################################
###############################################################################
