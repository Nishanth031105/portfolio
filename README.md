# Nishanth P — Portfolio

Monochrome, single-page portfolio built with Flask, HTML and CSS.

## Run locally

```bash
pip install -r requirements.txt
python3 app.py
```

Open http://127.0.0.1:5000

## Edit content

Everything is in **`data.py`**. Search for `TODO` to find the blanks
(about, email, phone, education, skills, project highlights, experience).
Empty fields and empty sections are hidden automatically.

- **Photo:** save a portrait as `static/img/profile.jpg` (shown in grayscale). Without it, the hero shows "NP".
- **Certificates:** drop images into `static/certificates/`. The file name becomes the caption.
- **Résumé PDF:** put `resume.pdf` in `static/` and set `"resume_pdf": "resume.pdf"` in `data.py`.

## Deploy (Vercel)

`vercel.json` is already set up.

1. Push this folder to a new GitHub repo.
2. On vercel.com → Add New → Project → import the repo → Deploy (no settings to change).

Or from the terminal: `npm i -g vercel && vercel --prod`.
