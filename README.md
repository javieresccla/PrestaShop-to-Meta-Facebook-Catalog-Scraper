# 🛒 PrestaShop to Meta (Facebook) Catalog Scraper

This is a little script I wrote a while ago that I decided to refactor and share, just in case it helps someone in a similar situation.

## 📖 The story behind this script
It all started with an emergency at work. The Facebook Pixel started failing and wasn't correctly importing our online store's product catalog into Meta. 

While the marketing team was trying to solve the technical issue with the integration, we needed to keep our dynamic ads running. As a workaround, I decided to put my (then recent) web scraping knowledge to the test. I wrote this script to extract all the products from the store and automatically generate the structured CSV file that Meta requires for manual catalog uploads. And it worked perfectly!

## 🚀 What does this script do?
- Automatically navigates a **PrestaShop** store using **Selenium** and Firefox.
- Accepts the cookie banner.
- Opens each product in a new tab to extract specific details (ID, title, description, price, image, etc.).
- Saves everything into a formatted `datos.csv` file, ready to be imported directly into Meta Business Manager.

> **💡 Note:** The CSS and XPath selectors used in this script (like `.current-price-value` or `.product_title`) are specifically tailored for **PrestaShop 1.7+** default structures (Classic theme and derivatives). 

## 🛠️ Prerequisites

You will need to have the following installed on your machine:
- [Python 3.x](https://www.python.org/)
- [Mozilla Firefox](https://www.mozilla.org/en-US/firefox/new/) browser

## ⚙️ Installation and Usage

1. **Clone or download this repository** to your computer.
2. **Create and activate a virtual environment** (Highly recommended, especially on Linux, to avoid the `externally-managed-environment` error):
   ```bash
   python3 -m venv my_env
   source my_env/bin/activate  # On Windows use: my_env\Scripts\activate
