import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/Users/uyathandwatelepe/Downloads/Python Projects/Project 1/grades.csv")

print(df['Math'].max())
print(df['Math'].min())

df['Average'] = df[['Math', 'Science', 'English', 'History']].mean(axis=1)

print(df)

df['Result'] = df['Average'].apply(lambda x: 'Pass' if x >= 60 else 'Fail')

print(df)

plt.figure(figsize=(10, 6))
plt.bar(df['Name'], df['Average'], color=['green' if r == 'Pass' else 'red' for r in df['Result']])
plt.axhline(y=60, color='black', linestyle='--', label='Pass Mark')
plt.title('Student Grade Analysis')
plt.xlabel('Students')
plt.ylabel('Average Grade')
plt.legend()
plt.show()