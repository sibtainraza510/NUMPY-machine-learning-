print("hello world");
import numpy as np;
import matplotlib.pyplot as plt;

x = np.linspace(0,10,100);
y = np.sin(x);
plt.plot(x,y,label='sine wave');
plt.xlabel('x');
plt.ylabel('sin(x)');
plt.title('sine wave example');
plt.legend();
plt.show();