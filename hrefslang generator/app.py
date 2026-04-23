from flask import Flask, render_template, request

app = Flask(__name__)

BASE_URL = "https://aimseducation.com"

countries = [
    ("india", "IN"),
    ("pakistan", "PK"),
    ("ghana", "GH"),
    ("kenya", "KE"),
    ("bangladesh", "BD"),
    ("nigeria", "NG"),
    ("algeria", "DZ"),
    ("uae", "AE"),
]

def clean_path(path):
    path = path.strip()
    if path.startswith("/"):
        path = path[1:]
    if path.endswith("/"):
        path = path[:-1]
    return path


def generate_hreflang(path):
    path = clean_path(path)

    lines = []

    for country, code in countries:
        url = f"{BASE_URL}/{country}/{path}"
        lines.append(
            f'<link rel="alternate" href="{url}" hreflang="en-{code}" />'
        )

    default_url = f"{BASE_URL}/{path}"
    lines.append(
        f'<link rel="alternate" href="{default_url}" hreflang="x-default" />'
    )

    return "\n".join(lines)


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        path = request.form.get("path")
        result = generate_hreflang(path)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)