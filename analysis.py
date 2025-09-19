import pandas as pd

# Load the dataset
df = pd.read_csv("metadata.csv")

# Inspect the data
print(df.shape)
print(df.info())
print(df.head())
print(df.isnull().sum())
print(df.describe())

#clean and prepare the data
# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))
print(df)

#Visualize data
import matplotlib.pyplot as plt
import seaborn as sns

# Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year"); plt.ylabel("Count")
plt.show()

# Top journals
top_journals = df['journal'].value_counts().head(5)
sns.barplot(x=top_journals.values, y=top_journals.index)
plt.title("Top Journals")
plt.show()
