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
| Bio, interests, education, skills, experience, accomplishments, projects, publications, social links | `data/profile.yaml` |
| Blog posts | `content/posts/<slug>/post.md` + `meta.yaml` (title, date, tags) + `images/` |
| Bucket list | `content/pages/bucket_list.md` |
| Avatar, project images, résumé | `assets/` |
| Page layouts | `app_pages/*.py` (navigation is in `app.py`) |

To add a post, create a new folder under `content/posts/` with a `post.md` and a `meta.yaml`.
To show a résumé download on the Contact page, add the PDF to `assets/` and set `resume:` in `data/profile.yaml`.
