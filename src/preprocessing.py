import pandas as pd
import os 

# Dataset Information

def dataset_info(df):

    print("\n =============First 5 rows ===============")
    print(df.head())

    print("\n ============= Dataset Shape ==============")
    print(df.shape)

    print("\n ============= DataSet Columns ============")
    print(df.columns.tolist())

    print("\n =============Data types ==================")
    print(df.dtypes)

    print("\n==============Statistical Summary ==========")
    print(df.describe())


# check missing value 

def check_missing_values(df):

    print("\n==================Missing Values =============")

    print(df.isnull().sum())


# check duplicates 

def check_duplicates(df):

    print("\n============== Duplicate Records =================")

    duplicate_count = df.duplicated().sum()

    print("Total duplicate rows:", duplicate_count)

# Clean Data 

def clean_data(df):

    print("\n========== DATA CLEANING ==========")

    df = df.copy()

    # Clean column names
    df.columns = df.columns.str.strip()

    # Remove duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)

    print("Duplicates removed:", before - after)

    # Numeric columns → median
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:
        df[column] = df[column].fillna(
            df[column].median()
        )

    # Categorical columns → mode
    categorical_columns = df.select_dtypes(
        include="object"
    ).columns

    for column in categorical_columns:

        if df[column].isnull().any():

            mode = df[column].mode()

            if not mode.empty:
                df[column] = df[column].fillna(
                    mode.iloc[0]
                )

    print("\nFinal columns:")
    print(df.columns.tolist())

    return df


# Save clean Dataset 

def save_clean_data(df):

    os.makedirs("data",exist_ok=True)

    output_path = (
        "data/"
        "Hr_Analytics_Cleaned.csv"
    ) 

    df.to_csv(
        output_path,
        index=False
    )

    print("\n=====================================")
    print("Cleaned Dataset Saved Successfully!")
    print("File:",output_path)
    print("=======================================")