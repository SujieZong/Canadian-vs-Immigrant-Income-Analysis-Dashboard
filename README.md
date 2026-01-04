# Canadian vs Immigrant Income Analysis Dashboard

**CS5001 Final Project - Fall 2024**  
_Author: Sujie Zong_

## Project Overview

This project analyzes and compares income data between Canadians and immigrants in Canada using data from Statistics Canada. The application provides an interactive dashboard that allows users to explore income disparities across different demographic groups, regions, and admission years.

## Features

- **Data Fetching**: Automatically downloads the latest income data from Statistics Canada
- **Interactive GUI**: Tkinter-based dashboard with filters for demographic analysis
- **Visual Analytics**: Grouped bar charts comparing income metrics across regions
- **Flexible Filtering**: Filter by age group, gender, immigrant admission year, and income type
- **Comprehensive Analysis**: Compare total income and employment income between groups

## Project Structure

```
final_submit/
├── src/                          # Source code
│   ├── canadians.py             # Canadians class definition
│   ├── immigrants.py            # Immigrants class definition
│   ├── model_functions.py       # Data processing functions
│   └── data_dashboard.py        # Main GUI application
├── tests/                       # Unit tests
│   ├── test_canadians.py
│   ├── test_immigrants.py
│   └── test_model_functions.py
├── data/                        # Data files
│   ├── canadians_income.csv
│   ├── immigrants_income.csv
│   └── *.xlsx                   # Raw data files
├── docs/                        # Documentation
│   ├── design.txt
│   └── codewalk preparation.txt
├── coverage/                    # Test coverage reports
└── README.md
```

## Data Sources

- **Canadian Income Dataset**: Statistics Canada Table 11-10-0239-01
- **Immigrant Income Dataset**: Statistics Canada Table 43-10-0027-01

Both datasets contain 2021 income data with demographic breakdowns by age, gender, and region.

## Installation & Setup

1. **Prerequisites**: Ensure you have Python 3.7+ installed

2. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:

   ```bash
   python main.py
   ```

   _Or alternatively:_

   ```bash
   cd src/
   python data_dashboard.py
   ```

## Usage

1. **Launch the Dashboard**: Run the main application to open the GUI
2. **Select Filters**: Choose demographic filters (age, gender, admission year)
3. **Choose Income Type**: Select between total income or employment income
4. **View Results**: Analyze the generated bar charts showing regional comparisons

## Key Classes

### `Canadians`

Represents Canadian demographic and income data with attributes:

- `age`: Age group (e.g., "15-24 years")
- `bio_gender`: Biological gender
- `region`: Canadian region/province
- `median_income`: Median total income
- `median_employment_income`: Median employment income

### `Immigrants`

Extends Canadian data structure with additional attribute:

- `admission_year`: Year of immigration to Canada

## Testing

Run the test suite to verify functionality:

```bash
# Run all tests from project root
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html --cov-report=term

# Run specific test file
python -m pytest tests/test_canadians.py -v
```

Test coverage reports are generated in the `coverage/` directory.

## Technical Details

- **Data Processing**: Pandas for data manipulation and analysis
- **Visualization**: Matplotlib with Tkinter integration
- **GUI Framework**: Tkinter with ttk widgets
- **Data Sources**: REST API calls to Statistics Canada
- **Testing**: Unit tests with pytest

## Future Enhancements

- Add export functionality for charts and data
- Implement trend analysis over multiple years
- Add statistical significance testing
- Expand demographic filtering options

## License

This project is created for educational purposes as part of CS5001 coursework.

---

_For questions or issues, please refer to the documentation in the `docs/` directory._
