# Collecting the raw lists again

Run these in order from an empty working folder, with `../classify.py` on the Python path. They need `curl`, `git` and internet access.

```bash
export PYTHONPATH=/path/to/landscape/scripts; cp /path/to/landscape/scripts/collect/core.txt .
for f in /path/to/landscape/scripts/collect/[1-8]_*.py; do python "$f"; done
```

Then run `python library/landscape/scripts/build.py`. Raw downloads include paper summaries, which are copyrighted, so don't add them to this repo.
