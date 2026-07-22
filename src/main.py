from extract import extract_data
from transform import clean_data
from load import load_to_db
from report import ETLReport

def main():
    report=ETLReport()
    df=extract_data(report)
    if df.empty or df is None:
        report.display()
        return
    df=clean_data(df,report)
    load_to_db(df,report)
    report.display()

if __name__=="__main__":
    main()

