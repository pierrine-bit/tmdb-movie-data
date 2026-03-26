import matplotlib.pyplot as plt
import os

# ensure folder exists
os.makedirs("reports/figures", exist_ok=True)


# ========================
# Revenue vs Budget
# ========================
def revenue_vs_budget(df):
    plt.figure()
    plt.scatter(df["budget_musd"], df["revenue_musd"])
    plt.title("Revenue vs Budget")
    plt.xlabel("Budget (M USD)")
    plt.ylabel("Revenue (M USD)")
    plt.savefig("reports/figures/revenue_vs_budget.png")
    plt.close()


# ========================
# Popularity vs Rating
# ========================
def popularity_vs_rating(df):
    plt.figure()
    plt.scatter(df["popularity"], df["vote_average"])
    plt.title("Popularity vs Rating")
    plt.savefig("reports/figures/popularity_vs_rating.png")
    plt.close()


# ========================
# ROI Distribution
# ========================
def roi_distribution(df):
    plt.figure()
    df["roi"].dropna().hist()
    plt.title("ROI Distribution")
    plt.savefig("reports/figures/roi_distribution.png")
    plt.close()


# ========================
# Yearly Trend
# ========================
def yearly_trends(df):
    if "year" not in df.columns:
        print("No year column")
        return

    yearly = df.groupby("year")["revenue_musd"].mean()

    plt.figure()
    yearly.plot()
    plt.title("Yearly Revenue Trend")
    plt.savefig("reports/figures/yearly_trend.png")
    plt.close()


# ========================
# Franchise Plot
# ========================
def franchise_plot(df):
    if "belongs_to_collection" not in df.columns:
        print("No franchise data available")
        return

    top = (
        df.groupby("belongs_to_collection")["revenue_musd"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure()
    top.plot(kind="bar")
    plt.title("Top Franchises by Revenue")
    plt.tight_layout()
    plt.savefig("reports/figures/franchise.png")
    plt.close()