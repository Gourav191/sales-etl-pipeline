import pandas as pd

def remove_duplicates(df,report):
    rows_before=len(df)
    df=df.drop_duplicates()
    rows_after=len(df)

    report.duplicates_removed=rows_before-rows_after

    return df


def handle_missing_values(df,report):
    missing_cities=df["City"].isna().sum()
    df["City"]=df["City"].fillna("Unknown")
    missing_customers=df["Customer"].isna().sum()
    df["Customer"]=df["Customer"].fillna("Unknown")

    report.missing_values["No of Missing Cities"]=missing_cities
    report.missing_values["No of Missing Customers"]=missing_customers

    return df


def standardize_data(df):
    df["City"]=df["City"].str.strip().str.capitalize()
    return df


def convert_dates(df,report):
    df["OrderDate"]=pd.to_datetime(df["OrderDate"],errors="coerce")
    invalid_dates=df["OrderDate"].isna().sum()

    report.invalid_dates=invalid_dates

    return df


def clean_data(df,report):
    df=remove_duplicates(df,report)
    df=handle_missing_values(df,report)
    df=standardize_data(df,report)
    df=convert_dates(df,report)

    report.records_after_cleaning=len(df)
    return df
