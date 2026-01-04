'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This is a file to test all the model functions except the file handling.
'''
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
import pandas as pd
import requests
from canadians import Canadians
from immigrants import Immigrants
from model_functions import *
from unittest.mock import patch, Mock

CANADIANS_INCOME = 'https://www150.statcan.gc.ca/t1/tbl1/en/dtl!downloadDbLoadingData.action?pid=1110023901&latestN=0&startDate=20210101&endDate=20210101&csvLocale=en&selectedMembers=%5B%5B7%2C8%2C13%5D%2C%5B%5D%2C%5B%5D%2C%5B3%5D%2C%5B1%2C5%5D%5D&checkedLevels=0D1%2C0D3%2C1D1%2C1D2%2C1D3%2C2D1%2C2D2%2C3D1'


@pytest.fixture
def sample_canadians_dataframe():
    data = {'geo': ['Canada', 'Ontario', 'Canada'],
            'age_group': ['25-34 years', '35-44 years', '35-44 years'],
            'sex': ['Both sexes', 'Females', 'Males'],
            'income_source': ['total_income', 'total_income', 'employment_income'],
            'value': [50000, 45000, 300],
            'uom': ['2022 constant dollars', '2022 constant dollars', 'person']}
    return pd.DataFrame(data)


@pytest.fixture
def sample_immigrants_dataframe():
    data = {'geo': ['Canada', 'Ontario', 'Canada'],
            'profile': ['25-34 years', '35-44 years', '35-44 years'],
            'sex': ['Total, sex', 'Females', 'Males'],
            'admission_year': ['2015 admission', '2016 admission', '2015 admission'],
            'statistics': ['median_total_income', 'median_total_income', 'employment_income'],
            'value': [45000, 30000, 300],
            'uom': ['Dollars', 'Dollars', 'person']}
    return pd.DataFrame(data)


@pytest.fixture
def canadians_list():
    canadians_data = {
        "geo": ["Canada", "Canada"],
        "age_group": ["25-34 years", "35-44 years"],
        "sex": ["Male", "Female"],
        "total_income": [50000, 60000],
        "employment_income": [45000, 55000]
    }
    canadians_df = pd.DataFrame(canadians_data)
    canadians_list = create_canadians_list(canadians_df)
    return canadians_list


@pytest.fixture
def immigrants_list():
    immigrants_data = {
        "geo": ["Canada", "Canada"],
        "age_group": ["25-34 years", "35-44 years"],
        "sex": ["Male", "Female"],
        "admission_year": ["2015", "2016"],
        "median_total_income": [48000, 58000],
        "median_employment_income": [42000, 53000]
    }
    immigrants_df = pd.DataFrame(immigrants_data)
    immigrants_list = create_immigrants_list(immigrants_df)
    return immigrants_list


def test_download_csv_url_not_str():
    with pytest.raises(TypeError):
        download_csv(123, '123')


def test_download_csv_filename_not_str():
    with pytest.raises(TypeError):
        download_csv(CANADIANS_INCOME, 123)


def test_download_csv_request_error_not_http_error():
    with pytest.raises(requests.exceptions.RequestException):
        download_csv('CANADIANS_INCOME', '123')


def test_download_csv_raise_for_status_http_error():
    # Create a mock response object
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "HTTP Error")

    # Mock requests.get to return the mock response
    with patch("requests.get", return_value=mock_response):
        with pytest.raises(requests.exceptions.HTTPError):
            download_csv(CANADIANS_INCOME, "test.csv")


def test_read_csv_to_dataframe_filename_not_str():
    with pytest.raises(TypeError):
        df = read_csv_to_dataframe(123)


def test_filter_data_take_str_with_match(sample_canadians_dataframe):
    filtered_df = filter_data(
        sample_canadians_dataframe, "uom", "2022 constant dollars")

    expected_data = {
        'geo': ['Canada', 'Ontario'],
        'age_group': ['25-34 years', '35-44 years'],
        'sex': ['Both sexes', 'Females'],
        'income_source': ['total_income', 'total_income'],
        'value': [50000, 45000],
        'uom': ['2022 constant dollars', '2022 constant dollars']
    }
    expected_df = pd.DataFrame(expected_data)
    pd.testing.assert_frame_equal(filtered_df, expected_df)


def test_filter_data_take_list_with_match(sample_canadians_dataframe):
    filtered_df = filter_data(
        sample_canadians_dataframe, "uom", ['2022 constant dollars', 'person'])

    expected_data = {
        'geo': ['Canada', 'Ontario', 'Canada'],
        'age_group': ['25-34 years', '35-44 years', '35-44 years'],
        'sex': ['Both sexes', 'Females', 'Males'],
        'income_source': ['total_income', 'total_income', 'employment_income'],
        'value': [50000, 45000, 300],
        'uom': ['2022 constant dollars', '2022 constant dollars', 'person']
    }
    expected_df = pd.DataFrame(expected_data)

    pd.testing.assert_frame_equal(filtered_df, expected_df)


def test_filter_data_invalid_dataframe():
    with pytest.raises(TypeError, match="The dataframe must be a pandas DataFrame."):
        df = filter_data("not a dataframe", "uom", "2022 constant dollars")


def test_filter_data_invalid_column_name_type(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The column_name must be a string."):
        df = filter_data(sample_canadians_dataframe,
                         123, "2022 constant dollars")


def test_filter_data_invalid_search_strings_type(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The search_strings must be a string or a list of strings."):
        df = filter_data(sample_canadians_dataframe, "uom",
                         {"2022 constant dollars": 1000})


def test_filter_data_nonexistent_column(sample_canadians_dataframe):
    with pytest.raises(KeyError, match="The column 'nonexistent_column' does not exist in the DataFrame."):
        df = filter_data(sample_canadians_dataframe,
                         "nonexistent_column", "2022 constant dollars")


def test_filter_data_no_matches(sample_canadians_dataframe):
    filtered_df = filter_data(
        sample_canadians_dataframe, "uom", "nonexistent_value")
    assert filtered_df.empty


def test_clear_canadians_dataframe_invalid_dataframe(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The dataframe must be a pandas DataFrame."):
        sample_canadians_dataframe = clear_canadians_dataframe(
            sample_canadians_dataframe.to_dict())


def test_clear_canadians_dataframe_valid(sample_canadians_dataframe):
    result_df = clear_canadians_dataframe(sample_canadians_dataframe)
    expected_dict = {'geo': ['Canada', 'Ontario'],
                     'age_group': ['25-34 years', '35-44 years'],
                     'sex': ['Both sexes', 'Females'],
                     'total_income': [50000, 45000]}
    expected_df = pd.DataFrame(expected_dict)
    pd.testing.assert_frame_equal(result_df.reset_index(
        drop=True), expected_df.reset_index(drop=True))


def test_clear_immigrants_dataframe_not_dataframe(sample_immigrants_dataframe):
    with pytest.raises(TypeError, match="The dataframe must be a pandas DataFrame."):
        sample_immigrants_dataframe = clear_immigrants_dataframe(
            sample_immigrants_dataframe.to_dict())


def test_clear_immigrants_dataframe_valid(sample_immigrants_dataframe):
    result_df = clear_immigrants_dataframe(sample_immigrants_dataframe)
    expected_dict = {'geo': ['Canada', 'Ontario'],
                     'sex': ['Both sexes', 'Females'],
                     'admission_year': ['2015', '2016'],
                     'age_group': ['25-34 years', '35-44 years'],
                     'median_total_income': [45000, 30000]}
    expected_df = pd.DataFrame(expected_dict)
    pd.testing.assert_frame_equal(result_df.reset_index(
        drop=True), expected_df.reset_index(drop=True))


def test_common_attributes_canadians_not_dataframe(sample_canadians_dataframe, sample_immigrants_dataframe):
    cleaned_immigrants = clear_immigrants_dataframe(
        sample_immigrants_dataframe)
    with pytest.raises(TypeError, match="The 'canadians' argument must be a pandas DataFrame."):
        get_common_attributes_from_canadians_and_immigrants_df(
            "not a dataframe", cleaned_immigrants)


def test_common_attributes_immigrants_not_dataframe(sample_canadians_dataframe, sample_immigrants_dataframe):
    cleaned_canadians = clear_canadians_dataframe(sample_canadians_dataframe)
    with pytest.raises(TypeError, match="The 'immigrants' argument must be a pandas DataFrame."):
        get_common_attributes_from_canadians_and_immigrants_df(
            cleaned_canadians, "not a dataframe")


def test_common_attributes_missing_column_canadians(sample_canadians_dataframe, sample_immigrants_dataframe):
    cleaned_canadians = clear_canadians_dataframe(sample_canadians_dataframe)
    cleaned_immigrants = clear_immigrants_dataframe(
        sample_immigrants_dataframe)
    with pytest.raises(KeyError, match="The column 'age_group' is missing from the 'canadians' DataFrame."):
        get_common_attributes_from_canadians_and_immigrants_df(
            cleaned_canadians.drop(columns=["age_group"]), cleaned_immigrants)


def test_common_attributes_missing_column_immigrants(sample_canadians_dataframe, sample_immigrants_dataframe):
    cleaned_canadians = clear_canadians_dataframe(sample_canadians_dataframe)
    cleaned_immigrants = clear_immigrants_dataframe(
        sample_immigrants_dataframe)
    with pytest.raises(KeyError, match="The column 'admission_year' is missing from the 'immigrants' DataFrame."):
        get_common_attributes_from_canadians_and_immigrants_df(
            cleaned_canadians, cleaned_immigrants.drop(columns=["admission_year"]))


def test_common_attributes_valid_data(sample_canadians_dataframe, sample_immigrants_dataframe):
    cleaned_canadians = clear_canadians_dataframe(sample_canadians_dataframe)
    cleaned_immigrants = clear_immigrants_dataframe(
        sample_immigrants_dataframe)
    common_attributes = get_common_attributes_from_canadians_and_immigrants_df(
        cleaned_canadians, cleaned_immigrants)
    expected_common = {
        'admission_year': ['2015', '2016'],
        'age_group': ['25-34 years', '35-44 years'],
        'geo': ['Canada', 'Ontario'],
        'sex': ['Both sexes', 'Females'],
    }
    assert common_attributes == expected_common


def test_create_canadians_list_invalid_dataframe():
    with pytest.raises(TypeError, match="The dataframe must be a pandas DataFrame."):
        create_canadians_list("not a dataframe")


def test_create_canadians_list_invalid_age_type(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The age parameter must be a list."):
        create_canadians_list(sample_canadians_dataframe, age="not a list")


def test_create_canadians_list_invalid_bio_gender_type(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The bio_gender parameter must be a list."):
        create_canadians_list(sample_canadians_dataframe,
                              bio_gender="not a list")


def test_create_canadians_list_invalid_region_type(sample_canadians_dataframe):
    with pytest.raises(TypeError, match="The region parameter must be a list."):
        create_canadians_list(sample_canadians_dataframe, region="not a list")


def test_create_canadians_list_valid_data():
    sample_data = {
        "geo": ["Canada", "Canada", "Ontario"],
        "age_group": ["25-34 years", "35-44 years", "35-44 years"],
        "sex": ["Both sexes", "Females", "Males"],
        "total_income": [50000, 45000, 30000],
        "employment_income": [40000, 30000, 20000]
    }
    sample_df = pd.DataFrame(sample_data)

    canadians_list = create_canadians_list(
        dataframe=sample_df,
        age=["25-34 years", "35-44 years"],
        bio_gender=["Both sexes", "Females"],
        region=["Canada"]
    )

    expected_canadians = [
        Canadians(age="25-34 years", bio_gender="Both sexes", region="Canada",
                  median_income=50000, median_employment_income=40000),
        Canadians(age="35-44 years", bio_gender="Females", region="Canada",
                  median_income=45000, median_employment_income=30000)
    ]

    assert len(canadians_list) == len(expected_canadians)
    for actual, expected in zip(canadians_list, expected_canadians):
        assert actual.age == expected.age
        assert actual.bio_gender == expected.bio_gender
        assert actual.region == expected.region
        assert actual.median_income == expected.median_income
        assert actual.median_employment_income == expected.median_employment_income


def test_create_immigrants_list_invalid_age_type(sample_immigrants_dataframe):
    with pytest.raises(TypeError, match="The age parameter must be a list."):
        create_immigrants_list(sample_immigrants_dataframe, age="not a list")


def test_create_immigrants_list_invalid_bio_gender_type(sample_immigrants_dataframe):
    with pytest.raises(TypeError, match="The bio_gender parameter must be a list."):
        create_immigrants_list(
            sample_immigrants_dataframe, bio_gender="not a list")


def test_create_immigrants_list_invalid_region_type(sample_immigrants_dataframe):
    with pytest.raises(TypeError, match="The region parameter must be a list."):
        create_immigrants_list(
            sample_immigrants_dataframe, region="not a list")


def test_create_immigrants_list_invalid_dataframe():
    with pytest.raises(TypeError, match="The dataframe must be a pandas DataFrame."):
        create_immigrants_list("not a dataframe")


def test_create_immigrants_list_invalid_admission_year(sample_immigrants_dataframe):
    with pytest.raises(TypeError, match="The admission_year parameter must be a list or None."):
        create_immigrants_list(
            sample_immigrants_dataframe, admission_year="not a list")


def test_create_immigrants_list_valid_data(sample_immigrants_dataframe):
    sample_data = {
        "geo": ["Canada", "Canada", "Ontario"],
        "age_group": ["25-34 years", "35-44 years", "35-44 years"],
        "sex": ["Both sexes", "Females", "Males"],
        "admission_year": ["2015", "2016", "2017"],
        "median_total_income": [45000, 30000, 20000],
        "median_employment_income": [40000, 25000, 15000]
    }
    sample_df = pd.DataFrame(sample_data)

    immigrants_list = create_immigrants_list(
        dataframe=sample_df,
        age=["25-34 years", "35-44 years"],
        bio_gender=["Both sexes", "Females"],
        region=["Canada"],
        admission_year=["2015", "2016"]
    )

    expected_immigrants = [
        Immigrants(age="25-34 years", bio_gender="Both sexes", region="Canada",
                   admission_year="2015", median_income=45000, median_employment_income=40000),
        Immigrants(age="35-44 years", bio_gender="Females", region="Canada",
                   admission_year="2016", median_income=30000, median_employment_income=25000)
    ]

    assert len(immigrants_list) == len(expected_immigrants)
    for actual, expected in zip(immigrants_list, expected_immigrants):
        assert actual.age == expected.age
        assert actual.bio_gender == expected.bio_gender
        assert actual.region == expected.region
        assert actual.admission_year == expected.admission_year
        assert actual.median_income == expected.median_income
        assert actual.median_employment_income == expected.median_employment_income


def test_check_demographics_invalid_canadian():
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    with pytest.raises(TypeError, match="The first argument must be a Canadians object."):
        check_immigrants_and_canadians_demographic_same(
            "not a Canadian", immigrant)


def test_check_demographics_invalid_immigrant():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    with pytest.raises(TypeError, match="The second argument must be an Immigrants object."):
        check_immigrants_and_canadians_demographic_same(
            canadian, "not an Immigrant")


def test_check_demographics_match():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    assert check_immigrants_and_canadians_demographic_same(canadian, immigrant)


def test_check_demographics_no_match():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    immigrant = Immigrants("35-44 years", "Females",
                           "Ontario", 30000, "2016", 25000)
    assert not check_immigrants_and_canadians_demographic_same(
        canadian, immigrant)


def test_calculate_median_total_income_difference_valid():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    result = calculate_median_total_income_difference(canadian, immigrant)
    assert result == 5000


def test_calculate_median_total_income_difference_invalid_first_arg():
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    with pytest.raises(TypeError, match="The first argument must be a Canadians or Immigrants object."):
        calculate_median_total_income_difference(
            "not a Canadian or Immigrant", immigrant)


def test_calculate_median_total_income_difference_invalid_second_arg():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    with pytest.raises(TypeError, match="The second argument must be a Canadians or Immigrants object."):
        calculate_median_total_income_difference(
            canadian, "not a Canadian or Immigrant")


def test_calculate_median_total_employment_income_difference_valid():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    result = calculate_median_total_employment_income_difference(
        canadian, immigrant)
    assert result == 5000


def test_calculate_median_total_employment_income_difference_invalid_first_arg():
    immigrant = Immigrants("25-34 years", "Both sexes",
                           "Canada", 45000, "2015", 40000)
    with pytest.raises(TypeError, match="The first argument must be a Canadians or Immigrants object."):
        calculate_median_total_employment_income_difference(
            "not a Canadian or Immigrant", immigrant)


def test_calculate_median_total_employment_income_difference_invalid_second_arg():
    canadian = Canadians("25-34 years", "Both sexes", "Canada", 50000, 45000)
    with pytest.raises(TypeError, match="The second argument must be a Canadians or Immigrants object."):
        calculate_median_total_employment_income_difference(
            canadian, "not a Canadian or Immigrant")


def test_calculate_income_difference_valid_total(canadians_list, immigrants_list):
    result_df = calculate_median_income_difference_between_canadians_and_immigrants(
        canadians_list, immigrants_list, median_income_difference_choice="total"
    )

    expected_data = {
        "region": ["Canada", "Canada"],
        "bio_gender": ["Male", "Female"],
        "age": ["25-34 years", "35-44 years"],
        "immigrant_admission_year": ["2015", "2016"],
        "general_canadians_median_total_income": [50000, 60000],
        "immigrants_median_total_income": [48000, 58000],
        "median_total_income_difference": [2000, 2000]
    }
    expected_df = pd.DataFrame(expected_data)

    pd.testing.assert_frame_equal(result_df.reset_index(
        drop=True), expected_df.reset_index(drop=True))


def test_calculate_income_difference_valid_employment(canadians_list, immigrants_list):
    result_df = calculate_median_income_difference_between_canadians_and_immigrants(
        canadians_list, immigrants_list, median_income_difference_choice="employment"
    )

    # Expected Data
    expected_data = {
        "region": ["Canada", "Canada"],
        "bio_gender": ["Male", "Female"],
        "age": ["25-34 years", "35-44 years"],
        "immigrant_admission_year": ["2015", "2016"],
        "general_canadians_median_employment_income": [45000, 55000],
        "immigrants_median_employment_income": [42000, 53000],
        "median_employment_income_difference": [3000, 2000]
    }
    expected_df = pd.DataFrame(expected_data)

    # Assert equality
    pd.testing.assert_frame_equal(result_df.reset_index(
        drop=True), expected_df.reset_index(drop=True))


def test_calculate_income_difference_invalid_canadians_list():
    with pytest.raises(TypeError, match="The canadians_list must be a list."):
        calculate_median_income_difference_between_canadians_and_immigrants(
            "not a list", [])


def test_calculate_income_difference_invalid_immigrants_list():
    with pytest.raises(TypeError, match="The immigrants_list must be a list."):
        calculate_median_income_difference_between_canadians_and_immigrants(
            [], "not a list")


def test_calculate_income_difference_invalid_choice(canadians_list, immigrants_list):
    with pytest.raises(ValueError, match="The median_income_difference_choice must be 'total' or 'employment'."):
        calculate_median_income_difference_between_canadians_and_immigrants(
            canadians_list, immigrants_list, median_income_difference_choice="invalid"
        )


def test_calculate_income_difference_invalid_canadian_object(immigrants_list):
    invalid_canadians_list = ["not a Canadian object"]
    with pytest.raises(ValueError, match="All elements in canadians_list must be Canadians objects."):
        calculate_median_income_difference_between_canadians_and_immigrants(
            invalid_canadians_list, immigrants_list)


def test_calculate_income_difference_invalid_immigrant_object(canadians_list):
    invalid_immigrants_list = ["not an Immigrant object"]
    with pytest.raises(ValueError, match="All elements in immigrants_list must be Immigrants objects."):
        calculate_median_income_difference_between_canadians_and_immigrants(
            canadians_list, invalid_immigrants_list)
