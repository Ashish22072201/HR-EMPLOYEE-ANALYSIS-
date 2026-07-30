import os 
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd 

#Create Output 

def create_output_folder():
    os.makedirs("Images",exist_ok=True)

    print("Images Folder Ready") 

# Salary Histogram 

def salary_histogram(df):
    plt.figure(figsize=(8,5))
    sns.histplot(
        data=df,
        x="MonthlySalary",
        bins=20,
        kde=True
    )
    plt.title("Salary Distribution")
    plt.xlabel("Annual Salary") 
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.savefig(
        "Images/salary_Distribution.png"
    )
    plt.show()
    plt.close()

# Age Histogram 
def age_histogram(df):
    plt.figure(figsize=(8,5))
    sns.histplot(
        data=df,
        x="Age",
        bins=15,
        kde=True
    )
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.savefig(
        "Images/Age_distribution.png"
    )
    plt.show()
    plt.close()

# Salary Box plot 
def salary_boxplot(df):
    plt.figure(figsize=(7,5))
    sns.boxplot(
        data=df,
        y="MonthlySalary"
    )
    plt.title("Salary Box Plot")
    plt.ylabel("Annual Salary")
    plt.tight_layout()
    plt.savefig(
        "Images/Salary_Boxplot.png"
    )
    plt.show()
    plt.close()

# Experience Box Plot 
def experience_boxplot(df):
    plt.figure(figsize=(8,5))
    sns.boxplot(
        data=df,
        y="ExperienceYears"
    )
    plt.title("Experience Box Plot")
    plt.ylabel("Total Working Years")
    plt.tight_layout()
    plt.savefig(
        "Images/Experience_Boxplot.png"
    )
    plt.show()
    plt.close()

# Department Count Plot 

def department_countplot(df):
    plt.figure(figsize=(10,5))
    sns.countplot(
        data=df,
        x="Department"
    )
    plt.title("Employee Count by Department")
    plt.xlabel("Department")
    plt.ylabel("Number of Employees")
    plt.xticks(
        rotation=45,
        ha="right"
    )
    plt.tight_layout()
    plt.savefig(
        "Images/Department_Count.png"
    )
    plt.show()
    plt.close()

# Gender Count Plot

def gender_counterplot(df):
    plt.figure(figsize=(7,5))
    sns.countplot(
        data=df,
        x="Gender"
    )
    plt.title("Employees Count by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Number of Employee")
    plt.tight_layout()
    plt.savefig(
        "Images/Gender_count.png"
    )
    plt.show()
    plt.close()

# Education Count plot 

def education_countplot(df):
    plt.figure(figsize=(8,5))
    sns.countplot(
        data=df,
        x="Education"
    )
    plt.title("Employee Count by Education")
    plt.xlabel("Education")
    plt.ylabel("Number of Employee")
    plt.xticks(
        rotation=30,
        ha="right"
    )
    plt.tight_layout()
    plt.savefig(
        "Images/Education_count.png"
    )
    plt.show()
    plt.close()

# Average Salary by Department 

def average_salary_department(df):
    average_salary =(
        df.groupby("Department")["MonthlySalary"]
        .mean()
        .sort_values(ascending=False)
    )
    plt.figure(figsize=(10,6))
    sns.barplot(
        x=average_salary.index,
        y=average_salary.values
    )
    plt.title("Average Salary by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Salary")
    plt.xticks(
        rotation=45,
        ha="right"
    )
    plt.tight_layout()
    plt.savefig(
        "Images/Average_Salary_Department.png"
    )
    plt.show()
    plt.close()

# Work mode pie chart 

def work_mode_pie(df):
    work_mode_count =(
        df["WorkMode"]
        .value_counts()
    )
    plt.figure(figsize=(7,7))
    plt.pie(
        work_mode_count.values,
        labels=work_mode_count.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Work Mode Distribution")
    plt.tight_layout()
    plt.savefig(
        "Images/Work_Mode_Pie.png"
    )
    plt.show()
    plt.close() 

# Experience VS Salary 

def experience_salary_scatter(df):
    plt.figure(figsize=(10,6))
    sns.scatterplot(
        data=df,
        x="ExperienceYears",
        y="MonthlySalary",
        hue="Department"
    )
    plt.title(
        "Experience VS Salary"
    )
    plt.xlabel(
        "Total Working Years"
    )
    plt.tight_layout()
    plt.savefig(
        "Images/Experience_Salary.png"
    )
    plt.show()
    plt.close()

# Correlation Heatmap 

def correlation_heatmap(df):
    numeric_data = df.select_dtypes(
        include="number"
    )
    correlation = numeric_data.corr()
    plt.figure(figsize=(12,8))
    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="coolwarm"
    )
    plt.title(
        "Correlation Heatmap"
    )
    plt.tight_layout()
    plt.savefig(
        "Images/Correlation_Heatmap.png"
    )
    plt.show()
    plt.close()


# Pair Plot 
def pair_plot(df):
    selected_columns =[
        "Age",
        "ExperienceYears",
        "MonthlySalary",
        "PerformanceRating",
        "JobSatisfaction"
    ]

    pair = sns.pairplot(
        df[selected_columns]
    )

    pair.fig.suptitle(
        "Hr Analytics Pair Plot",
        y=1.02
    )

    pair.savefig(
        "Images/Pair_Plot.png"
    )

    plt.show()

    plt.close("all")

# Run All Visualizations 

def generate_all_visualizations(df):

    print("\n")
    print("=" * 50)
    print("Starting Data Visualization")
    print("=" * 50)

    create_output_folder()

    salary_histogram(df)

    age_histogram(df)

    salary_boxplot(df)

    experience_boxplot(df)

    department_countplot(df)

    gender_counterplot(df)

    education_countplot(df)

    average_salary_department(df)

    work_mode_pie(df)

    experience_salary_scatter(df)

    correlation_heatmap(df)

    pair_plot(df)

    print("\n")
    print("=" * 50)
    print("All visualization created successfully!")
    print("=" * 50)