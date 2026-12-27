# JMF Media website

Website for [JMF Media - Joy Made Familiar Media](https://www.jmf.co.ke), a photography, videography, drone and design company in Nairobi, Kenya.

Built with Flask, Jinja2, SQLAlchemy and Tailwind CSS, and hosted with Phusion Passenger.

## Setup

1. Create a virtual environment and install dependencies:
   `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in the values. All credentials are read from the environment; none are stored in the code.
3. Create the database tables: `python create_db.py`
4. Run locally: `python app.py`
5. Rebuild the CSS after template changes: `npm install`, then
   `npx tailwindcss -i app/static/src/css/input.css -o app/static/src/css/output.css`

## Credits

Designed, developed and maintained by **[Chacha Technologies](https://chacha.ke)** (Chacha Technologies Limited). See [AUTHORS](AUTHORS).

Photos, videos, logos and brand assets belong to JMF Media and are not covered by the code licence.

## Media

Media files are not included in this repository. Place them in `app/static/img/` (including `favicon_io/`, `logo/`, `clients/` and `images/`) and `app/static/videos/` at the paths the templates reference.

## Licence

Code is released under the [MIT License](LICENSE). Keep the copyright notice and the file headers in any copy or substantial portion of the code.
