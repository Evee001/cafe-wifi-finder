# Cafe & Wifi Finder

A small Flask site that lists cafes that are good for working: coffee, wifi and power-socket ratings, opening hours and a map link for each.

**Live demo:** https://cafe-wifi-finder-enoch.vercel.app/cafes

The hosted demo is read-only, because Vercel's file system can't be written to. Run it locally to add your own cafes through the form.

## Features

- Cafe table rendered from a CSV file with Jinja templates
- Add-a-cafe form with Flask-WTF validation (required fields, valid URL, rating dropdowns)
- Bootstrap 5 styling through Bootstrap-Flask

## Run it locally

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Built with:** Python, Flask, Flask-WTF, WTForms, Bootstrap 5.
