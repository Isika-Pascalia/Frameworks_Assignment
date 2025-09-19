# Week-8 Python Assignment – CORD-19 Metadata Analysis

This project is a simplified data analysis of the CORD-19 research metadata.  
It demonstrates **data cleaning**, **basic visualization**, and a **Streamlit** web application.

---

## 📂 Project Structure

```
Week-8-Python-Assignment/
│
├─ metadata.csv      # Lightweight sample dataset
├─ analysis.py       # Jupyter/Python script for data cleaning & exploration
├─ app.py            # Streamlit interactive web app
└─ README.md         # Project documentation
```

---

## 🗂 Dataset

`metadata.csv` is a small, custom CSV containing:
- **title** – paper title  
- **abstract** – brief abstract text  
- **publish_time** – publication date (YYYY-MM-DD)  
- **authors** – author list  
- **journal** – journal name  
- **source** – data source

This file was manually created to avoid downloading the full CORD-19 dataset.

---

## 🚀 Requirements

- Python 3.7+
- pandas
- matplotlib
- seaborn
- streamlit
- wordcloud (optional)

Install dependencies:

```bash
pip install pandas matplotlib seaborn streamlit wordcloud
```

---

## 🔎 Data Exploration (`analysis.py`)

Key steps:
1. Load the CSV using **pandas**.
2. Inspect dimensions, data types, and missing values.
3. Clean data:
   - Convert `publish_time` to `datetime`.
   - Extract publication year.
   - Calculate abstract word count.
4. Visualize:
   - Publications by year.
   - Top publishing journals.

Run the analysis:

```bash
python analysis.py
```

---

## 🌐 Streamlit App (`app.py`)

Interactive web app to explore publication trends.

Features:
- Year range slider to filter publications.
- Dynamic bar chart of papers by year.
- Data table preview of the filtered dataset.

Start the app:

```bash
streamlit run app.py
```

Then open the browser link displayed in the terminal (usually http://localhost:8501).

---

## 📝 Results

- Clear upward trend in COVID-19 research from 2019–2022 (based on sample).
- Most frequent journals include **Nature**, **The Lancet**, and **NEJM** in this dataset.

---

## 📤 Submission

This repository is hosted on GitHub:  
[https://github.com/<Isika-Pascalia>/Frameworks_Assignment](https://github.com/<isika-Pascalia>/Frameworks_Assignment)



---

