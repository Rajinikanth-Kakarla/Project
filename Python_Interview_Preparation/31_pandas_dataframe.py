# Q31. Create and display a Pandas DataFrame.
# Requirement: pip install pandas
import pandas as pd

if __name__ == "__main__":
    data = {"Name": ["A", "B", "C"], "Age": [20, 21, 22], "Marks": [80, 90, 85]}
    dataframe = pd.DataFrame(data)
    print(dataframe.to_string(index=False))

# Output:
# Name  Age  Marks
#    A   20     80
#    B   21     90
#    C   22     85
