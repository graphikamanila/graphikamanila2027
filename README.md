# Graphika Manila 2027 website

Static site for https://2027.graphikamanila.com.

- `site/` is the website exactly as it is served.
- `tools/` holds the scripts that generate the speaker, About and Terms pages from the homepage's header, footer and styles.
- Every push to `main` that changes `site/` uploads the changed files to the subdomain through GitHub Actions (`.github/workflows/deploy.yml`), using the cPanel API over HTTPS with the `CPANEL_TOKEN` repository secret. Running the workflow by hand uploads the whole site.