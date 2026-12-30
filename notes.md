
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

--------------------------------------

> From (4) , baro_altitude and vertical_rate are the only columsn with empty values. since some planes that are on_ground have this cols empty instead of 0. 

    - The empty cols are 10% of sampled data 

> Update rate: 65 seconds theoreticaal and in practice also 64-67 seconds. Sometime the planes might send their data late.

    - 65 seoncd misses info of any filgts the comes / leaves inside this window.

> Data observations:

    - if baro-alttitde or vertical_rate is empty  then on_ground mostly True

    -  on_ground flips (True--->false--->True) possible if plane just driving on ground. 

    - Data gaps:
        - 25 dec some manually run data
        - 39 hr gap b/ 25 and 27 dec  ( 27 when 24/7 run began)
        - and 27 dec 24 /7 data runnin stopped for an hr ig
        - 28 Dec  , 6 hr gap (14:00–20:14), lid closing issue