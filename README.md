<div align="center">

# CORONA SCOPE

**An interactive Streamlit web application for monitoring, exploring, analysing and visualising global COVID-19 statistics, with user authentication, interactive dashboards, AI assistance and personalised account management.**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-red.svg)](https://streamlit.io/)
[![Database](https://img.shields.io/badge/Database-SQLite-blue.svg)](https://www.sqlite.org/)

[>Demonstration Video.](https://livemdxac-my.sharepoint.com/:v:/g/personal/fk523_live_mdx_ac_uk/IQBdwVOXEssjQq7CpFssTfLyAXC3WnzAFIE4xFK8grRGDmc)

<img width="850" height="485" alt="Screenshot 2026-12-18 011724" src="https://github.com/user-attachments/assets/6046c5b4-1da4-4dbb-8cb0-84034d24141b" />
        SCREENSHOT OF THE DASHBOARD PAGE.
        
</div>

---

## About

**Corona Scope** is a COVID-19 monitoring and data visualisation application developed using Python and Streamlit. It provides an interactive platform for exploring COVID-19 statistics across different countries.

The application retrieves information from the **disease.sh API**, processes the data using Pandas and presents it through interactive dashboards, charts and geographical visualisations.

Users can explore statistics, compare countries, manage their accounts, interact with an AI assistant and download reports for further analysis.

The application is designed for students, researchers, data analysts and individuals interested in understanding COVID-19 statistics and their geographical distribution.

## Features

- **User Authentication:** Provides registration and login functionality. User passwords are protected using bcrypt hashing.

- **SQLite Database:** Stores and manages user account information and application records using SQLite.

- **COVID-19 Data Explorer (`1_Data.py`):** Allows users to explore, filter and examine available COVID-19 statistics.

- **Interactive Dashboard (`2_Dashboard.py`):** Displays COVID-19 statistics through graphical representations, comparisons and summary metrics.

- **Data Management (`3_Manage.py`):** Provides functionality for managing application records, including adding, editing and deleting information.

- **AI Assistant (`4_Ask_AI.py`):** Provides an interactive interface where users can ask questions and receive AI-supported responses.

- **Geographical Visualisation:** Displays COVID-19 information through a world map, helping users understand the geographical distribution of cases.

- **Data Export:** Supports downloading available information in CSV, Excel and PDF formats.

- **User Profile Management (`5_Profile.py`):** Allows users to manage their personal profile information, username and profile picture.

- **Account Settings (`6_Settings.py`):** Provides account management and application customisation options, including password management, theme preferences and other available settings.

- **Theme Customisation:** Allows users to personalise the application's appearance through different colour and theme options.

## Tech Stack

| Area | Tools |
|---|---|
| Programming Language | Python 3.13.14 |
| Web Application | Streamlit |
| Database | SQLite (`sqlite3`) |
| Data Processing | Pandas, NumPy |
| Data Visualisation | Plotly, Matplotlib |
| External Data | disease.sh API, Requests |
| Authentication | bcrypt |
| Excel Export | OpenPyXL |
| PDF Generation | ReportLab |
| AI Integration | Groq AI /  OpenAI|
| Version Control | Git and GitHub |

## Data Source

Corona Scope retrieves COVID-19 statistics using the disease.sh API.

**API Source:**

https://disease.sh/v3/covid-19/countries

The API provides information about COVID-19 cases, deaths, recoveries and other country-related statistics.

The retrieved information is processed using Python and Pandas before being displayed through the application's dashboards and visualisations.

## Getting Started

**Prerequisites:**

- Python 3.11 or later.
- Git.
- An internet connection for retrieving API data.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/faithgeorgekif08-gth/CST1510_CW2.git
```

**2. Navigate to the project directory**

```bash
cd CST1510_CW2
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run Main.py
```
The application should open automatically in your default web browser.

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register:** Open the application and create an account using the registration form.
2. **Log In:** Enter your registered username and password to access the application.
3. **Explore Data:** Navigate to the Data page to examine and filter available COVID-19 information.
4. **View Dashboard:** Open the Dashboard to explore statistical summaries, graphical representations and geographical distributions.
5. **Manage Records:** Use the Manage page to add, update or delete available records.
6. **Ask AI:** Access the AI Assistant to interact with the application through questions and AI-supported responses.
7. **Manage Profile:** Open the Profile page to view and customise personal account information and profile pictures.
8. **Customise Settings:** Access the Settings page to manage account preferences, password options and application appearance.
9. **Export Reports:** Download available information in CSV, Excel or PDF formats.

   
<img width="943" height="449" alt="Screenshot 2026-12-17 175534" src="https://github.com/user-attachments/assets/2ae02b36-20ae-44e8-b2cd-c118460f5c26" />
            LOGIN PAGE SCREENSHOT

   
<img width="934" height="458" alt="Screenshot 2026-12-18 101230" src="https://github.com/user-attachments/assets/c2959537-c0c0-4331-b280-bf8dadf6006a" />
            ASK AI PAGE SCREENSHOT


## Project Structure

```text
CST1510_CW2/
│
├── Main.py
├── Auth.py
├── Fetch_data.py
├── Load_data.py
│
├── app_model/
│   ├── __init__.py
│   ├── db.py
│   ├── schema.py
│   ├── session.py
│   ├── users.py
│   ├── theme.py
│   └── profile.py
│
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   ├── 4_Ask_AI.py
│   ├── 5_Profile.py
│   └── 6_Settings.py
│
├── DATA/
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Description of Main Components

| File/Folder      | Purpose                                                                |
|------------------|------------------------------------------------------------------------|
| Main.py          | Main entry point of the application.                                   |
| Auth.py          | Handles authentication-related functionality.                          |
| Fetch_data.py    | Retrieves COVID-19 information from the external API.                  |
| Load_data.py     | Processes and loads the retrieved information.                         |
| app_model/       | Contains database, session, user, theme and profile-related functions. |
| pages/           | Contains the different application interfaces.                         |
| DATA/            | Stores application data and related files.                             |
| requirements.txt | Lists the Python dependencies required to run the application.         |
| .gitignore       | Specifies files and folders that should not be tracked by Git.         |

## Security

Corona Scope incorporates security measures to help protect user information.

- **Password Protection:** Passwords are hashed using bcrypt rather than being stored as plain text.
- **Authentication:** Registration and login functionality controls access to the application.
- **Database Security:** Parameterised SQL queries help reduce the risk of SQL injection.
- **Session Management:** Streamlit session state maintains user login information during application interactions.
- **Sensitive Information:** API keys and credentials should be stored securely and excluded from public repositories using `.gitignore`.

## Deployment

The application can be deployed using **Streamlit Community Cloud**, allowing users to access it through a web browser.

The deployment process involves:

1. Uploading the project repository to GitHub.
2. Connecting the repository to Streamlit Community Cloud.
3. Selecting `Main.py` as the application entry point.
4. Configuring any required secrets.
5. Deploying the application.

**Live Application:** https://cst-1510-cw2-corona-scope.streamlit.app/

## Author

**Faith George Kifaluka**

**Student ID:** M01077916

**Programme:** BSc Artificial Intelligence and Data Science

Made for **CST 1510**
**GitHub Repository:**

https://github.com/faithgeorgekif08-gth/CST1510_CW2

## Acknowledgements

- **Data Source:** [disease.sh API](https://disease.sh/) for providing COVID-19 statistics.
- **Web Framework:** [Streamlit](https://streamlit.io/).
- **Data Processing:** [Pandas](https://pandas.pydata.org/) and [NumPy](https://numpy.org/).
- **Visualisation:** [Plotly](https://plotly.com/) and [Matplotlib](https://matplotlib.org/).
- **Database:** [SQLite](https://www.sqlite.org/).
- **Generative AI:** ChatGPT was used as a supporting tool for debugging, understanding Python code, developing selected application features and improving project documentation.


