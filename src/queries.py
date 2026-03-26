import pandas as pd


# ========================
# SEARCH 1:
# Sci-Fi Action + Bruce Willis
# ========================
def search_bruce_willis(df):

    if "cast" not in df.columns or "genres" not in df.columns:
        print("Missing columns for Bruce Willis search")
        return pd.DataFrame()

    result = df[
        df["cast"].str.contains("Bruce Willis", case=False, na=False) &
        df["genres"].str.contains("Science Fiction", na=False) &
        df["genres"].str.contains("Action", na=False)
    ]

    return result.sort_values("vote_average", ascending=False)


# ========================
# SEARCH 2:
# Uma Thurman + Tarantino
# ========================
def search_tarantino_uma(df):

    if "cast" not in df.columns or "director" not in df.columns:
        print("Missing columns for Tarantino search")
        return pd.DataFrame()

    result = df[
        df["cast"].str.contains("Uma Thurman", case=False, na=False) &
        df["director"].str.contains("Quentin Tarantino", case=False, na=False)
    ]

    return result.sort_values("runtime", ascending=True)