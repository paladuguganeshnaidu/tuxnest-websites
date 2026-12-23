# TuxNest websites

Production source for the five TuxNest websites, owned by **paladuguganeshnaidu**.

| Source directory | Existing Cloudflare Pages project | Live URL |
| --- | --- | --- |
| `sites/tuxnest` | `tuxnest` | https://tuxnest.pages.dev/ |
| `sites/tuxnestdesktop` | `tuxnestdesktop` | https://tuxnestdesktop.pages.dev/ |
| `sites/tuxnestforvscode` | `tuxnestforvscode` | https://tuxnestforvscode.pages.dev/ |
| `sites/tuxnestssh` | `tuxnestssh` | https://tuxnestssh.pages.dev/ |
| `sites/tuxnestlinux` | `tuxnestlinux` | https://tuxnestlinux.pages.dev/ |

Four sites use static folders. Linux serves its HTML, reference files and UI assets from the `FILES` map in `_worker.js`. All outputs are checked in.

## Update the design and search index

Edit `src/styles/experience.css`, `src/js/tuxnest-ui.js` or `src/range.svg`. The small transparent penguin in `src/mascot.webp` comes from the owner's portfolio. Run the following after UI changes and after adding, renaming or retitling pages.

```sh
python3 scripts/refresh_ui.py
python3 scripts/validate_sites.py
```

The refresh command reuses the existing Tailwind layer, updates the presentation assets and derives a local index from each page's title and canonical URL. The search dialog opens from the header or Ctrl/Command + K. Each product starts with its own results. Choose All products to search the full suite. Queries stay in the browser. The older `refactor_ui.py` is a historical content migration that regenerates pages from an earlier commit. Use the refresh command for routine updates.

## Edit and publish

Edit the appropriate site directory, run `python3 scripts/validate_sites.py`, and push to `main`. GitHub Actions validates all sites, deploys each directory to its existing Cloudflare Pages project, and verifies the live responses. Pull requests run validation only. The workflow also supports manual dispatch.

Cloudflare Direct Upload projects cannot be converted to native Git integration in place. GitHub Actions keeps the current project names and production addresses while providing deployment on push.

## Deployment credential

The workflow uses the repository Actions secret `CLOUDFLARE_API_TOKEN`, with Cloudflare Pages Edit permission for the owning Cloudflare account. Never place this value in source code. The account ID is configured in the workflow; it is an identifier, not a credential. Configure the secret before expecting deployment jobs to succeed.

## Preview locally

Run `python3 -m http.server 8080 --directory sites/tuxnest` and open http://localhost:8080/. Replace the directory to preview Desktop or VS Code. Python's server does not apply Cloudflare `_headers` or `_redirects`; use a Cloudflare preview to test routing rules.

## Content maintenance

Keep each page's title, description, canonical URL and structured data consistent with visible content. Update `sitemap.xml`, `site-knowledge.json`, `llms.txt` and `llms-full.txt` when changing content. Released functionality and planned applications must remain distinguishable. Search engine indexing and AI citations are controlled by the respective engines.

## Recovery

The first complete source import matches the production deployments published on 17 November 2026. Existing project history remains available in Cloudflare for rollback. The `tuxnestdeskop` spelling-alias project is a separate existing redirect function and is not overwritten by this repository's deployment workflow.
