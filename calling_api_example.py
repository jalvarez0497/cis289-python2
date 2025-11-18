"""
* Name         : file-name
* Author       : Jean Alvarez Robles
* Created      : Date
* Module       : 
* Topic        : 
* Description  : 
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""
import json
import requests
import threading

response = requests.get("https://api.spacexdata.com/v4/starlink")

pythoned_json = json.loads(response.text)

starlink_ids = []
for item in pythoned_json:
    if item['id']:
        starlink_ids.append(item['id'])

response_onesat = requests.get(f"https://api.spacexdata.com/v4/starlink/{starlink_ids[0]}")

starlink_ids_small = starlink_ids[0:50]

variable_lock = threading.Lock()
sat_info_dict = {}


def thread_locker(starlink_id):
    response_sat_it = requests.get(f"https://api.spacexdata.com/v4/starlink/{starlink_id}")
    with variable_lock:
        if response_sat_it.ok:
            response_sat_it_py = json.loads(response_sat_it.text)
            sat_info_dict[starlink_id] = [response_sat_it_py['spaceTrack']['OBJECT_NAME'],
                                            response_sat_it_py['spaceTrack']['LAUNCH_DATE'],
                                            response_sat_it_py['spaceTrack']['DECAY_DATE']]
        else:
            print("!!Response Error!!", response_sat_it)

for ident in starlink_ids_small:
    thread = threading.Thread(target=thread_locker, args=(ident,))
    thread.start()