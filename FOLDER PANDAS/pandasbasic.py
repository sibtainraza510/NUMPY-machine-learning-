import pandas as pd;
# data = {"Name" : ["john","peter","lisa"], "age" : [25,28,31],"salary" : [30000,45000,25000]};
# df = pd.DataFrame(data);
# print(df);

# data = pd.read_csv("C:/Users/MD.MUNNA/OneDrive/Desktop/python data analytics/FOLDER PANDAS/employees.csv")
# print(data);


## calling excel file;
# data = pd.read_excel("C:/Users/MD.MUNNA/OneDrive/Desktop/python data analytics/FOLDER PANDAS/Book5+6.xlsx");
# print(data);
# print(data.head(10));
# print(data.tail(10));
# print(data.info());
# print(data.describe());
# print(data.isnull().sum());


#### duplicates checking
# print(data.duplicated());
# print(data["EEID"].duplicated().sum());
# print(data.drop_duplicates("EEID"));


########work with missing data;
# print(data.dropna());
# print(data.replace(np.nan,30000));

# data["salary"] = data["salary"].replace(np.nan, 30000);
# print(data);

# print(data["salary"].mean());
# print(data.fillna(method = "bfill"));
# print(data.fillna(method = "ffill"));