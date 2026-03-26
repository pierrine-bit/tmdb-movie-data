def add_kpis(df):
    return df


def compute_kpis(df):

    return {
        "top_revenue": df.sort_values("revenue_musd", ascending=False).head(10),
        "top_rating": df.sort_values("vote_average", ascending=False).head(10),
        "top_popularity": df.sort_values("popularity", ascending=False).head(10),
    }