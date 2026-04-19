import streamlit as  st
import pickle
import pandas as pd
import  requests 
import pickle
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl','rb'))
movies = pd.DataFrame(movies_dict)
def fetch_poster(movie_id):
    try:
        url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=2d9089e0402b2b5c7494d323522d452aa&language=en-US'
        response = requests.get(url, timeout=5)  # timeout जरूरी है
        data = response.json()
        if 'poster_path' in data and data['poster_path']:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        else:
            return "https://via.placeholder.com/300x450?text=No+Image"
    except Exception as e:
        print(f"Error fetching poster for movie_id {movie_id}: {e}")
        return "https://via.placeholder.com/300x450?text=Error"

#def  fetch_poster(movie_id):
 #response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=2d9089e0402b2b5c7494d323522d452aa&#language=en-US'.format(movie_id))
 #data=response.json()
 #return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
def recommend(movie):
 movie_index = movies[movies['title']== movie].index[0] 
 distances = similarity[movie_index]  
 movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x: x[1])[1:6]   
 recommended_movies = []    
 recommended_movies_posters =[]
 for i in movies_list: 
  movie_id = movies.iloc[i[0]].movie_id  
  recommended_movies.append(movies.iloc[i[0]].title)  
  recommended_movies_posters.append(fetch_poster(movie_id)) 
 return recommended_movies, recommended_movies_posters  

 
st.title('Movie Recommender System') 
selected_movie_name = st.selectbox('Enter movie name?', movies['title'].values)
if st.button('Recommend'): 
 names,posters = recommend(selected_movie_name)
col1,col2,col3,col4,col5 = st.columns(5) 
names, posters = recommend(selected_movie_name)

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
        st.text(names[0])
        st.image(posters[0])
with col2:
        st.text(names[1])
        st.image(posters[1])
with col3:
        st.text(names[2])
        st.image(posters[2])
with col4:
        st.text(names[3])
        st.image(posters[3])
with col5:
        st.text(names[4])
        st.image(posters[4])

#with col1:
 #       st.text(names[0])
  #      st.image(posters[0])
#with col2:
 #       st.text(names[1])
  #      st.image(posters[1])
#with col3:
 #       st.text(names[2])
  #      st.image(posters[2])
#with col4:
 #       st.text(names[3])
  #      st.image(posters[3])
#with col5:
 #       st.text(names[4])
  #      st.image(posters[4])


 #recommendations = recommend(selected_movie_name) 
 #for i in recommendations:
  #st.write(i)







 


 



