import os
import logging
import matplotlib.pyplot as plt
from config import QUALITY_SCORE_WEIGHTS


# -----------------------------------
# Weighted Quality Score Calculation
# -----------------------------------
def calculate_quality_score(original_df, quality_report):
    total_cells = original_df.shape[0] * original_df.shape[1]

    total_missing = quality_report["missing"]["count"].sum()
    total_duplicates = quality_report["duplicates"]
    total_outliers = sum(quality_report["outliers"].values())
    total_rule_violations = sum(quality_report["rule_violations"].values())

    missing_ratio = total_missing / total_cells
    duplicate_ratio = total_duplicates / total_cells
    outlier_ratio = total_outliers / total_cells
    rule_ratio = total_rule_violations / total_cells

    score = 100 - (
        missing_ratio * QUALITY_SCORE_WEIGHTS["missing"] * 100 +
        duplicate_ratio * QUALITY_SCORE_WEIGHTS["duplicates"] * 100 +
        outlier_ratio * QUALITY_SCORE_WEIGHTS["outliers"] * 100 +
        rule_ratio * QUALITY_SCORE_WEIGHTS["rules"] * 100
    )

    return round(max(score, 0), 2)


# -----------------------------------
# Text Report Generation
# -----------------------------------
def generate_text_report(original_df, cleaned_df, quality_report, cleaning_summary):
    report_lines = []

    report_lines.append("DATA QUALITY REPORT")
    report_lines.append("=" * 60)

    report_lines.append(f"Original Rows: {original_df.shape[0]}")
    report_lines.append(f"Original Columns: {original_df.shape[1]}")
    report_lines.append(f"Cleaned Rows: {cleaned_df.shape[0]}")
    report_lines.append("")

    report_lines.append("Missing Values (Count):")
    report_lines.append(str(quality_report["missing"]["count"]))
    report_lines.append("")

    report_lines.append("Missing Percentage:")
    report_lines.append(str(quality_report["missing"]["percent"]))
    report_lines.append("")

    report_lines.append(f"Duplicate Rows Detected: {quality_report['duplicates']}")
    report_lines.append(f"Duplicates Removed: {cleaning_summary.get('duplicates_removed', 0)}")
    report_lines.append("")

    report_lines.append("Outliers Detected Per Column:")
    report_lines.append(str(quality_report["outliers"]))
    report_lines.append("")

    report_lines.append("Rule Violations:")
    report_lines.append(str(quality_report["rule_violations"]))
    report_lines.append("")

    score = calculate_quality_score(original_df, quality_report)
    report_lines.append(f"Overall Data Quality Score: {score} / 100")

    logging.info("Text report generated successfully.")

    return "\n".join(report_lines)


# -----------------------------------
# Save Text Report
# -----------------------------------
def save_text_report(report_text, filename="reports/data_quality_report.txt"):
    os.makedirs("reports", exist_ok=True)

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report_text)

    logging.info(f"Text report saved at {filename}")
    print(f"\n📄 Text Report saved to {filename}")


# -----------------------------------
# HTML Report Generation
# -----------------------------------
def generate_html_report(report_text, filename="reports/data_quality_report.html"):
    os.makedirs("reports", exist_ok=True)

    html_content = f"""
    <html>
    <head>
        <title>Data Quality Report</title>
        <style>
            body {{ font-family: Arial; padding: 20px; }}
            pre {{ background-color: #f4f4f4; padding: 15px; }}
        </style>
    </head>
    <body>
        <h1>Data Quality Report</h1>
        <pre>{report_text}</pre>
    </body>
    </html>
    """

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html_content)

    logging.info(f"HTML report saved at {filename}")
    print(f"🌐 HTML Report saved to {filename}")


# -----------------------------------
# Visualization (Missing Values Plot)
# -----------------------------------
def generate_missing_plot(df, filename="reports/missing_plot.png"):
    os.makedirs("reports", exist_ok=True)

    missing = df.isnull().sum()

    plt.figure()
    missing.plot(kind="bar")
    plt.title("Missing Values Per Column")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

    logging.info(f"Missing values plot saved at {filename}")