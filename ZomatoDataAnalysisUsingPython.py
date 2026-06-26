import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#Creating Dataframe
dataframe = pd.read_csv(r"D:\C Drive Backup\Desktop\Prod NITT\Data Analytics Portofolio Projects\Zomato data Analysis\Zomato-data-.csv")
print(dataframe.head())
#Data Cleaning and preparation
def handleRate(value):
    value=str(value).split('/')
    value=value[0];
    return float(value)

dataframe['rate']=dataframe['rate'].apply(handleRate)
print(dataframe.head())
#getting summary
dataframe.info()
#checking null values
print(dataframe.isnull().sum())
#exploring restaurant types
sns.countplot(x=dataframe['listed_in(type)'])
plt.xlabel("Type of restaurant")
#votes by restaurant
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})
plt.plot(result, c='green', marker='o')
plt.xlabel('Type of restaurant')
plt.ylabel('Votes')
#restaurent with highest no of votes
max_votes = dataframe['votes'].max()
restaurant_with_max_votes = dataframe.loc[dataframe['votes'] == max_votes, 'name']
print('Restaurant(s) with the maximum votes:')
print(restaurant_with_max_votes)
#online order availability
plt.show()
sns.countplot(x=dataframe['online_order'])
plt.show()
#analyze ratings
plt.hist(dataframe['rate'],bins=5)
plt.title('Ratings Distribution')
plt.show()
#Compare ratings between restaurants that accept online orders and those that don't.
plt.figure(figsize = (6,6))
sns.boxplot(x = 'online_order', y = 'rate', data = dataframe)
plt.show()
#Order Mode Preferences by Restaurant Type
pivot_table = dataframe.pivot_table(index='listed_in(type)', columns='online_order', aggfunc='size', fill_value=0)
sns.heatmap(pivot_table, annot=True, cmap='YlGnBu', fmt='d')
plt.title('Heatmap')
plt.xlabel('Online Order')
plt.ylabel('Listed In (Type)')
plt.show()
