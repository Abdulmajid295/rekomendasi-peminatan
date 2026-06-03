from flask import Flask, render_template, request
from data import criteria, specialization_info
from recommendation import calculate_scores, rank_specializations, get_best_recommendation

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", criteria=criteria)

@app.route("/recommend", methods=["POST"])
def recommend():
    selected = request.form.getlist("criteria")

    scores_data = calculate_scores(selected)
    ranking = rank_specializations(scores_data)

    specializations_mapping = {k: v["name"] for k, v in specialization_info.items()}
    best_name, best_score = get_best_recommendation(ranking, specializations_mapping)

    labels = [specialization_info[r[0]]["name"] for r in ranking]  # Menggunakan nama asli untuk label grafik
    scores = [r[1] for r in ranking]

    return render_template(
        "result.html",
        ranking=ranking,
        specialization_info=specialization_info,
        best_name=best_name,
        labels=labels,
        scores=scores
    )

# ROUTE BARU: Menampilkan halaman informasi cara kerja sistem (Tugas 3)
@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)