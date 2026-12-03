# LONDON Holidays

Streamlit family flight comparison dashboard for:
- Mumbai (BOM) to London Heathrow (LHR)
- Outbound comparison: 11 or 12 December 2026
- Return: 4 January 2027
- 2 adults + 1 child (Ryan, age 11)
- Economy, nonstop preferred

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io/
2. Select this GitHub repository.
3. Set the app file path to `london-holidays/app.py`.
4. Deploy.

Candidate flight schedules are labelled for verification. This app does not retrieve live fares or make bookings. Enter live quotes from airline and comparison websites to calculate the family total.
