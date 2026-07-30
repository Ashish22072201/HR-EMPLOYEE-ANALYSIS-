import pandas as pd 

# Descriptive Statisrics 

def descriptive_analysis(df):

    print("\n" + "=" * 50 )
    print("Descriptive Statistical Analysis ")
    print("=" * 50 )

    print(df.describe())

#Salary Analysis 

def salary_analysis(df):

    print("\n" + "=" * 50 )
    print("Salary Analysis")
    print("=" * 50 )

    print("Average Salary : ",
        df["MonthlySalary"].mean())

    print("Minimum Salary:",
          df["MonthlySalary"].min())

    print("Maximum Salary:",
          df["MonthlySalary"].max())

    print("Median Salary:",
          df["MonthlySalary"].median())

# Department Wise Analysis 

def department_analysis(df):

    print("\n" + "=" * 50 )
    print("Department Wise Analysis ")
    print("=" * 50 )

    department = df.groupby("Department").agg(
        Employee_Count=("EmployeeID","count"),
        Average_Salary=("MonthlySalary","mean"),
        Average_Experience=("ExperienceYears","mean"),
        Average_Performance=("PerformanceRating","mean")

    ).round(2)
    print(department) 

    return department

# Education wise Salary 

def education_salary_analysis(df):

    print("\n" + "=" * 50)
    print("Education Wise Salary Analysis ")
    print("=" * 50 )

    result = (
        df.groupby("Education")["MonthlySalary"]
        .mean()
        .sort_values(ascending=False)
        .round(2)
    )

    print(result)

# Experience VS Salary 

def experience_salary_analysis(df):

    print("\n" + "=" * 50)
    print("Experience VS Salary ")
    print("=" * 50 )

    result = df[
        [
            "ExperienceYears",
            "YearsAtCompany",
            "MonthlySalary"
        ]
    ]

    print(result.head(10))

    print("\nCorrelation between Experience and Salary ")

    correlation = (
        df["ExperienceYears"]
        .corr(df["MonthlySalary"])
    ) 

    print(round(correlation,3))

# Work Mode Analysis 

def work_mode_analysis(df):

    print("\n" + "=" * 50)
    print("Work Mode Analysis ")
    print("=" * 50 )

    result = df.groupby("WorkMode").agg(
        Employee_Count = ("EmployeeID","count"),
        Average_Salary =("MonthlySalary","mean"),
        Average_Performance =("PerformanceRating","mean"),

        Attrition_Count=(
            "Attrition",
            lambda x:(x=="Yes").sum()
        )
    ).round(2)

    print(result)

# Gender Distribution 

def gender_analysis(df):

    print("\n" + "=" * 50)
    print("Gender Distribution")
    print("=" * 50)

    result = df["Gender"].value_counts()

    print(result)

    print("\nGender Percentage :")

    percentage=(
        df["Gender"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

    print(percentage)

# Correlation Analysis  

def correlation_analysis(df):

    print("\n" + "=" * 50)
    print("Correlation Analysis") 
    print("=" * 50 )

    numeric_data = df.select_dtypes(
        include ="number"
    )

    correlation = numeric_data.corr().round(2)

    print(correlation)

# Top 10 highest Paid Employee 

def top_paid_employee(df):

    print("\n" + "=" * 50)
    print("Top 10 Highest Paid Employee")
    print("=" * 50)

    result = df.nlargest(
        10,
        "MonthlySalary"
    )[
        [
            "EmployeeID",
            "Department",
            "JobRole",
            "MonthlySalary"
        ]
    ]

    print(result)

# Highest perfromance Employees 

def highest_performance(df):

    print("\n" + "=" * 50)
    print("Highest Performance Employee")
    print("=" * 50)

    highest_rating =(
        df["PerformanceRating"].max()
    )

    result = df[
        df["PerformanceRating"]
        == highest_rating
    ][
        [
            "EmployeeID",
            "Department",
            "JobRole",
            "PerformanceRating"
        ]
    ] 

    print("Highest Performance Rating:",
          highest_rating) 

    print(result)

# Attrition Analysis 
def attrition_analysis(df):

    department_attrition = df.groupby("Department").agg(
        Employee_Count=("EmployeeID", "count"),
        Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
    )

    department_attrition["Attrition_Rate"] = (
        department_attrition["Attrition_Count"]
        / department_attrition["Employee_Count"]
        * 100
    )

    department_attrition = department_attrition.sort_values(
        by="Attrition_Count",
        ascending=False
    )

    print("\n========== ATTRITION ANALYSIS ==========")
    print(department_attrition)

    print(
        "\nDepartment with Highest Attrition:",
        department_attrition.index[0]
    )

    return department_attrition


# Above Company Average Salary  

def above_average_salary(df):

    print("\n" + "=" * 50)
    print("Employees Above Company Average Salary ")
    print("=" * 50)

    average_salary = (
        df["MonthlySalary"].mean()
    )

    result = df[
        df["MonthlySalary"]
        > average_salary
    ][
        [
            "EmployeeID",
            "Department",
            "JobRole",
            "MonthlySalary"
        ]
    ].sort_values(
        "MonthlySalary",
        ascending=False
    )

    print("Company Average Salary : ",
          round(average_salary,2))

    print(result)


# main eda FUnction 

def run_analysis(df):

    descriptive_analysis(df)
    salary_analysis(df)
    department_analysis(df)
    education_salary_analysis(df)
    experience_salary_analysis(df)
    work_mode_analysis(df)
    gender_analysis(df)
    correlation_analysis(df)
    top_paid_employee(df)
    highest_performance(df)
    attrition_analysis(df)
    above_average_salary(df)
    