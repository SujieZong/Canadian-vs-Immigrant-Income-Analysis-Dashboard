'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This is a file to test the Canadians class.
'''
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from canadians import Canadians
import pytest


@pytest.fixture
def valid_canadians_data():
    return {'age': '25-34 years',
            'bio_gender': 'Males',
            'region': 'Ontario',
            'median_income': 50000,
            'median_employment_income': 45000}


def test_canadians_initialization(valid_canadians_data):
    canadians = Canadians(**valid_canadians_data)
    assert canadians.age == valid_canadians_data['age']
    assert canadians.bio_gender == valid_canadians_data['bio_gender']
    assert canadians.region == valid_canadians_data['region']
    assert canadians.median_income == valid_canadians_data['median_income']
    assert canadians.median_employment_income == valid_canadians_data[
        'median_employment_income']


def test_invalid_age_type(valid_canadians_data):
    with pytest.raises(TypeError, match="age group must be a string."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['age'] = 30
        Canadians(**invalid_data)


def test_invalid_bio_gender_type(valid_canadians_data):
    with pytest.raises(TypeError, match="bio_gender must be a string."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['bio_gender'] = 1
        Canadians(**invalid_data)


def test_invalid_region_type(valid_canadians_data):
    with pytest.raises(TypeError, match="region must be a string."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['region'] = 10
        Canadians(**invalid_data)


def test_invalid_median_income_type(valid_canadians_data):
    with pytest.raises(TypeError, match="median_income must be an integer or float."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['median_income'] = '50000'
        Canadians(**invalid_data)


def test_invalid_median_employment_income_type(valid_canadians_data):
    with pytest.raises(TypeError, match="median_employment_income must be an integer or float."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['median_employment_income'] = '50000'
        Canadians(**invalid_data)


def test_negative_median_income(valid_canadians_data):
    with pytest.raises(ValueError, match="median_income cannot be negative."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['median_income'] = -50000
        Canadians(**invalid_data)


def test_negative_median_employment_income(valid_canadians_data):
    with pytest.raises(ValueError, match="median_employment_income cannot be negative."):
        invalid_data = valid_canadians_data.copy()
        invalid_data['median_employment_income'] = -50000
        Canadians(**invalid_data)


def test_canadians_str(valid_canadians_data):
    canadians = Canadians(**valid_canadians_data)
    excepted_str = ('Canadians(age=25-34 years, bio_gender=Males, '
                    'region=Ontario, median_employment_income=45000, median_income=50000)')
    assert str(canadians) == excepted_str


def test_canadians_equality_true(valid_canadians_data):
    canadians_1 = Canadians(**valid_canadians_data)
    canadians_2 = Canadians(**valid_canadians_data)
    assert canadians_1.__eq__(canadians_2) is True


def test_canadians_equality_false_with_canadians(valid_canadians_data):
    canadians_1 = Canadians(**valid_canadians_data)
    modified = valid_canadians_data.copy()
    modified['age'] = '35-44 years'
    canadians_3 = Canadians(**modified)
    assert canadians_1.__eq__(canadians_3) is False


def test_canadians_equality_false_with_non_canadians(valid_canadians_data):
    canadians_1 = Canadians(**valid_canadians_data)
    canadians_2 = ('Canadians(age=25-34 years, bio_gender=Male, region=Ontario, '
                   'median_employment_income=45000, median_income=50000)')
    assert canadians_1.__eq__(canadians_2) is False
