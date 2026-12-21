# tools/build.py

Generates the template-based pages of kristinaperes.es as static HTML for GitHub Pages:
`index.html`, `sobre-la-autora/`, `contacto/`, `privacidad/`, `404.html`, `robots.txt`,
`llms.txt`, `sitemap.xml`.

The design and SEO/GEO layer (JSON-LD entity graph, AI-crawler robots.txt, llms.txt,
sitemap) are ported from the FastAPI template
[personal-site](https://github.com/kristinaperez/personal-site_optim_llms) into plain files,
because GitHub Pages serves static files only.

Edit the constants and text at the top of `build.py`, then run from the repo root:

    python3 tools/build.py .

Pages under `ai/`, `cac/` and `guias/` are hand-written and are not touched by the script.

**Note (2026-12-21):** `index.html` and `sitemap.xml` are now also edited by hand (offers section, new pages). Re-running `build.py` would overwrite those edits; update the script first or edit the files directly.
