# Q32. Fill missing numeric values with the column mean using Pandas.
# Requirement: pip install pandas
import pandas as pd

if __name__ == "__main__":
    dataframe = pd.DataFrame({"Name": ["A", "B", "C"], "Marks": [80, None, 90]})
    dataframe["Marks"] = dataframe["Marks"].fillna(dataframe["Marks"].mean())
    print(dataframe.to_string(index=False))

# Output:
# Name  Marks
#    A   80.0
#    B   85.0
#    C   90.0
