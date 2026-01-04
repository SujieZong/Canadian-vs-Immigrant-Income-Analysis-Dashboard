'''
   CS5001
   Final Project
   Fall 2024
   Sujie Zong

   This is a file to define the Canadians class.
'''
SMALLEST_VALUE = 0


class Canadians:
    """
    A class representing demographic and economic data for Canadians.

    Attributes:
        age (str): The age group of the Canadian (e.g., "15-24 years").
        bio_gender (str): The biological gender of the Canadian (e.g., "Male", "Female", "Both sexes").
        region (str): The region where the Canadian resides (e.g., "Canada", "Ontario").
        median_income (float): The median total income for this demographic group.
        median_employment_income (float): The median employment income for this demographic group.
    """

    def __init__(self, age, bio_gender, region, median_income=0, median_employment_income=0):
        """
        Initializes a Canadians object with demographic and economic attributes.

        Parameters:
            age (str): The age group of the Canadian.
            bio_gender (str): The biological gender of the Canadian.
            region (str): The region of residence.
            median_income (float/int): The median total income.
            median_employment_income (float/int): The median employment income.

        Raises:
            ValueError: If 'median_income' or 'median_employment_income' is negative.
            TypeError: If any input parameter is not of the expected type.
        """
        if not isinstance(age, str):
            raise TypeError("age group must be a string.")
        if not isinstance(bio_gender, str):
            raise TypeError("bio_gender must be a string.")
        if not isinstance(region, str):
            raise TypeError("region must be a string.")
        if not isinstance(median_income, (int, float)):
            raise TypeError("median_income must be an integer or float.")
        if median_income < SMALLEST_VALUE:
            raise ValueError("median_income cannot be negative.")
        if not isinstance(median_employment_income, (int, float)):
            raise TypeError(
                "median_employment_income must be an integer or float.")
        if median_employment_income < SMALLEST_VALUE:
            raise ValueError("median_employment_income cannot be negative.")

        self.age = age
        self.bio_gender = bio_gender
        self.region = region
        self.median_employment_income = median_employment_income
        self.median_income = median_income

    def __str__(self):
        """
        Returns a user-friendly string representation of the Canadians object.

        Returns:
            str: A string representation of the Canadians object.
        """
        return (f"Canadians("
                f"age={self.age}, "
                f"bio_gender={self.bio_gender}, "
                f"region={self.region}, "
                f"median_employment_income={self.median_employment_income}, "
                f"median_income={self.median_income})")

    def __eq__(self, other):
        """
        Compares two Canadians objects for equality based on their attributes.

        Parameters:
            other (Canadians): Another Canadians object to compare.

        Returns:
            bool: True if the two objects have the same attributes, False otherwise.
        """
        if isinstance(other, Canadians):
            return (self.age == other.age and
                    self.bio_gender == other.bio_gender and
                    self.region == other.region and
                    self.median_employment_income == other.median_employment_income and
                    self.median_income == other.median_income)
        return False
