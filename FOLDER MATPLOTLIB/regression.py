import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
sns.lmplot(x = 'total_bill',y = 'tip',data = tips);
plt.show();   

sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex')
plt.show();   

sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex',palette='coolwarm')
plt.show();  
sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex',palette='coolwarm',markers=['o','v'],
           scatter_kws={'s':50})
plt.show();  

# import seaborn as sns
# import matplotlib.pyplot as plt

# # Load the dataset
# tips = sns.load_dataset("tips")

# # Check the first few rows to make sure data is loaded
# print(tips.head())

# # First plot
# sns.lmplot(x='total_bill', y='tip', data=tips)
# plt.show()

# # Second plot with 'hue'
# sns.lmplot(x='total_bill', y='tip', data=tips, hue='sex')
# plt.show()

# # Third plot with color palette
# sns.lmplot(x='total_bill', y='tip', data=tips, hue='sex', palette='coolwarm')
# plt.show()

# # Fourth plot with custom markers
# sns.lmplot(x='total_bill', y='tip', data=tips, hue='sex', palette='coolwarm', markers=['o', 'v'],
#            scatter_kws={'s': 50})
# plt.show()
