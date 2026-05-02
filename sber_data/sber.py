import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

''' Метод Тьюки
Суть метода:
1.Рассчитать 1-й и 3-й квартиль ((или 25-й и 75-й) персентиль) ряда данных, в котором нужно найти выбросы.
2.Вычесть первый квартиль из третьего — получится мера распределения данных,
называемая межквартильным размахом (МР или IQR). МР устойчив к экстремальным значениям распределения (то есть робастный),
в отличие от стандартной ошибки, которая более чувствительна к выбросам.
3.Рассчитать нижнюю и верхнюю границы Тьюки.
4.Найти наблюдения, которые выходят за пределы границ '''


def outliers_iqr(data, feature):
    x = data[feature]
    quartile_1, quartile_3 = x.quantile(0.25), x.quantile(0.75),
    iqr = quartile_3 - quartile_1
    lower_bound = quartile_1 - (iqr * 1.5)
    upper_bound = quartile_3 + (iqr * 1.5)
    outliers = data[(x < lower_bound) | (x > upper_bound)]
    cleaned = data[(x >= lower_bound) & (x <= upper_bound)]
    return outliers, cleaned


'''Описание алгоритма метода z-отклонений:
1.Вычислить математическое ожидание μ (среднее) и стандартное отклонение σ признака x;
2.Вычислить нижнюю и верхнюю границу интервала:
3.Найти наблюдения, которые выходят за пределы границ
'''


def outliers_z_score(data, feature, log_scale=False):
    if log_scale:
        x = np.log(data[feature] + 1)
    else:
        x = data[feature]
    mu = x.mean()
    sigma = x.std()
    lower_bound = mu - 3 * sigma
    upper_bound = mu + 3 * sigma
    outliers = data[(x < lower_bound) | (x > upper_bound)]
    cleaned = data[(x >= lower_bound) & (x <= upper_bound)]
    return outliers, cleaned


sber_data = pd.read_csv('sber_data.csv')

cols_null_percent = sber_data.isnull().mean() * 100
cols_with_null = cols_null_percent[cols_null_percent > 0].sort_values(ascending=False)
print(cols_with_null)  # Процентное соотношение пропусков в столбцах

cols_with_null.plot(
    kind='bar',
    figsize=(10, 4),
    title='Распределение пропусков в данных'
)
plt.show()  # Визуализация пропусков

drop_data = sber_data.copy()
thresh = drop_data.shape[0] * 0.7
drop_data = drop_data.dropna(thresh=thresh, axis=1)
drop_data = drop_data.dropna(how='any', axis=0)
drop_data.isnull().mean()
print(drop_data.shape)

cols = cols_with_null.index
sber_data[cols].hist(figsize=(20, 8), color='lightpink')
plt.show()

fill_data = sber_data.copy()
values = {
    'life_sq': fill_data['full_sq'],
    'metro_min_walk': fill_data['metro_min_walk'].median(),
    'metro_km_walk': fill_data['metro_km_walk'].median(),
    'railroad_station_walk_km': fill_data['railroad_station_walk_km'].median(),
    'railroad_station_walk_min': fill_data['railroad_station_walk_min'].median(),
    'hospital_beds_raion': fill_data['hospital_beds_raion'].mode()[0],
    'preschool_quota': fill_data['preschool_quota'].mode()[0],
    'school_quota': fill_data['school_quota'].mode()[0],
    'floor': fill_data['floor'].mode()[0]
}
fill_data = fill_data.fillna(values)
fill_data.isnull().mean()
cols = cols_with_null.index
fill_data[cols].hist(figsize=(20, 8), color='lightpink');
plt.show()

print(sber_data['life_sq'].describe())  # Статистика по жил.площади
print(sber_data[sber_data['life_sq'] == 0].shape[0])  # Число квартир с нулевой жил.площадью

top5_life_sq = sber_data['life_sq'].nlargest(5)
print(top5_life_sq)
print(sber_data[sber_data['life_sq'] > 1000])
fake = sber_data[sber_data['life_sq'] > sber_data['full_sq']]
print(fake.shape[0])
cleaned = sber_data.drop(fake.index, axis=0)
print(f'Результирующее число записей: {cleaned.shape[0]}')

fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(15, 4))
histplot = sns.histplot(data=sber_data, x='full_sq', ax=axes[0])
histplot.set_title('Full Square Distribution')
boxplot = sns.boxplot(data=sber_data, x='full_sq', ax=axes[1])
boxplot.set_title('Full Square Boxplot')

outliers, cleaned = outliers_iqr(sber_data, 'full_sq')
print(f'Число выбросов по методу Тьюки: {outliers.shape[0]}')
print(f'Результирующее число записей: {cleaned.shape[0]}')

fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(15, 4))
histplot = sns.histplot(data=cleaned, x='full_sq', ax=axes[0])
histplot.set_title('Cleaned Full Square Distribution')
boxplot = sns.boxplot(data=cleaned, x='full_sq', ax=axes[1])
boxplot.set_title('Cleaned Full Square Boxplot')

fig, axes = plt.subplots(1, 2, figsize=(15, 4))
# гистограмма исходного признака
histplot = sns.histplot(sber_data['mkad_km'], bins=30, ax=axes[0])
histplot.set_title('MKAD до преобразований')
# гистограмма в логарифмическом масштабе
log_mkad_km = np.log(sber_data['mkad_km'] + 1)
histplot = sns.histplot(log_mkad_km, bins=30, ax=axes[1])
histplot.set_title('MKAD после логарифмирования')
plt.show()

outliers, cleaned = outliers_z_score(sber_data, 'mkad_km', log_scale=True)
print(f'Число выбросов по методу z-отклонения: {outliers.shape[0]}')
print(f'Результирующее число записей: {cleaned.shape[0]}')

fig, ax = plt.subplots(1, 1, figsize=(8, 4))
log_mkad_km = np.log(sber_data['mkad_km'] + 1)
histplot = sns.histplot(log_mkad_km, bins=30, ax=ax)
histplot.axvline(log_mkad_km.mean(), color='k', lw=2)
histplot.axvline(log_mkad_km.mean() + 3 * log_mkad_km.std(), color='k', ls='--', lw=2)
histplot.axvline(log_mkad_km.mean() - 3 * log_mkad_km.std(), color='k', ls='--', lw=2)
histplot.set_title('Удалённость от MKAD')
plt.show()

outliers, cleaned = outliers_z_score(sber_data, 'floor', log_scale=True)
print(outliers['floor'])
