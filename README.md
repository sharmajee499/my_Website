# Sandesh Sharma — Streamlit site

Streamlit version of the Hugo/R Markdown site (the Hugo source is on `master`).

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Where things live

| What | Where |
| --- | --- |
| Bio, interests, education, skills (with icons), experience, accomplishments, projects, publications, social links | `assets/content/profile/profile.yaml` |
| Blog posts | `assets/content/posts/<slug>/post.md` + `meta.yaml` (title, date, tags) + `images/` |
| Bucket list | `assets/content/pages/bucket_list.md` |
| Avatar and project images | `assets/images/` (project images in `assets/images/projects/`) |
| Résumé | `assets/` |
| Home page sections (About, Skills, Experience, …) | `sections.py`, in the order set in `app_pages/home.py` |
| Other pages | `app_pages/blog.py`, `app_pages/bucket_list.py` (navigation is in `app.py`) |
| Site icon (tiger) | `assets/images/tiger.png`, plus `tiger-dark-mode.png` for dark mode |

To add a post, create a new folder under `assets/content/posts/` with a `post.md` and a `meta.yaml`.
To show a résumé download on the Contact page, add the PDF to `assets/` and set `resume:` in `assets/content/profile/profile.yaml`.
