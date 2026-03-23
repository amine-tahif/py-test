import requests
from colorama import init, Fore, Style

# Initialize colorama for Windows
init()

def fetch_quote():
    # We swapped the URL to a more reliable free API
    url = "https://dummyjson.com/quotes/random"
    try:
        response = requests.get(url) # Removed verify=False as it's not strictly needed here
        if response.status_code == 200:
            data = response.json()
            # DummyJSON returns the text inside the 'quote' key
            print(Fore.GREEN + Style.BRIGHT + f"\"{data['quote']}\"")
            print(Fore.CYAN + f"- {data['author']}" + Style.RESET_ALL)
        else:
            print(Fore.RED + "Could not fetch a quote today.")
    except Exception as e:
        print(Fore.RED + f"An error occurred: {e}")

if __name__ == "__main__":
    print(Fore.YELLOW + "Fetching your daily quote..." + Style.RESET_ALL)
    fetch_quote()