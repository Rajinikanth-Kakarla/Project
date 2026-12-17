# Q34. Filter DataFrame rows where Marks is greater than 50.
# Requirement: pip install pandas
import pandas as pd

if __name__ == "__main__":
    dataframe = pd.DataFrame({"Name": ["A", "B", "C"], "Marks": [80, 45, 90]})
    print(dataframe[dataframe["Marks"] > 50].to_string(index=False))

# Output:
# Name  Marks
#    A     80
#    C     90
