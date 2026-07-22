import pandas as pd

def extract_data(report):
    try:
        df=pd.read_excel("data/dirty_sales.xlsx")
        report.records_read=len(df)
        return df
    except Exception as e:
        print(f"Error:{e}")
        report.error_message=str(e)
        report.status = "FAILED"
        return None