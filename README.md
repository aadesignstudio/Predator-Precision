# Predator Precision prototype

Buy-flow concept for the Predator Precision David Beckham boot. Mobile only, private prototype.

- `index.html` is the built page. It is fully static: no build step, no dependencies.
- `source/build.py` generates `index.html` from the template and the NB Architekt glyph outlines in `source/assets/`. Run it from a folder that also holds the media files.
- Deploys on Vercel. `staging` is the branch to review on a phone; `vercel.json` and `robots.txt` keep it out of search engines.
