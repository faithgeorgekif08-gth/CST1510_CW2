# Corona Scope

A web app that shows COVID-19 data to a logged-in user and lets the user see charts, graphs and maps on the data. The user can also ask any question to AI on the data.

Made for CST1510.

**Data:** | COVID 19 by country from the API, https://disease.sh/v3/covid-19/countries


## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API (Week 8)
python load_data.py         # put it in the database (Week 10)
streamlit run Main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it
(The file is placed in .gitignore, never to be uploaded) to be tested with `python -m pytest`.


## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves as`DATA/raw.csv` |
| `load_data.py` | copies the CSV into the database |
| `main.py`, `pages/` | the Streamlit app: Login/Register, Data, Dashboard, Manage, Ask AI, Profile, Settings |
| `app_model/db.py` | connects to the database |
| `app_model/schema.py` | creates the tables |
| `app_model/users.py` | password hashing, register, login, user SQL |
| `app_model/records.py` | read, search, add, edit and delete the data |
| `app_model/session.py` | remembers who is logged in |
| `app_model/ai.py` | asks the AI about the data |
| `app_model/Theme.py` | changes the appearence of the app |
| `tests/` | automatic checks |
| `requirements.txt`| all the needed modules to be installed |

### GitHub repository link
**Link:** |for the coursework, https://github.com/faithgeorgekif08-gth/CST1510_CW2

