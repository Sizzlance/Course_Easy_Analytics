import pandas as pd

import re
def get_year_release(arg):
    candidates = re.findall(r'\(\d{4}\)', arg)
    if len(candidates) > 0:
        year = candidates[0].replace('(', '')
        year = year.replace(')', '')
        return int(year)
    else:
        return None

pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)
pd.set_option('display.max_colwidth', None)

movies = pd.read_csv('movies.csv')
ratings1 = pd.read_csv('ratings1.csv')
ratings2 = pd.read_csv('ratings2.csv')
dates = pd.read_csv('dates.csv')


ratings = pd.concat([ratings1, ratings2],
                    ignore_index=True)
ratings = ratings.drop_duplicates(ignore_index=True)

ratings_dates = pd.concat([ratings, dates], axis=1)

merged = ratings_dates.merge(
    movies,
    on='movieId',
    how='left'
)

merged['year_release'] = merged['title'].apply(get_year_release)
max_rate = merged[merged['year_release'] == 2003].sort_values(by=['rating','title'], ascending=[True, False])

films_2017 = merged[merged['year_release'] == 2017]
min_rate = films_2017.groupby('genres')['rating'].mean()
res = min_rate.sort_values()


viewer = merged.groupby('userId')['genres'].nunique().sort_values()

min_count = merged.groupby('userId')['rating'].agg(['count', 'mean']).sort_values(by=['count', 'mean'], ascending=[True, False])

mask = merged[merged['year_release'] == 2018]
max_avg_rate = mask.groupby('genres')['rating'].agg(['mean', 'count']).sort_values(by='mean')


merged['date'] = pd.to_datetime(merged['date'])
merged['year_rating'] = merged['date'].dt.year


result = merged.pivot_table(
    values='rating',
    index='genres',
    columns='year_rating',
    aggfunc='mean'
)

print(merged['genres'].value_counts().head(1))

min_drama_rating = merged[merged['genres'].str.contains('Drama')]['rating'].min()
print(min_drama_rating)

print(result.loc['Comedy'])

top_2018 = result[2018].sort_values(ascending=False)
print(top_2018.head(10))