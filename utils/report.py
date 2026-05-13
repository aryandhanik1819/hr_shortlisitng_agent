import pandas as pd

def save_report(df):

    df.to_csv(
        "outputs/final_report.csv",
        index=False
    )

    return "outputs/final_report.csv"