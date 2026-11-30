import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, marks, attendance = input().split()
    records.append([name, int(marks), float(attendance)])

df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if len(eligible) == 0:
    print("No eligible students")
else:
    print(eligible.to_string(index=False))

print("Total eligible students:", len(eligible))
