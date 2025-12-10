import random
from textblob import TextBlob


movies = [
    {"title": "Inception", "genre": "Sci-Fi", "rating": 8.8, "overview": "A thief enters dreams to steal secrets.", "mood": "mind-bending"},
    {"title": "The Dark Knight", "genre": "Action", "rating": 9.0, "overview": "Batman faces the Joker in a chaotic Gotham.", "mood": "intense"},
    {"title": "Interstellar", "genre": "Sci-Fi", "rating": 8.6, "overview": "A team travels through a wormhole to save humanity.", "mood": "emotional"},
    {"title": "La La Land", "genre": "Romance", "rating": 8.0, "overview": "A musician and an actress pursue their dreams.", "mood": "happy"},
    {"title": "Parasite", "genre": "Thriller", "rating": 8.6, "overview": "A poor family infiltrates a wealthy household.", "mood": "dark"},
]


def sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.2:
        return "Positive"
    elif polarity < -0.2:
        return "Negative"
    else:
        return "Neutral"

def recommend_ai(genre=None, mood=None, min_rating=None):
    results = movies
    if genre:
        results = [m for m in results if m["genre"].lower() == genre.lower()]
    if mood:
        results = [m for m in results if m["mood"].lower() == mood.lower()]
    if min_rating:
        results = [m for m in results if m["rating"] >= min_rating]
    return results


def recommend_random():
    return random.choice(movies)


def display(movie):
    print(f"Title: {movie['title']}")
    print(f"Genre: {movie['genre']}")
    print(f"IMDB Rating: {movie['rating']}")
    print(f"Sentiment (Overview): {sentiment(movie['overview'])}")
    print(f"Overview: {movie['overview']}")
    print("-" * 40)


print("Movie Recommendation System")
print("1. AI-based recommendation")
print("2. Random recommendation")

choice = input("Choose an option (1 or 2): ")

if choice == "1":
    genre = input("Enter genre (or press Enter to skip): ")
    mood = input("Enter mood (or press Enter to skip): ")
    rating_input = input("Enter minimum IMDB rating (or press Enter to skip): ")

    min_rating = float(rating_input) if rating_input else None

    results = recommend_ai(
        genre=genre if genre else None,
        mood=mood if mood else None,
        min_rating=min_rating
    )

    if not results:
        print("No movies match your filters.")
    else:
        for m in results:
            display(m)

elif choice == "2":
    movie = recommend_random()
    display(movie)

else:
    print("Invalid choice.")