import urllib.request
import json
import matplotlib.pyplot as plt

SCORES_API_URL = "https://example.org/api/scores"


def plot_student_scores(
    api_url: str = SCORES_API_URL, out_path: str = "student_scores.png"
) -> float:
    with urllib.request.urlopen(api_url, timeout=10) as resp:
        records = json.loads(resp.read().decode("utf-8"))

    names = [str(r["name"]) for r in records]
    scores = [float(r["score"]) for r in records]
    if not scores:
        raise ValueError("No score records returned from API.")

    avg_score = sum(scores) / len(scores)
    print(f"Average Score: {avg_score:.2f}")

    plt.figure(figsize=(10, 5))
    plt.bar(names, scores)
    plt.axhline(avg_score, linestyle="--", label=f"Average ({avg_score:.2f})")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.title("Student Test Scores")
    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    return avg_score


if __name__ == "__main__":
    plot_student_scores()