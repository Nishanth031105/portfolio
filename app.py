import os
from datetime import date

from flask import Flask, render_template

import data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
CERT_DIR = os.path.join(STATIC_DIR, "certificates")
IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".gif")
# Words shown in capitals in certificate captions (file names are lower-case)
ACRONYMS = {"ai", "ml", "aiml", "ksit", "sjbit", "amc", "nptel", "icret", "aws", "iit", "v3"}

app = Flask(__name__)


def find_profile_photo():
    for name in ("profile.jpg", "profile.jpeg", "profile.png", "profile.webp"):
        if os.path.exists(os.path.join(STATIC_DIR, "img", name)):
            return f"img/{name}"
    return None


def list_certificates():
    if not os.path.isdir(CERT_DIR):
        return []
    certs = []
    for name in sorted(os.listdir(CERT_DIR)):
        if name.lower().endswith(IMAGE_EXTS):
            words = os.path.splitext(name)[0].replace("-", " ").replace("_", " ").split()
            caption = " ".join(w.upper() if w.lower() in ACRONYMS else w.capitalize() for w in words)
            certs.append({"file": f"certificates/{name}", "caption": caption})
    return certs


@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=data.PROFILE,
        education=data.EDUCATION,
        publication=data.PUBLICATION,
        projects=data.PROJECTS,
        achievements=data.ACHIEVEMENTS,
        courses=data.COURSES,
        certificates=list_certificates(),
        photo=find_profile_photo(),
        year=date.today().year,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"\n  Portfolio running at http://127.0.0.1:{port}\n")
    app.run(host="0.0.0.0", port=port, debug=True)
