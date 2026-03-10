📊 Top 100 Universities Analytics

This project analyzes the **Top 100 Universities dataset** using **Python (Pandas)** for data wrangling and **Tableau Public** for interactive dashboard visualization.

---

## 🚀 Project Overview
- Dataset: `top_100_universities_dataset.csv`
- Tools:
  - **Python (Pandas)** → Data cleaning, aggregation, and exploratory analysis
  - **Tableau Public** → Interactive dashboards and KPI visualization

---

## 🛠️ Python Analysis
Using **Pandas**, we explored:
- Top 10 universities by student population
- Average programs offered by university type
- Universities established before 1300
- Faculty and campus area distributions

Example script:
```python
import pandas as pd

df = pd.read_csv("top_100_universities_dataset.csv")

# Top 10 universities by student population
top_students = df.sort_values(by="Total_Students", ascending=False).head(10)
print(top_students[["University_Name", "Total_Students"]])

# Average programs offered by university type
avg_programs = df.groupby("University_Type")["Programs_Offered"].mean()
print(avg_programs)
📈 Tableau Dashboard
The University Analytics Dashboard highlights:

KPIs: Total Students, Total Faculty, Total Campuses

Top 10 Universities by Students

Students by Location

University Acres by Location

Campuses by Universities

Interactive filters allow exploration by University Type and Country.

👉 View the Tableau Dashboard (replace with your published link)

📊 Key Insights
Total Students across all universities: 3.10M

Total Faculty: 440K

Largest student populations: Pennsylvania, Yale, Columbia, Edinburgh, Imperial

Campus area hotspots: Cambridge (China), Princeton (China), New York (China)
Author
Developed by Syrus  
Feel free to connect and share feedback!

---

This README gives your repo a **professional look** and makes it clear how Python and Tableau work together in your project.  

Would you like me to also add a **screenshot thumbnail of your Tableau dashboard** (so visitors see a preview right in GitHub)?
