from sqlalchemy import select
from sqlalchemy.orm import selectinload

from models import Movie


# BEGIN (write your solution here)
def format(movies: list[Movie] , director):
    results = []
    results.append (
                f"{movies.title} by {director.name}, "
                f"released on {movies.release_date}, "
                f"duration: {movies.duration} min, "
                f"genre: {movies.genre}, "
                f"rating: {movies.rating}"
            )
    return results

async def get_all_movies(async_session):
    async with async_session.begin():
        query = select(Movie).options(selectinload(Movie.director)).order_by(Movie.title)
        result = await async_session.execute(query)
        movies_directors = result.scalars().all()
        results = []

    for movies in movies_directors:
        results.extend(format(movies, movies.director))

    return results
# END

