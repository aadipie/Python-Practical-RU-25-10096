# Python Practical

**Name:** Aditya Kumar  
**ERP:** RU-25-10096

## Programs

Each unit contains two Python programs. Select a question to open its source file.

| Folder | First program | Second program |
| --- | --- | --- |
| `unit 1` | [Q1.1 Number theory and patterns](unit%201/Q1_1_number_theory_pattern_suite.py) | [Q1.2 Text analysis and password checks](unit%201/Q1_2_text_forensics_password_auditor.py) |
| `unit 2` | [Q2.2 Recursion and data processing](unit%202/Q2_2_functional_data_pipeline.py) | [Q2.3 Scientific calculator and calculation history](unit%202/Q2_3_scientific_calculator_logger.py) |
| `unit 3` | [Q3.2 Employee payroll](unit%203/Q3_2_employee_payroll_system.py) | [Q3.3 Library management](unit%203/Q3_3_library_management_system.py) |
| `unit 4` | [Q4.1 Server log analysis](unit%204/Q4_1_log_analyzer.py) | [Q4.2 Student data cleaning and reporting](unit%204/Q4_2_structured_data_etl.py) |
| `unit 5` | [Q5.1 Sales data cleaning](unit%205/Q5_1_sales_data_cleaning.py) | [Q5.2 Student performance charts](unit%205/Q5_2_student_performance_charts.py) |

## Running the programs

Use Python 3.9 or newer. Extract the ZIP and open a terminal in the folder containing this README. Units 1–4 use the Python standard library.

Run a program by placing its path in quotes, as in this example for Q1.1.

```bash
python3 "unit 1/Q1_1_number_theory_pattern_suite.py"
```

For Unit 5, install pandas and Matplotlib in a virtual environment. These commands work in macOS Terminal.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install pandas matplotlib
python3 "unit 5/Q5_1_sales_data_cleaning.py"
python3 "unit 5/Q5_2_student_performance_charts.py"
```

## Data and reports

The scripts in Units 4 and 5 write files in their own folders. Running them again replaces the sample data and reports. Q4.1 appends a new entry to the audit log on each run.

| Question | Files |
| --- | --- |
| Q4.1 | `server.log`, `report.txt`, `audit.txt` |
| Q4.2 | `students.csv`, `students_cleaned.json`, `students_cleaned.xml`, [Student performance report](unit%204/students_report.html) |
| Q5.1 | `sales_data.csv`, `sales_cleaned.csv` |
| Q5.2 | `student_performance.csv`, [Subject averages](unit%205/subject_averages.png), [Grade distribution](unit%205/grade_distribution.png), [Percentage histogram](unit%205/percentage_histogram.png) |
