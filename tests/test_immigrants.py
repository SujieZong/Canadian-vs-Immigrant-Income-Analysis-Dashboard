'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This is a file to test the Immigrants class.
'''
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from immigrants import Immigrants
import pytest


@pytest.fixture
def valid_immigrants_data():
    return {'age': '25-34 years',
            'bio_gender': 'Males',
            'region': 'Ontario',
            'median_income': 50000,
            'admission_year': '2015',
            'median_employment_income': 45000}


def test_immigrants_initialization(valid_immigrants_data):
    immigrants = Immigrants(**valid_immigrants_data)
    assert immigrants.age == valid_immigrants_data['age']
    assert immigrants.bio_gender == valid_immigrants_data['bio_gender']
    assert immigrants.region == valid_immigrants_data['region']
    assert immigrants.median_income == valid_immigrants_data['median_income']
    assert immigrants.admission_year == valid_immigrants_data['admission_year']
    assert immigrants.median_employment_income == valid_immigrants_data[
        'median_employment_income']


def test_invalid_age_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="age group must be a string."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['age'] = 30
        Immigrants(**invalid_data)


def test_invalid_bio_gender_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="bio_gender must be a string."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['bio_gender'] = 1
        Immigrants(**invalid_data)


def test_invalid_region_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="region must be a string."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['region'] = 10
        Immigrants(**invalid_data)


def test_invalid_median_income_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="median_income must be an integer or float."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['median_income'] = '50000'
        Immigrants(**invalid_data)


def test_invalid_admission_year_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="admission_year must be a string."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['admission_year'] = 2015
        Immigrants(**invalid_data)


def test_invalid_median_employment_income_type(valid_immigrants_data):
    with pytest.raises(TypeError, match="median_employment_income must be an integer or float."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['median_employment_income'] = '50000'
        Immigrants(**invalid_data)


def test_negative_median_income(valid_immigrants_data):
    with pytest.raises(ValueError, match="median_income cannot be negative."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['median_income'] = -50000
        Immigrants(**invalid_data)


def test_negative_median_employment_income(valid_immigrants_data):
    with pytest.raises(ValueError, match="median_employment_income cannot be negative."):
        invalid_data = valid_immigrants_data.copy()
        invalid_data['median_employment_income'] = -50000
        Immigrants(**invalid_data)


def test_immigrants_str(valid_immigrants_data):
    immigrants = Immigrants(**valid_immigrants_data)
    excepted_str = ('Immigrants(age=25-34 years, bio_gender=Males, region=Ontario, '
                    'admission_year=2015, median_employment_income=45000, median_income=50000)')
    assert str(immigrants) == excepted_str


def test_immigrants_equality_true(valid_immigrants_data):
    immigrants_1 = Immigrants(**valid_immigrants_data)
    immigrants_2 = Immigrants(**valid_immigrants_data)
    assert immigrants_1.__eq__(immigrants_2) is True


def test_immigrants_equality_false_with_immigrants(valid_immigrants_data):
    immigrants_1 = Immigrants(**valid_immigrants_data)
    modified = valid_immigrants_data.copy()
    modified['age'] = '35-44 years'
    immigrants_3 = Immigrants(**modified)
    assert immigrants_1.__eq__(immigrants_3) is False


def test_immigrants_equality_false_with_non_immigrants(valid_immigrants_data):
    immigrants_1 = Immigrants(**valid_immigrants_data)
    immigrants_2 = ('Immigrants(age=25-34 years, bio_gender=Male, region=Ontario, '
                    'median_employment_income=45000, median_income=50000)')
    assert immigrants_1.__eq__(immigrants_2) is False
