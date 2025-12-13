import seaborn as sns 
import matplotlib.pyplot as plt;
flights = sns.load_dataset('flights')
# # print(flights);
# tips = sns.load_dataset("tips")
# print(tips);
# tipscorr  = tips[['total_bill','tip','size']]
# # print(tipscorr);
# tipscorr.corr()
# sns.heatmap(tipscorr.corr(),annot= True)
# sns.clustermap(tipscorr.corr());



pvtflight = flights.pivot_table(values = 'passengers',index = 'month',columns = 'year');
# print(pvtflight);
sns.heatmap(pvtflight)

plt.show();    





