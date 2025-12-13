import pandas as pd

data = {
    "Name": ["ayushi", "rohit", "pranjali"],
    "gender": ["F", "M", "F"],
    "salary": [20000, 25000, 27000]
}

df = pd.DataFrame(data)

# Write to CSV
df.to_csv("employees.csv", index=False)

print("CSV file created!")
