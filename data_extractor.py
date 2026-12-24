# Step 1 - Request data
# Step 2 - Accept and clean or transform data
# Step 3 - Save data in excel file.

# Import required libraries
import requests
import pandas as pd
from datetime import datetime
import time

# API Link
coingecko_api_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,tether&vs_currencies=usd,thb"

def request_to_api(api_url):
    """Request data to coingecko api and return response with json format"""
    response = requests.get(api_url)
    print(response.status_code) # status code = 200 means success

    if response.status_code != 200:
        print("Error! Cannot connect to API.")
        
    if response.status_code == 200:
        # preview the response data
        print(response.text)
        
        # convert data type as json to extract price data
        response = response.json()
        
        return response
    
    
def extract_data(response, cur_datetime):
    """Extract data from the response dictionary."""
    name_list = []
    usd_price_list = []
    thb_price_list = []
    for key in response.keys():
        # extract name and store in name list
        name_list.append(key)
        # extract price
        price = response.get(key)
        # extract usd and thb from price
        usd_price = price.get('usd')
        thb_price = price.get('thb')
        
        # store usd and thb prices in the lists
        usd_price_list.append(usd_price)
        thb_price_list.append(thb_price)
    
    # Create a dataframe (table)
    # Create a dictionary
    data = {"Name":name_list,
            "USD_Price":usd_price_list,
            "THB_Price":thb_price_list}
    
    #print(data)
    df = pd.DataFrame(data)
    
    # Add extracted datetime to the dataframe
    df["Extracted Datetime"] = cur_datetime
    
    return df


def save_as_excel(df, file_dt_string):
    """Export as excel file"""
    df.to_excel(f"Output {file_dt_string}.xlsx", index=False)
    print("File is saved.")
    

################# Main #######################

def main():
    # Get current date time
    current_datetime = datetime.now()
    # convert to string format to use as filename
    current_datetime_str = current_datetime.strftime("%Y-%m-%d %H-%M-%S")

    # Step 1 - Get data
    my_response = request_to_api(api_url=coingecko_api_url)
    # Step 2 - Extract & transform data as dataframe
    out_df = extract_data(response=my_response, cur_datetime=current_datetime)
    # Setp 3 - Save as excel file
    save_as_excel(df=out_df, file_dt_string=current_datetime_str)

if __name__=="__main__":
    while True:
        main()
        time.sleep(60)
