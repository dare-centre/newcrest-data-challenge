"""
Model visualisation utilities for the DARE-Newcrest flotation plant data
challenge.

Provides functions for plotting observed versus modelled values, visualising
time-series predictions, and displaying model performance metrics.
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

###############################################################################
###############################################################################


def plot_model_fit(x, y_obs, y_mod, mod_metrics=None, **kwargs):
    """
    Visualise model predictions against observed values.

    Generate side-by-side plots showing observed versus modelled values and
    their corresponding time series. Optionally display model performance
    metrics.
    """
    # Sort values for plotting by x axis.
    sns.set_theme(style="whitegrid", font_scale=1.2)

    # Plot.
    _fig, axes = plt.subplots(
        nrows=1, ncols=2, figsize=(14, 5), gridspec_kw={"width_ratios": [2, 3]}
    )
    ax = axes[0]
    ax.scatter(y_obs, y_mod, s=10)

    # Get limits.
    lims = [np.minimum(y_obs.min(), y_mod.min()), np.maximum(y_obs.max(), y_mod.max())]

    # Plot a 1:1 line.
    ax.plot(lims, lims, "--", color="xkcd:bright red", lw=4)

    # Add text with model performance.
    if mod_metrics is not None:
        ax.text(
            0.95,
            0.05,
            (
                f"R2 = {mod_metrics['r2']:.2f}\n"
                f"RMSE = {mod_metrics['rmse']:.2f}\n"
                f"MAE = {mod_metrics['mae']:.2f}"
            ),
            horizontalalignment="right",
            verticalalignment="bottom",
            bbox={"edgecolor": "black", "facecolor": "white"},
            transform=ax.transAxes,
        )

    # Set axis limits to be the same.
    ax.set_xlim(lims)
    ax.set_ylim(lims)

    ax.set_xlabel("Observed", labelpad=10)
    ax.set_ylabel("Modelled", labelpad=10)
    ax.set_title(kwargs.get("title", "Model fit"), pad=15)

    # Plot the time series.
    ax = axes[1]
    ax.plot(x, y_obs, label="Observed", color="xkcd:blue")
    ax.plot(x, y_mod, label="Modelled", color="xkcd:orange")
    ax.set_xlabel("Date", labelpad=10)
    ax.set_ylabel("Value", labelpad=10)

    # Format the times on the x axis.
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))

    # Rotate the x axis labels.
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")

    ax.set_title(f"Time series - {kwargs.get('title', 'Model fit').lower()}", pad=15)
    plt.legend()
    plt.show()


###############################################################################
###############################################################################
