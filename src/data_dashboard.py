'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This is a driver file for the data dashboard including the view function and the controller.
'''

import pandas as pd
import requests

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from canadians import Canadians
from immigrants import Immigrants
from model_functions import *

CANADIANS_INCOME = 'https://www150.statcan.gc.ca/t1/tbl1/en/dtl!downloadDbLoadingData.action?pid=1110023901&latestN=0&startDate=20210101&endDate=20210101&csvLocale=en&selectedMembers=%5B%5B7%2C8%2C13%5D%2C%5B%5D%2C%5B%5D%2C%5B3%5D%2C%5B1%2C5%5D%5D&checkedLevels=0D1%2C0D3%2C1D1%2C1D2%2C1D3%2C2D1%2C2D2%2C3D1'
IMMIGRANT_INCOME = 'https://www150.statcan.gc.ca/t1/tbl1/en/dtl!downloadDbLoadingData.action?pid=4310002701&latestN=0&startDate=20210101&endDate=20210101&csvLocale=en&selectedMembers=%5B%5B%5D%2C%5B%5D%2C%5B%5D%2C%5B8%2C9%2C10%2C11%2C12%2C13%5D%2C%5B4%2C5%2C6%2C7%2C8%2C9%2C10%5D%2C%5B1%2C9%2C10%5D%5D&checkedLevels=0D1%2C0D2%2C1D1%2C1D2%2C2D1'

# View function


def make_bar_graph_from_data_frame(ax, df1, xticklabels, title):
    """
    Creates and updates the bar graph on the given Matplotlib Axes with improved readability.

    Args:
        ax (matplotlib.axes.Axes): The Matplotlib Axes object to draw the graph on.
        df1 (pandas.DataFrame): DataFrame containing the data to plot.
        xticklabels (list): List of labels for the x-axis (e.g., regions).
        title (str): Title of the graph.

    Raises:
        TypeError: If the arguments are not the wanted types.

    """
    if not isinstance(ax, plt.Axes):
        raise TypeError("The ax argument must be a Matplotlib Axes object.")
    if not isinstance(df1, pd.DataFrame):
        raise TypeError("The df1 argument must be a Pandas DataFrame.")
    if not isinstance(xticklabels, list):
        raise TypeError("The xticklabels argument must be a list.")
    if not isinstance(title, str):
        raise TypeError("The title argument must be a string.")

    ax.clear()
    try:
        df1.plot(kind='bar', x='region', legend=True, ax=ax)

        # Rotate x-axis labels for readability
        ax.set_xticklabels(xticklabels, rotation=45, ha="right", fontsize=5)

        # Adjust titles and labels with smaller font sizes
        ax.set_title(title, fontsize=5)
        ax.set_xlabel("Regions", fontsize=5)
        ax.set_ylabel("Median Income Difference (CAD)", fontsize=5)
        ax.tick_params(axis="x", labelsize=5)
        ax.tick_params(axis="y", labelsize=5)

        # Move legend outside the plot
        ax.legend(loc="upper left", bbox_to_anchor=(1.05, 1), fontsize=5)

        # Automatically adjust layout for spacing
        ax.figure.tight_layout(pad=2.0)
    except Exception as e:
        raise RuntimeError(f"Error while plotting the graph: {e}")


def fetch_and_prepare_data():
    """
    Fetches, cleans, and prepares income data from predefined URLs.

    Returns:
        tuple: A tuple containing two DataFrames:
            - general_income_df (pandas.DataFrame): Cleaned DataFrame for general income data.
            - immigrant_income_df (pandas.DataFrame): Cleaned DataFrame for immigrant income data.

    Raises:
        RuntimeError: If fetching or cleaning data fails.
    """
    try:
        download_csv(CANADIANS_INCOME, "canadians_income.csv")
        download_csv(IMMIGRANT_INCOME, "immigrants_income.csv")

        general_income_df = read_csv_to_dataframe("canadians_income.csv")
        immigrant_income_df = read_csv_to_dataframe("immigrants_income.csv")

        general_income_df = clear_canadians_dataframe(general_income_df)
        immigrant_income_df = clear_immigrants_dataframe(immigrant_income_df)

        return general_income_df, immigrant_income_df
    except Exception as e:
        raise RuntimeError(f"Failed to fetch and prepare data: {e}")


def update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes,
                 age_var, gender_var, admission_year_var, difference_type_var):
    """
    Updates the bar graph based on the current dropdown selections.

    Args:
        ax (matplotlib.axes.Axes): The Matplotlib Axes object to update the graph on.
        canvas (FigureCanvasTkAgg): Canvas object for embedding Matplotlib in Tkinter.
        general_income_df (pandas.DataFrame): DataFrame containing general income data.
        immigrant_income_df (pandas.DataFrame): DataFrame containing immigrant income data.
        attributes (dict): Dictionary containing demographic attributes.
        age_var (tk.StringVar): Variable holding the selected age group.
        gender_var (tk.StringVar): Variable holding the selected gender.
        admission_year_var (tk.StringVar): Variable holding the selected admission year.
        difference_type_var (tk.StringVar): Variable holding the selected income difference type.

    Raises:
        RuntimeError: If the graph update process fails.
    """
    age = [age_var.get()]
    gender = [gender_var.get()]
    admission_year = [admission_year_var.get()]
    difference_type = difference_type_var.get().lower()

    try:
        if not all([age, gender, admission_year, difference_type]):
            raise ValueError("All dropdowns must have a valid selection.")

        canadians_list = create_canadians_list(
            general_income_df, age, gender, [])
        immigrants_list = create_immigrants_list(
            immigrant_income_df, age, gender, [], admission_year
        )

        results_df = calculate_median_income_difference_between_canadians_and_immigrants(
            canadians_list, immigrants_list, difference_type
        )

        if results_df.empty:
            ax.clear()
            ax.set_title("No Data Available")
            canvas.draw()
            return

        # Validate DataFrame structure
        if 'region' not in results_df.columns:
            raise ValueError("Results DataFrame missing 'region' column")
        
        region_list = results_df["region"].tolist()
        if not region_list:
            ax.clear()
            ax.set_title("No Regional Data Available")
            canvas.draw()
            return

        title = f"2021 Median Income Difference\n(Age: {age[0]}, Gender: {
            gender[0]}, Admission Year: {admission_year[0]}, Type: {difference_type})"
        make_bar_graph_from_data_frame(
            ax, results_df, region_list, title)
        canvas.draw()
    except ValueError as ve:
        messagebox.showerror("Input Error", str(ve))
    except Exception as e:
        messagebox.showerror("Error", f"Failed to update graph: {e}")


def main():
    """
    The main function initializes the GUI and sets up the application.

    Steps:
        1. Fetch and prepare data.
        2. Initialize the Tkinter window.
        3. Create dropdown menus for filters and set default values.
        4. Embed a Matplotlib graph in the GUI.
        5. Update the graph dynamically based on filter selections.
    """
    try:
        # Fetch and prepare data
        general_income_df, immigrant_income_df = fetch_and_prepare_data()
        if general_income_df is None or immigrant_income_df is None:
            return

        attributes = get_common_attributes_from_canadians_and_immigrants_df(
            general_income_df, immigrant_income_df
        )

        # Validate attributes before proceeding
        required_attrs = ["age_group", "sex", "admission_year"]
        for attr in required_attrs:
            if attr not in attributes or len(attributes[attr]) == 0:
                messagebox.showerror("Data Error", f"No valid data found for {attr}")
                return

        # Main tkinter window
        root = tk.Tk()
        root.title("2021 Median Income Analysis")
        root.attributes("-fullscreen", True)

        # Variables with safe default values
        age_var = tk.StringVar(value=attributes["age_group"][0])
        gender_var = tk.StringVar(value=attributes["sex"][0])
        admission_year_var = tk.StringVar(
            value=attributes["admission_year"][0])
        difference_type_var = tk.StringVar(value="Total")

        # Layout for filters and graph
        filter_frame = ttk.Frame(root)
        filter_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        graph_frame = ttk.Frame(root)
        graph_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        root.columnconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)

        # Filters
        ttk.Label(filter_frame, text="Age Group:").grid(
            row=0, column=0, sticky="w", padx=5, pady=5)
        age_menu = ttk.Combobox(filter_frame, textvariable=age_var,
                                values=attributes["age_group"], state="readonly")
        age_menu.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(filter_frame, text="Gender:").grid(
            row=0, column=2, sticky="w", padx=5, pady=5)
        gender_menu = ttk.Combobox(
            filter_frame, textvariable=gender_var, values=attributes["sex"], state="readonly")
        gender_menu.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(filter_frame, text="Immigrant Admission Year:").grid(
            row=0, column=4, sticky="w", padx=5, pady=5)
        admission_year_menu = ttk.Combobox(
            filter_frame, textvariable=admission_year_var, values=attributes["admission_year"], state="readonly")
        admission_year_menu.grid(row=0, column=5, padx=5, pady=5)

        ttk.Label(filter_frame, text="Difference Type:").grid(
            row=0, column=6, sticky="w", padx=5, pady=5)
        difference_type_menu = ttk.Combobox(filter_frame, textvariable=difference_type_var, values=[
                                            "Total", "Employment"], state="readonly")
        difference_type_menu.grid(row=0, column=7, padx=5, pady=5)

        # Graph
        fig, ax = plt.subplots(figsize=(8, 6))
        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas_widget = canvas.get_tk_widget()
        canvas_widget.pack(fill=tk.BOTH, expand=True)

        # Update graph on selection change
        age_var.trace_add("write", lambda *args: update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes,
                                                              age_var, gender_var, admission_year_var, difference_type_var))
        gender_var.trace_add("write", lambda *args: update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes,
                                                                 age_var, gender_var, admission_year_var, difference_type_var))
        admission_year_var.trace_add("write", lambda *args: update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes,
                                                                         age_var, gender_var, admission_year_var, difference_type_var))
        difference_type_var.trace_add("write", lambda *args: update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes,
                                                                          age_var, gender_var, admission_year_var, difference_type_var))

        # Initial graph
        update_graph(ax, canvas, general_income_df, immigrant_income_df, attributes, age_var, gender_var,
                     admission_year_var, difference_type_var)

        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")


if __name__ == '__main__':
    main()
