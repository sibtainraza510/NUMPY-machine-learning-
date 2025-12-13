import seaborn as sns;
import matplotlib.pyplot as plt;

# tips = sns.load_dataset('tips')
# print(tips.head())

df = sns.load_dataset('tips')
df
df['size'].unique()

# plt.subplot(1,2,1)
# sns.histplot(df['total_bill'],bins = 20,kde = True)
# plt.subplot(1,2,2)
# sns.histplot(df['tip'],bins = 20,kde = True)
# plt.show();



# sns.jointplot(x = 'total_bill', y = 'tip', data = df,kind = 'scatter')
# sns.jointplot(x = 'total_bill', y = 'tip', data = df,kind = 'reg')
# sns.pairplot(df,hue='size',palette='rainbow')
sns.rugplot(df['tip'])
plt.show();



