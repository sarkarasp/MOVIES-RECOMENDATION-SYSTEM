import streamlit as st  # type: ignore[reportMissingImports]
import pandas as pd
import nltk
import sklearn
import numpy
import pickle
import joblib

st.title("Movie Recommendation System")


with open('movies.pickle', 'rb') as m:

## Load joblib library --> similarity 
    similarities = joblib.load('similarity.joblib')

    movies = pickle.load(m)
    movies_names = movies['title'].values

   ## Function for Movie Recomendation 
   
    def recomend(name_movie):

         # Convert user input into lowercase and remove extra spaces
        name_movie = name_movie.strip().lower()
 
        movie_index = movies[movies['title'].str.lower() == name_movie]

         # Check whether movie exists
        if movie_index.empty:
            return "Movie not found! Please enter a valid movie name."
        
         # Get movie index
        movie_index = movie_index.index[0]

        recomendations = similarities[movie_index]

        movie_list = sorted(enumerate(recomendations), reverse= True, key= lambda x:x[1])[1:6]
        recommended_movies =[]

        for i in movie_list:
            recommended_movies.append(movies.iloc[i[0]].title)
        return recommended_movies
          
        
    name_movie = st.selectbox('Enter the Movie Name', movies_names)
    
    if st.button("Recomended"):
        r = recomend(name_movie)
        st.write("The Recomended Movies are : ")

        for i in r:
            st.write(i)

    

