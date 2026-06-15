import streamlit as st
import pandas as pd

# Dataset
old_age_homes = [
    {
        "Name": "Golden Care Home",
        "City": "Bangalore",
        "Min_Age": 60,
        "Condition": "Diabetes",
        "Care_Level": "Medical",
        "Contact": "9876543210"
    },
    {
        "Name": "Peaceful Senior Living",
        "City": "Bangalore",
        "Min_Age": 65,
        "Condition": "Heart Disease",
        "Care_Level": "High",
        "Contact": "9876543211"
    },
    {
        "Name": "Sunrise Elder Care",
        "City": "Chennai",
        "Min_Age": 60,
        "Condition": "Healthy",
        "Care_Level": "Normal",
        "Contact": "9876543212"
    },
    {
        "Name": "Silver Nest",
        "City": "Hyderabad",
        "Min_Age": 65,
        "Condition": "Arthritis",
        "Care_Level": "Medical",
        "Contact": "9876543213"
    }
]

df = pd.DataFrame(old_age_homes)

st.title("🏡 Old Age Home Recommendation Chatbot")

city = st.text_input("Enter Your City")

age = st.number_input(
    "Enter Age",
    min_value=50,
    max_value=100,
    step=1
)

condition = st.selectbox(
    "Select Medical Condition",
    ["Healthy", "Diabetes", "Heart Disease", "Arthritis"]
)

if st.button("Recommend Old Age Home"):

    result = df[
        (df["City"].str.lower() == city.lower()) &
        (df["Min_Age"] <= age) &
        (df["Condition"].str.lower() == condition.lower())
    ]

    if not result.empty:
        st.success("Suitable Old Age Homes Found")

        for _, row in result.iterrows():
            st.subheader(row["Name"])
            st.write("📍 City:", row["City"])
            st.write("🏥 Care Level:", row["Care_Level"])
            st.write("📞 Contact:", row["Contact"])
            st.write("---")

    else:
        st.error("No suitable old age home found in your city.")