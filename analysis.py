
import pandas as pd
import numpy as np

SUBJECTS = ["Python", "SQL", "Java"]


def load_student_data(file_path):
    """Load and validate student CSV data."""

    try:
        # Read CSV without assuming its header structure
        df = pd.read_csv(
            file_path,
            header=None,
            dtype=str,
            encoding="utf-8-sig"
        )

        # Handle files where each complete row is stored
        # as a single comma-separated string
        if df.shape[1] == 1:
            df = df.iloc[:, 0].str.split(",", expand=True)

        # First row contains column names
        df.columns = df.iloc[0].str.strip()
        df = df.iloc[1:].reset_index(drop=True)

        # Remove extra spaces
        df.columns = df.columns.str.strip()

        # Check required columns
        required_columns = ["StudentID", "Name"] + SUBJECTS

        missing = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns: {missing}"
            )

        # Keep only required columns
        df = df[required_columns].copy()

        # Validate student names
        df["Name"] = df["Name"].str.strip()

        if df["Name"].isna().any() or df["Name"].eq("").any():
            raise ValueError("Student names cannot be empty.")

        # Validate numeric columns
        for col in ["StudentID"] + SUBJECTS:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

            if df[col].isna().any():
                raise ValueError(
                    f"Invalid or missing values found in {col}."
                )

        # Validate StudentID
        if (df["StudentID"] <= 0).any():
            raise ValueError("StudentID must be positive.")

        if df["StudentID"].duplicated().any():
            raise ValueError("Duplicate StudentID found.")

        # Validate marks between 0 and 100
        for col in SUBJECTS:
            if not df[col].between(0, 100).all():
                raise ValueError(
                    f"{col} marks must be between 0 and 100."
                )

        df["StudentID"] = df["StudentID"].astype(int)

        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )


def calculate_marks(df):
    """Calculate total, percentage and result."""

    df = df.copy()

    df["Total"] = df[SUBJECTS].sum(axis=1)

    df["Percentage"] = np.round(
        df["Total"] / len(SUBJECTS), 2
    )

    df["Result"] = np.where(
        df[SUBJECTS].ge(50).all(axis=1),
        "Pass",
        "Fail"
    )

    return df


def get_top_students(df, count=3):
    """Return top performing students."""

    return df.sort_values(
        by=["Percentage", "Name"],
        ascending=[False, True]
    ).head(count)


def get_subject_average(df):
    """Calculate subject-wise average."""

    return df[SUBJECTS].mean().round(2).rename_axis(None)




def get_highest_marks(df):
    """Find highest marks in each subject."""

    return df[SUBJECTS].max().rename_axis(None)


def get_lowest_marks(df):
    """Find lowest marks in each subject."""

    return df[SUBJECTS].min().rename_axis(None)


def get_result_summary(df):
    """Count pass and fail students."""

    return df["Result"].value_counts()


def get_class_average(df):
    """Calculate overall class percentage average."""

    return round(df["Percentage"].mean(), 2)


def save_report(df, output_path):
    """Save final student report."""

    import os

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df.to_csv(output_path, index=False)

    return output_path
