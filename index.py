python
import pandas as pd
import plotly.express as px

# Load the Freelancer Business Activities Dataset
file_path = "DL06-Freelance-Activities-ADRA-OD-010-AFR.xlsx"
data = pd.read_excel(file_path)

# Rename columns for easier access
data.columns = ['Activity_ID', 'Activity_Name_EN', 'Activity_Name_AR']

# Display the first 5 rows of the dataset
print(data.head())

# Create a bar chart to show the count of activities in each category
data['Category'] = data['Activity_Name_EN'].apply(lambda x: x.split()[0])  # Example categorization by the first word
category_count = data['Category'].value_counts()

fig = px.bar(x=category_count.index, y=category_count.values, title="Freelancer Activities by Category",
             labels={'x': 'Category', 'y': 'Count'})
fig.show()

# Search functionality for specific services
def search_activity(keyword):
    results = data[data['Activity_Name_EN'].str.contains(keyword, case=False, na=False)]
    return results

# Example: Search for all activities related to 'Consultancy'
search_results = search_activity('Consultancy')
print(search_results)
