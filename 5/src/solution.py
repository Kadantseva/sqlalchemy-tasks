from sqlalchemy import select

from models import Director, Movie


# BEGIN (write your solution here)

def format(director: Director ,movies: list):
    results = []
    for movie in movies:
        results.append (
                    f"{movie.title} by {director.name}, "
                    f"released on {movie.release_date}, "
                    f"duration: {movie.duration} min, "
                    f"genre: {movie.genre}, "
                    f"rating: {movie.rating}"
                )
    return results

def get_movies_with_directors(session):
    query = select(Director, Movie).join(Director.movies).order_by(Movie.title)
    directors_movies = session.execute(query).scalars().all()
    results = []

    for director in directors_movies:
            results.extend(format(director, director.movies))

    return results
# END

