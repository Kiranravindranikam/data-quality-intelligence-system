import argparse
import logging
import os

from data_loader import DataLoader
from quality_checker import QualityChecker
from cleaner import clean_data
from report_generator import (
    generate_text_report,
    save_text_report,
    generate_html_report,
    generate_missing_plot
)
from logger import setup_logger


def main():
    setup_logger()
    logging.info("Application started.")

    parser = argparse.ArgumentParser(
        description="Data Quality & Cleaning Intelligence System"
    )
    parser.add_argument("file_path", help="Path to input CSV file")

    args = parser.parse_args()

    try:
        # ----------------------------
        # Load Data
        # ----------------------------
        loader = DataLoader(args.file_path)
        df = loader.load()

        print("\n📊 Dataset Loaded Successfully")
        print("Shape:", loader.get_shape())
        print("Columns:", loader.get_columns())
        print("Data Types:\n", loader.get_dtypes())
        print("Preview:\n", loader.preview())

        logging.info("Dataset loaded successfully.")

        # ----------------------------
        # Quality Check
        # ----------------------------
        checker = QualityChecker(df)
        quality_report = checker.generate_report(outlier_method="IQR")

        logging.info("Quality checks completed.")

        # ----------------------------
        # Cleaning
        # ----------------------------
        cleaned_df, cleaning_summary = clean_data(df)

        os.makedirs("cleaned_data", exist_ok=True)
        cleaned_df.to_csv("cleaned_data/cleaned_output.csv", index=False)

        logging.info("Cleaning completed and file saved.")

        # ----------------------------
        # Report Generation
        # ----------------------------
        report_text = generate_text_report(
            original_df=df,
            cleaned_df=cleaned_df,
            quality_report=quality_report,
            cleaning_summary=cleaning_summary
        )

        print("\n" + report_text)

        save_text_report(report_text)
        generate_html_report(report_text)
        generate_missing_plot(df)

        logging.info("Reports generated successfully.")
        logging.info("Application completed successfully.")

    except Exception as e:
        logging.error(f"Critical Error: {str(e)}")
        print("\n❌ Error occurred. Check logs/project.log for details.")


if __name__ == "__main__":
    main()