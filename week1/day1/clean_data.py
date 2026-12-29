import pandas as pd


def clean_column_names(df):
    """Standardize column names."""
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def clean_text(value):
    """Remove unnecessary whitespace."""
    if pd.isna(value):
        return value

    return " ".join(str(value).split())


def remove_duplicates(df):
    """Remove duplicate rows."""
    return df.drop_duplicates().copy()
def clean_datetime(df):
    """Convert created_at to datetime using the known format."""
    df = df.copy()

    df["created_at"] = pd.to_datetime(
        df["created_at"],
        format="%a %b %d %H:%M:%S %z %Y",
        errors="coerce",
        utc=True
    )

    return df



def clean_message_column(df):
    """Remove extra whitespace from messages."""
    df = df.copy()
    df["text"] = df["text"].apply(clean_text)
    return df
def clean_dataset(df):
    """Apply all cleaning operations to the dataset."""

    df = clean_column_names(df)
    df = remove_duplicates(df)
    df = clean_message_column(df)
    df = mark_blank_messages_missing(df)
    df = clean_datetime(df)

    return df
def parse_business_date(value):
    """Parse dates in day/month/year format correctly."""
    return pd.to_datetime(value, format="%d/%m/%Y")
def mark_blank_messages_missing(df):
    """Replace empty or whitespace-only messages with missing values."""
    df = df.copy()

    df["text"] = df["text"].replace(r"^\s*$", pd.NA, regex=True)

    return df
