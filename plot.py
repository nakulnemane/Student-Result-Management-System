import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data={
    'Name':['nakul','lokesh','laksh'],
    'Marks':[90,60,70]
}
df=pd.DataFrame(data)
print(df.head())
#***plt.plot(df['Name'],df['Marks'])
#plt.xlabel('Name')
#plt.ylabel('Marks')
#plt.show()
cat=df['Name'] 
val=df['Marks']
plt.bar(cat,val)
plt.xlabel('cat')
plt.ylabel('val')
plt.show()