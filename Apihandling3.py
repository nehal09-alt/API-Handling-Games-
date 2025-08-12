import requests
def get_joke():
    url = "https://api.freeapi.app/api/v1/public/randomjokes/joke/random"
    response = requests.get(url)
    data = response.json()

    if ["success"] and "data" in data :
        jokes_data = data["data"]
        cotegories_data = jokes_data["content"]
        return cotegories_data 
    else :
        raise Exception("Failed to crack A jokes")
    
    

def main():
    try :
        cotegroies_data = get_joke()
        print(f"JOkes : {cotegroies_data}")
    except Exception as e :
        print(str(e))

if __name__== "__main__":
    main()