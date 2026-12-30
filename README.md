# New York Medical Cannabis Certification Guide

A responsive, informational single-article website with Streamlit and a standalone HTML version. It includes two local editorial images, one exact-match backlink in the article, semantic headings, metadata, Article JSON-LD, sitemap, robots and llms files.

## Deploy to Streamlit Community Cloud

1. Create a new GitHub repository and upload **all** files and folders, including the hidden `.streamlit/config.toml` file and the `static/` directory. Do not upload just the ZIP file.
2. Open https://share.streamlit.io/ and create an app using the GitHub repository.
3. Select the main branch and `app.py` as the entry point. Python 3.12 is suitable.
4. Set an available app subdomain and deploy.

## Deployment URL

The intended Streamlit URL is `https://medical-marijuanas-card-ny.streamlit.app/`, used throughout the canonical metadata, social metadata, structured data, sitemap, robots and llms files. Choose `medical-marijuanas-card-ny` as your Streamlit app subdomain, subject to availability. The URL is not verified as a live deployment. If the actual deployment URL differs, replace the address in `index.html`, `sitemap.xml`, `robots.txt`, and `llms.txt`, run `python sync_static.py`, and commit the changes.

## Files served by Streamlit

The root app renders the article using Streamlit's supported HTML element. Static serving is enabled in `.streamlit/config.toml`.

| File | Deployment path |
|---|---|
| App | `/` |
| Standalone HTML | `/app/static/index.html` |
| Sitemap | `/app/static/sitemap.xml` |
| Robots | `/app/static/robots.txt` |
| LLM guidance | `/app/static/llms.txt` |

Streamlit serves these files at the **app/static** prefix; it does not provide arbitrary root-path routing or a supported custom head metadata API for its app shell. The included HTML has canonical, social metadata and Article JSON-LD, but the Streamlit-rendered app root does not inherit that full head. The static robots file is not equivalent to a standard site-root /robots.txt, and search engines may ignore it. Likewise, /app/static/llms.txt is not the conventional root location. Sitemap submission and indexing are not guaranteed. For full conventional technical SEO, use the standalone HTML and root SEO files on a static web host (and update the URL, asset paths and sitemap directive for that host).

## Local preview

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

You can also open the repository's `index.html` in a browser directly for a standalone preview. After updating the HTML or SEO files, run `python sync_static.py` to regenerate the static copies.

## Editorial notes

The article is informational, not a medical or legal recommendation. Rules were checked against New York Office of Cannabis Management guidance and CDC cannabis safety information. Illustrations are AI-generated and do not depict actual patients or practitioners.

Backlink: the exact anchor text “medical marijuanas card NY” points to `https://medcert.us/new-york/` once in the article. The contents panel uses only same-page anchors.
