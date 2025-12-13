##column transformation;

import pandas as pd;


# df = pd.read_excel("Book5+6.xlsx");
# df.loc[(df["Bonus %"] == 0), "getbonus"] = "no bonus";
# df.loc[(df["Bonus %"] > 0), "getbonus"] = " bonus";
# print(df.head(10));


# data = pd.read_excel("practice_1.xlsx");
# data["full name "] = data["first name"].str.capitalize() +" "+ data["last name"].str.capitalize();
# print(data);

##colum transformation part 2
# data = pd.read_excel("practice_1.xlsx");
# data["bonus"] = (data["salary"]/100)*20;
# print(data);

# data = {"months" : ["january","february","march","april"]};
# a = pd.DataFrame(data);
# print(a);

# def extract(value):
# 	return value[0:3]

# a["short_months"] = a["months"].map(extract);
# print(a);


#### group by;
# data = pd.read_excel("ESD.xlsx");
# print(data.head(10));
# gp = data.groupby("department").agg({"gender" : "count"})
# print(gp);
# gp = data.groupby(["department"]).agg({"eeid" : "count"});
# print(gp);

# gp1 = data.groupby("country").agg({"age" : "mean"});
# print(gp1);

# gp1 = data.groupby(["country", "gender"]).agg({"annual salary" : "max"});
# print(gp1);


########merge , concatenate, all;
# data1 = {"emp id" : ["E01","E02","E03","E04","E05","E06"],
# 		 "names" : ["ram","shyam","rahul","vishal","ravi","john"],
# 		 "age" : [34,56,23,44,32,36]
# 		 };
# data2 = {"emp id" : ["E01","E02","E03","E04","E05","E06"],
# 		 "salary" : [45000,56000,34000,30000,30000,50000,62000]
# 		 };

# df1 = pd.DataFrame(data1);
# df2 = pd.DataFrame(data2);
# print(df1);
# print();
# print(df2);

# print(pd.merge(df1,df2,on="Emp Id"));
# print(pd.merge(left = df1,right = df2, on = "emp id" , how = "left"));


# data1 = {"emp id" : ["E01","E02","E03","E04","E05","E06"],
# 		 "names" : ["ram","shyam","rahul","vishal","ravi","john"],
# 		 "age" : [34,56,23,44,32,36]
# 		 };
# data2 = {"emp id" : ["E07","E08","E09","E10","E11","E12"],
# 		"names" : ["ram1","shyam1","rahul1","vishal1","ravi1","john1"],
# 		 "salary" : [45000,56000,34000,30000,30000,50000,62000]
# 		 };

# df1 = pd.DataFrame(data1);
# df2 = pd.DataFrame(data2);


