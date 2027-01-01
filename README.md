# PubChem Lookup
Looks up compound IDs on PubChem, 
retries when the server is busy (503), 
and saves the results in a SQLite database.
## How to run

```bash
pip install requests
python fetch_pubchem.py
```

## Example output

```
404
**** saved in database ****
(180, 'acetone')
(702, 'ethanol')
(2244, 'aspirin')
```
## API

```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs`

- `GET /cid/aspirin` returns `{"name": "aspirin", "cid": 2244}`
- `GET /cid/abcxyz123` returns `404`