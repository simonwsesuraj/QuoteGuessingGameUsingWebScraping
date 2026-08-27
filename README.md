# Quote Guessing Game

A simple Python web scraping project that collects quotes and author information from [Quotes to Scrape](http://quotes.toscrape.com/) and turns the data into an interactive guessing game.

## Features

* Scrapes quotes from multiple pages.
* Extracts quote text, author name, and author profile link.
* Handles pagination automatically.
* Stores scraped data using Python lists and dictionaries.
* Randomly selects a quote for the guessing game.
* Gives the player 4 attempts to identify the author.
* Provides progressive hints:

  * Author's birth date and location
  * First-name initial
  * Last-name initial
* Uses exception handling for scraping errors.

## Technologies Used

* **Python**
* **Requests** – HTTP requests
* **BeautifulSoup** – HTML parsing and web scraping
* **Random** – Random quote selection
* **Time** – Request delay using `sleep()`

## Project Structure

```text
QuoteGuessingGame/
│
├── main.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/QuoteGuessingGame.git
```

Navigate to the project:

```bash
cd QuoteGuessingGame
```

Install the required packages:

```bash
pip install requests beautifulsoup4
```

## Run the Project

```bash
python main.py
```

## How It Works

```text
Website
   ↓
Requests
   ↓
BeautifulSoup
   ↓
Extract Quotes & Authors
   ↓
Store Data
   ↓
Random Quote Selection
   ↓
User Guesses Author
   ↓
Hints
   ↓
Result
```

## Example

```text
Here's the quote:

“The world as we have created it is a process of our thinking...”

Who said this quote?
Guesses remaining: 4:
```

If the answer is incorrect, the game provides hints to help identify the author.

## Learning Objectives

This project helps practice:

* Python Object-Oriented Programming
* Classes and objects
* Web scraping
* HTML parsing
* Lists and dictionaries
* Loops and conditional statements
* Exception handling
* Random data selection
* Pagination
* Working with web requests

## ScreenShot
![Quote Guessing Game](https://github.com/simonwsesuraj/QuoteGuessingGameUsingWebScraping/blob/4a9f6392f52cb37a41243c94db58e880e4be6ed8/images/image.png)

## Disclaimer

This project is created for **educational and practice purposes** to learn Python web scraping and basic game development.
