def clean_movies_df(df):

    df = df.copy()

    # Keep important columns
    cols = [
        "id", "title", "popularity", "vote_average", "vote_count",
        "release_date", "budget", "revenue", "runtime",
        "genres", "cast", "director", "belongs_to_collection"
    ]

    df = df[cols]

    # Convert date
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")

    # Drop bad rows
    df = df.dropna(subset=["title"])

    return df