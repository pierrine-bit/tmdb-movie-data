def engineer_features(df):

    df = df.copy()

    # Convert numeric safely
    df["budget"] = pd.to_numeric(df["budget"], errors="coerce")
    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
    df["runtime"] = pd.to_numeric(df["runtime"], errors="coerce")

    # Convert to millions
    df["budget_musd"] = df["budget"] / 1_000_000
    df["revenue_musd"] = df["revenue"] / 1_000_000

    # Profit & ROI
    df["profit"] = df["revenue_musd"] - df["budget_musd"]
    df["roi"] = df["revenue_musd"] / df["budget_musd"]

    # Clean invalid values
    df["roi"] = df["roi"].replace([float("inf"), -float("inf")], None)

    # Year
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df["year"] = df["release_date"].dt.year

    return df