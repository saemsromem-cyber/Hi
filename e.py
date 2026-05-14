movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
for i in range (len(movies)):
     if ratings[i] >= 7.5 or ratings[i] <= 9.0:
         print(movies[i])