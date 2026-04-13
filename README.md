# Certificate Download App

This app lets users type their name, preview their certificate, and download it.

## Run locally

```bash
pip install -r requirements.txt
streamlit run certif.py
```

## How it works

- `data.json` maps names to certificate image files.
- `certif.py` loads the data, finds the closest matching name, and shows the certificate.
- The certificate images are stored in `Pathalogy Certificates/`.
