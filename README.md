# Shell Egypt – Home Gym Equipment Web Scraping

## Project Overview
This project collects home gym equipment product data from the Shell Egypt website using Python.

The collected data is cleaned, organized, and analyzed using Pandas.

## Website
https://www.shellegypt.com/home-gym-equipment-shop

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- CSV

## Data Collected
The scraper extracts the following information:
- Product Description
- Product Price (EGP)
- Availability
- Product Image URL
- Product URL

## Pagination
The scraper collects products from multiple pages.

## Data Analysis and Filtering
Pandas is used to filter products based on:
- Products priced above 5,000 EGP.
- Products priced between 500 and 5,000 EGP.
- Available and out-of-stock products.
- Products containing "Dumbbell".
- Products containing "Weight" or "Bar".
- The 5 most expensive products.
- The 5 cheapest products.

## Data Cleaning
- Checked for duplicate product links.
- Checked for duplicate rows.
- Checked for missing values.

No duplicate records or missing values were found in the collected dataset.

## Output Files
The project generates CSV files containing the scraped data and filtered results.

## How to Run
1. Install the required libraries:
   `pip install requests beautifulsoup4 pandas`
2. Run the Python script:
   `python shellegypt.py`

