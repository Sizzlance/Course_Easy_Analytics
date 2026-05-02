import pandas as pd

countries = pd.Series(
    data = ['Англия', 'Канада', 'США', 'Россия', 'Украина', 'Беларусь', 'Казахстан'],
    index = ['UK', 'CA', 'US', 'RU', 'UA', 'BY', 'KZ'],
    name = 'countries'
)
print(countries)

print(countries.loc[['US', 'RU', 'UK']])

print(countries.iloc[1:4])

countries_df = pd.DataFrame({
    'country': ['Англия', 'Канада', 'США', 'Россия', 'Беларусь', 'Казахстан'],
    'population': [56.29, 38.05, 322.28, 146.24,  9.5, 17.04],
    'area': [133396, 9984670, 9826630, 17125191, 207600, 2724902]
})

print(countries_df)

countries_df.index = ['UK', 'CA', 'US', 'RU', 'BY', 'KZ']

print(countries_df) # Сами задали индексы

# Среднее по каждому столбцу (axis=0)
average_col = countries_df.mean(axis=0, numeric_only=True)
print(average_col)

# Среднее по каждой строке (axis=1)
average_str = countries_df.mean(axis=1, numeric_only=True)
print(average_str)

# Доступ к столбцам
print(countries_df.population)
print(countries_df['population'])

# Доступ к ячейкам и срезам loc и iloc:

# Получить площадь Великобритании
print(countries_df.loc['UK', 'area'])
print('=========================================')

# Получить население и площадь России
print(countries_df.loc['RU', ['population', 'area']])
print('=========================================')

# Выбрать данные для нескольких стран
print(countries_df.loc[['BY', 'KZ'], ['population', 'area']])
print('=========================================')

# Тот же результат через числовые индексы
print(countries_df.iloc[4:6, 1:3])
print('=========================================')

# Сохраняем DataFrame в CSV-файл
countries_df.to_csv('countries.csv', index=False, sep=';')





