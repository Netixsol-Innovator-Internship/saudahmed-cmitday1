
import pandas as pd

from day1.clean_data import (
    clean_column_names,
    clean_text,
    remove_duplicates,
    clean_datetime,
    clean_message_column,
    parse_business_date,
    mark_blank_messages_missing
)


def test_clean_column_names():
    df = pd.DataFrame(columns=[" Customer Name ", "Email Address"])
    result = clean_column_names(df)
    assert list(result.columns) == ["customer_name", "email_address"]


def test_clean_text():
    assert clean_text("  Hello    World  ") == "Hello World"


def test_clean_text_preserves_missing_values():
    assert pd.isna(clean_text(None))


def test_remove_duplicates():
    df = pd.DataFrame({"name": ["Ali", "Ali", "Sara"]})
    result = remove_duplicates(df)
    assert len(result) == 2


def test_clean_datetime():
    df = pd.DataFrame({
        "created_at": ["Wed Oct 11 06:55:44 +0000 2017"]
    })
    result = clean_datetime(df)
    assert pd.api.types.is_datetime64_any_dtype(result["created_at"])
    assert result["created_at"].iloc[0].day == 11


def test_clean_message_column():
    df = pd.DataFrame({"text": ["  Hello    World  "]})
    result = clean_message_column(df)
    assert result["text"].iloc[0] == "Hello World"


def test_clean_datetime_interprets_day_and_month_correctly():
    df = pd.DataFrame({
        "created_at": ["Wed Oct 11 06:55:44 +0000 2017"]
    })
    result = clean_datetime(df)
    date = result["created_at"].iloc[0]

    assert date.day == 11
    assert date.month == 10
    assert date.year == 2017


def test_parse_business_date_day_month():
    result = parse_business_date("03/04/2017")

    assert result.day == 3
    assert result.month == 4
    assert result.year == 2017


def test_mark_blank_messages_missing():
    df = pd.DataFrame({
        "text": ["Hello", "   ", ""]
    })

    result = mark_blank_messages_missing(df)

    assert result["text"].iloc[0] == "Hello"
    assert pd.isna(result["text"].iloc[1])
    assert pd.isna(result["text"].iloc[2])
