import gradio as gr
import joblib

data = joblib.load('/content/model.joblib')

movies = data['movies']
similarity = data['similarity']

def recommend_movie(title):
    match = movies[movies['title'].str.lower() == title.strip().lower()]

    if match.empty:
        return "Movie not found. Please enter an exact movie title."

    index = match.index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    result = []

    for i, score in scores[1:6]:
        result.append(movies.iloc[i]['title'])

    return "\n".join(result)

app = gr.Interface(
    fn=recommend_movie,
    inputs=gr.Textbox(label="Enter Movie Name"),
    outputs=gr.Textbox(label="Recommended Movies"),
    title="Movie Recommendation System"
)

app.launch(share=True)     