import pandas as pd

mydata =  {"cars":["BMW", "Audi", "Highlander"],
           "prize":[75000, 72000, 55000]}

mydf = pd.DataFrame(mydata)
print(mydf.head(3))