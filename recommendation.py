from data import specializations, rules, weights

def calculate_scores(user_input):
    scores = {}

    for spec in specializations:
        score = 0

        for criterion in rules[spec]:
            if criterion in user_input:
                score += weights[criterion]

        scores[spec] = score

    return scores


def rank_specializations(scores):
    ranked = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    return ranked

def get_best_recommendation(ranking, specializations):
    best_code, best_score = ranking[0]
    best_name = specializations[best_code]

    return best_name, best_score