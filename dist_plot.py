import seaborn as sns,numpy as np 
sns.set_theme(); np.random.seed(0)
x=np.random.randn(100)
ax=sns.distplot(x)
x,y=np.random.RandomState(8).multivariate_normal([0,0],[(1,0),(0,1)],1000)
df=sns.DataFrame({"x":x,"y":y})
print(df)