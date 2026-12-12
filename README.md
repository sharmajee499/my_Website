# Sandesh Sharma: personal website (Hugo Blox)

Built with [Hugo](https://gohugo.io/) and [Hugo Blox](https://hugoblox.com/), deployed on Netlify.

## Run locally

Needs Hugo extended (version in `hugoblox.yaml`), Go, and Node.js with pnpm.

```bash
pnpm install
hugo server
```

## Where things live

| What | Where |
| --- | --- |
| Bio, education, experience, accomplishments, social links | `data/authors/me.yaml` |
| Home page sections and their order | `content/_index.md` |
| Blog posts | `content/blog/<slug>/index.md`, with `featured.*` and `images/` |
| Projects | `content/projects/<slug>/` |
| Publications | `content/publications/<slug>/` |
| Bucket list | `content/bucket-list.md` |
| Site name, colors, fonts, features | `config/_default/params.yaml`, `data/fonts/rose.yaml` |
| Menu | `config/_default/menus.yaml` |
| Avatar, About background, favicon | `assets/media/authors/me.jpg`, `assets/media/background.jpg`, `assets/media/icon.png` |
