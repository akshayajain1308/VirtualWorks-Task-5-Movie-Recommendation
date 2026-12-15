# VirtualWorks-Task-5-Movie-Recommendation
Movie Recommendation System using Machine Learning and Gradio
# Movie Recommendation System

## Project Overview
This project is a Movie Recommendation System developed using Machine Learning and Python. It recommends similar movies based on the movie title entered by the user.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Gradio
- Joblib

## Algorithm
Cosine Similarity is used to identify movies that are similar to the selected movie.

## Dataset
The project uses movie information and ratings data to generate recommendations.

## Model Details
- Model: Movie Recommendation Model
- Algorithm: Cosine Similarity
- Saved Model: model.joblib

## How to Run

1. Install the required libraries:
   `pip install -r requirements.txt`

2. Run the application:
   `python app.py`

3. Enter a movie name.
4. Click Submit to get movie recommendations.

## Live Application

[Open Movie Recommendation System](https://31bab5ac2c16375e93.gradio.live/)

## Limitations
- Recommendations depend on the available dataset.
- Movies not present in the dataset cannot be recommended.
- The system may not understand spelling mistakes or alternative movie titles.

## Responsible Use
This application is intended for entertainment and educational purposes. Recommendations should not be treated as professional or guaranteed suggestions.

## Screenshots
Add two screenshots here:
1. Application showing successful movie recommendations.
2. Application showing an invalid movie input.
