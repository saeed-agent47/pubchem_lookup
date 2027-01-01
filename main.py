import time
import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()

def get_cid(name):
    try:
        for attempt in range(3):
            response = requests.get("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/" + name + "/cids/JSON",
                                    timeout=10)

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

@app.get("/cid/{name}")
def find_compound(name: str):
    cid = get_cid(name)
    if cid is None:
        raise HTTPException(status_code=404, detail="متأسفانه ماده مورد نظر پیدا نشد")
    return {'name': name, 'cid': cid}
