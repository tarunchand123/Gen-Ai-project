# Currency Converter

A Streamlit currency converter with live rates, built on two LangChain tools.

## Problem statement
People need a quick way to convert an amount between currencies at current rates.

## Objectives
- Fetch live exchange rates from exchangerate-api
- Wrap the rate lookup and conversion as LangChain tools
- Provide a simple web interface

## Technologies and libraries
- Python, Streamlit
- LangChain Core tools
- Requests, python-dotenv
- [ExchangeRate-API](https://www.exchangerate-api.com)

## Features
- 30 currencies with a one-click swap
- Forward and reverse rates
- Rates cached for 1 hour, with manual refresh
- Optional per-session API key in the sidebar
- 3D styled interface

## Project structure
```
currency-converter/
├── main.py            # Streamlit UI
├── tools.py           # LangChain tools
├── styles.py          # CSS and HTML helpers
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation
Requires Python 3.12 (the version this was tested with). 

```bash
git clone https://github.com/<your-username>/currency-converter.git
cd currency-converter
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

```bash
cp .env.example .env      # Windows: copy .env.example .env
```
Then put your key in `.env`: `EXCHANGE_API_KEY`.

## How to run
```bash
streamlit run main.py
```

## Example usage
Enter an amount, choose **From** and **To** currencies, and the result updates on screen.

## Screenshots
Coming soon.

## Limitations
- Needs an internet connection and an ExchangeRate-API key
- The tools are called directly by the app; no LLM is involved
