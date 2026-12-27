import os
from dotenv import load_dotenv
import requests
import time
import csv
import os

# Script to fetch flight data


TOKEN_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"

# Bounding box covering mainland Spain + Balearics
SPAIN_BOX = "https://opensky-network.org/api/states/all?lamin=35.9&lomin=-9.5&lamax=44.0&lomax=4.5"



def load_secrets():
    # reads client_id(username) and client_secret(password) from .env
    # returns client_id , client_secret
    load_dotenv()
    client_id, client_secret = os.getenv("OPENSKY_CLIENT_ID"), os.getenv("OPENSKY_CLIENT_SECRET")

    if client_id is None:
        raise ValueError("OPENSKY_CLIENT_ID missing from .env")
    if client_secret is None:
        raise ValueError("OPENSKY_CLIENT_SECRET missing from .env")

    return client_id , client_secret

def get_token(client_id, client_secret):
    # sends them to OpenSky's auth server and get back an access token.

    # using POST request to send my id and secret to the opensky server and the SAME POST retuen the token. 

    # post ( found  on page https://openskynetwork.github.io/opensky-api/rest.html#authentication )
    r = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials", # lets the opensky know this particular post request is automatic (therefore 24/7)
            "client_id": client_id,
            "client_secret": client_secret,
        }
    )

    if r.status_code != 200 : #  success code (200)
        raise  ValueError("wrong id or secret")
    else:
        my_token =  r.json()["access_token"]  # r is just object , r.json() gives a dict so we can read field like  r.json()["key"]
        return my_token



def fetch_states(token):
    #call /states/all with your Spain box and the Bearer header, and get back JSON.
    
    # Getting info for spain box :-
    r2 = requests.get(SPAIN_BOX, headers= {"Authorization": f"Bearer {token}"})

    # errors handeled in main()
    if r2.status_code != 200 : #  success code (200)
        raise  ValueError(r2.status_code) # raise dosen't need return , fetch_states() stops automatically here
    else:
        return r2.json()

    

def parse_states(data):
    # turn each state vector (a plane list) into a row with named fields . (Q4 in notes.md)

    # state vector is a dict with the 2 keys, time and states. states is 2D array, planes vs values

    planes_list = data["states"]
    planes_list_filtered = []

    for plane in planes_list:


        planes_list_filtered.append({
                
            "icao24" : plane[0] , #(unique identifier)
            "time_position" : plane[3], #(timestamp of plane)
            "longitude"  : plane[5],
            "latitude"  : plane[6],
            "baro_altitude"  : plane[7],
            "on_ground" : plane[8],
            "true_track"  : plane[10],#(if flying toward BCN)
            "velocity"   : plane[9],
            "vertical_rate"  : plane[11]#(acending /decending)
            
            })

    return planes_list_filtered

        
        


def save_to_csv(rows): # csv simpler than df for this 24/7 run, we'll use df when we need to work with data 
    # append the rows to a CSV  with a fetch timestamp, and write the header only if the file is new.
    
    # check if csv esits/ header exixts
    csv_exists =  os.path.exists("data/planes.csv")


    #  write header if not exist 
    with open("data/planes.csv", "a", newline="") as file: 

        writer = csv.DictWriter(file, fieldnames=[ # header
                            
        "icao24",
        "time_position",
        "longitude",
        "latitude",
        "baro_altitude",
        "on_ground",
        "true_track",
        "velocity",
        "vertical_rate"
        
        ])

        # first run, header written  
        if not csv_exists:
            writer.writeheader()

        # write rows now that header exists
        writer.writerows(rows)  

        



     

def main():     # calls all func in order of load_secrets -> get_token -> fetch_states -> parse_states ->  save_to_csv

        
    client_id , client_secret = load_secrets()
    #print( client_id )

    token = get_token(client_id , client_secret)
    #  print( token )
    


    while True: # 24 / 7
  
    
        # token expires every 30 mins, so we use 401 err to mae a new one 
        try:
            all_states = fetch_states(token)
        except ValueError as error_name:
            print("error caught: ", error_name)
            if error_name.args[0] == 401: #new token
                token = get_token(client_id , client_secret) # new token
                all_states = fetch_states(token)
                print("new token used ")
            else: 
                raise
        
        # print( all_states )

        planes_list_filtered = parse_states(all_states)
        #print( planes_list_filtered )

        save_to_csv(planes_list_filtered)

        time.sleep(65) # wait 65 sec beteween each requets so we have daya spreadout  throughout 1 day
    
       



   

   
    

if __name__ == "__main__": # It lets a file work both as a script and as an importable module. When i run name is main() so i run the API call but when someone imports this file, name is the file name (fetch_flights.py) since they need the script's functions, not calling it.
    main()