import streamlit as st

st.set_page_config(
    page_title="Movie Trailer",
    page_icon="🎬",
    layout="centered"
)

# --------- GET DATA FROM SESSION STATE ---------
trailer_url = st.session_state.get("trailer_url")
movie_title = st.session_state.get("movie_title", "Movie Trailer")
movie_overview = st.session_state.get(
    "movie_overview",
    "No description available."
)

# --------- TITLE ---------
st.markdown(
    f"<h2 style='text-align:center; color:#E50914; margin-bottom:20px;'>🎬 {movie_title}</h2>",
    unsafe_allow_html=True
)

# --------- TRAILER VIDEO ---------
if trailer_url:
    st.video(trailer_url)
else:
    st.error("Trailer not found.")

# --------- DESCRIPTION (VIDEO KE NICHE) ---------
st.markdown(
    f"""
    <div style="
        max-width: 900px;
        margin: 25px auto 30px auto;
        font-size: 17px;
        line-height: 1.7;
        color: #dddddd;
        text-align: center;
    ">
        {movie_overview}
    </div>
    """,
    unsafe_allow_html=True
)

# --------- BACK + WATCH NOW BUTTONS (SIDE BY SIDE) ---------
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("⬅ Back"):
        st.switch_page("app.py")

with col2:
    watch_url = f"https://www.google.com/search?q=watch+{movie_title.replace(' ', '+')}+online"
    st.markdown(
        f"""
        <a href="{watch_url}" target="_blank">
            <button style="
                width: 100%;
                height: 45px;
                font-size: 15px;
                border-radius: 8px;
                background: linear-gradient(135deg, #1f1f1f, #1f6fff);
                color: white;
                border: 1px solid #333;
                cursor: pointer;
            ">
                ▶ Watch Now
            </button>
        </a>
        """,
        unsafe_allow_html=True
    )






