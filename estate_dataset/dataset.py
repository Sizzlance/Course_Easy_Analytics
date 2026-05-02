import pandas as pd
import numpy as np

data = pd.read_csv('melb_data_fe.csv')

print(data[(data['Suburb'] == 'Abbotsford') & (data['Price'] > 1000000)].loc[:, ['Rooms', 'Price', 'SellerG']])

print(data[(data['Bedroom'] == 3) & (data['Distance'] < 5)].sort_values(by='Price', ascending=False)['Price'])

print(data[(data['Method'] == 'S') & (data['SellerG'] == 'Biggin')].shape[0])

data['Date'] = pd.to_datetime(data['Date'])

data['YearSale'] = data['Date'].dt.year
print(data['YearSale'])

price1 = data[data['Weekend'] == 1]['Price'].mean()
price2 = data[data['Weekend'] == 0]['Price'].mean()
print(price1 > price2)

data['TotalRooms'] = data['Rooms'] + data['Bedroom'] + data['Bathroom']

data['AverageRoomArea'] = data['BuildingArea'] / data['TotalRooms']
data['AverageRoomArea'] = data['AverageRoomArea'].replace(np.inf, 0).fillna(0)

data['OldBuilding'] = data['AgeBuilding'] > 50

print(data.sort_values(by='AreaRatio', ascending=False, ignore_index=True).loc[228, 'BuildingArea'])

types = data[data['Rooms'] > 3].sort_values(by=['Rooms', 'MeanRoomsSquare'], ascending=[True, False], ignore_index=True)

reg = data.groupby('Regionname')['Price'].std()

rooms = data.groupby('Rooms')['Price'].mean().sort_values()

data.pivot_table(
    values='Price',
    index='Rooms',
    columns='Type',
    fill_value=0
).round()

task = data.pivot_table(
    values='Price',
    index='SellerG',
    columns='Type',
    aggfunc='median',
    fill_value=0
).sort_values(by='house', ascending=False)

types = data.pivot_table(
    values=['Price', 'BuildingArea'],
    index='Type',
    aggfunc='mean'
)

max_price = data.pivot_table(
    values='Price',
    index='Regionname',
    columns='Rooms',
    aggfunc='max',
    fill_value=0
)

top_5 = data.pivot_table(
    values='Regionname',
    index='Suburb',
    aggfunc='count'
).sort_values(by='Regionname')

print(data.isna().sum())

mode = data['CouncilArea'].mode()[0]

data['CouncilArea'] = data['CouncilArea'].fillna(mode)

data = data.drop_duplicates()

data['Date'] = pd.to_datetime(data['Date'])

data['YearSale'] = data['Date'].dt.year

sales = data[data['YearSale'] == 2017]

top_3 = sales.pivot_table(
    values='Price',
    index='StreetType',
    aggfunc='median'
).sort_values(by='Price')

print(top_3.tail(3))
