#  TMDB Movie Data Pipeline

##  Overview
This project builds an end-to-end data pipeline using TMDB API.  
It fetches movie data, processes it with PySpark, and visualizes it using Streamlit.

---

##  Features
- Parallel API data fetching
- Data cleaning and transformation
- Feature engineering (rating categories)
- KPI analysis
- Data saved as CSV
- Interactive dashboard (Streamlit)

---

##  Architecture
API → Spark Processing → CSV Storage → Dashboard

---

##  How to Run

### 1. Run pipeline
py -3.10 main.py

### 2. Run dashboard
py -3.10 -m streamlit run app.py

---

## Output
- data/movies.csv

---

##  Tech Stack
- Python
- PySpark
- Pandas







Notebook 1 review update