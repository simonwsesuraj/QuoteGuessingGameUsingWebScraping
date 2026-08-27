import requests

from bs4 import BeautifulSoup
from time import sleep
from random import choice

class QuoteGuessingGame:
    def __init__(self):
        self.all_quotes = []
        self.base_url = "http://quotes.toscrape.com/"
        self.url = "/page/1"

    def get_data(self):
        while self.url:
            try:
                response = requests.get(f"{self.base_url}{self.url}")
                # print(response.status_code)
                soup = BeautifulSoup(response.text,'html.parser')
                quotes = soup.find_all(class_='quote')

                for quote in quotes:
                    self.all_quotes.append({
                        "text":quote.find(class_='text').get_text(),
                        "author":quote.find(class_='author').get_text(),
                        "link":quote.find("a")["href"]
                    })

                next_button = soup.find(class_="next")
                self.url = next_button.find('a')["href"] if next_button else None
                sleep(2)
            except Exception as e:
                print(e)


    def display_quotes(self):
        for index,quote in enumerate(self.all_quotes,start=1):
            print("\n","="*60)
            print(f"Quote:{index}")
            print("\n","="*60)
            print(f"Text    :{quote['text']}")
            print(f"Author  :{quote['author']}")
            print(f"Bio-Link:{quote['link']}")


    def guess(self):
        quote = choice(self.all_quotes)
        # print(f"Answer:{quote['author']}")
        remaining_guesses = 4
        print(f"Her's quote  :{quote['text']}")

        guess = ''

        while guess.lower()!=quote['author'].lower() and remaining_guesses>0:

            guess = input(f"Who said this quote?Guesses remaing: {remaining_guesses}\n")
            remaining_guesses-=1

            if guess.lower() == quote['author'].lower():
                print("CONGRADULATIONS!!! YOU GOT IT RIGHT.")
                break
            

            elif remaining_guesses == 3:
                response = requests.get(f"{self.base_url}{quote['link']}")
                soup = BeautifulSoup(response.text,'html.parser')
                dob = soup.find(class_='author-born-date').get_text()
                place = soup.find(class_='author-born-location').get_text()
                print(f"Here's the hint: The author was born on{dob}{place}")

            elif remaining_guesses == 2:
                print(f"Here's the hont: The autor first name is {quote['author'][0]}")
            elif remaining_guesses == 1:
                last_initial = quote["author"].split(" ")[1][0]
                print(
                    f"Here's a hint: The author's last name starts with: {last_initial}")
    
            else:
                print(
                     f"Sorry, you ran out of guesses. The answer was {quote['author']}")




        


obj = QuoteGuessingGame()
obj.get_data()
# obj.display_quotes()
obj.guess()