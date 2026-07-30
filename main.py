import pandas as pd 
from src.load_data import load_data 
from src.sql_connection import create_connection
from src.report import generate_pdf_report

from src.preprocessing import (
    dataset_info,
    check_missing_values,
    check_duplicates,
    clean_data,
    save_clean_data
)

from src.analysis import run_analysis
from src.visualisation import generate_all_visualizations 

from src.sql_connection import create_connection 
from src.sql_analysis import run_sql_analysis


def main():

    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT DATABASE();")

    result = cursor.fetchone()

    print("Connected Database:", result[0])

    cursor.close()
    connection.close() 

    connection = create_connection()

    query = "SELECT * FROM employee"

    df = pd.read_sql(query,connection)

    print(df)

    connection.close() 


    
def main1():

    print("=" * 60)
    print("Employee Performance & Hr Analytics") 
    print("=" * 60)

    # Load Data 
    print("\n Loading Dataset ....")

    file_path = (
        "data/HR_analysis.csv"
    )
    df=load_data(file_path)
    print("\n================ ACTUAL COLUMNS ================")
    print(df.columns.tolist())
    print("=================================================")
    # Explore Data 

    print("\n Exploring Dataset....")

    dataset_info(df)
    check_missing_values(df)
    check_duplicates(df)

    # Clean Data 
    print("\n Cleaning Dataset....")

    cleaned_df = clean_data(df)

    # Save Cleaned Data 
    print("\n Saving Cleaned Dataset....")

    save_clean_data(cleaned_df)

    # EDA / Analysis  
    cleaned_df = clean_data(df)

    print("\n========== ACTUAL COLUMNS ==========")
    for i, col in enumerate(cleaned_df.columns):
        print(i, repr(col))

    print("\n========== FIRST 3 ROWS ==========")
    print(cleaned_df.head(3))

    run_analysis(cleaned_df)
    
    # -------------------------------
    # SQL Analysis
    # -------------------------------

    print("\n" + "="*60)
    print("Running SQL Analysis")
    print("="*60)
    
    run_sql_analysis()

    # Visualization 

    print("\n Creating Visualization....") 
    print(cleaned_df.columns.tolist())

    generate_all_visualizations(cleaned_df)  

    print("\n Generating Pdf Report..... ")
    generate_pdf_report(cleaned_df)


    # completed 

    print("\n" + "=" * 60)
    print("Project Completed Successfully !")
    print("=" * 60)

# start program 

main() 
main1()