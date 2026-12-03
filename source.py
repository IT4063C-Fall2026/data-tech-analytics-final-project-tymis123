#!/usr/bin/env python
# coding: utf-8

# Analyzing Technology Careers and the IT Job Market
# 
# ![Banner](./assets/banner.jpeg)

# ## Topic
# *What problem are you (or your stakeholder) trying to address?*
# 
# Analyzing Technology Careers and the IT Job Market:
# 
# I want to look at the technology job market and the opportunities available for new graduates. Technology is always changing, so it can be hard for students to know which careers are in demand. For this project, I want to compare IT careers based on salary, job growth, and education requirements.
# 

# ## Project Question
# *What specific question are you seeking to answer with this project?*
# *This is not the same as the questions you ask to limit the scope of the project.*
# 
# Which IT careers are expected to grow the most, and how do they compare based on salary, job growth, and education requirements?

# ## What would an answer look like?
# *What is your hypothesized answer to your question?*
# 
# I think the results will show that some IT careers are growing faster and paying more than others. I also think careers that require higher levels of education may offer higher salaries. I will use charts and data analysis to compare these careers and see if my predictions are correct.

# ## Data Sources
# *What 3 data sources have you identified for this project?*
# *How are you going to relate these datasets?*
# 
# 1. BLS Employment Projections (XLSX): Provides job growth projections, employment numbers, and education requirements.
# 
# 2. BLS Occupational Employment and Wage Statistics (XLSX): Provides salary and employment information for different occupations.
# 
# 3. USAJOBS Occupational Series (API/JSON): Provides occupational names and codes for federal careers.
# 
# I will compare the two BLS datasets using occupation names and codes. I will also use USAJOBS as a separate source to explore federal IT careers. Together, these sources will help me better understand the IT job market.

# ## Approach and Analysis
# *What is your approach to answering your project question?*
# *How will you use the identified data to answer your project question?*
# 
# I will start by reviewing and cleaning the datasets. Then, I will compare IT careers based on salary, job growth, and education requirements.
# 
# I will use static and interactive charts to compare careers and identify patterns in the data. I will also use machine learning models to predict job growth and compare how well each model performs.
# 
# Finally, I will review the results and explain what they show about the IT job market.

# In[38]:


import pandas as pd

# Load the employment projections dataset
bls_projections = pd.read_excel(
    "occupation.xlsx",
    sheet_name="Table 1.2",
    header=1
)

employment_df = bls_projections.copy()

print(employment_df.columns.tolist())


# In[39]:


bls_wages = pd.read_excel("wages.xlsx")
bls_wages.head()


# ## Resources and References
# *What resources and references have you used for this project?*
# 
# ### Data Sources
# - [BLS Employment Projections](https://www.bls.gov/emp/)
# - [BLS Occupational Employment and Wage Statistics](https://www.bls.gov/oes/)
# - [USAJOBS Occupational Series API](https://data.usajobs.gov/api/codelist/occupationalseries)
# 
# ### Tools and Documentation
# - [Pandas](https://pandas.pydata.org/docs/) - Data cleaning and analysis.
# - [Matplotlib](https://matplotlib.org/) - Data visualizations.
# - [Seaborn](https://seaborn.pydata.org/) - Statistical visualizations.
# - [Scikit-learn](https://scikit-learn.org/) - Machine learning and data preparation.
# - [Requests](https://requests.readthedocs.io/) - Collecting API data.
# - [Jupyter Notebook](https://jupyter.org/) - Project development.
# - [Plotly](https://plotly.com/python/) - Interactive data visualizations.

# In[40]:


import requests

url = "https://data.usajobs.gov/api/codelist/occupationalseries"

response = requests.get(url)

usajobs_data = response.json()
usajobs_data


# # Checkpoint 2: Exploratory Data Analysis & Visualization
# 
# ## 1. Exploratory Data Analysis (EDA)
# 
# In this section, I will explore the IT job market data to compare salaries, job growth, and employment trends. I will also check for missing values, duplicates, and other issues in the datasets.

# # Checkpoint 2: Exploratory Data Analysis & Visualization
# 
# ## 1. Exploratory Data Analysis (EDA)
# 
# In this section, I will explore the IT job market data to compare salaries, job growth, and employment trends.
# I will also check for missing values, duplicates, and other issues in the datasets.

# In[41]:


get_ipython().run_line_magic('pip', 'install pandas openpyxl matplotlib seaborn')


# In[42]:


import pandas as pd

# Load the employment and salary datasets
employment_df = pd.read_excel("occupation.xlsx", sheet_name="Table 1.2", header=1)
wages_df = pd.read_excel("wages.xlsx")

# Check the columns and first five rows
print("Employment Data:")
display(employment_df.head())
print(employment_df.columns.tolist())

print("Wage Data:")
display(wages_df.head())
print(wages_df.columns.tolist())


# In[43]:


# Statistical summary of employment data
print("Employment Data Summary:")
display(employment_df.describe())

# Statistical summary of salary data
print("Salary Data Summary:")
display(wages_df.describe())


# Statistical Summary Findings
# 
# The employment dataset shows that job growth varies across different occupations. Some careers are expected to grow, while others may decline between 2025 and 2035.
# 
# The salary dataset also shows differences in employment levels across occupations. These results will help me compare IT careers and understand which jobs may offer better opportunities.

# In[44]:


# Check for missing values
print("Employment Missing Values:")
print(employment_df.isnull().sum())

print("Salary Missing Values:")
print(wages_df.isnull().sum())

# Check for duplicates
print("Employment Duplicates:", employment_df.duplicated().sum())
print("Salary Duplicates:", wages_df.duplicated().sum())


# ### Missing Values and Duplicates
# 
# Both datasets contain missing values. The employment data has missing information in job experience and training requirements. The salary data also has missing information in some columns.
# 
# Neither dataset has duplicate rows. I will review the missing values and only remove information that is not useful for my analysis.

# In[45]:


print("Employment Data Types:")
print(employment_df.dtypes)

print("Salary Data Types:")
print(wages_df.dtypes)


# ### Data Types
# 
# Most columns have the correct data types. However, some salary and percentage columns are stored as text instead of numbers. I will convert the columns needed for my analysis so I can compare salaries and job growth correctly.

# In[46]:


# Convert employment data columns to numbers
employment_df["Median annual wage, dollars, 2025"] = pd.to_numeric(
    employment_df["Median annual wage, dollars, 2025"], errors="coerce"
)

employment_df["Percent self-employed, 2025"] = pd.to_numeric(
    employment_df["Percent self-employed, 2025"], errors="coerce"
)

# Check the updated data types
print(employment_df[[
    "Median annual wage, dollars, 2025",
    "Percent self-employed, 2025"
]].dtypes)


# In[47]:


# Check the relationship between salary and job growth
correlation = employment_df[
    ["Median annual wage, dollars, 2025",
     "Employment change, percent, 2025–35"]
].corr()

display(correlation)


# Correlation Findings
# 
# The correlation between salary and job growth is 0.21. This shows a weak positive relationship. Higher-paying jobs may have slightly higher growth, but salary alone does not strongly predict job growth.

# In[48]:


import matplotlib.pyplot as plt

# Show the distribution of annual salaries
plt.hist(employment_df["Median annual wage, dollars, 2025"].dropna())

plt.title("Annual Salary Distribution")
plt.xlabel("Annual Salary ($)")
plt.ylabel("Number of Occupations")

plt.show()


# Visualization 1: Annual Salary Distribution
# 
# I used a histogram to show how annual salaries are distributed across occupations. Most jobs fall within the lower salary ranges, while fewer jobs have very high salaries. This shows that higher-paying occupations are less common in the dataset.

# In[49]:


# Show the distribution of job growth
plt.hist(employment_df["Employment change, percent, 2025–35"].dropna())

plt.title("Job Growth Distribution (2025–2035)")
plt.xlabel("Employment Growth (%)")
plt.ylabel("Number of Occupations")

plt.show()


# Visualization 2: Job Growth Distribution
# 
# I used a histogram to show the expected job growth between 2025 and 2035. Most occupations are expected to have small to moderate growth. Some jobs are expected to decline, while a few have much higher growth rates.

# In[50]:


# Compare salary and job growth
plt.scatter(
    employment_df["Median annual wage, dollars, 2025"],
    employment_df["Employment change, percent, 2025–35"],
    alpha=0.5
)

plt.title("Salary vs. Job Growth")
plt.xlabel("Annual Salary ($)")
plt.ylabel("Job Growth (%)")

plt.show()


# Visualization 3: Salary vs. Job Growth
# 
# I used a scatterplot to compare annual salaries and job growth. 
# The chart shows that higher salaries do not always mean higher job growth. 
# Most jobs are grouped in the lower salary ranges, with different growth rates.

# In[51]:


import seaborn as sns

# Select computer and IT occupations
it_jobs = employment_df[
    employment_df["2025 National Employment Matrix code"].str.startswith("15-", na=False)
].copy()

# Keep individual occupations
it_jobs = it_jobs[it_jobs["Occupation type"] == "Line item"]

# Show the 10 fastest-growing IT occupations
top_it_jobs = it_jobs.sort_values(
    "Employment change, percent, 2025–35",
    ascending=False
).head(10)

sns.barplot(
    data=top_it_jobs,
    x="Employment change, percent, 2025–35",
    y="2025 National Employment Matrix title"
)


# Visualization 4: Fastest-Growing Careers
# 
# This bar chart compares the projected job growth of 10 careers from 2025 to 2035. Data scientists have the highest growth, followed by computer and information research scientists and information security analysts. This shows that careers related to data and technology are expected to grow.

# ## 2. Data Cleaning and Transformation
# 
# In this section, I will clean the datasets by checking missing values, duplicates, outliers, and data types. This will help make the data more accurate for my analysis.

# In[52]:


# Check missing values in both datasets
print("Employment Missing Values:")
print(employment_df.isnull().sum())

print("Salary Missing Values:")
print(wages_df.isnull().sum())


# In[53]:


# Remove rows missing salary or job growth data
employment_df = employment_df.dropna(
    subset=[
        "Median annual wage, dollars, 2025",
        "Employment change, percent, 2025–35"
    ]
)

# Check the remaining missing values
print(employment_df.isnull().sum())


# Missing Values
# 
# I found missing values in both datasets. I removed rows from the employment data that were missing salary or job growth information because those values are important for my project. I kept other missing values that do not affect my current analysis.

# In[54]:


# Check for duplicates
print("Employment Duplicates:", employment_df.duplicated().sum())
print("Salary Duplicates:", wages_df.duplicated().sum())

# Remove duplicates if there are any
employment_df = employment_df.drop_duplicates()
wages_df = wages_df.drop_duplicates()


# Duplicate Values
# 
# I checked both datasets for duplicate rows. I used Python to remove any duplicates so the same information would not be counted twice.

# In[55]:


# Check the highest and lowest salaries
print("Highest Salary:")
print(employment_df["Median annual wage, dollars, 2025"].max())

print("Lowest Salary:")
print(employment_df["Median annual wage, dollars, 2025"].min())

# Check the highest and lowest job growth
print("Highest Job Growth:")
print(employment_df["Employment change, percent, 2025–35"].max())

print("Lowest Job Growth:")
print(employment_df["Employment change, percent, 2025–35"].min())


# Outliers
# 
# I checked the highest and lowest salaries and job growth rates. The results showed some large differences between occupations. I decided to keep these values for now because they may represent real changes in the job market. Removing them could leave out useful information.

# Data Types
# 
# I checked the data types in both datasets. Some salary and percentage values were stored as text instead of numbers. I converted the columns needed for my analysis into numeric values so I could compare salaries and job growth correctly.

# 3. Machine Learning Plan
# 
# Type of Machine Learning
# 
# I plan to use supervised learning with regression to predict job growth based on salary and employment data. This could help me understand which IT careers may grow in the future.
# 
# Possible Challenges
# 
# One challenge is that some information is missing from the datasets. Another challenge is that job growth can change depending on the economy and technology.
# 
# How I Will Address These Challenges
# 
# I will continue cleaning the data and focus on the information that is available. I will also compare the model's predictions with the actual data to see how accurate they are.

# 4. Prior Feedback and Updates
# 
# Prior Feedback
# 
# I reviewed my project from Checkpoint 1 and continued working on my original research question about IT careers, salaries, and job growth.
# 
# Project Updates
# 
# For Checkpoint 2, I added statistical summaries, checked the data for missing values and duplicates, and created four visualizations. I also cleaned the data and added a machine learning plan.
# 
# These updates helped me better understand the IT job market and prepare for the next part of my project.

# # Checkpoint 3: Machine Learning
# 
# ## 1. Machine Learning Implementation Process
# 
# ### EDA
# 
# 
# In this checkpoint, I will use my IT job market data to build machine learning models that predict job growth. I will review the data for missing values and other issues before training the models.

# In[56]:


import pandas as pd

# Load the employment dataset
employment_df = pd.read_excel(
    "occupation.xlsx",
    sheet_name="Table 1.2",
    header=1
)

print(employment_df.columns.tolist())

# Check the dataset
print("Dataset Shape:")
print(employment_df.shape)

print("\nMissing Values:")
print(employment_df.isnull().sum())

print("\nDuplicate Rows:")
print(employment_df.duplicated().sum())

print("\nData Types:")
print(employment_df.dtypes)


# ### Prepare: Training and Testing Data
# 
# I will use 80% of the data to train my model and 20% to test it. This will help me see how well the model predicts job growth using data it has not seen before.

# In[57]:


get_ipython().run_line_magic('pip', 'install scikit-learn')


# In[58]:


employment_df = pd.read_excel(
    "occupation.xlsx",
    sheet_name="Table 1.2",
    header=1
)

employment_df.columns = employment_df.columns.astype(str)


# In[59]:


from sklearn.model_selection import train_test_split

features = [
    "Median annual wage, dollars, 2025",
    "Employment, 2025",
    "Typical education needed for entry"
]

target = "Employment change, percent, 2025–35"

model_df = employment_df.dropna(subset=[target]).copy()

model_df[features[0]] = pd.to_numeric(
    model_df[features[0]], errors="coerce"
)

X = model_df[features]
y = model_df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))


# ### Process: Data Cleaning Pipeline
# 
# I will prepare the data for machine learning by filling in missing values, converting education levels into numbers, and scaling the numerical data. This will help the models work with the information correctly.

# In[60]:


from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Separate numerical and categorical columns
numeric_features = features[:2]
categorical_features = [features[2]]

# Prepare numerical data
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Prepare categorical data
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


# Combine both pipelines
preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

print("Data cleaning pipeline created successfully!")


# ### Analyze: Training Machine Learning Models
# 
# I will train two different models to predict job growth. I will compare their results to see which model performs better.

# In[61]:


from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline

# Model 1: Linear Regression
linear_model = Pipeline([
    ("preprocessor", preprocessor),
    ("model", LinearRegression())
])

linear_model.fit(X_train, y_train)

# Model 2: Random Forest Regression
forest_model = Pipeline([
    ("preprocessor", preprocessor),
    ("model", RandomForestRegressor(random_state=42))
])

forest_model.fit(X_train, y_train)

print("Both models trained successfully!")


# In[62]:


from sklearn.metrics import mean_absolute_error, r2_score

# Make predictions
linear_predictions = linear_model.predict(X_test)
forest_predictions = forest_model.predict(X_test)

# Linear Regression results
print("Linear Regression")
print("MAE:", mean_absolute_error(y_test, linear_predictions))
print("R2:", r2_score(y_test, linear_predictions))

# Random Forest results
print("\nRandom Forest Regression")
print("MAE:", mean_absolute_error(y_test, forest_predictions))
print("R2:", r2_score(y_test, forest_predictions))


# Evaluate: Model Comparison
# 
# I tested two machine learning models to predict job growth in different careers. The Random Forest model performed slightly better than Linear Regression because it had a lower prediction error and a higher R² score.
# 
# However, both models had low scores, which means they were not very accurate at explaining job growth. I would choose Random Forest for now, but I could improve the results by adding more useful information to the dataset.

# 2. Prior Feedback and Updates
# 
# Prior Feedback
# 
# I continued working on my original research question about IT careers, salaries, and job growth. I reviewed my previous work to see what needed improvement.
# 
# Project Updates
# 
# For Checkpoint 3, I prepared my data for machine learning, divided it into training and testing sets, and created a data cleaning pipeline.
# 
# I also trained two machine learning models and compared their results. Random Forest performed slightly better, but both models could still be improved.

# # Final Project: Additional Analysis
# 
# ## 1. Combining Data Sources
# 
# I will combine the BLS employment and wage datasets using occupation codes. This will allow me to compare salary, employment, and projected job growth across IT careers.

# In[63]:


# Review the wage data before combining datasets
display(wages_df[[
    "AREA_TITLE",
    "NAICS_TITLE",
    "OCC_CODE",
    "OCC_TITLE",
    "A_MEDIAN"
]].head(10))

print(wages_df["AREA_TITLE"].unique()[:20])
print(wages_df["NAICS_TITLE"].unique()[:20])


# In[64]:


# Check for duplicate occupation codes
print("Employment dataset duplicates:")
display(employment_df[
    employment_df["2025 National Employment Matrix code"].duplicated(keep=False)
].head(10))

print("Wage dataset duplicates:")
display(wages_df[
    wages_df["OCC_CODE"].duplicated(keep=False)
].head(10))


# In[65]:


# Clean employment data
employment_clean = employment_df.dropna(
    subset=["2025 National Employment Matrix code"]
)

# Clean wage data
wages_clean = wages_df[["OCC_CODE", "A_MEDIAN"]].dropna()
wages_clean = wages_clean.drop_duplicates()

# Combine both datasets
combined_df = pd.merge(
    employment_clean,
    wages_clean,
    left_on="2025 National Employment Matrix code",
    right_on="OCC_CODE",
    how="inner",
    validate="one_to_one"
)

print("Combined records:", len(combined_df))
display(combined_df.head())


# In[66]:


# Filter for individual computer-related careers
it_df = combined_df[
    (combined_df["OCC_CODE"].str.startswith("15-1")) &
    (combined_df["Occupation type"] == "Line item")
].copy()

print("IT career records:", len(it_df))

display(it_df[[
    "2025 National Employment Matrix title",
    "A_MEDIAN",
    "Employment change, percent, 2025–35",
    "Typical education needed for entry"
]])


# ### Data Integration Findings
# 
# I combined the employment and wage datasets using occupation codes. Before combining them, I removed records with missing occupation codes and repeated wage records.
# 
# The combined dataset contained 1,110 records. I then filtered the data to focus on 15 individual computer-related careers. This allowed me to compare salaries, projected job growth, and education requirements.

# ## 2. Interactive Data Visualizations
# 
# I will use Plotly to create interactive charts that compare IT careers based on salary, projected job growth, and education requirements. These charts will allow users to explore the data more closely.

# In[67]:


get_ipython().run_line_magic('pip', 'install plotly nbformat')


# In[68]:


import plotly.express as px

# Compare median salaries across IT careers
fig = px.bar(
    it_df.sort_values("A_MEDIAN", ascending=False),
    x="A_MEDIAN",
    y="2025 National Employment Matrix title",
    orientation="h",
    title="Median Annual Salaries of IT Careers",
    labels={
        "A_MEDIAN": "Median Annual Salary ($)",
        "2025 National Employment Matrix title": "IT Career"
    }
)

fig.update_layout(
    yaxis_autorange="reversed",
    height=650
)

fig.show()


# In[69]:


# Compare salary, job growth, and education requirements
fig = px.scatter(
    it_df,
    x="Employment change, percent, 2025–35",
    y="A_MEDIAN",
    color="Typical education needed for entry",
    hover_name="2025 National Employment Matrix title",
    title="IT Career Salaries vs. Projected Job Growth",
    labels={
        "Employment change, percent, 2025–35": "Projected Job Growth (%)",
        "A_MEDIAN": "Median Annual Salary ($)",
        "Typical education needed for entry": "Education Level"
    }
)

fig.update_traces(marker=dict(size=12))
fig.show()


# ### Visualization Findings
# 
# The charts show that computer and information research scientists have the highest median salary and projected job growth among the IT careers studied. Information security analysts also have strong projected job growth.
# 
# Most of the IT careers require a bachelor's degree. However, not all careers with the same education requirements have similar salaries or job growth.
# 
# These results show that salary, education, and job growth are all important factors when choosing an IT career.

# ## 3. Machine Learning Review
# 
# I used Linear Regression and Random Forest to predict projected job growth based on salary, employment numbers, and education requirements.
# 
# Random Forest performed slightly better than Linear Regression. However, both models had low R² scores, which shows that these factors alone were not enough to explain job growth accurately.
# 
# The models were trained using different types of occupations because the IT dataset only contained 15 records. This means the results may not fully represent the IT job market.
# 
# In the future, I would collect more IT career data and include additional factors to improve the models.

# ## 4. Federal IT Careers
# 
# I will use the USAJOBS occupational series data to explore IT career categories within the federal government. This will provide another perspective on IT career opportunities.

# In[70]:


# Convert USAJOBS occupational series into a DataFrame
federal_df = pd.DataFrame(
    usajobs_data["CodeList"][0]["ValidValue"]
)

display(federal_df.head())
print(federal_df.columns.tolist())


# In[71]:


# Filter active federal IT occupational series
federal_it = federal_df[
    (federal_df["JobFamily"] == "2200") &
    (federal_df["IsDisabled"] == "No")
]

print("Federal IT occupational series:", len(federal_it))

display(federal_it[["Code", "Value"]])


# ### Federal IT Career Findings
# 
# The USAJOBS dataset contained 21 active federal IT occupational series. Many of these categories focused on cybersecurity, including network operations, digital forensics, and cybersecurity engineering.
# 
# This supports the BLS findings that information security is an important area of IT. However, the USAJOBS data identifies career categories rather than current job openings or projected job growth.

# ## 5. Final Findings and Conclusion
# 
# The goal of this project was to compare IT careers based on salary, projected job growth, and education requirements.
# 
# The results showed that computer and information research scientists and information security analysts had the highest projected job growth. Database architects and software developers also offered high salaries and positive job growth.
# 
# Most of the IT careers studied required a bachelor's degree. However, a higher salary did not always mean higher job growth.
# 
# Random Forest performed slightly better than Linear Regression, but both models had limited accuracy.
# 
# Overall, this project helped me understand the IT job market and how data can be used to make better career decisions. In the future, I would collect more data to improve my analysis and machine learning models.

# In[72]:


# ⚠️ Make sure you run this cell at the end of your notebook before every submission!
get_ipython().system('jupyter nbconvert --to python source.ipynb')

