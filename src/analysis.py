def franchise_vs_standalone(df):
    return df.groupby(df["vote_average"] > 7).mean()


def top_franchises(df):
    return df.sort_values("revenue_musd", ascending=False).head(10)


def top_directors(df):
    return df.sort_values("vote_average", ascending=False).head(10)