# Sandesh Sharma — Streamlit site

Streamlit version of the Hugo/R Markdown site that lives in the rest of this repo.

## Run locally

```bash
cd streamlit_app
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

## Migration tools

`tools/convert_posts.py` converts the rendered blogdown HTML under `content/post/` into Markdown
(math kept as `$...$`, images copied next to each post). `tools/extract_profile.py` pulled
`data/profile.yaml` out of the Hugo front matter. Both were run once; you don't need them to run the app.
