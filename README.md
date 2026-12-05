# Ling Wang's academic homepage

[Visit the website](https://lwmath.github.io/)

This repository contains the Jekyll source for my academic homepage, including publications, talks, teaching materials, notes, and CV. GitHub Pages publishes the site from `master`.

## Update the site

| Content | Source |
| --- | --- |
| Homepage biography | [`_pages/about.md`](_pages/about.md) |
| Publications | [`_data/publications.yml`](_data/publications.yml) |
| Talks | [`_data/talks.yml`](_data/talks.yml) |
| CV | [`_pages/cv.md`](_pages/cv.md) and [`files/CV_lw.pdf`](files/CV_lw.pdf) |
| Teaching | [`_pages/teaching.md`](_pages/teaching.md) and [`Teaching/`](Teaching/) |
| Study notes | [`_pages/notes.md`](_pages/notes.md) and [`files/`](files/) |
| Main navigation and sitemap | [`_data/navigation.yml`](_data/navigation.yml) |
| Author profile and site settings | [`_config.yml`](_config.yml) |

The homepage and archive both use the same talks data. Keep dates in `YYYY-MM-DD` format and add `end_date` for multi-day events. The publication page and homepage share the same publications data. See [the repository guide](AGENTS.md) for field conventions.

The singular `/publication/`, legacy `/teachings/`, and old CV addresses redirect to the current pages. Example content inherited from the template is kept for reference and excluded from search indexing.

## Preview and verify

With Ruby and Bundler installed, run:

```sh
bundle install
bundle exec jekyll serve
```

Open [the local preview](http://localhost:4000/). To check the generated output locally, run `bundle exec jekyll build --safe`, then `python3 scripts/check_built_site.py`. The check also runs in GitHub Actions. Review affected pages before pushing and check the [Pages deployment](https://github.com/lwmath/lwmath.github.io/actions) afterward. When changing source files under `assets/js/`, install the Node dependencies with `npm install` and rebuild the served bundle with `npm run build:js`.

The site is based on [AcademicPages](https://github.com/academicpages/academicpages.github.io), a fork of [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes). See [LICENSE](LICENSE).
