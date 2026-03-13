💰 Employee Salary Prediction using Machine Learning
📌 Overview

This project predicts employee salaries based on different HR-related factors such as experience, job rate, department, overtime hours, and leaves using Machine Learning algorithms.

The objective of this project is to build a model that can help organizations estimate salaries based on employee attributes and historical HR data.

This project also includes a Streamlit web application where users can input employee details and get a salary prediction instantly.

🚀 Project Features

✔ Data Cleaning and Preprocessing
✔ Exploratory Data Analysis (EDA)
✔ Outlier Detection using Boxplot
✔ Multiple Machine Learning Models Comparison
✔ Best Model Selection
✔ Model Saving using Joblib
✔ Interactive Streamlit Web App for predictions

🛠️ Technologies Used
Technology	Purpose
Python	Programming Language
Pandas	Data manipulation
NumPy	Numerical operations
Matplotlib	Data visualization
Scikit-learn	Machine Learning models
Streamlit	Web app deployment
Joblib	Model saving and loading
📊 Dataset Description

The dataset contains employee information used to predict salary.

Features
Feature	Description
Years	Number of years in the company
Gender	Employee gender
Department	Employee department
Country	Country of employee
Center	Work center location
Job Rate	Job performance rating
Sick Leaves	Number of sick leaves
Unpaid Leaves	Number of unpaid leaves
Overtime Hours	Extra working hours
Target Variable

Annual Salary

🔍 Exploratory Data Analysis (EDA)

EDA was performed to understand the dataset and detect patterns.

Visualizations used:

Box Plot → Outlier detection

Histogram → Data distribution

Correlation Analysis → Feature relationships

🤖 Machine Learning Models Used

Multiple algorithms were trained and compared:

1️⃣ Linear Regression
2️⃣ Decision Tree Regressor
3️⃣ Random Forest Regressor

Best Model

The Decision Tree Regressor performed best for this dataset.

📈 Model Evaluation

The model was evaluated using the following metrics:

R² Score

Mean Absolute Error (MAE)

Mean Squared Error (MSE)

These metrics help determine how well the model predicts salaries.
