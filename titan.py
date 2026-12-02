import pandas as pd
data = pd.read_csv('titanic2.csv')

age = data.loc[(data['Age'] >= 20) & (data['Age'] <= 40), ['Name', 'Fare']]
print(age)

fare = data.loc[data['Fare'] > 100, ['Survived', 'Name', 'Pclass']]
print(fare)

survives = data.loc[(data['Survived'] == 1) & (data['Pclass'] == 3), 'Name']
print(survives)

#practice 2
data.loc[0:4, 'Name'] = 'Test passenger'
print(data.loc[0:4, ['Name']])

#changing fare of 10 to 15 rows to 999
data.loc[10:15, 'Fare'] = 999
print(data.loc[10:15, ['Name', 'Fare']])

