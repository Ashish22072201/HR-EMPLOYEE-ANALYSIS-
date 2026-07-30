from src.sql_connection import create_connection 
import pandas as pd 

def execute_query(title, query):

    conn = create_connection()

    cursor = conn.cursor()

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = [i[0] for i in cursor.description]

    df = pd.DataFrame(rows, columns=columns)

    print(df)

# Employee Count Department 
def employee_count_department():
    query = """
    SELECT
        Department,
        COUNT(*) AS TotalEmployees
    FROM employee
    GROUP BY Department
    ORDER BY TotalEmployees DESC;
    """
    execute_query(
        "Employee Count Department Wise",
        query
    ) 

# Average Salary 
def average_salary_department():
    query = """
    SELECT
        Department,
        ROUND(AVG(MonthlySalary),2) AS AverageSalary
    FROM employee
    GROUP BY Department
    ORDER BY AverageSalary DESC;
    """
    execute_query(
        "Average Salary Department Wise",
        query
    ) 

# Top 10 Salary
def top10_salary():
    query = """
    SELECT
        EmployeeID,
        Department,
        JobRole,
        MonthlySalary
    FROM employee
    ORDER BY MonthlySalary DESC
    LIMIT 10;
    """
    execute_query(
        "Top 10 Highest Paid Employees",
        query
    ) 

# Average Experience 
def average_experience():

    query = """
    SELECT
        Department,
        ROUND(AVG(ExperienceYears),2) AS AverageExperience
    FROM employee
    GROUP BY Department
    ORDER BY AverageExperience DESC;
    """

    execute_query(
        "Average Experience",
        query
    ) 

# Highest Performance 
def highest_performance():

    query = """
    SELECT
        EmployeeID,
        Department,
        JobRole,
        PerformanceRating
    FROM employee
    WHERE PerformanceRating =
    (
        SELECT MAX(PerformanceRating)
        FROM employee
    );
    """

    execute_query(
        "Highest Performance Employees",
        query
    )  

# Work Mode 
def workmode_count():

    query = """
    SELECT
        WorkMode,
        COUNT(*) AS TotalEmployees
    FROM employee
    GROUP BY WorkMode;
    """

    execute_query(
        "Work Mode Count",
        query
    )  

# Highest Attrition 
def highest_attrition():

    query = """
    SELECT
        Department,
        COUNT(*) AS TotalAttrition
    FROM employee
    WHERE Attrition='Yes'
    GROUP BY Department
    ORDER BY TotalAttrition DESC;
    """

    execute_query(
        "Department Attrition",
        query
    ) 

# Salary Rank 
def salary_rank():

    query = """
    SELECT
        EmployeeID,
        Department,
        JobRole,
        MonthlySalary,
        RANK() OVER(
            PARTITION BY Department
            ORDER BY MonthlySalary DESC
        ) AS SalaryRank
    FROM employee;
    """

    execute_query(
        "Salary Rank",
        query
    )

# Above Average Salary 
def above_average_salary():

    query = """
    SELECT EmployeeID,
           MonthlySalary
    FROM employee

    WHERE MonthlySalary >

    (
        SELECT AVG(MonthlySalary)
        FROM employee
    );
    """

    execute_query(
        "Above Average Salary",
        query
    ) 

# Gender Distribution 
def gender_distribution():

    query = """
    SELECT
        Gender,
        COUNT(*) AS TotalEmployees
    FROM employee
    GROUP BY Gender;
    """

    execute_query(
        "Gender Distribution",
        query
    ) 

def run_sql_analysis():

    employee_count_department()

    average_salary_department()

    top10_salary()

    average_experience()

    highest_performance()

    workmode_count()

    highest_attrition()

    salary_rank()

    above_average_salary()

    gender_distribution()