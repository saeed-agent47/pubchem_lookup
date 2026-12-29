import requests

def get_cid(name):
    try:
        url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/" + name + "/cids/JSON"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return data["IdentifierList"]["CID"][0]
        else:
            return None
    except requests.exceptions.RequestException:
        print("network error")
        return None



list_name = ["aspirin", "acetone", "abcxyz123", "ethanol"]
for name in list_name :
    result = get_cid(name)
    print(name, result)