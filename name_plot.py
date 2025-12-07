import seaborn as sns 
import matplotlib.pyplot as plt
data=sns.load_dataset("tips")
data.head(5)
sns.set(font_scale=1.5,style="white")
sns.lmplot(x="total_bill",y="tip",data=data)
plt.show()