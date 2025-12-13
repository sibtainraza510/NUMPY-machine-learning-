import matplotlib.pyplot as plt 
import seaborn as sns ;
df = sns.load_dataset("tips")
print(df);
sns.countplot(x = df['sex'],hue = df['smoker'])
sns.barplot(x = df['sex'],y = df['total_bill'])
# plt.show();


import numpy as np 
sns.barplot(x = df['sex'],y = df['tip'],estimator=np.sum);
sns.boxplot(x= 'tip',y = 'day',data = df,palette = 'rainbow')
sns.violinplot(x = 'day',y = 'total_bill',data = df)
sns.stripplot(x = 'day',y = 'total_bill',data = df)
sns.swarmplot(x = 'day',y = 'total_bill',data = df)

sns.violinplot(x= 'tip',y = 'day',data = df)
sns.swarmplot(x= 'tip',y = 'day',data = df)
plt.show();