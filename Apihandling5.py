import requests


def file_name ():
    url= ("d2cb734c82759fe9214de763a711d4a6")
    response = requests.get(url)
    data = response.json()
    if["success"] and "data" in data :
        user_data= data["data"]
        user_name = user_data["name you want "]
        return user_name 
    else:
        raise Exception (f"i dont know")


def main():
    try :
        user_name = file_name ()
        print("Temperature : {temperature} , Weather : {weather}")
        
    except Exception as e:
        print(str(e))


if __name__=="__main__":
    main()