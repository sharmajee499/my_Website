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
| Bio, interests, education, skills, experience, accomplishments, projects, publications, social links | `assets/content/profile/profile.yaml` |
| Blog posts | `assets/content/posts/<slug>/post.md` + `meta.yaml` (title, date, tags) + `images/` |
| Bucket list | `assets/content/pages/bucket_list.md` |
| Avatar, project images, résumé | `assets/` (top level and `assets/projects/`) |
| Page layouts | `app_pages/*.py` (navigation is in `app.py`) |

To add a post, create a new folder under `assets/content/posts/` with a `post.md` and a `meta.yaml`.
To show a résumé download on the Contact page, add the PDF to `assets/` and set `resume:` in `assets/content/profile/profile.yaml`.
