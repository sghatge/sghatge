import streamlit as st
import pandas as pd
from datetime import date
from io import StringIO

st.set_page_config(page_title="LONDON Holidays", page_icon="✈️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.block-container{padding-top:1.3rem;padding-bottom:2rem;max-width:1450px}
.hero{background:linear-gradient(115deg,#102b50 0%,#1c5781 60%,#1d8290 100%);padding:28px 30px;border-radius:18px;color:white;margin-bottom:18px}
.hero h1{color:white;font-size:2.2rem;margin:0 0 6px 0}
.hero p{color:#d9e9f4;margin:0}
.metric-card{background:#f4f8fc;border:1px solid #dbe7f1;padding:14px 16px;border-radius:14px}
.small-muted{color:#66788a;font-size:.83rem}
.flight-card{border:1px solid #dce6ef;border-radius:14px;padding:14px;margin:8px 0;background:#fff}
.stButton>button{border-radius:10px;font-weight:600}
[data-testid="stMetric"]{background:#f4f8fc;padding:12px;border-radius:12px;border:1px solid #e0eaf2}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>✈️ LONDON Holidays</h1>
  <p>Family flight planner · Mumbai ⇄ London Heathrow · December 2026 / January 2027</p>
</div>
""", unsafe_allow_html=True)

# Core trip facts and editable inputs
with st.sidebar:
    st.header("Trip configuration")
    outbound = st.selectbox("Outbound date", ["11 Dec 2026", "12 Dec 2026", "Compare both"])
    return_date = st.date_input("Return date", value=date(2027,1,4), min_value=date(2027,1,4), max_value=date(2027,1,4), format="DD/MM/YYYY")
    adults = st.number_input("Adults", min_value=1, max_value=8, value=2)
    children = st.number_input("Children", min_value=0, max_value=8, value=1)
    child_age = st.number_input("Ryan's age", min_value=0, max_value=17, value=11)
    cabin = st.selectbox("Cabin", ["Economy", "Premium Economy", "Business"])
    stops = st.selectbox("Stops", ["Nonstop only", "Allow 1 stop", "Any"])
    baggage = st.selectbox("Checked baggage target", ["1 × 23 kg per traveller", "2 × 23 kg per traveller", "Shared family allowance", "Cabin baggage only"])
    budget = st.number_input("Target total family budget (INR)", min_value=0, value=0, step=5000, help="Enter 0 if you have no fixed budget.")
    st.caption("Passenger names: Raashi, Swati and Ryan. Indian passports.")

passengers = int(adults + children)
st.caption("Current family profile: Raashi (adult) · Swati (adult) · Ryan (11) | Indian passports | Economy | Nonstop preferred")
if passengers != 3:
    st.info(f"Passenger count changed to {passengers}. Update the passenger names and ages before booking.")

# Candidate timetable records; not a live inventory feed.
rows = [
    ["11 Dec 2026","Air India","AI129","06:15","11:05","10h 20m","Nonstop","Candidate schedule; verify","https://www.airindia.com/"],
    ["11 Dec 2026","British Airways","BA138","02:15","07:05","10h 20m","Nonstop","Candidate schedule; verify","https://www.britishairways.com/"],
    ["11 Dec 2026","Virgin Atlantic","VS359","05:15","10:15","10h 30m","Nonstop","Candidate schedule; verify","https://www.virginatlantic.com/"],
    ["12 Dec 2026","Air India","AI129","06:15","11:05","10h 20m","Nonstop","Candidate schedule; verify","https://www.airindia.com/"],
    ["12 Dec 2026","British Airways","BA138","02:15","07:05","10h 20m","Nonstop","Candidate schedule; verify","https://www.britishairways.com/"],
    ["12 Dec 2026","British Airways","BA134","07:40","12:35","10h 25m","Nonstop","Candidate schedule; verify","https://www.britishairways.com/"],
    ["12 Dec 2026","British Airways","BA198","13:10","18:20","10h 40m","Nonstop","Candidate schedule; verify","https://www.britishairways.com/"],
    ["12 Dec 2026","Virgin Atlantic","VS359","05:15","10:15","10h 30m","Nonstop","Candidate schedule; verify","https://www.virginatlantic.com/"],
    ["12 Dec 2026","Virgin Atlantic","VS355","10:40","15:40","10h 30m","Nonstop","Candidate schedule; verify","https://www.virginatlantic.com/"],
]
df = pd.DataFrame(rows, columns=["Outbound date","Airline","Flight","BOM depart","LHR arrive","Duration","Stops","Schedule status","Booking website"])
if outbound != "Compare both":
    df = df[df["Outbound date"] == outbound].copy()

st.subheader("Trip overview")
m1,m2,m3,m4 = st.columns(4)
m1.metric("Travellers", passengers)
m2.metric("Outbound", "11 / 12 Dec")
m3.metric("Return", "4 Jan 2027")
m4.metric("Route", "BOM ⇄ LHR")
st.divider()

tab1,tab2,tab3,tab4 = st.tabs(["✈️ Flight comparison","💷 Family fare calculator","📋 Booking checklist","🔗 Booking websites"])

with tab1:
    st.subheader("Nonstop outbound candidates")
    st.markdown('<p class="small-muted">Candidate timetable references only. Confirm exact-date operation, flight number, local times and seats directly with the airline before booking.</p>', unsafe_allow_html=True)
    airlines = st.multiselect("Airlines", sorted(df["Airline"].unique()), default=sorted(df["Airline"].unique()))
    filtered = df[df["Airline"].isin(airlines)].copy()
    st.dataframe(filtered.drop(columns=["Booking website"]), use_container_width=True, hide_index=True)
    st.subheader("Return flight — 4 January 2027")
    return_candidates = pd.DataFrame([
        ["Air India","AI128","13:30","04:20 (+1 day)","Nonstop candidate","https://www.airindia.com/"],
        ["Air India","AI130","20:30","11:20 (+1 day)","Nonstop candidate","https://www.airindia.com/"],
        ["British Airways","BA139","09:35","00:15 (+1 day)","Nonstop candidate","https://www.britishairways.com/"],
        ["British Airways","BA135","15:05","05:40 (+1 day)","Nonstop candidate","https://www.britishairways.com/"],
        ["British Airways","BA199","20:15","11:10 (+1 day)","Nonstop candidate","https://www.britishairways.com/"],
        ["Virgin Atlantic","VS358","12:25","03:00 (+1 day)","Nonstop candidate","https://www.virginatlantic.com/"],
        ["Virgin Atlantic","VS354","18:15","08:50 (+1 day)","Nonstop candidate","https://www.virginatlantic.com/"],
    ], columns=["Airline","Flight","LHR depart (GMT)","BOM arrive (IST)","Status","Website"])
    st.dataframe(return_candidates.drop(columns=["Website"]), use_container_width=True, hide_index=True)
    st.warning("No exact-date return inventory or complete family round-trip price is verified in this app. Do not treat candidate schedules as confirmed bookings.")

with tab2:
    st.subheader("Enter live prices to compare the true family total")
    st.caption("Enter the total displayed for each passenger type from the airline or booking website. Include taxes and fees where possible.")
    col1,col2,col3 = st.columns(3)
    adult1 = col1.number_input("Adult 1 fare (INR)", min_value=0, value=0, step=500)
    adult2 = col2.number_input("Adult 2 fare (INR)", min_value=0, value=0, step=500)
    childfare = col3.number_input("Child fare (INR)", min_value=0, value=0, step=500)
    fees = st.number_input("Extra family fees (INR)", min_value=0, value=0, step=500)
    bag_fees = st.number_input("Additional baggage / seat fees (INR)", min_value=0, value=0, step=500)
    total = int(adult1+adult2+childfare+fees+bag_fees)
    c1,c2 = st.columns(2)
    c1.metric("Estimated family total", f"₹{total:,.0f}" if total else "Enter fares")
    c2.metric("Budget status", ("Within target" if budget and total and total<=budget else "Over target" if budget and total and total>budget else "No target set"))
    airline = st.selectbox("Airline quoted", ["Air India","British Airways","Virgin Atlantic","Other"])
    source = st.selectbox("Quote source", ["Airline direct","MakeMyTrip","Skyscanner partner","Trip.com","Other"])
    quote_date = st.date_input("Date checked", value=date.today())
    quote_url = st.text_input("Exact quote / booking URL")
    if st.button("Add quote to comparison"):
        if total == 0:
            st.error("Enter at least one fare before saving the quote.")
        else:
            st.session_state.setdefault("quotes", [])
            st.session_state["quotes"].append({"Airline":airline,"Source":source,"Date checked":str(quote_date),"Family total INR":total,"Outbound option":outbound,"Quote URL":quote_url})
            st.success("Quote added to this session's comparison.")
    if st.session_state.get("quotes"):
        qdf=pd.DataFrame(st.session_state["quotes"]).sort_values("Family total INR")
        st.dataframe(qdf,use_container_width=True,hide_index=True)
        st.download_button("Download quote comparison CSV",qdf.to_csv(index=False).encode("utf-8"),"london_holidays_quotes.csv","text/csv")

with tab3:
    st.subheader("Family travel readiness")
    tasks = [
        "All three passports checked for validity throughout the stay",
        "UK visitor visas approved for each traveller",
        "Passenger names match passports exactly",
        "Ryan's date of birth entered correctly",
        "Round-trip nonstop flights confirmed on exact dates",
        "Checked baggage allowance confirmed for each passenger",
        "Family seating selected / seat allocation checked",
        "Refund, cancellation and date-change rules reviewed",
        "Travel insurance arranged",
        "Hotel / accommodation details available",
        "Airport transfer to BOM and onward transport in London arranged",
        "E-tickets and visa documents saved offline",
    ]
    done = []
    for task in tasks:
        done.append(st.checkbox(task, key="check_"+task))
    st.progress(sum(done)/len(done))
    st.caption(f"{sum(done)} of {len(done)} readiness checks completed.")

with tab4:
    st.subheader("Compare and book")
    links = [
        ("Air India","https://www.airindia.com/"),
        ("British Airways","https://www.britishairways.com/"),
        ("Virgin Atlantic","https://www.virginatlantic.com/"),
        ("MakeMyTrip","https://www.makemytrip.com/international-flights/"),
        ("Skyscanner","https://www.skyscanner.co.in/routes/bom/lhr/mumbai-to-london-heathrow.html"),
        ("Trip.com","https://www.trip.com/flights/mumbai-to-london/airfares-bom-lon/"),
    ]
    for label,url in links:
        st.markdown(f"- [{label}]({url})")
    st.info("On Skyscanner, select your exact dates, 2 adults + 1 child aged 11, Economy, then enable the Direct flights filter. Compare the final payable total after selecting the same baggage and seat options.")

st.divider()
st.caption("LONDON Holidays · Family flight planning workspace · Prices and inventory must be refreshed on the seller website. This app does not book tickets or fetch live airline inventory.")
