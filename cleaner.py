import numpy as np


def standardize_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)

    removed = before - after
    return df, removed


def fill_missing_values(df):
    for col in df.columns:
        if df[col].dtype in [np.int64, np.float64]:
            median_value = df[col].median()
            df[col] = df[col].fillna(median_value)
        else:
            mode_value = df[col].mode()[0]
            df[col] = df[col].fillna(mode_value)

    return df


def remove_outliers_iqr(df):
    numeric_cols = df.select_dtypes(include=np.number).columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1

        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]

    return df


def clean_data(df):
    df = standardize_column_names(df)

    df, duplicates_removed = remove_duplicates(df)

    df = fill_missing_values(df)

    df = remove_outliers_iqr(df)

    cleaning_summary = {
        "duplicates_removed": duplicates_removed
    }

    return df, cleaning_summary