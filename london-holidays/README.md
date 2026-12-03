# LONDON Holidays

A Streamlit family flight comparison workspace for Mumbai (BOM) ⇄ London Heathrow (LHR).

## Trip profile
- Outbound comparison: 11 or 12 December 2026
- Return: 4 January 2027 (fixed)
- Current family: 2 adults + Ryan (11)
- Indian passports · Economy · Nonstop preferred · 1 × 23 kg target

## Features
- Search shortcuts for Skyscanner, MakeMyTrip, Google Flights and airlines
- Capture verified round-trip family quotes
- Compare total family cost and fare conditions
- CSV export
- Family travel readiness checklist

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io/
2. Select repository `sghatge/sghatge`, branch `main`.
3. Set main file path to `london-holidays/app.py`.
4. Deploy.

## Data integrity
No flight numbers, schedules, prices or inventory are hardcoded. Enter details only after checking a live seller result. The app does not book tickets or store passport numbers.
