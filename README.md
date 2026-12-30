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
