# Startup Funding Analysis

## Objective

The objective of this project is to analyze startup funding data and extract meaningful insights such as the most funded sectors, investor activity, and funding trends over time using data analytics techniques.

---

## Dataset

* Source: Kaggle
* Dataset: Indian Startup Funding Dataset
* Format: CSV

---

## Tools and Technologies Used

* Python
* Pandas
* Matplotlib

---

## Data Preprocessing

The dataset required several preprocessing steps before analysis:

* Removed commas from funding amounts and converted them to numeric format
* Converted date values into a standard datetime format and extracted the year
* Handled missing and inconsistent values
* Standardized industry names to remove duplication (for example, different variations of ecommerce were merged)

---

## Analysis Performed

### Top Funded Sectors

Identified industries that received the highest total funding.

### Year-wise Funding Trend

Analyzed how startup funding has changed over time.

### Top Investors

Determined the most active investors based on the number of investments.

### Top Startup Cities

Identified cities with the highest startup activity.

---

## Results and Insights

* Consumer internet and ecommerce sectors receive the highest funding
* Startup funding shows a general growth trend over the years
* A small group of investors contribute to a large number of investments
* Major startup hubs include cities such as Bangalore and Gurgaon

---

## Project Structure

```id="c0k3zq"
startup-funding-analysis/
│
├── data/
├── notebook/
├── outputs/
│   ├── plots/
│   └── dashboard/
├── src/
└── README.md
```

---

## How to Run

```bash id="g7o8e1"
pip install pandas matplotlib
python src/analysis.py
```

---

## Output

The generated visualizations are stored in the `outputs/plots/` directory. These include:

* Top funded sectors
* Year-wise funding trends
* Top investors
* Top startup cities

---

## Conclusion

This project demonstrates how startup funding data can be analyzed to identify key trends in investment and industry growth. The analysis provides insights into the sectors and regions that attract the most funding, as well as the behavior of investors over time.

---

## Author

Sibin
B.Tech Data Analytics Student
