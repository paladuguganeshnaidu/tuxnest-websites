# TuxNest websites

Production source for the TuxNest websites, owned by **paladuguganeshnaidu**.

| Source directory | Existing Cloudflare Pages project | Live URL |
| --- | --- | --- |
| `sites/tuxnest` | `tuxnest` | https://tuxnest.pages.dev/ |
| `sites/tuxnestdesktop` | `tuxnestdesktop` | https://tuxnestdesktop.pages.dev/ |
| `sites/tuxnestforvscode` | `tuxnestforvscode` | https://tuxnestforvscode.pages.dev/ |

Each directory is a complete static deployment including HTML, CSS, JavaScript, original media, crawler references, public IndexNow verification files, response headers and applicable redirects. No build step is required.

## UI/UX reference preview

The independent [UI/UX preview](ui-ux-preview/README.md) contains 14 frontend-only demo routes, a central dashboard, comparison views and six responsive viewport selectors. It does not call any real model, execute commands, connect accounts or replace a production website. Its source, validation evidence and known limitations are kept together at the repository root.

Production source remains in `sites/`; the existing deployment workflow continues to handle the configured production projects. During the Desktop deployment, the workflow copies the standalone preview to `https://tuxnestdesktop.pages.dev/ui-ux-preview/` without changing the product homepage.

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
