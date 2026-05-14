import unicodedata
import pandas as pd
import jdatetime
from datetime import datetime

def normalize_symbol(text):
    if pd.isna(text):
        return None
    text = str(text)
    text = text.replace("\u202b", "").replace("\u202c", "").replace("\u200f", "").replace("\u200c", "").replace("\ufeff", "")
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("ي", "ی").replace("ك", "ک")
    return text.strip()


def safe_call(name, func, *args):

    try:
        df = func(*args)

        if df is None or df.empty:
            return name, None

        return name, df

    except Exception as e:
        print(f"{name} error:", e)
        return name, None
    

def to_shamsi(date_int):

    date_str = str(date_int)
    dt = datetime.strptime(date_str, "%Y%m%d")

    jdate = jdatetime.date.fromgregorian(date=dt)

    return f"{jdate.year}/{jdate.month:02}/{jdate.day:02}"