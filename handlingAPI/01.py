import requests
def fetch_product():
    url="https://api.freeapi.app/api/v1/public/randomproducts/product/random"
    response=requests.get(url)
    data=response.json()
    
    if data["success"] and "data" in data:
        product_data=data["data"]
        product_name=product_data["Name"]
        product_description=product_data["Description"]
        return product_name, product_description
    else:
        raise Exception("Failed to fetch product data")
    

def main():
    try:
        name, description = fetch_product()
        print(f"Product Name: {name}")
        print(f"Product Description: {description}")
    except Exception as e:
        print(str(e))
if __name__=="__main__":
    main()        
