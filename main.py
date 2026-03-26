from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import pandas as pd
import os

from src.utils import setup_logging
from src.data_fetcher import fetch_movies_parallel
from src.visualization import (
    revenue_vs_budget,
    popularity_vs_rating,
    roi_distribution,
    yearly_trends,
    #franchise_plot
)


def create_spark():
    return SparkSession.builder \
        .appName("TMDB Pipeline") \
        .master("local[*]") \
        .getOrCreate()


def main():
    print("Starting TMDB PySpark Pipeline")

    logger = setup_logging()
    spark = create_spark()

    try:
        # ========================
        # STEP 1: FETCH
        # ========================
        results = fetch_movies_parallel()

        if not results:
            print("No data fetched")
            return

        print(f"Movies fetched: {len(results)}")

        # ========================
        # STEP 2: FLATTEN JSON
        # ========================
        data = []

        for m in results:
            genres = "|".join([g["name"] for g in m.get("genres", [])])

            cast = "|".join([
                c["name"] for c in m.get("credits", {}).get("cast", [])[:5]
            ])

            director = ""
            for c in m.get("credits", {}).get("crew", []):
                if c.get("job") == "Director":
                    director = c.get("name")
                    break

            collection = ""
            if m.get("belongs_to_collection"):
                collection = m["belongs_to_collection"].get("name")

            data.append({
                "id": m.get("id"),
                "title": m.get("title"),
                "popularity": float(m.get("popularity") or 0),
                "vote_average": float(m.get("vote_average") or 0),
                "vote_count": int(m.get("vote_count") or 0),
                "release_date": m.get("release_date"),
                "budget": float(m.get("budget") or 0),
                "revenue": float(m.get("revenue") or 0),
                "runtime": float(m.get("runtime") or 0),
                "genres": genres,
                "cast": cast,
                "director": director,
                "belongs_to_collection": collection
            })

        # ========================
        # STEP 3: CREATE SPARK DF
        # ========================
        df = spark.createDataFrame(data)

        # ========================
        # STEP 4: FEATURE ENGINEERING (SPARK)
        # ========================
        df = df.withColumn("budget_musd", col("budget") / 1_000_000)
        df = df.withColumn("revenue_musd", col("revenue") / 1_000_000)
        df = df.withColumn("profit", col("revenue_musd") - col("budget_musd"))
        df = df.withColumn("roi", col("revenue_musd") / col("budget_musd"))

        # ========================
        # STEP 5: SAVE DATA
        # ========================
        os.makedirs("data", exist_ok=True)
        df.toPandas().to_csv("data/movies_final.csv", index=False)

        # ========================
        # STEP 6: KPI (SPARK)
        # ========================
        top_revenue = df.orderBy(col("revenue_musd").desc()).limit(10)
        top_rating = df.orderBy(col("vote_average").desc()).limit(10)

        os.makedirs("reports", exist_ok=True)
        top_revenue.toPandas().to_csv("reports/top_revenue.csv", index=False)
        top_rating.toPandas().to_csv("reports/top_rating.csv", index=False)

        # ========================
        # STEP 7: SEARCH
        # ========================
        bruce = df.filter(col("cast").contains("Bruce Willis"))
        tarantino = df.filter(
            (col("cast").contains("Uma Thurman")) &
            (col("director").contains("Quentin Tarantino"))
        )

        bruce.toPandas().to_csv("reports/bruce.csv", index=False)
        tarantino.toPandas().to_csv("reports/tarantino.csv", index=False)

        # ========================
        # STEP 8: VISUALIZATION
        # ========================
        pdf = df.toPandas()

        os.makedirs("reports/figures", exist_ok=True)

        revenue_vs_budget(pdf)
        popularity_vs_rating(pdf)
        roi_distribution(pdf)
        yearly_trends(pdf)
        #franchise_plot(pdf)

        print("Pipeline completed successfully")

    except Exception as e:
        print("Error:", e)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()