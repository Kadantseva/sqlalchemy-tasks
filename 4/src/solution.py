from sqlalchemy import select

from models import Movie


# BEGIN (write your solution here)

def format_movie(movie: Movie):
    return (
                f"{movie.title} by {movie.director}, "
                f"released on {movie.release_date}, "
                f"duration: {movie.duration} min, "
                f"genre: {movie.genre}, "
                f"rating: {movie.rating}"
            )

def get_all_movies(session):
    query = select(Movie).order_by(Movie.title)
    movies = session.execute(query).scalars().all()
    movies_result = []

    for movie in movies:
        movies_result.append(format_movie(movie))
    
    return movies_result

def get_movies_by_director(session, director_name):
    query = select(Movie).where(Movie.director == director_name).order_by(Movie.release_date)
    movies = session.execute(query).scalars().all()
    movies_result = []
    for movie in movies:
        movies_result.append(format_movie(movie))
    
    return movies_result

def get_top_rated_movies(session, n):
    query = select(Movie).order_by(Movie.rating.desc()).limit(n)
    movies = session.execute(query).scalars().all()
    movies_result = []
    for movie in movies:
        movies_result.append(format_movie(movie))
    
    return movies_result

# END

