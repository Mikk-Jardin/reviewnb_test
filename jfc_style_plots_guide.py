# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: .venv (3.10.12)
#     language: python
#     name: python3
# ---

# %% [markdown]
# # JFC Plot Style Guide
# ---
# ***Author: Mikk Jardin***
#
# ***Date: 2026-01-22***

# %% [markdown]
# # What is this notebook for?
#
# This notebook is a guide on templatizing the visual styles of plots using Matplotlib and Seaborn with the goal of making the visuals of LENA Devs more consistent when presenting to JFC stakeholders.

# %% [markdown]
# The notebooks contains the following:
# * Notebook Setup
# * Sample Code for:
#     * Line Plots
#     * Histograms
#     * Bar Plots
#     * Scatter Plots

# %% [markdown]
# # Notebook Setup

# %% [markdown]
# This section will contain all code cells that **MUST be run** in order to setup the visual style settings of Matplotlib and Seaborn.
#
#
# **It is highly recommended to have these cells in all your notebooks for JFC efforts to create thee visual consistency of LENA developers.**

# %%
# Import packages
import pandas as pd
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# %% [markdown]
# ## Color Dictionary
#
# One aspect of visual consistency is utilizing the same color palette. Below we will create a python dictionary that contains the colors of JFC's brand.

# %% [markdown]
# Whenever you need to make a visual a specific color, you can simpy reference the dictionary and name.
#
# For example: sns.scatterplot(x,
#                 y,
#                 c=`jfc_cmap['Bright Orange']`)

# %%
# Set color dictionary
core_cmap = {
    "White": "#ffffff",
    "Neutral": "#f3f1e5",
    "Red": "#E4002B",
    "Black": "#000000"
}

jfc_cmap = {
    "Bright Orange": "#ffb652",
    "Dark Orange": "#ff9956",
    "Bright Purple": "#b76ee3",
    "Dark Purple": "#dc0096",
    "Bright Green": "#00b764",
    "Dark Green": "#44844e",
    "Bright Blue": "#5dd7ff",
    "Dark Blue": "#00afc5",
    "Bright Grey": "#567af7",
    "Dark Grey": "#1f3845",
}

# %% [markdown]
# ## Matplotlib and Seaborn Parameter Settings
#
# The code cell below does the following:
# * Set the different style parameters for Matplotlib and Seaborn
# * Set the `jfc_cmap` colors as the default colors to use for plots
# * Sets the `core_cmap['Neutral]` color asa the default background of plots (so it matches the background color of the powerpoint template)

# %% [markdown]
# Feel free to modify some of the values to suit your needs.

# %%
# --- Matplotlib-only style (session-wide) ---
mpl.rcParams.update({
    # --- Figure & saving ---
    "figure.dpi": 100,               # Display resolution
    "savefig.dpi": 200,              # Saved image resolution
    "savefig.bbox": "tight",         # Trim whitespace on save
    "savefig.pad_inches": 0.1,       # Padding around saved figure

    # --- Backgrounds ---
    "figure.facecolor": "#f3f1e5",   # Figure background color
    "axes.facecolor": "#f3f1e5",     # Axes background color

    # --- Fonts ---
    "font.size": 11,                 # Base font size

    # --- Axes ---
    "axes.titlesize": 12,            # Title font size
    "axes.labelsize": 11,            # Axis label font size
    "axes.titlepad": 10,             # Space between title and plot
    "axes.grid": False,              # Disable grid by default

    # --- Grid (only if enabled) ---
    "grid.alpha": 0.25,              # Grid transparency
    "grid.linestyle": "-",           # Grid line style

    # --- Lines & markers ---
    "lines.linewidth": 2.0,          # Line thickness
    "lines.markersize": 6,           # Marker size

    # --- Ticks ---
    "xtick.labelsize": 10,           # X tick label size
    "ytick.labelsize": 10,           # Y tick label size
    "ytick.left": False,             # Removes tick marks 
    "ytick.right": False,            # Removes tick marks
    "xtick.top": False,              # Removes tick marks
    "xtick.bottom": False,           # Removes tick marks 

    # --- Layering ---
    "axes.axisbelow": True,          # Draw gridlines and ticks below plot elements

    # --- Legend ---
    "legend.fontsize": 10,           # Legend text size
    "legend.frameon": False,         # Remove legend box

    # --- Patches (bars, boxes, fills) ---
    "patch.linewidth": 0.0,          # Remove borders from patches
})

# --- Color cycle (Matplotlib-native, no extra imports) ---
mpl.rcParams["axes.prop_cycle"] = mpl.cycler(
    color=list(jfc_cmap.values())        # Line/bar color sequence
)


# %% [markdown]
# ## Functions

# %%
def haversine(lat1, lon1, lat2, lon2):
    # Earth radius in kilometers
    R = 6371.0
    
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = np.sin(dlat / 2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2)**2
    c = 2 * np.arcsin(np.sqrt(a))
    
    return R * c


# %%
def apply_thousands_format(ax, axis="y", style="k"):
    if style == "comma":
        fmt = mticker.StrMethodFormatter("{x:,.0f}")
    else:  # "k"
        fmt = mticker.EngFormatter()
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(fmt)



# %% [markdown]
# # Load Data

# %%
df = pd.read_csv('202512-divvy-tripdata.csv')
df.head()

# %%
df.info()

# %%
# Feature Engineering
df['ended_at'] = pd.to_datetime(df['ended_at'])
df['started_at'] = pd.to_datetime(df['started_at'])

df['ride_date'] = df['started_at'].dt.date

df['ride_duration'] = df['ended_at'] - df['started_at']
df['ride_duration'] = round(df['ride_duration'].dt.seconds / 60, 1)

df["distance_km"] = round(haversine(
    df["start_lat"],
    df["start_lng"],
    df["end_lat"],
    df["end_lng"]
), 1)


# %%
df.head()

# %% [markdown]
# # Sample Plots

# %% [markdown]
# ## Line Plots

# %%
_df = df['ride_date'].value_counts()
fig, ax = plt.subplots(1, 1)

sns.lineplot(_df)

ax.set_title('Number of Booked Bike Shares Per Day')
ax.set_ylabel('Ride Shares')
ax.set_xlabel('Date')

ax.tick_params(axis="x", labelrotation=45)


# %%
_df = df['ride_date'].value_counts()
fig, ax = plt.subplots(1, 1)

sns.lineplot(_df,
             color=jfc_cmap['Bright Green']) # Reference the jfc_cmap to specify the color of plot

ax.set_title('Number of Booked Bike Shares Per Day')
ax.set_ylabel('Ride Shares')
ax.set_xlabel('Date')

ax.tick_params(axis="x", labelrotation=45)


# %% [markdown]
# ## Histograms/Histplots

# %%
df['ride_duration'].describe()

# %%
_df = df[df['ride_duration'] < 100]
fig, ax = plt.subplots(1, 1)

sns.histplot(_df['ride_duration'])

ax.set_title('Distribution of Ride Durations')
ax.set_ylabel('Count')
ax.set_xlabel('Ride Duration')

# %%
_df = df[df['ride_duration'] < 100]
fig, ax = plt.subplots(1, 1)

sns.histplot(_df['ride_duration'])

ax.set_title('Distribution of Ride Durations')
ax.set_ylabel('Count')
ax.set_xlabel('Ride Duration')

# Mark median mileage
_med = _df['ride_duration'].median()
ax.axvline(_med,
            linestyle='--',
            color='black',
            label='median')
ax.text(x=_med + 1, # +1000 adjusts the text a little to the right
        y=ax.get_ylim()[1] * 0.5,
        s=f"{round(_med, 1)} mins (median)")

# %%
_df = df[df['ride_duration'] < 100]
fig, ax = plt.subplots(1, 1)

sns.histplot(_df['ride_duration'])

ax.set_title('Distribution of Ride Durations')
ax.set_ylabel('Count')
ax.set_xlabel('Ride Duration')

# Ride Type dictionary
ride_type_dict = {
    'classic_bike': 'Classic',
    'electric_bike': 'Electric'
}


buffer = 0.3
for ride_type in _df['rideable_type'].unique():

    _med = df[df['rideable_type'] == ride_type]['ride_duration'].median()

    ax.axvline(_med,
               linestyle='--',
               color=core_cmap['Black'],
               label=f'{ride_type_dict[ride_type]} median')
    
    ax.text(x=_med,
            y=ax.get_ylim()[1] * buffer,
            s=f"{ride_type_dict[ride_type]} {round(_med, 1)} mins")
    
    buffer += 0.3

# %% [markdown]
# ## Bar Plots

# %%
_df = df['member_casual'].value_counts()
fig, ax = plt.subplots(1, 1)

sns.barplot(_df,
            palette=[jfc_cmap['Bright Green'], jfc_cmap['Bright Blue']]
            )

ax.set_title('Number of Bike Shares by Member Type')
ax.set_ylabel('Count')
ax.set_xlabel('Member Type')

ax.set_xticks([0, 1], ['Member', 'Casual'])

# Use Tick Formatter to Clean up big values
apply_thousands_format(ax, axis="y", style="k")

# %%
_df = df['member_casual'].value_counts()
fig, ax = plt.subplots(1, 1)

sns.barplot(_df,
            palette=[jfc_cmap['Bright Green'], jfc_cmap['Bright Orange']]
            )

ax.set_title('Number of Bike Shares by Member Type')
ax.set_ylabel('Count')
ax.set_xlabel('Member Type')

ax.set_xticks([0, 1], ['Member', 'Casual'])

# Use Tick Formatter to Clean up big values
apply_thousands_format(ax, axis="y", style="k")

# Sometimes you will need grid lines to make your plots easier to read
ax.grid(True,
        axis="y", # or 'y' if you want horizontal
        alpha=0.5, # opacity
        )

# %% [markdown]
# ## Scatter Plots

# %%
fig, ax = plt.subplots(1, 1)

sns.scatterplot(x=df['ride_duration'],
                y=df['distance_km'])

ax.set_title('Ride Duration vs. Distance Traveled')
ax.set_ylabel('Distance Traveled')
ax.set_xlabel('Ride Duration')

# Use Tick Formatter to Clean up big values
apply_thousands_format(ax, axis="x", style="comma")


# %%
fig, ax = plt.subplots(1, 1)

sns.scatterplot(x=df['ride_duration'],
                y=df['distance_km'],
                hue=df['member_casual'],
                palette=[jfc_cmap['Bright Green'], jfc_cmap['Bright Orange']])

ax.set_title('Ride Duration vs. Distance Traveled')
ax.set_ylabel('Distance Traveled')
ax.set_xlabel('Ride Duration')

# Use Tick Formatter to Clean up big values
apply_thousands_format(ax, axis="y", style="comma")


# %%
