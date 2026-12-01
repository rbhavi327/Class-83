import seaborn as sns
import matplotlib.pyplot as plt
#Part 1
df = sns.load_dataset('tips')
df = df.dropna()
print("First 5 rows of dataset:")
print(df.head())
print("\n Info on dataset")
print(df.info())

sns.barplot(x='day',y='total_bill',hue='sex',data=df)
plt.title("Barplot of total bill")
plt.xlabel('Day')
plt.ylabel('Total Bill')
plt.show()

sns.countplot(x='day',hue='sex',data=df)
plt.title("Count plot of days")
plt.xlabel("Day")
plt.ylabel("count")
plt.show()

#Part 2
sns.boxplot(data=df,x='day',y='total_bill')
plt.title("Boxplot")
plt.xlabel("day")
plt.ylabel('total bill')
plt.show()

sns.stripplot(data=df,x='day',y='total_bill',jitter=True)
plt.title("Stripplot")
plt.xlabel('day')
plt.ylabel('total bill')
plt.show()

sns.swarmplot(data=df,x='day',y='total_bill')
plt.title("Swarmplot")
plt.xlabel("day")
plt.ylabel('total bill')
plt.show()

#Part 3
sns.jointplot(data=df,x='total_bill',y='tip')
plt.suptitle("Jointplot",y=1.02)
plt.show()


sns.jointplot(data=df,x='total_bill',y='tip',kind='kde')
plt.suptitle("KDE Jointplot",y=1.02)
plt.show()

#Part 4
sns.pairplot(data=df[['total_bill','tip','size']])
plt.suptitle("Pairplot",y=1.02)
plt.show()

#Part 5
sns.pointplot(data=df,x='day',y='total_bill',hue='sex')
plt.title("Point plot")
plt.xlabel('Day')
plt.ylabel('Total bill')
plt.show()

sns.lmplot(data=df,x='total_bill',y='tip')
plt.title('lmplot')
plt.show()