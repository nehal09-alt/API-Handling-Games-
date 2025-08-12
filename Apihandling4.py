import requests

def random_quote():
    url = ("https://api.freeapi.app/api/v1/public/quotes/quote/random")
    response = requests.get(url)
    data = response.json()
     
    if ["success"] and "data" in data :
        quote_data = data["data"]
        author_quote = quote_data["author"]
        author_content =quote_data["content"]
        return author_quote , author_content
    else :
        raise Exception("Failed to Print Quote ..")
    
def main():
    try :
        author_quote , author_content = random_quote()
        print(f"Author Name : {author_quote}\nQuote : {author_content}")
    except Exception as e :
        print(str(e))

if __name__ == "__main__":
    main()
