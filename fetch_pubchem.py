import requests
import sqlite3
import time


def get_cid(name):
    try:
        for attempt in range(3):
            response = requests.get("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/" + name + "/cids/JSON", timeout=10)

            if response.status_code == 200:
                data = response.json()
                return data["IdentifierList"]["CID"][0]
            elif response.status_code == 503:
                print('Server is busy, waiting please for 2 seconds ....')
                time.sleep(2)
            else:
                print(response.status_code)
                return None
    except requests.exceptions.RequestException:
        print("network error")
        return None




list_name = ["aspirin", "acetone", "abcxyz123", "ethanol"]
conn = sqlite3.connect("chem.db")
conn.execute('CREATE TABLE IF NOT EXISTS Compounds (cid INTEGER PRIMARY KEY,name TEXT)')

for name in list_name :
    result = get_cid(name)

    if result != None:
        conn.execute('insert or ignore into Compounds values (?, ?)', (result, name))

    conn.commit()
print('**** saved in database ****')
for row in conn.execute('select cid, name from compounds'):
    print(row)
conn.close()