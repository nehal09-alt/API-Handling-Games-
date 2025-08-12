import requests

def stocks():
    url = "https://api.freeapi.app/api/v1/public/stocks/stock/random"
    response = requests.get(url)
    data = response.json()

    if data ["success"] and "data" in data :
        stocks_data = data["data"]
        stocks_name = stocks_data["Name"]
        stocks_cap = stocks_data["MarketCap"]
        stocks_price = stocks_data["CurrentPrice"]
        return stocks_name ,stocks_cap , stocks_price 
    else :
        raise Exception("Failed to fetch data ")
    
def main():
    try :
        stocks_name ,stocks_cap , stocks_price =stocks()
        print(f"Name of Stocks  : {stocks_name} \n Market Capital of stocks : {stocks_cap} \n Stck Price : {stocks_price}")
    except Exception as e :
        print(str(e))
if __name__ == '__main__':
    main()