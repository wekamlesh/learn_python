import pandas as pd

data = pd.DataFrame({"category": ["bus", "food", "bus"], "amount": [2, 3, 2]})
print(data["amount"].sum())
