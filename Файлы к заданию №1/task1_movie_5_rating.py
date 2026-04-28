import os
import pandas as pd

# Файлы movies.csv и ratings.csv должны лежать в одной папке с этим .py файлом
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MOVIES_FILE = os.path.join(BASE_DIR, "movies.csv")
RATINGS_FILE = os.path.join(BASE_DIR, "ratings.csv")


def main():
    movies = pd.read_csv(MOVIES_FILE)
    ratings = pd.read_csv(RATINGS_FILE)

    # Оставляем только оценки 5.0
    ratings_5 = ratings[ratings["rating"] == 5.0]

    # Считаем количество оценок 5.0 для каждого фильма
    count_5 = (
        ratings_5
        .groupby("movieId")
        .size()
        .reset_index(name="count_5")
    )

    # Добавляем названия фильмов
    result = count_5.merge(movies[["movieId", "title"]], on="movieId", how="left")

    # Находим фильм с максимальным количеством оценок 5.0
    best_movie = result.sort_values("count_5", ascending=False).iloc[0]

    print("Фильм, которому было выставлено больше всего оценок 5.0:")
    print(f"Название фильма: {best_movie['title']}")
    print(f"Количество оценок 5.0: {best_movie['count_5']}")

    # Дополнительно сохраняем полный результат в CSV
    output_file = os.path.join(BASE_DIR, "task1_result.csv")
    result.sort_values("count_5", ascending=False).to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"\nПолная таблица сохранена в файл: {output_file}")


if __name__ == "__main__":
    main()
