import pandas as pd
import matplotlib.pyplot as plt
files = [
    "api_data_aadhar_enrolment_0_500000.csv",
    "api_data_aadhar_enrolment_500000_1000000.csv",
    "api_data_aadhar_enrolment_1000000_1006029.csv"
]
df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print("Total Records:", len(df))
print("Unique Raw States:", df['state'].nunique())
df['state'] = (
    df['state']
    .astype(str)
    .str.lower()
    .str.strip()
    .str.replace('&', 'and')
    .str.replace(r'\s+', ' ', regex=True)
)
state_corrections = {
    'orissa': 'odisha',
    'pondicherry': 'puducherry',
    'uttaranchal': 'uttarakhand',
    'west bangal': 'west bengal',
    'daman and diu': 'dadra and nagar haveli and daman and diu',
    'dadra and nagar haveli': 'dadra and nagar haveli and daman and diu'
}
df['state'] = df['state'].replace(state_corrections)
print("Cleaned Unique States:", df['state'].nunique())
df['total_enrolment'] = (
    df['age_0_5'] +
    df['age_5_17'] +
    df['age_18_greater']
)
state_summary = df.groupby('state')['total_enrolment'].sum()
top10 = state_summary.sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
top10.plot(kind='bar')
plt.title("Top 10 States by Aadhaar Enrolment")
plt.xlabel("State")
plt.ylabel("Total Enrolments")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
bottom10 = state_summary.sort_values().head(10)
plt.figure(figsize=(10,5))
bottom10.plot(kind='bar')
plt.title("Bottom 10 States by Aadhaar Enrolment")
plt.xlabel("State")
plt.ylabel("Total Enrolments")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
age_totals = [
    df['age_0_5'].sum(),
    df['age_5_17'].sum(),
    df['age_18_greater'].sum()
]
labels = ['0–5 Years', '5–17 Years', '18+ Years']
plt.figure()
plt.pie(age_totals, labels=labels, autopct='%1.1f%%')
plt.title("Age Group-wise Aadhaar Enrolment Distribution")
plt.show()
