import os
from dotenv import load_dotenv

# Script to fetch flight data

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
    pass

def fetch_states(token):
    #call /states/all with your Spain box and the Bearer header, and get back JSON.
    pass

def parse_states(data):
    # turn each state vector (a plain list) into a row with named fields . (Q4 in notes.md)
    pass

def save_to_csv(rows):
    # append the rows to a CSV with a fetch timestamp, and write the header only if the file is new.
    pass 

def main():
    # calls all func in order of load_secrets -> get_token -> fetch_states -> parse_states ->  save_to_csv
    client_id , client_secret = load_secrets()
    print( client_id )
    

if __name__ == "__main__": # It lets a file work both as a script and as an importable module. When i run name is main() so i run the API call but when someone imports this file, name is the file name (fetch_flights.py) since they need the script's functions, not calling it.
    main()