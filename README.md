***Project Structure***

Movie-Recommender/  
│  
├── .venv/                  # Virtual environment (don't commit)  
├── data/  
│   ├── movies.csv  
│   └── ratings.csv  
├── app.py  
├── recommender.py  
├── similarity.pkl  
├── movies.pkl  
├── requirements.txt  
├── .gitignore  
├── README.md  
└── notebooks/  
    └── MovieRecommender.ipynb  

I've built a movie recommendation engine in Python using a content-based filtering approach. I started by loading movie metadata such as genres, plot summaries, cast, and directors into Pandas. I combined these attributes into a single text feature and transformed them into numerical vectors using Scikit-learn's TfidfVectorizer. Then I calculated cosine similarity between movie vectors to identify the most similar titles. When a user selects a movie, the system retrieves the top similar movies based on these similarity scores. I also explored collaborative filtering using the Surprise library with the SVD algorithm to predict user ratings from historical preferences. The application was deployed with Streamlit to provide an interactive interface, and models were serialized using Pickle for efficient loading. This project strengthened my skills in feature engineering, similarity-based machine learning, recommendation algorithms, and model deployment.

***Evaluation Metrics***

| Metric      | Description                                                                |
| ----------- | -------------------------------------------------------------------------- |
| RMSE        | Root Mean Squared Error between predicted and actual ratings               |
| MAE         | Mean Absolute Error                                                        |
| Precision@K | Fraction of recommended movies in the top *K* that are relevant            |
| Recall@K    | Fraction of all relevant movies that appear in the top *K* recommendations |
| F1-score    | Harmonic mean of Precision@K and Recall@K                                  |


***Tech Stack***

| Component               | Technology                                 |
| ----------------------- | ------------------------------------------ |
| Programming Language    | Python                                     |
| Data Manipulation       | Pandas, NumPy                              |
| Machine Learning        | Scikit-learn                               |
| Text Processing         | TF-IDF Vectorizer                          |
| Similarity Measure      | Cosine Similarity                          |
| Collaborative Filtering | Surprise (SVD)                             |
| Model Serialization     | Pickle                                     |
| Frontend                | Streamlit                                  |
| Deployment              | Streamlit Cloud |

This is a simple one page application which shows the recommended movies based on the selected movie.
![alt text](data/image.png)