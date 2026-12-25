
import streamlit as st
import requests
import os
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Pet Adoption",
    page_icon="🐾",
    layout="wide"
)

API_URL = "https://pet-adoption3-3.onrender.com"

# Create assets folder
os.makedirs("assets", exist_ok=True)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #fff8f0;
}
h1 {
    color: #75452e;
}
h2, h3 {
    color: #9b5c36;
}
</style>
""", unsafe_allow_html=True)

# Pet Details
pets = [
    {
        "name": "Boomer",
        "breed": "Golden Retriever",
        "age": "3 Months",
        "gender": "Male",
        "image": "assets/boomer.png",
        "description": "Friendly, playful and loving puppy."
    },
    {
        "name": "Misty",
        "breed": "Persian Cat",
        "age": "2 Months",
        "gender": "Female",
        "image": "assets/misty.png",
        "description": "Cute, gentle and adorable kitten."
    }
]

# Sidebar
st.sidebar.title("🐾 Pet Adoption")
page = st.sidebar.radio(
    "Select Menu",
    ["Home", "Available Pets", "Upload Pet Picture",
     "Adoption Form", "Contact"]
)

# HOME PAGE
if page == "Home":

    st.title("🐾 Welcome to Pet Adoption")
    st.subheader("Find Your Perfect Furry Friend ❤️")

    st.write(
        "Give a homeless pet a loving home. "
        "Adopt a pet and make their life happier!"
    )

    col1, col2 = st.columns(2)

    for col, pet in zip([col1, col2], pets):
        with col:
            if os.path.exists(pet["image"]):
                st.image(pet["image"], width=300)
            else:
                st.info("Picture not uploaded yet.")

            st.subheader(pet["name"])
            st.write("Breed:", pet["breed"])
            st.write("Age:", pet["age"])

# AVAILABLE PETS
elif page == "Available Pets":

    st.title("🐶 Available Pets")

    search = st.text_input("Search by pet name or breed")

    for pet in pets:
        if search.lower() in (
            pet["name"] + pet["breed"]
        ).lower():

            col1, col2 = st.columns(2)

            with col1:
                if os.path.exists(pet["image"]):
                    st.image(pet["image"], width=250)
                else:
                    st.info("Pet picture unavailable.")

            with col2:
                st.subheader(pet["name"])
                st.write("Breed:", pet["breed"])
                st.write("Age:", pet["age"])
                st.write("Gender:", pet["gender"])
                st.write(pet["description"])
                st.success("Available for Adoption ❤️")

            st.divider()

# UPLOAD PET PICTURE
elif page == "Upload Pet Picture":

    st.title("📸 Upload Pet Picture")

    pet_name = st.selectbox(
        "Select Pet",
        ["Boomer", "Misty"]
    )

    uploaded_file = st.file_uploader(
        "Choose Pet Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        st.image(uploaded_file, width=300)

        if st.button("Upload Picture"):

            filename = pet_name.lower() + ".png"
            filepath = os.path.join("assets", filename)

            img = Image.open(uploaded_file).convert("RGB")
            img.save(filepath)

            st.success(
                pet_name + "'s picture uploaded successfully! ❤️"
            )

            st.rerun()

# ADOPTION FORM
elif page == "Adoption Form":

    st.title("❤️ Adopt Your Favourite Pet")

    with st.form("adoption_form"):

        name = st.text_input("Your Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")

        pet_name = st.selectbox(
            "Choose Pet",
            ["Boomer", "Misty"]
        )

        message = st.text_area(
            "Why do you want to adopt this pet?"
        )

        submit = st.form_submit_button(
            "Submit Application"
        )

        if submit:

            if not name or not email or not phone:
                st.warning("Please fill all required fields.")

            else:

                data = {
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "pet_name": pet_name,
                    "message": message
                }

                try:
                    response = requests.post(
                        API_URL + "/adoptions",
                        json=data,
                        timeout=30
                    )

                    if response.status_code in [200, 201]:
                        st.success(
                            "Application submitted successfully! ❤️"
                        )
                    else:
                        st.error(
                            f"Error {response.status_code}: {response.text}"
                        )

                except requests.exceptions.RequestException as e:
                    st.error(f"Backend connection failed: {e}")

# CONTACT PAGE
elif page == "Contact":

    st.title("📞 Contact Us")

    st.write("📧 Email: petadoption@gmail.com")
    st.write("📱 Phone: 9876543210")
    st.write("📍 Location: Hyderabad, Telangana")

    st.success("Adopt Don't Shop! 🐾")
