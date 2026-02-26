import numpy as np
import logging
from config import RULES


class QualityChecker:

    def __init__(self, df):
        self.df = df

    # ----------------------------
    # Missing Values
    # ----------------------------
    def check_missing(self):
        missing_count = self.df.isnull().sum()
        missing_percent = (missing_count / len(self.df)) * 100

        logging.info("Missing value check completed.")

        return {
            "count": missing_count,
            "percent": missing_percent
        }

    # ----------------------------
    # Duplicate Rows
    # ----------------------------
    def check_duplicates(self):
        duplicate_count = self.df.duplicated().sum()
        logging.info("Duplicate check completed.")
        return duplicate_count

    # ----------------------------
    # Column Type Detection
    # ----------------------------
    def detect_column_types(self):
        numeric_cols = self.df.select_dtypes(include=np.number).columns.tolist()
        categorical_cols = self.df.select_dtypes(exclude=np.number).columns.tolist()

        return {
            "numeric": numeric_cols,
            "categorical": categorical_cols
        }

    # ----------------------------
    # IQR Outlier Detection
    # ----------------------------
    def detect_outliers_iqr(self):
        outliers = {}
        numeric_cols = self.df.select_dtypes(include=np.number)

        for col in numeric_cols:
            Q1 = self.df[col].quantile(0.25)
            Q3 = self.df[col].quantile(0.75)
            IQR = Q3 - Q1

            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR

            count = len(
                self.df[(self.df[col] < lower) | (self.df[col] > upper)]
            )

            outliers[col] = count

        logging.info("IQR outlier detection completed.")
        return outliers

    # ----------------------------
    # Rule-Based Validation
    # ----------------------------
    def apply_rules(self):
        violations = {}

        for col, rule in RULES.items():
            if col not in self.df.columns:
                continue

            violations[col] = 0

            if "min" in rule:
                violations[col] += len(self.df[self.df[col] < rule["min"]])

            if "max" in rule:
                violations[col] += len(self.df[self.df[col] > rule["max"]])

        logging.info("Rule-based validation completed.")
        return violations

    # ----------------------------
    # Master Quality Report
    # ----------------------------
    def generate_report(self, outlier_method="IQR"):
        missing = self.check_missing()
        duplicates = self.check_duplicates()
        column_types = self.detect_column_types()
        outliers = self.detect_outliers_iqr()
        rule_violations = self.apply_rules()

        report = {
            "missing": missing,
            "duplicates": duplicates,
            "column_types": column_types,
            "outliers": outliers,
            "rule_violations": rule_violations
        }

        logging.info("Full quality report generated.")
        return report