import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

#set page
st.set_page_config(layout = 'wide')
st.title('Netflix Data Dashboard')
st.caption('Interactive Dashboard for Content Distribution, Genre & Country Insights and Ratings')

#Load data
df1 = pd.read_csv('data/Netflix_main_data.csv')
df2 = pd.read_csv('data/Netflix_exploded_data.csv')

#Filters
st.sidebar.header('Filters')

year_range = st.sidebar.slider(
    "Select Release Year Range",
    min_value = int(df2['year_added'].min()),
    max_value = int(df2['year_added'].max()),
    value = (
        int(df2['year_added'].min()),
        int(df2['year_added'].max())
    )
)
filtered_df1 = df1[
    (df1['year_added'] >= year_range[0]) &
    (df1['year_added'] <= year_range[1])
    ]
filtered_df2 = df2[
    (df2['year_added'] >= year_range[0]) &
    (df2['year_added'] <= year_range[1])
    ]

Type = st.sidebar.selectbox("Select Type", ['All'] + list(df1['type'].unique()))
if Type != 'All':
    filtered_df1 = filtered_df1[filtered_df1['type'] == Type]

genre = st.sidebar.selectbox("Select Genre", ['All'] + list(df2['listed_in'].unique()))
if genre != 'All':
    filtered_df2 = filtered_df2[filtered_df2['listed_in'] == genre]

country = st.sidebar.selectbox("Select Country", ['All'] + list(df2['country'].unique()))
if country != 'All':
    filtered_df2 = filtered_df2[filtered_df2['country'] == country]

#KPI
total_movies = filtered_df1[filtered_df1['type'] == 'Movie'].shape[0]
total_TV_shows = filtered_df1[filtered_df1['type'] == 'TV Show'].shape[0]
total_titles = filtered_df1['title'].nunique()
total_countries = filtered_df2['country'].nunique()
most_common_genre = filtered_df2['listed_in'].mode()[0]
latest_release_year = filtered_df1['year_added'].max()

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🎬Total Movies", total_movies)

with col2:
    st.metric("📺Total TV Shows", total_TV_shows)

with col3:
    st.metric("📽️Total Titles", total_titles)

col4, col5, col6 = st.columns(3)
with col4:
    st.metric("🌍Total Countries", total_countries)

with col5:
    st.metric("🎭Most Common Genre", most_common_genre)

with col6:
    st.metric("📅Latest Release Year", latest_release_year)

#Charts
Col1, Col2 = st.columns(2)

#1. Movie vs Tv shows
type_counts = filtered_df1['type'].value_counts()
fig1 = px.pie(
    values = type_counts.values,
    names = type_counts.index,
    hole = 0.5,
    title = '🎬Movies vs TV Shows'
)
fig1.update_traces(
    textposition = 'inside',
    textinfo = 'percent+label',
    marker = dict(
        colors = ['#E50914', '#221F1F']
    )
)
with Col1:
    st.plotly_chart(fig1)

#2. Content added over years
yearly_content = filtered_df1['year_added'].value_counts().sort_index()
fig2 = px.line(
    x = yearly_content.index,
    y = yearly_content.values,
    title = '📈Content Added Over Years',
    labels = {
        'x': 'Year Added',
        'y': 'Number of Titles'
    },
    markers = True
).update_layout(
    hovermode = 'x unified'
).update_traces(
    line = dict(width = 4)
)

with Col2:
    st.plotly_chart(
        fig2,
        use_container_width = True
    )

Col3, Col4 = st.columns(2)

#3. Top genre
top_genre = filtered_df2['listed_in'].value_counts().head(10)
fig3 = px.bar(
    x = top_genre.values,
    y = top_genre.index,
    orientation = 'h',
    title = '🎭Top 10 Genres on Netflix',
    labels = {
        'x': 'Number of Titles',
        'y': 'Genre'
    }
).update_layout(
    yaxis = dict(categoryorder = 'total ascending')
).update_traces(
    text = top_genre.values,
    textposition = 'outside'
)
with Col3:
    st.plotly_chart(
        fig3,
        use_container_width = True
    )

#4. Top Countries
top_country = filtered_df2['country'].value_counts().head(10)
fig4 = px.bar(
    x = top_country.values,
    y = top_country.index,
    orientation = 'h',
    title = '🌍Top 10 Countries uploading content on Netflix',
    labels = {
        'x': 'Number of Titles',
        'y': 'Countries'
    }
).update_layout(
    yaxis = dict(categoryorder = 'total ascending')
).update_traces(
    text = top_country.values,
    textposition = 'outside'
)
with Col4:
    st.plotly_chart(
        fig4,
        use_container_width = True
    )

#5. Rating Distribution
ratings = filtered_df1['rating'].value_counts()
fig5 = px.pie(
    values = ratings.values,
    names = ratings.index,
    hole = 0.5,
    title = '✨Ratings Analysis'
).update_traces(
    textposition = 'inside',
    textinfo = 'percent+label'
)

st.plotly_chart(
    fig5,
    use_container_width = True
)

Col5, Col6 = st.columns(2)

#6. Movie and TV Show Duration Distributions
movie_df = filtered_df1[filtered_df1['type'] == 'Movie'].copy()
movie_df['duration_int'] = movie_df[
    'duration'
    ].str.extract('(\d+)').astype(int)

tv_df = filtered_df1[filtered_df1['type'] == 'TV Show'].copy()
tv_df['duration_int'] = tv_df[
    'duration'
    ].str.extract('(\d+)').astype(int)

fig6 = px.histogram(
    movie_df,
    x = 'duration_int',
    nbins = 30,
    title = '📽️Movie Duration Distribution',
    labels = {
        'duration_int': 'Duration (Minutes)'
    }
).update_layout(
    yaxis_title = 'Number of Titles'
)

fig7 = px.histogram(
    tv_df,
    x = 'duration_int',
    title = '📺TV Show Seasons Distribution'
).update_layout(
    xaxis_title = 'Duration(Seasons)',
    yaxis_title = 'Number of Titles'
)

with Col5:
    st.plotly_chart(
        fig6,
        use_container_width = True
    )

with Col6:
    st.plotly_chart(
        fig7,
        use_container_width = True
    )