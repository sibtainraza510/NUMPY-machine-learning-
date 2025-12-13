import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

x = np.linspace(0,5,11)
x
y = x **3 
y


plt.plot(x,y)
plt.title("Hello")
plt.xlabel("Chacha")
plt.ylabel("Chachi")
# plt.show()
###array([  0.   ,   0.125,   1.   ,   3.375,   8.   ,  15.625,  27.   ,42.875,  64.   ,  91.125, 125.   ])

# plt.subplot(2,2,1)
# plt.plot(x,y)
# plt.subplot(2,2,4)
# plt.plot(x,y)
# plt.subplot(2,2,3)
# plt.plot(y,x)
# plt.subplot(2,2,2)
# plt.plot(x**2,x**2)
# plt.show()


##object oriented way;;
# fig = plt.figure(figsize=(20,8),dpi = 100)
# axis1 = fig.add_axes([0.1,0.1,.4,.8])
# axis1.plot(x,y)
# axis2 = fig.add_axes([0.3,0.4,.3,.3])
# axis2.plot(x,y)
# plt.show();


# fig = plt.figure(figsize=(20,8),dpi = 100)
# axis1 = fig.add_axes([0.1,0.1,.4,.8])
# axis1.plot(x,y)
# axis2 = fig.add_axes([0.3,0.4,.3,.3])
# axis2.plot(x,y)
# plt.show();

# plt.scatter(x,y)
# plt.show();


## types of plots
# from random import sample
# data = sample(range(1,1000),100)
# plt.hist(data)
# plt.show();