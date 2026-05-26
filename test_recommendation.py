from recommendation import calculate_scores, rank_specializations

user_profile = ["C1", "C4"]

scores = calculate_scores(user_profile)
ranking = rank_specializations(scores)

print("Hasil Rekomendasi:\n")

for r in ranking:
    print(r)