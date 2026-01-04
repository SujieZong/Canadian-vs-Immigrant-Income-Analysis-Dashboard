'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This file contains the model functions in my project.
'''

import pandas as pd
import requests
from canadians import Canadians
from immigrants import Immigrants


def download_csv(url, filename):
    """
    Downloads a CSV file from the given URL and saves it to the specified filename.

    Args:
        url (str): The URL to download the CSV file from.
        filename (str): The name of the file to save the content.

    Raises:
        TypeError: If the URL or filename is not a string.
        requests.exceptions.RequestException: For issues with the HTTP request.
        OSError: For issues with writing to the file.
    """
    if not isinstance(url, str):
        raise TypeError("The URL must be a string.")
    if not isinstance(filename, str):
        raise TypeError("The filename must be a string.")

    try:
        response = requests.get(url)
        response.raise_for_status()
        with open(filename, 'wb') as file:
            file.write(response.content)
        print(f'Downloaded: {filename}')
    except requests.exceptions.RequestException as req_err:
        print(f"HTTP request failed for {url}: {req_err}")
        raise
    except OSError as os_err:
        print(f"File operation failed for {filename}: {os_err}")
        raise
    except Exception as e:
        print(f"Unknown error happens {filename}: {e}")
        raise


def read_csv_to_dataframe(filename):
    """
    Reads a CSV file into a pandas DataFrame and cleans the column names.

    Args:
        filename (str): The name of the CSV file to read.

    Returns:
        pandas.DataFrame: The DataFrame containing the CSV data.

    Raises:
        TypeError: If the filename is not a string.
        FileNotFoundError: If the file does not exist.
        Exception: If the CSV file cannot be parsed.
    """
    if not isinstance(filename, str):
        raise TypeError("The filename must be a string.")

    try:
        df = pd.read_csv(filename)
        # Clean column names
        df.columns = [col.strip().lower().replace(' ', '_')
                      for col in df.columns]
        return df
    except FileNotFoundError as e:
        raise FileNotFoundError(f"The file {filename} does not exist.") from e
    except Exception as e:
        print(f"Error parsing the CSV file {filename}: {e}")
        raise


def filter_data(dataframe, column_name, search_strings):
    """
    Filters a DataFrame based on whether the specified column contains 
    the specified search string or any of the strings in a list.

    Args:
        dataframe (pandas.DataFrame): The DataFrame to filter.
        column_name (str): The name of the column to search within.
        search_strings (str or list): A string or a list of strings to search for.

    Returns:
        pandas.DataFrame: The filtered DataFrame.

    Raises:
        TypeError: If inputs are not of the expected types.
        KeyError: If the specified column does not exist in the DataFrame.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The dataframe must be a pandas DataFrame.")
    if not isinstance(column_name, str):
        raise TypeError("The column_name must be a string.")
    if not isinstance(search_strings, (str, list)):
        raise TypeError(
            "The search_strings must be a string or a list of strings.")
    if column_name not in dataframe.columns:
        raise KeyError(
            f"The column '{column_name}' does not exist in the DataFrame.")

    # Convert single string to a list for consistent processing
    if isinstance(search_strings, str):
        search_strings = [search_strings]

    filtered_df = dataframe[dataframe[column_name].isin(search_strings)]
    return filtered_df


def clear_canadians_dataframe(dataframe):
    """
    Cleans and reshapes the Canadians DataFrame for analysis.

    Args:
        dataframe (pandas.DataFrame): The DataFrame containing Canadians data.

    Returns:
        pandas.DataFrame: The cleaned and reshaped DataFrame.

    Raises:
        TypeError: If the input is not a pandas DataFrame.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The dataframe must be a pandas DataFrame.")

    dataframe = filter_data(dataframe, 'uom', '2022 constant dollars')
    # 'uom' means unit of measures and is one of the column name inherited from the original dataset
    reshaped_data = dataframe.pivot_table(
        index=['geo', 'age_group', 'sex'],  # Columns to keep as indices
        columns='income_source',            # Column to pivot
        values='value',                     # Values to fill in the pivoted columns
        aggfunc='first'                     # Handle duplicates by taking the first value
    ).reset_index()

    # Flatten the column headers
    reshaped_data.columns.name = None  # Remove the column level name
    reshaped_data.columns = [col if isinstance(col, str) else col[1]
                             for col in reshaped_data.columns]
    reshaped_data.columns = [col.strip().lower().replace(' ', '_')
                             for col in reshaped_data.columns]
    return reshaped_data


def clear_immigrants_dataframe(dataframe):
    """
    Cleans and reshapes the Immigrants DataFrame for analysis.

    Args:
        dataframe (pandas.DataFrame): The DataFrame containing Immigrants data.

    Returns:
        pandas.DataFrame: The cleaned and reshaped DataFrame.

    Raises:
        TypeError: If the input is not a pandas DataFrame.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The dataframe must be a pandas DataFrame.")

    dataframe = filter_data(dataframe, 'uom', ['Dollars'])
    reshaped_data = dataframe.pivot_table(
        # Columns to keep as indices
        index=['geo', 'sex', 'admission_year', 'profile'],
        columns='statistics',                                # Column to pivot
        # Values to fill in the pivoted columns
        values='value',
        # Handle duplicates by taking the first value
        aggfunc='first'
    ).reset_index()

    # Flatten the column headers
    reshaped_data.columns.name = None  # Remove the column level name
    reshaped_data.columns = [col if isinstance(col, str) else col[1]
                             for col in reshaped_data.columns]
    reshaped_data['sex'] = reshaped_data['sex'].replace(
        'Total, sex', 'Both sexes')
    reshaped_data['admission_year'] = reshaped_data['admission_year'].str[:4]
    reshaped_data.columns = [col.strip().lower().replace(' ', '_')
                             for col in reshaped_data.columns]
    reshaped_data = reshaped_data.rename(columns={'profile': 'age_group'})
    return reshaped_data


def get_common_attributes_from_canadians_and_immigrants_df(canadians, immigrants):
    """
    Extracts common demographic attributes from Canadians and Immigrants DataFrames.

    This function finds the common values in specified demographic columns between
    the 'canadians' and 'immigrants' DataFrames. It returns a dictionary containing
    the common values for each attribute, including 'admission_year' from the
    'immigrants' DataFrame.

    Args:
        canadians (pandas.DataFrame): The DataFrame containing Canadians data.
        immigrants (pandas.DataFrame): The DataFrame containing Immigrants data.

    Returns:
        dict: A dictionary where keys are attribute names and values are lists of
              common attribute values.

    Raises:
        TypeError: If any of the inputs are not pandas DataFrames.
        KeyError: If required columns are missing from the DataFrames.
    """

    if not isinstance(canadians, pd.DataFrame):
        raise TypeError("The 'canadians' argument must be a pandas DataFrame.")
    if not isinstance(immigrants, pd.DataFrame):
        raise TypeError(
            "The 'immigrants' argument must be a pandas DataFrame.")

    # Define the required columns for each DataFrame
    required_columns_canadians = ['age_group', 'geo', 'sex']
    required_columns_immigrants = ['age_group', 'geo', 'sex', 'admission_year']

    for column in required_columns_canadians:
        if column not in canadians.columns:
            raise KeyError(
                f"The column '{column}' is missing from the 'canadians' DataFrame.")

    for column in required_columns_immigrants:
        if column not in immigrants.columns:
            raise KeyError(
                f"The column '{column}' is missing from the 'immigrants' DataFrame.")

    admission_years = list(set(immigrants['admission_year']))
    admission_years.sort()
    attibutes_dict = {'admission_year': admission_years}
    column_name_index = ['age_group', 'geo', 'sex']
    for i in column_name_index:
        values_canadians = set(canadians[i])
        values_immigrants = set(immigrants[i])
        common_values = values_canadians.intersection(values_immigrants)
        common_values_list = list(common_values)
        common_values_list.sort()
        attibutes_dict[i] = common_values_list
    return attibutes_dict


def create_canadians_list(dataframe, age=[], bio_gender=[], region=[]):
    """
    Converts a cleaned DataFrame into a list of Canadians objects based on filters.

    Args:
        dataframe (pandas.DataFrame): The cleaned DataFrame containing Canadians data.
        age (list, optional): List of age groups to filter by. Defaults empty.
        bio_gender (list, optional): List of genders to filter by. Defaults empty.
        region (list, optional): List of regions to filter by.Defaults empty.

    Returns:
        list: A list of Canadians objects.

    Raises:
        TypeError: If inputs are not of the expected types.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The dataframe must be a pandas DataFrame.")
    if not isinstance(age, list):
        raise TypeError("The age parameter must be a list.")
    if not isinstance(bio_gender, list):
        raise TypeError("The bio_gender parameter must be a list.")
    if not isinstance(region, list):
        raise TypeError("The region parameter must be a list.")

    canadians_list = []
    parameters_dict = {'age_group': age, 'sex': bio_gender, 'geo': region}
    for key in parameters_dict:
        if parameters_dict[key] != []:
            dataframe = filter_data(dataframe, key, parameters_dict[key])

    for _, row in dataframe.iterrows():
        canadians_list.append(Canadians(
            age=row['age_group'],
            bio_gender=row['sex'],
            region=row['geo'],
            median_income=row['total_income'],
            median_employment_income=row['employment_income']
        ))
    return canadians_list


def create_immigrants_list(dataframe, age=[], bio_gender=[], region=[], admission_year=[]):
    """
    Converts a cleaned DataFrame into a list of Immigrants objects based on filters.

    Args:
        dataframe (pandas.DataFrame): The cleaned DataFrame containing Immigrants data.
        age (list, optional): List of age groups to filter by. Defaults empty.
        bio_gender (list, optional): List of genders to filter by. Defaults empty.
        region (list, optional): List of regions to filter by. Defaults empty.
        admission_year (list, optional): List of admission years to filter by. Defaults empty.

    Returns:
        list: A list of Immigrants objects.

    Raises:
        TypeError: If inputs are not of the expected types.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The dataframe must be a pandas DataFrame.")
    if not isinstance(age, list):
        raise TypeError("The age parameter must be a list or None.")
    if not isinstance(bio_gender, list):
        raise TypeError("The bio_gender parameter must be a list or None.")
    if not isinstance(region, list):
        raise TypeError("The region parameter must be a list or None.")
    if not isinstance(admission_year, list):
        raise TypeError("The admission_year parameter must be a list or None.")

    immigrants_list = []
    parameters_dict = {'age_group': age, 'sex': bio_gender,
                       'geo': region, 'admission_year': admission_year}
    for key in parameters_dict:
        if parameters_dict[key] != []:
            dataframe = filter_data(dataframe, key, parameters_dict[key])
    for _, row in dataframe.iterrows():
        immigrants_list.append(Immigrants(
            age=row['age_group'],
            bio_gender=row['sex'],
            region=row['geo'],
            admission_year=row['admission_year'],
            median_income=row['median_total_income'],
            median_employment_income=row[
                'median_employment_income']
        ))

    return immigrants_list


def check_immigrants_and_canadians_demographic_same(canadian, immigrant):
    """
    Checks if a Canadian and an Immigrant object have the same demographic attributes.

    Args:
        canadian (Canadians): The Canadian object.
        immigrant (Immigrants): The Immigrant object.

    Returns:
        bool: True if demographics match, False otherwise.

    Raises:
        TypeError: If inputs are not instances of the expected classes.
    """
    if not isinstance(canadian, Canadians):
        raise TypeError("The first argument must be a Canadians object.")
    if not isinstance(immigrant, Immigrants):
        raise TypeError("The second argument must be an Immigrants object.")
    same = False

    if canadian.age == immigrant.age and \
            canadian.region == immigrant.region and \
            canadian.bio_gender == immigrant.bio_gender:
        same = True

    return same


def calculate_median_total_income_difference(group_1, group_2):
    """
    Calculates the difference in median total income between two demographic groups.

    Args:
        group_1 (object):  Canadians or Immigrants.
        group_2 (object):  Canadians or Immigrants.

    Returns:
        float: The difference in median total income.

    Raises:
        TypeError: If inputs are not instances of Canadians or Immigrants.
    """
    if not isinstance(group_1, (Canadians, Immigrants)):
        raise TypeError(
            "The first argument must be a Canadians or Immigrants object.")
    if not isinstance(group_2, (Canadians, Immigrants)):
        raise TypeError(
            "The second argument must be a Canadians or Immigrants object.")
    return group_1.median_income - group_2.median_income


def calculate_median_total_employment_income_difference(group_1, group_2):
    """
    Calculates the difference in median employment income between two demographic groups.

    Args:
        group_1 (object):  Canadians or Immigrants.
        group_2 (object):  Canadians or Immigrants.

    Returns:
        float: The difference in median employment income.

    Raises:
        TypeError: If inputs are not instances of Canadians or Immigrants.
    """
    if not isinstance(group_1, (Canadians, Immigrants)):
        raise TypeError(
            "The first argument must be a Canadians or Immigrants object.")
    if not isinstance(group_2, (Canadians, Immigrants)):
        raise TypeError(
            "The second argument must be a Canadians or Immigrants object.")
    return group_1.median_employment_income - group_2.median_employment_income


def calculate_median_income_difference_between_canadians_and_immigrants(
        canadians_list, immigrants_list, median_income_difference_choice='total'):
    """
    Analyzes and calculates income differences between Canadians and Immigrants in the same demographic groups.

    Args:
        canadians_list (list): List of Canadians objects.
        immigrants_list (list): List of Immigrants objects.
        median_income_difference_choice (str): Choice of income difference to calculate ('total', 'employment').

    Returns:
        pandas.DataFrame: A DataFrame containing the calculated differences.

    Raises:
        TypeError: If inputs are not of the expected types.
        ValueError: If inputs are invalid values.
    """
    if not isinstance(canadians_list, list):
        raise TypeError("The canadians_list must be a list.")
    if not isinstance(immigrants_list, list):
        raise TypeError("The immigrants_list must be a list.")
    if median_income_difference_choice not in ('total', 'employment'):
        raise ValueError(
            "The median_income_difference_choice must be 'total' or 'employment'.")

    results = []

    # Loop through Canadians and Immigrants
    for canadian in canadians_list:
        if not isinstance(canadian, Canadians):
            raise ValueError(
                "All elements in canadians_list must be Canadians objects.")
        for immigrant in immigrants_list:
            if not isinstance(immigrant, Immigrants):
                raise ValueError(
                    "All elements in immigrants_list must be Immigrants objects.")

            # Check if the demographic groups are the same
            if check_immigrants_and_canadians_demographic_same(canadian, immigrant):
                # Calculate differences
                result = {
                    "region": canadian.region,
                    "bio_gender": canadian.bio_gender,
                    "age": canadian.age,
                    "immigrant_admission_year": immigrant.admission_year
                }
                if median_income_difference_choice == 'total':

                    median_income_diff = calculate_median_total_income_difference(
                        canadian, immigrant)
                    result.update({
                        "general_canadians_median_total_income": canadian.median_income,
                        "immigrants_median_total_income": immigrant.median_income,
                        "median_total_income_difference": median_income_diff
                    })

                if median_income_difference_choice == 'employment':

                    median_employment_income_diff = calculate_median_total_employment_income_difference(
                        canadian, immigrant)
                    result.update({
                        "general_canadians_median_employment_income": canadian.median_employment_income,
                        "immigrants_median_employment_income": immigrant.median_employment_income,
                        "median_employment_income_difference": median_employment_income_diff
                    })

                results.append(result)
    results_df = pd.DataFrame(results)
    return results_df
