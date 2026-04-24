from src.ingestion.ingestion import load_data
from src.standardization.standardization import standardize_email
from src.validation.validation import validate_email
from src.classification.classification import classify
from src.reporting.reporting import generate_report
from src.export.export import export_data

def main():
    df = load_data()

    df["email_clean"] = df["email"].apply(standardize_email)
    df["status"] = df["email_clean"].apply(validate_email)
    df["action"] = df["status"].apply(classify)

    generate_report(df)
    export_data(df)

if __name__ == "__main__":
    main()