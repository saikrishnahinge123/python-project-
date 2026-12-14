import streamlit as st

# Application title
st.title("🎬 Movie Ticket Booking System")

st.write("Welcome to Online Movie Ticket Booking!")

st.title("Movie Collection")
col11, col12 = st.columns(2)
col21, col22 = st.columns(2)
col31, col32 = st.columns(2)
col41, col42 = st.columns(2)


with col11: 
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQqeYCzxDipAPod-5-gYmx1e9eke2hzGGad5E8rC1c0rA&s=10.jpg",width=300, )
    st.subheader("Movie name : Pushpa 2")
    st.write("Movie price : ₹ 250") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col12: 
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRr_pxUX2g5NEzvNn9ABg4ubVgArdZl6gdyplSmEosXzg&s=10",width=300,)
    st.subheader("Movie name : Salaar")
    st.write("Movie price : ₹ 180") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col21:     
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT9ICinp7ZE-CeN45GEydt13_1u2flKh9euomuFvuLbtA&s=10",width=300,)
    st.subheader("Movie name : RRR")
    st.write("Movie price : ₹ 200") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")

with col22: 
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJPy39tLwFnevhh93hU-hvWLVr6wXVblWq6YXAgRJIZw&s=10.jpg",width=300)
    st.subheader("Movie name : Devara")
    st.write("Movie price : ₹ 220") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col31: 
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRlPfpBPWAmayw_6uTrGs4wXT6ZBh5RaO5P6eZ4fpaf1Q&s=10.jpg",width=300)
    st.subheader("Movie name : Kalki 2898 AD")
    st.write("Movie price : ₹ 250") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col32: 
    st.image("https://m.media-amazon.com/images/M/MV5BZDI5NGQ3MTctMmU1ZC00N2FjLWI4ZGItMmQyODZlMTU0Yzk0XkEyXkFqcGc@._V1_.jpg",width=300)
    st.subheader("Movie name : Vrushakarma ")
    st.write("Movie price : ₹ 150") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col41: 
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS6w1-IubpuwIUli_XYB5FU-CAAltNC9b0UBvVhWUAIxPSm8w3B-gBGx-Y&s=10",width=300)
    st.subheader("Movie name : Alias Rukmini")
    st.write("Movie price : ₹ 200") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")
with col42: 
    st.image("https://m.media-amazon.com/images/M/MV5BODMzMjM5ZDctZDI2NC00OTdjLTk5MjQtZDliNzAzYzc3MzAxXkEyXkFqcGc@._V1_.jpg",width=300)
    st.subheader("Movie name : Aakasamlo Oka Tara")
    st.write("Movie price : ₹ 180") 
    st.write("Show Timings : 10:00 AM, 2:00 PM, 6:00 PM, 9:00 PM ")






# Customer details -------------------------

st.header("1. Customer Details")

name = st.text_input("Enter Customer Name")

mobile = st.text_input("Enter Mobile Number")

#-------------------- Movie details-----------------------------------------

movies = {
    "Pushpa 2": 250,
    "RRR": 200,            
    "Salaar": 180,
    "Devara": 220,
    "Kalki 2898 AD": 250,
    "Vrushakarma": 150,
    "Alias Rukmini": 200,
    "Aakasamlo Oka Tara": 180
}

# ------------------Theatre details---------------------------------
theatres = [
    "PVR Cinemas",
    "INOX",
    "AMB Cinemas",
    "Asian Cinemas",
    "Devi 70MM",
    "AAA Cinemas (Asian Allu Arjun Cinemas)",
    "Sudarshan Theatre 35MM",
    "Sandhya 35MM / 70MM",
]

# Function to calculate price
def calculate_price(price, tickets):
    return price * tickets


st.header("2. Select Movie")

movie = st.selectbox(
    "Choose Your Movie",
    list(movies.keys())
)

# Theatre selection
theatre = st.selectbox(
    "Select Theatre",
    theatres
)

# ------------------------------------Show time ----------------------------------------
st.header("3. Select Show Time")
show_time = st.radio(
    "Choose Show",
    ["10:00 AM", "2:00 PM", "6:00 PM", "9:00 PM"]
)

# -----------------------Ticket selection-----------------------------

st.header("4. Ticket Details")

tickets = st.number_input(
    "Number of Tickets (***You can book a maximum of 10 tickets only)",
    min_value=1,
    max_value=10,
    value=1
)

# ----------------------Calculate ticket price--------------------------

price = movies[movie]

total = calculate_price(price, tickets)

st.write("Ticket Price: ₹", price)

st.write("Total Amount: ₹", total)

# ------------------Booking confirmation-------------------


st.header("5. Confirm Booking")

if st.button("Book Tickets",type="primary"):

    if name.strip() == "" or mobile.strip() == "":
        st.error("Please enter customer details")

    elif not mobile.isdigit() or len(mobile) != 10:
        st.error("Enter a valid 10-digit mobile number")

    else:
        st.success("Booking Successful!")

        # Create two columns
        col1, col2 = st.columns(2)

        # right side - Booking Receipt
        with col2:

            st.subheader("🎟️ Booking Receipt")

            st.write("Customer Name:", name)
            st.write("Mobile Number:", mobile)
            st.write("Movie Name:", movie)
            st.write("Theatre:", theatre)
            st.write("Show Time:", show_time)
            st.write("Number of Tickets:", tickets)

            st.write("---")
            st.subheader(f"Total Amount: ₹{total}")

        # left side - Movie Image
        with col1:

            st.subheader("🎬 Your Selected Movie")

            movie_images = {
                "Pushpa 2": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQqeYCzxDipAPod-5-gYmx1e9eke2hzGGad5E8rC1c0rA&s=10",
                "RRR": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT9ICinp7ZE-CeN45GEydt13_1u2flKh9euomuFvuLbtA&s=10",
                "Salaar": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRr_pxUX2g5NEzvNn9ABg4ubVgArdZl6gdyplSmEosXzg&s=10",
                "Devara": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJPy39tLwFnevhh93hU-hvWLVr6wXVblWq6YXAgRJIZw&s=10",
                "Kalki 2898 AD": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRlPfpBPWAmayw_6uTrGs4wXT6ZBh5RaO5P6eZ4fpaf1Q&s=10",
                "Vrushakarma": "https://m.media-amazon.com/images/M/MV5BZDI5NGQ3MTctMmU1ZC00N2FjLWI4ZGItMmQyODZlMTU0Yzk0XkEyXkFqcGc@._V1_.jpg",
                "Alias Rukmini": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS6w1-IubpuwIUli_XYB5FU-CAAltNC9b0UBvVhWUAIxPSm8w3B-gBGx-Y&s=10",
                "Aakasamlo Oka Tara": "https://m.media-amazon.com/images/M/MV5BODMzMjM5ZDctZDI2NC00OTdjLTk5MjQtZDliNzAzYzc3MzAxXkEyXkFqcGc@._V1_.jpg"
            
            }

            st.image(movie_images[movie], width=250)

            st.write("Enjoy Your Movie! 🍿")

            st.balloons()
