from flask import Flask, render_template, request
from data import criteria, specializations, descriptions
from recommendation import calculate_scores, rank_specializations, get_best_recommendation

app = Flask(__name__)

# Halaman utama
@app.route("/")
def index():
    return render_template("index.html", criteria=criteria)

# Proses rekomendasi
@app.route("/recommend", methods=["POST"])
def recommend():
    selected = request.form.getlist("criteria")

    scores = calculate_scores(selected)
    ranking = rank_specializations(scores)

    best_name, best_score = get_best_recommendation(ranking, specializations)

    return render_template(
        "result.html",
        ranking=ranking,
        specializations=specializations,
        descriptions=descriptions,
        best_name=best_name
    )

if __name__ == "__main__":
    app.run(debug=True)