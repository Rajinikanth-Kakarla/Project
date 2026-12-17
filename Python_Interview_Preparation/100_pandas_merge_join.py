# Q100. Merge two Pandas DataFrames using a common key.
# Q100. Requirement: pip install pandas

# Requirement: pip install pandas
import pandas as pd


if __name__ == "__main__":
    employees = pd.DataFrame({
        "EmployeeID": [1, 2, 3],
        "Name": ["Asha", "Ravi", "Neha"],
    })
    departments = pd.DataFrame({
        "EmployeeID": [1, 2, 3],
        "Department": ["IT", "HR", "Finance"],
    })

    result = pd.merge(employees, departments, on="EmployeeID")
    print(result.to_string(index=False))


# Output:
#  EmployeeID Name Department
#           1 Asha         IT
#           2 Ravi         HR
#           3 Neha    Finance
