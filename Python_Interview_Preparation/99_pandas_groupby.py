# Q99. Group a DataFrame by department and calculate average salary.
# Q99. Requirement: pip install pandas

# Requirement: pip install pandas
import pandas as pd


if __name__ == "__main__":
    data = {
        "Department": ["IT", "HR", "IT", "HR"],
        "Salary": [50000, 40000, 60000, 45000],
    }
    dataframe = pd.DataFrame(data)
    result = dataframe.groupby("Department")["Salary"].mean()
    print(result.to_string())


# Output:
# Department
# HR    42500.0
# IT    55000.0
