# import pickle
# import streamlit as st
# import requests

# # ---------------- PAGE CONFIG ----------------
# st.set_page_config(
#     page_title="Movie Recommender",
#     page_icon="🎬",
#     layout="wide"
# )

# # ---------------- GLOBAL CSS ----------------
# st.markdown("""
# <style>

# /* --------- FULL PAGE BACKGROUND IMAGE --------- */
# .stApp {
#     background: 
#         linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.85)),
#         url("https://i.pinimg.com/originals/d5/66/1f/d5661f5867d8a4f47baffaacce0f2856.jpg");
#     background-size: cover;
#     background-position: center;
#     background-attachment: fixed;
#     color: white;
# }

# /* --------- MAIN HEADING STYLE --------- */
# .main-title {
#     text-align: center;
#     font-size: 52px;
#     font-weight: 800;
#     margin-top: 10px;
#     margin-bottom: 30px;
#     color: #ffffff;
#     text-shadow: 0px 0px 6px rgba(255,255,255,0.35);
#     letter-spacing: 1px;
# }

# /* --------- DIVIDER --------- */
# hr {
#     border: none;
#     height: 1px;
#     background: linear-gradient(to right, transparent, #E50914, transparent);
#     margin: 30px 0;
# }

# /* --------- DEFAULT BUTTON STYLE --------- */
# div.stButton > button {
#     width: 100%;
#     height: 45px;
#     font-size: 15px;
#     border-radius: 8px;
#     background: linear-gradient(135deg, #1f1f1f, #0f0f0f);
#     color: white;
#     border: 1px solid #333;
# }

# div.stButton > button:hover {
#     border: 1px solid #E50914;
#     color: #E50914;
# }

# /* --------- WATCH NOW LINK BUTTON --------- */
# .watch-now-btn {
#     width: 100%;
#     height: 45px;
#     font-size: 15px;
#     border-radius: 8px;
#     background: linear-gradient(135deg, #1f1f1f, #0f0f0f);
#     color: white;
#     border: 1px solid #333;
#     cursor: pointer;
# }

# .watch-now-btn:hover {
#     border: 1px solid #E50914;
#     color: #E50914;
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------------- FUNCTIONS ----------------

# @st.cache_data(show_spinner=False)
# def fetch_poster(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
#     try:
#         data = requests.get(url, timeout=5).json()
#         if data.get("poster_path"):
#             return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
#     except:
#         pass
#     return "https://image.tmdb.org/t/p/w500/wwemzKWzjKYJFfCeiB57q3r4Bcm.png"


# @st.cache_data(show_spinner=False)
# def fetch_trailer(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
#     try:
#         data = requests.get(url, timeout=5).json()
#         for video in data.get("results", []):
#             if video["site"] == "YouTube" and video["type"] == "Trailer":
#                 return f"https://www.youtube.com/embed/{video['key']}"
#     except:
#         pass
#     return None


# @st.cache_data(show_spinner=False)
# def fetch_details(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
#     try:
#         data = requests.get(url, timeout=5).json()

#         genres = data.get("genres", [])
#         genre_names = ", ".join([g["name"] for g in genres]) if genres else "N/A"

#         return {
#             "rating": data.get("vote_average", "N/A"),
#             "release": data.get("release_date", "N/A"),
#             "overview": data.get("overview", "No description available."),
#             "genres": genre_names
#         }
#     except:
#         return {
#             "rating": "N/A",
#             "release": "N/A",
#             "overview": "No description available.",
#             "genres": "N/A"
#         }


# def recommend(movie):
#     movie_index = movies[movies["title"] == movie].index[0]
#     similarity_scores = sorted(
#         list(enumerate(similarity[movie_index])),
#         key=lambda x: x[1],
#         reverse=True
#     )

#     names, posters, trailers, details = [], [], [], []

#     for i in similarity_scores[1:6]:
#         idx = i[0]
#         movie_id = movies.iloc[idx].movie_id
#         names.append(movies.iloc[idx].title)
#         posters.append(fetch_poster(movie_id))
#         trailers.append(fetch_trailer(movie_id))
#         details.append(fetch_details(movie_id))

#     return names, posters, trailers, details


# # ---------------- LOAD DATA ----------------
# movies = pickle.load(open("artifacts/movie_list.pkl", "rb"))
# similarity = pickle.load(open("artifacts/similarity.pkl", "rb"))
# movie_list = movies["title"].values

# # ---------------- SESSION STATE ----------------
# if "recommendations" not in st.session_state:
#     st.session_state.recommendations = None

# # ---------------- UI ----------------
# st.markdown("<div class='main-title'>🎬 Movie Recommendation System</div>", unsafe_allow_html=True)
# st.markdown("<hr>", unsafe_allow_html=True)

# selected_movie = st.selectbox("Select a movie", movie_list)

# if st.button("🎬 Show Recommendations"):
#     st.session_state.recommendations = recommend(selected_movie)

# # ---------------- SHOW RECOMMENDATIONS ----------------
# if st.session_state.recommendations:
#     names, posters, trailers, details = st.session_state.recommendations
#     st.markdown("---")

#     cols = st.columns(5)

#     for i in range(5):
#         with cols[i]:
#             st.image(posters[i], width=230)

#             year = details[i]["release"][:4] if details[i]["release"] != "N/A" else "N/A"
#             st.markdown(f"### {names[i]} ({year})")
#             st.markdown(f"*({details[i]['genres']})*")
#             st.markdown(f"⭐ **{details[i]['rating']}**")

#             col1, col2 = st.columns(2)

#             with col1:
#                 if trailers[i]:
#                     if st.button("Watch Trailer", key=f"trailer_{i}"):
#                         st.session_state.trailer_url = trailers[i]
#                         st.session_state.movie_title = names[i]
#                         st.session_state.movie_overview = details[i]["overview"] 
#                         st.switch_page("pages/Trailer.py")

#             with col2:
#                 movie_name = names[i]
#                 watch_url = f"https://www.google.com/search?q=watch+{movie_name.replace(' ', '+')}+online"
#                 st.markdown(
#                     f"""
#                     <a href="{watch_url}" target="_blank">
#                         <button class="watch-now-btn">Watch Now</button>
#                     </a>
#                     """,
#                     unsafe_allow_html=True
#                 )


import warnings
warnings.filterwarnings("ignore")


import pickle
import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- GLOBAL CSS ----------------
st.markdown("""
<style>

/* --------- FULL PAGE BACKGROUND IMAGE --------- */
.stApp {
    background: 
        linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.85)),
        url("https://i.pinimg.com/originals/d5/66/1f/d5661f5867d8a4f47baffaacce0f2856.jpg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: white;
}

/* --------- MAIN HEADING STYLE --------- */
.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: 800;
    margin-top: 10px;
    margin-bottom: 30px;
    color: #ffffff;
    text-shadow: 0px 0px 6px rgba(255,255,255,0.35);
    letter-spacing: 1px;
}

/* --------- DIVIDER --------- */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(to right, transparent, #ffffff, transparent);
    margin: 30px 0;
}

/* --------- MOVIE CARD FIX --------- */
.movie-card {
    width: 230px;
    margin: auto;
    text-align: center;
}

.movie-card img {
    max-width: 230px;
    height: auto;
}

/* --------- DEFAULT BUTTON STYLE --------- */
div.stButton > button {
    width: 100%;
    height: 45px;
    font-size: 15px;
    border-radius: 8px;
    background: linear-gradient(135deg, #1f1f1f, #0f0f0f);
    color: white;
    border: 1px solid #333;
}

div.stButton > button:hover {
    border: 1px solid #1f6fff;
    color:#1f6fff;
}

/* --------- WATCH NOW LINK BUTTON --------- */
.watch-now-btn {
    width: 100%;
    height: 45px;
    font-size: 15px;
    border-radius: 8px;
    background: linear-gradient(135deg, #1f1f1f, #0f0f0f);
    color: white;
    border: 1px solid #333;
    cursor: pointer;
}

.watch-now-btn:hover {
    border: 1px solid #1f6fff;
    color: #1f6fff;
}

</style>
""", unsafe_allow_html=True)

# ---------------- FUNCTIONS ----------------

@st.cache_data(show_spinner=False, ttl=3600)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url, timeout=5).json()
        if data.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
    except:
        pass
    return "https://image.tmdb.org/t/p/w500/wwemzKWzjKYJFfCeiB57q3r4Bcm.png"


@st.cache_data(show_spinner=False, ttl=3600)
def fetch_trailer(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url, timeout=5).json()
        for video in data.get("results", []):
            if video["site"] == "YouTube" and video["type"] == "Trailer":
                return f"https://www.youtube.com/embed/{video['key']}"
    except:
        pass
    return None


@st.cache_data(show_spinner=False, ttl=3600)
def fetch_details(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url, timeout=5).json()
        genres = ", ".join([g["name"] for g in data.get("genres", [])]) or "N/A"
        return {
            "rating": data.get("vote_average", "N/A"),
            "release": data.get("release_date", "N/A"),
            "overview": data.get("overview", "No description available."),
            "genres": genres
        }
    except:
        return {
            "rating": "N/A",
            "release": "N/A",
            "overview": "No description available.",
            "genres": "N/A"
        }


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    similarity_scores = sorted(
        list(enumerate(similarity[movie_index])),
        key=lambda x: x[1],
        reverse=True
    )

    names, posters, trailers, details = [], [], [], []

    for i in similarity_scores[1:6]:
        idx = i[0]
        movie_id = movies.iloc[idx].movie_id
        names.append(movies.iloc[idx].title)
        posters.append(fetch_poster(movie_id))
        trailers.append(fetch_trailer(movie_id))
        details.append(fetch_details(movie_id))

    return names, posters, trailers, details


# ---------------- LOAD DATA ----------------
@st.cache_resource
def load_movies():
    with open("artifacts/movie_list.pkl", "rb") as f:
        return pickle.load(f)

@st.cache_resource
def load_similarity():
    with open("artifacts/similarity.pkl", "rb") as f:
        return pickle.load(f)

movies = load_movies()
similarity = load_similarity()

movie_list = movies["title"].values

# ---------------- SESSION STATE ----------------
if "recommendations" not in st.session_state:
    st.session_state.recommendations = None

# ---------------- UI ----------------
st.markdown("<div class='main-title'>🎬 Movie Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

selected_movie = st.selectbox("Select a movie", movie_list)

if st.button("🎬 Show Recommendations"):
    st.session_state.recommendations = recommend(selected_movie)

# ---------------- SHOW RECOMMENDATIONS ----------------
if st.session_state.recommendations:
    names, posters, trailers, details = st.session_state.recommendations
    st.markdown("---")

    # FIXED 4 COLUMNS (NO OVERLAP EVER)
    cols = st.columns(4)

    for i in range(len(names)):
        with cols[i % 4]:
            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)

            st.image(posters[i], width=230)

            year = details[i]["release"][:4] if details[i]["release"] != "N/A" else "N/A"
            st.markdown(f"### {names[i]} ({year})")
            st.markdown(f"*({details[i]['genres']})*")
            st.markdown(f"⭐ **{details[i]['rating']}**")

            c1, c2 = st.columns(2)

            with c1:
                if trailers[i]:
                    if st.button("Watch Trailer", key=f"trailer_{i}"):
                        st.session_state.trailer_url = trailers[i]
                        st.session_state.movie_title = names[i]
                        st.session_state.movie_overview = details[i]["overview"]
                        st.switch_page("pages/Trailer.py")

            with c2:
                watch_url = f"https://www.google.com/search?q=watch+{names[i].replace(' ', '+')}+online"
                st.markdown(
                    f"""
                    <a href="{watch_url}" target="_blank">
                        <button class="watch-now-btn">Watch Now</button>
                    </a>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown("</div>", unsafe_allow_html=True)
