
import matplotlib.pyplot as plt
from scipy import stats

x=list(map(float,input('x values: ').split()))
y=list(map(float,input('y values: ').split()))

slope, intercept, r, p, std_err = stats.linregress(x, y)

def func(x):
    return slope * x + intercept

mymodel=list(map(func,x))
plt.scatter(x,y)
plt.plot(x,mymodel,color='red')
plt.show()







