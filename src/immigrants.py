'''
   CS5001
   Final Project- Milestone 1
   Fall 2024
   Sujie Zong

   This is a file to define the Immigrants class.
'''
SMALLEST_VALUE = 0


class Immigrants:
    """
    A class representing demographic and economic data for immigrants.

    Attributes:
        age (str): The age group of the immigrant (e.g., "15-24 years").
        bio_gender (str): The biological gender of the immigrant (e.g., "Male", "Female", "Both sexes").
        region (str): The region where the immigrant resides (e.g., "Canada", "Ontario").
        admission_year (str): The year of admission for the immigrant.
        median_income (floa/int): The median total income for this demographic group.
        median_employment_income (float/int): The median employment income for this demographic group.
    """

    def __init__(self, age, bio_gender, region, median_income, admission_year, median_employment_income=0):
        """
        Initializes an Immigrants object with demographic and economic attributes.

        Parameters:
            age (str): The age group of the immigrant.
            bio_gender (str): The biological gender of the immigrant.
            region (str): The region of residence.
            median_income (float/int): The median total income.
            admission_year (str): The year of admission.
            median_employment_income (float/int): The median employment income.

        Raises:
            ValueError: If 'median_income' or 'median_employment_income' is negative, or 'admission_year' is invalid.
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
        if not isinstance(admission_year, str):
            raise TypeError("admission_year must be a string.")
        if not isinstance(median_employment_income, (int, float)):
            raise TypeError(
                "median_employment_income must be an integer or float.")
        if median_employment_income < SMALLEST_VALUE:
            raise ValueError("median_employment_income cannot be negative.")

        self.age = age
        self.bio_gender = bio_gender
        self.region = region
        self.admission_year = admission_year
        self.median_employment_income = median_employment_income
        self.median_income = median_income

    def __str__(self):
        """
        Returns a user-friendly string representation of the Immigrants object.

        Returns:
            str: A string representation of the Immigrants object.
        """
        return (f"Immigrants("
                f"age={self.age}, "
                f"bio_gender={self.bio_gender}, "
                f"region={self.region}, "
                f"admission_year={self.admission_year}, "
                f"median_employment_income={self.median_employment_income}, "
                f"median_income={self.median_income})")

    def __eq__(self, other):
        """
        Compares two Immigrants objects for equality based on their attributes.

        Parameters:
            other (Immigrants): Another Immigrants object to compare.

        Returns:
            bool: True if the two objects have the same attributes, False otherwise.
        """
        if isinstance(other, Immigrants):
            return (self.age == other.age and
                    self.bio_gender == other.bio_gender and
                    self.region == other.region and
                    self.admission_year == other.admission_year and
                    self.median_employment_income == other.median_employment_income and
                    self.median_income == other.median_income)
        return False
