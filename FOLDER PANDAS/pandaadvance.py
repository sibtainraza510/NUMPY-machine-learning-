
###### daatframes;;

# import pandas as pd;
# dict = {"fruits" : ["mango", "apples","banana","papaya"],
# 		"price" : [100,150,50,35],
# 		"quantity" : [15,10,10,3]
# 		};



# df1 = pd.DataFrame(dict);
# print(df1);

# df2 = df1.copy();
# df2.loc[0,"quantity"] = 0;
# print(df2);

# print(df1.compare(df2));
# print(df1.compare(df2,keep_shape=True));




##########pivoting dataframes;;

# import pandas as pd

# data = {
#     "keys" : ["k1","k2","k1","k2"],
#     "names" : ["john","ben","david","peter"],
#     "houses": ["red","blue","green","red"]
# }

# df = pd.DataFrame(data)

# print(df)
# print(df.pivot(index="keys", columns="names", values="houses"))

############melting ;;

import pandas as pd

data = {
    "keys" : ["k1","k2","k1","k2"],
    "names" : ["john","ben","david","peter"],
    "houses": ["red","blue","green","red"]
}

df = pd.DataFrame(data)
print(df)

melted = pd.melt(
    df,
    id_vars=["names"],
    value_vars=["houses"],
    var_name="attribute",
    value_name="value"
)

print(melted)

