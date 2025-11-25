# ============================================================
# PROBLEM SOLUTION IMPLEMENTATION:
# DATA VISUALIZATION USING MATPLOTLIB AND SEABORN
# ============================================================
# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Step 2: Create / Import Dataset
np.random.seed(42)
data = pd.DataFrame({
'ID': range(1, 101),
'Category': np.random.choice(['A', 'B', 'C', 'D'], 100),
'Department': np.random.choice(['IT', 'HR', 'Finance', 'Marketing'], 100),
'Value1': np.random.randn(100) * 10 + 50,
'Value2': np.random.randn(100) * 5 + 25,
'Score': np.random.randint(60, 100, 100),
'Date': pd.date_range(start='2024-01-01', periods=100, freq='D')
})
# Display sample data
display(data.head())
# Step 3: Matplotlib Visualizations
plt.figure(figsize=(8,5))
plt.plot(data['Date'], data['Value1'], color='blue', label='Value1')
plt.title('Daily Trend of Value1')
plt.xlabel('Date')
plt.ylabel('Value1')
plt.legend()
plt.grid(True)
plt.show()
plt.figure(figsize=(8,5))
plt.hist(data['Score'], bins=10, color='skyblue', edgecolor='black')
plt.title('Distribution of Employee Scores')
plt.xlabel('Score')
plt.ylabel('Frequency')
plt.show()


# Step 4: Seaborn Visualizations
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8,5))
sns.boxplot(x='Department', y='Score', data=data, palette='Set2')
plt.title('Employee Score Distribution by Department')
plt.show()
plt.figure(figsize=(8,5))
sns.scatterplot(x='Value1', y='Value2', hue='Department', data=data, s=80, palette='Set1')
plt.title('Relationship between Value1 and Value2')
plt.show()
plt.figure(figsize=(6,4))
sns.heatmap(data[['Value1', 'Value2', 'Score']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()
# Step 5: Summary
print("Data visualization completed successfully.")
print("Insights can now be derived from the charts above.")