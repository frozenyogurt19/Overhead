
How im gonna use the aircraft data:-

> (1) Which endpoint will you call, and how do you limit it to Spain?

    - Query with bounding box covering mainland Spain + Balearics: https://opensky-network.org/api/states/all?lamin=35.9&lomin=-9.5&lamax=44.0&lomax=4.5

    - The values are mapping the coordinates box 
        lamin = 35.9   (south, Tarifa)
        lamax = 44.0   (north, Galicia coast)
        lomin = -9.5   (west, Galicia coast)
        lomax = 4.5    (east, Menorca)

        >> So, area of box  = 8.1 × 14 = 113 sq degrees


> (2) How does authentication work?
    - Log in to your OpenSky account and visit the Account page.

    - Create a new API client and retrieve your client_id(username) and client_secret (password).

    - Exchange these for an access token, then pass it as a Bearer token on every request

    NOTE: client_secret goes in .env 

> (3) What are the limits for logged-in vs anonymous users?
    
    - looged in gives my upto 1 hr past data 
    - if i want live data, i get update every 5 secs
    - i have 4k api credits per day 
   
    >> 113 sq degrees so 100–400 band so each request = 3 credits. 4k / 3 = 1333 requests allowed per day.

    >> On continuous streaming live data, I request every ~65 seconds (86400 sec / 1333 requests)

> (4) Pick some state-vector fields useful for predicting arrival time, and say why each helps.

    - icao24 (unique identifier)
    - velocity  
    - time_position (timestamp of plane)
    - latitude and longitude 
    - baro_altitude 
    - vertical_rate (acending /decending)
    - on_ground
    - true_track (if flying toward BCN)

> (5) Where will the output go (screen, CSV or JSON), and why?

    - csv, as its easy to read, append, easy to work with pandas (data tables library).