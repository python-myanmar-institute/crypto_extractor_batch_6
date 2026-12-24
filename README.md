# Cryptocurrency Price Data Extraction

## Project Overview
This Python script extracts cryptocurrency prices from the [CoinGecko API](https://www.coingecko.com/), transforms the data into a Pandas DataFrame, and exports the results to Excel files.

The script automatically collects Bitcoin, Ethereum, and Tether prices in USD and THB every 60 seconds.

## Data Extraction Workflow
1. **Request Data** – Connect to the CoinGecko API and retrieve cryptocurrency price data in JSON format.
2. **Extract & Transform Data** – Extract cryptocurrency names and prices, organize them into a Pandas DataFrame, and add the extraction date and time.
3. **Save Data** – Export the extracted data into an Excel file with a timestamp in the filename.

## Technologies & Libraries
- Python
- Requests – API requests
- Pandas – Data extraction and transformation
- OpenPyXL – Excel file export engine
- Datetime – Timestamp management
- Time – Set the extraction interval

## Installation
Create a virtual environment.

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the Python script:

```bash
python data_extractor.py
```

The script will automatically:
- Request cryptocurrency prices from the CoinGecko API.
- Process and transform the response data.
- Generate an Excel file.
- Repeat the extraction process every 60 seconds.

## Output Example

**Excel filename:** `Output 2026-12-24 20-30-00.xlsx`

| Name | USD_Price | THB_Price | Extracted Datetime |
|---|---:|---:|---|
| bitcoin | 90000 | 2900000 | 2026-12-24 20:30 |
| ethereum | 3000 | 97000 | 2026-12-24 20:30 |
| tether | 1 | 32 | 2026-12-24 20:30 |

*Note: Prices above are illustrative examples.*

## Author
Python Myanmar Institute
