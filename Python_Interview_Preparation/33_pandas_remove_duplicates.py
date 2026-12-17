# Q33. Remove duplicate rows from a Pandas DataFrame.
# Requirement: pip install pandas
import pandas as pd

if __name__ == "__main__":
    dataframe = pd.DataFrame({"Name": ["A", "B", "A"], "Marks": [80, 90, 80]})
    print(dataframe.drop_duplicates().to_string(index=False))

# Output:
# Name  Marks
#    A     80
#    B     90
