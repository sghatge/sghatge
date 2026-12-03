import streamlit as st
import pandas as pd
from datetime import date
from urllib.parse import quote

st.set_page_config(page_title="LONDON Holidays", page_icon="✈️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.block-container{padding-top:1.2rem;padding-bottom:2rem;max-width:1500px}
.hero{background:linear-gradient(115deg,#102b50 0%,#1c5781 58%,#16828b 100%);padding:30px 32px;border-radius:18px;color:white;margin-bottom:18px}
.hero h1{color:white;font-size:2.25rem;margin:0 0 7px}
.hero p{color:#e1edf7;margin:0}
[data-testid="stMetric"]{background:#f3f7fb;padding:13px;border-radius:13px;border:1px solid #dce7f1}
.stButton>button{border-radius:10px;font-weight:650}
div[data-testid="stTabs"] button{font-weight:650}
.note{background:#fff7e6;border-left:4px solid #e6a23c;padding:12px 14px;border-radius:8px}
.good{background:#eaf7f0;border-left:4px solid #269b63;padding:12px 14px;border-radius:8px}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>✈️ LONDON Holidays</h1>
<p>Family flight command centre · Mumbai ⇄ London Heathrow · December 2026 / January 2027</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Trip settings")
    outbound_choice = st.radio("Outbound date comparison", ["Compare 11 & 12 December", "11 December only", "12 December only"])
    adults = st.number_input("Adults", 1, 8, 2)
    children = st.number_input("Children", 0, 8, 1)
    ryan_age = st.number_input("Child age at travel", 0, 17, 11)
    cabin = st.selectbox("Cabin", ["Economy", "Premium Economy", "Business"])
    nonstop = st.toggle("Nonstop flights only", value=True)
    baggage = st.selectbox("Checked baggage target", ["1 × 23 kg per passenger", "2 × 23 kg per passenger", "Shared family allowance", "Cabin baggage only"])
    seat_pref = st.selectbox("Seating", ["All three together", "Two together + child adjacent", "Any available seats"])
    flexibility = st.selectbox("Ticket flexibility", ["Compare refundable and non-refundable", "Cheapest non-refundable", "Refundable only"])
    budget = st.number_input("Optional family budget (INR)", min_value=0, value=0, step=5000)
    st.caption("Passenger labels: Raashi · Swati · Ryan")

pax = int(adults + children)
st.caption(f"Family: {adults} adults + {children} child(ren) · Ryan age entered: {ryan_age} · Indian passports · {cabin} · Return fixed: 4 January 2027")
if pax != 3:
    st.warning("Passenger count differs from the current family plan. Confirm passenger names and ages before booking.")

c1,c2,c3,c4 = st.columns(4)
c1.metric("Travellers", pax)
c2.metric("Outbound", "11 / 12 Dec 2026")
c3.metric("Return", "4 Jan 2027")
c4.metric("Route", "BOM ⇄ LHR")
st.markdown('<div class="note"><b>Live-data integrity:</b> This tracker does not have a connected airline inventory feed. It deliberately does not display unverified flight numbers, schedules, fares, or availability. Add quotes verified on the seller website; the tracker will compare the complete family cost.</div>', unsafe_allow_html=True)

# Main-page comparison: the key decision view is visible immediately on opening the app.
st.subheader("📊 Family flight comparison")
quotes = st.session_state.get("quotes", [])
if quotes:
    home_df = pd.DataFrame(quotes).sort_values("Family total INR", ascending=True).reset_index(drop=True)
    if budget:
        home_df["Budget check"] = home_df["Family total INR"].apply(lambda x: "Within budget" if x <= budget else "Over budget")
    best = home_df.iloc[0]
    m1, m2, m3 = st.columns(3)
    m1.metric("Lowest saved family fare", f"₹{best['Family total INR']:,.0f}")
    m2.metric("Best saved option", str(best["Airline"]))
    m3.metric("Quotes captured", len(home_df))
    st.dataframe(home_df, use_container_width=True, hide_index=True, column_config={
        "Booking URL": st.column_config.LinkColumn("Booking URL", display_text="Open quote")
    })
    st.success(f"Lowest entered quote: ₹{best['Family total INR']:,.0f} — {best['Airline']} via {best['Source']}. This is the lowest saved quote, not a live market-wide cheapest result.")
    d1, d2 = st.columns([1, 5])
    d1.download_button("⬇️ Export CSV", home_df.to_csv(index=False).encode("utf-8"), "LONDON_Holidays_Flight_Comparison.csv", "text/csv")
    if d2.button("Clear saved quotes", key="clear_home_quotes"):
        st.session_state["quotes"] = []
        st.rerun()
else:
    st.info("No flight quotes added yet. Use **Add a quote** below after checking live results on airline or travel websites. Your comparison will appear here automatically.")
    st.caption("Compare the complete fare for all three passengers, including baggage, seat selection and payment fees.")

tab1,tab3,tab4,tab5 = st.tabs(["🔎 Search flights", "➕ Add a quote", "🧳 Travel readiness", "🔗 Booking sources"])

with tab1:
    st.subheader("Search exact-date nonstop options")
    st.write("Use the same passenger count, cabin, baggage and direct-flight filter on each site. Search both outbound dates against the fixed return date.")
    dates = []
    if outbound_choice in ["Compare 11 & 12 December", "11 December only"]:
        dates.append(("Outbound 11 Dec 2026", "11 Dec 2026"))
    if outbound_choice in ["Compare 11 & 12 December", "12 December only"]:
        dates.append(("Outbound 12 Dec 2026", "12 Dec 2026"))
    for label, date_label in dates:
        with st.container(border=True):
            st.markdown(f"**{label} → Return 4 Jan 2027**")
            st.caption(f"{pax} passenger(s) · {cabin} · {'Direct only' if nonstop else 'Any stops'} · {baggage}")
            st.markdown("- [Search Google Flights](https://www.google.com/travel/flights)")
            st.markdown("- [Search Skyscanner](https://www.skyscanner.co.in/)")
            st.markdown("- [Search MakeMyTrip](https://www.makemytrip.com/international-flights/)")
            st.markdown("- [Search Air India](https://www.airindia.com/)")
            st.markdown("- [Search British Airways](https://www.britishairways.com/)")
            st.markdown("- [Search Virgin Atlantic](https://www.virginatlantic.com/)")
    st.info("On each search site, set BOM → LHR and LHR → BOM, select the exact dates, 2 adults + Ryan (age 11), Economy, and the nonstop filter. Check final price after baggage, seats and payment fees.")

with tab3:
    st.subheader("Capture a verified round-trip quote")
    with st.form("quote_form"):
        q1,q2 = st.columns(2)
        airline = q1.selectbox("Airline", ["Air India", "British Airways", "Virgin Atlantic", "Other"])
        source = q2.selectbox("Source", ["Airline direct", "Skyscanner", "MakeMyTrip", "Google Flights", "Other"])
        outbound_date = st.selectbox("Outbound date", ["11 Dec 2026", "12 Dec 2026"])
        flight_out = st.text_input("Outbound flight number (as shown by seller)")
        flight_back = st.text_input("Return flight number (as shown by seller)")
        time_out = st.text_input("Outbound local departure / arrival times")
        time_back = st.text_input("Return local departure / arrival times")
        stops = st.selectbox("Stops", ["Nonstop", "1 stop", "2+ stops"])
        total_fare = st.number_input("Complete family round-trip total (INR)", min_value=0, step=500, value=0)
        includes_bag = st.selectbox("23 kg checked baggage included?", ["Yes — each passenger", "Yes — shared allowance", "No", "Not clear"])
        seats = st.selectbox("Family seating", ["Together confirmed", "Paid seat selection available", "Seat allocation not guaranteed", "Not checked"])
        fare_rule = st.selectbox("Fare flexibility", ["Refundable", "Changeable with fee", "Non-refundable", "Not checked"])
        checked = st.date_input("Date quote checked", value=date.today())
        url = st.text_input("Exact results / booking URL")
        submitted = st.form_submit_button("Save verified quote", type="primary")
    if submitted:
        if total_fare <= 0:
            st.error("Enter the full round-trip total for all travellers.")
        elif not url.startswith("http"):
            st.error("Paste the exact results or booking URL so you can reopen and verify this quote.")
        else:
            st.session_state.setdefault("quotes", []).append({
                "Outbound date": outbound_date, "Airline": airline, "Source": source,
                "Outbound flight": flight_out, "Return flight": flight_back,
                "Outbound times": time_out, "Return times": time_back, "Stops": stops,
                "Family total INR": int(total_fare), "23 kg baggage": includes_bag,
                "Family seating": seats, "Fare rule": fare_rule,
                "Checked on": str(checked), "Booking URL": url
            })
            st.success("Quote saved to this browser session.")

with tab4:
    st.subheader("Family travel readiness checklist")
    checklist = [
        "Indian passports checked for validity and condition",
        "UK visitor visa approved for each traveller (including child)",
        "Passenger names and dates of birth match passports",
        "Correct child age entered in airline booking",
        "Exact-date round-trip flights and nonstop status verified",
        "23 kg checked baggage allowance confirmed per passenger",
        "Family seating confirmed or seat fees included",
        "Final payable family total and currency checked",
        "Refund, cancellation and date-change rules reviewed",
        "Travel insurance arranged for all travellers",
        "Accommodation and UK contact details available",
        "Airport transfers planned in Mumbai and London",
        "E-tickets, visas and insurance saved offline"
    ]
    done = [st.checkbox(item, key="ready_"+str(i)) for i,item in enumerate(checklist)]
    st.progress(sum(done)/len(done))
    st.write(f"**{sum(done)} / {len(done)} completed**")
    st.caption("UK entry requirements depend on each traveller's circumstances. Check the official UK government guidance before travel.")

with tab5:
    st.subheader("Trusted booking and travel information")
    links = [
        ("Skyscanner India", "https://www.skyscanner.co.in/"),
        ("MakeMyTrip international flights", "https://www.makemytrip.com/international-flights/"),
        ("Google Flights", "https://www.google.com/travel/flights"),
        ("Air India", "https://www.airindia.com/"),
        ("British Airways", "https://www.britishairways.com/"),
        ("Virgin Atlantic", "https://www.virginatlantic.com/"),
        ("UK visitor visa — GOV.UK", "https://www.gov.uk/standard-visitor"),
        ("UK passport / entry requirements — GOV.UK", "https://www.gov.uk/uk-border-control")
    ]
    for name,link in links:
        st.markdown(f"- [{name}]({link})")
    st.warning("Book directly with the airline where the total price and fare conditions are comparable. If using an OTA, check who handles changes, refunds and schedule disruptions.")

st.divider()
st.caption("LONDON Holidays · Planning and comparison tool only · No tickets are booked, no passenger passport data is stored, and no live fare inventory is queried.")
