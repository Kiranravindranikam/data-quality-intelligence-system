import pandas as pd
import os
import logging


class DataLoader:
    """
    Handles dataset loading and basic metadata extraction.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None

    def validate_file(self):
        """
        Validate file existence and extension.
        """
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")

        if not self.file_path.endswith(".csv"):
            raise ValueError("Only CSV files are supported.")

    def load(self):
        """
        Load CSV file into pandas DataFrame.
        """
        try:
            self.validate_file()
            self.df = pd.read_csv(self.file_path)

            logging.info(f"Dataset loaded successfully from {self.file_path}")
            return self.df

        except Exception as e:
            logging.error(f"Error loading dataset: {str(e)}")
            raise

    def get_shape(self):
        """
        Return dataset shape.
        """
        if self.df is None:
            raise ValueError("Data not loaded yet.")
        return self.df.shape

    def get_columns(self):
        """
        Return column names.
        """
        if self.df is None:
            raise ValueError("Data not loaded yet.")
        return self.df.columns.tolist()

    def get_dtypes(self):
        """
        Return data types.
        """
        if self.df is None:
            raise ValueError("Data not loaded yet.")
        return self.df.dtypes

    def preview(self, n=5):
        """
        Return first n rows.
        """
        if self.df is None:
            raise ValueError("Data not loaded yet.")
        return self.df.head(n)