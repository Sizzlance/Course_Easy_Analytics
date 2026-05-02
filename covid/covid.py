import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

country_vac = pd.read_csv('country_vaccinations.csv')
covid_data = pd.read_csv('covid_data.csv')

covid_data = covid_data.groupby(
    ['date', 'country'],
    as_index=False
)[['confirmed', 'deaths', 'recovered']].sum()

covid_data['date'] = pd.to_datetime(covid_data['date'])
country_vac['date'] = pd.to_datetime(country_vac['date'])

covid_data['active'] = covid_data['confirmed'] - covid_data['deaths'] - covid_data['recovered']

covid_data = covid_data.sort_values(by=['country', 'date'])
covid_data['daily_confirmed'] = covid_data.groupby('country')['confirmed'].diff()
covid_data['daily_deaths'] = covid_data.groupby('country')['deaths'].diff()
covid_data['daily_recovered'] = covid_data.groupby('country')['recovered'].diff()

print(covid_data.sort_values(by='date'))  # Самая первая дата в таблице covid_data

print(country_vac.sort_values(by='date').tail()['date'])  # Дата, после которой записей больше нет

kaz_data = covid_data[covid_data['country'] == 'Kazakhstan']
kaz_fat = kaz_data['deaths'] / kaz_data['confirmed'] * 100
max_fat = kaz_fat.max()
print(max_fat)  # Максимальная летальность в Казахстане

bel_data = covid_data[covid_data['country'] == 'Belarus']
bel_rec = bel_data['recovered'] / bel_data['confirmed'] * 100
print(bel_rec.mean())  # Средний процент выздоровевших в Беларуси

covid_df = covid_data.merge(
    country_vac,
    on=['date', 'country'],
    how='left'
)
print(covid_df)  # Объединение таблиц

grouped_cases = covid_df.groupby('date')['daily_confirmed'].sum()
grouped_cases.plot(
    kind='line',
    figsize=(15, 5),
    title='Ежедневная заболеваемость во времени',
    grid=True,
    lw=2
)
plt.show()  # График заболеваемости за все время

grouped_cases.plot(
    kind='hist',
    figsize=(12, 6),
    title='Распределение ежедневной заболеваемости',
    grid=True,
    color='red',
    bins=25
)
plt.show()  # Распределение ежедневной заболеваемости во всем мире

grouped_country = covid_df.groupby(['country'])['confirmed'].last()
grouped_country = grouped_country.nlargest(10)
grouped_country.plot(
    kind='bar',
    grid=True,
    figsize=(12, 4),
    colormap='viridis'
)
plt.show()  # Топ 10 стран по заболеваемости

top_5_lower_vac = covid_df.groupby(['country'])['total_vaccinations'].last().nsmallest(5).plot(kind='bar')
plt.show()  # Топ 5 стран с наименьшим числом вакцинаций

mex_data = covid_df[covid_df['country'] == 'Mexico']
fig = plt.figure(figsize=(8, 4))
axes = fig.add_axes([0.1, 0.1, 0.8, 0.8])
axes.scatter(
    x=mex_data['people_fully_vaccinated'],
    y=mex_data['daily_confirmed'],
    s=100,
    marker='.',
    c='green'
)
plt.show()  # Зависимость числа ежедневно обнаруживаемых случаев заражения от общего количества привитых вторым компонентом в Мексике

vaccine_combinations = covid_df['vaccines'].value_counts()[:10]
fig = plt.figure(figsize=(5, 5))
axes = fig.add_axes([0, 0, 1, 1])
axes.pie(
    vaccine_combinations,
    labels=vaccine_combinations.index,
    autopct='%.2f%%',
    explode=[0.15, 0, 0, 0, 0, 0, 0, 0, 0, 0]
)
plt.show()  # Топ 10 вакцинаций по распространенности

usa_data = covid_df[covid_df['country'] == 'United States']
usa_grouped = usa_data.groupby(['date'])[['confirmed', 'active', 'deaths', 'recovered']].sum()

fig = plt.figure(figsize=(10, 4))
axes = fig.add_axes([0, 0, 1, 1])
axes.plot(usa_grouped['confirmed'], label='Общее число зафиксированных случаев', lw=3)
axes.plot(usa_grouped['deaths'], label='Общее число смертей', lw=3)
axes.plot(usa_grouped['recovered'], label='Общее число выздоровевших пациентов', lw=3)
axes.plot(usa_grouped['active'], label='Общее число активных случаев', lw=3, linestyle='dashed')

axes.set_title('Статистика Covid-19 в США', fontsize=16)
axes.set_xlabel('Даты')
axes.set_ylabel('Число случаев')
axes.set_yticks(range(0, 100000, 10000))
axes.xaxis.set_tick_params(rotation=30)
axes.grid()
axes.legend()
plt.show()  # Статистика по США

russia_data = covid_df[covid_df['country'] == 'Russia']
fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(15, 4))

# Столбчатая диаграмма
axes[0].bar(
    x=russia_data['date'],
    height=russia_data['daily_vaccinations'],
    label='Число вакцинированных',
)
axes[0].set_title('Ежедневная вакцинация в России')
axes[0].xaxis.set_tick_params(rotation=45)

# линейный график
axes[1].plot(
    russia_data["date"],
    russia_data["daily_confirmed"],
    label="Число заболевших",
    color="tomato",
    lw=2,
)
axes[1].set_title("Ежедневная заболеваемость в России")
axes[1].xaxis.set_tick_params(rotation=45)

# гистограмма
axes[2].hist(
    x=russia_data["daily_confirmed"], label=["Число заболевших"], color="lime", bins=20
)
axes[2].set_title("Гистограмма заболеваемости в России")
axes[2].xaxis.set_tick_params(rotation=30)
plt.show()

countries = ['Russia', 'Australia', 'Germany', 'Canada', 'United Kingdom']
croped_covid_df = covid_df[covid_df['country'].isin(countries)]

populations = pd.DataFrame([
    ['Canada', 40275801],
    ['Germany', 83962276],
    ['Russia', 146000300],
    ['Australia', 27785015],
    ['United Kingdom', 67736802]
],
    columns=['country', 'population']
)
croped_covid_df = croped_covid_df.merge(populations, on=['country'])
croped_covid_df['daily_confirmed_per_hundred'] = croped_covid_df['daily_confirmed'] / croped_covid_df[
    'population'] * 100
croped_covid_df.head()

fig, axes = plt.subplots(nrows=2, ncols=1, figsize=(10, 8))
sns.histplot(
    data=croped_covid_df,
    x='daily_confirmed_per_hundred',
    bins=25,
    kde=True,
    ax=axes[0]
)

axes[0].set_title('Гистограмма ежедневной заболеваемости на 100 человек', fontsize=16)
sns.histplot(
    data=croped_covid_df,
    x='daily_confirmed_per_hundred',
    y='country',
    bins=25,
    color='red',
    ax=axes[1]
)
plt.show()

jointplot = sns.jointplot(
    data=croped_covid_df,
    x='people_fully_vaccinated_per_hundred',
    y='daily_confirmed_per_hundred',
    hue='country',
    xlim=(0, 40),
    ylim=(0, 0.1),
    height=8,
)
plt.show()
