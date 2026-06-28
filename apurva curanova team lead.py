import streamlit as st
import pyrebase
import base64
from datetime import datetime
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Curanova", page_icon="💊", layout="wide")

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "menu" not in st.session_state:
    st.session_state.menu = "Home"
if "product_cart" not in st.session_state:
    st.session_state.product_cart = []
if "show_checkout" not in st.session_state:
    st.session_state.show_checkout = False
if "product_category" not in st.session_state:
    st.session_state.product_category = "Protein"

# ---------------- FIREBASE ----------------
firebaseConfig = {
    "apiKey": "AIzaSyC2EIAVSOD8YJnLPMnrRyIWY7SzqMlrzQ4",
    "authDomain": "curanova-c2881.firebaseapp.com",
    "projectId": "curanova-c2881",
    "storageBucket": "curanova-c2881.firebasestorage.app",
    "messagingSenderId": "307525255825",
    "appId": "1:307525255825:web:f852fc26143da312213530",
    "databaseURL": ""
}
firebase = pyrebase.initialize_app(firebaseConfig)
auth = firebase.auth()

# ---------------- LOGIN PAGE CSS ----------------
def set_bg(image_file):
    try:
        with open(image_file, "rb") as file:
            encoded = base64.b64encode(file.read()).decode()
        st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        .stButton>button {{
            border-radius: 15px;
            height: 45px;
            font-size: 16px;
            background: linear-gradient(45deg, #6dd5ed, #2193b0);
            color: white;
            border: none;
            transition: 0.3s;
        }}
        .stButton>button:hover {{
            transform: scale(1.05);
        }}
        </style>
        """, unsafe_allow_html=True)
    except:
        pass

# ---------------- HOME PAGE CSS ----------------
def set_home_css():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #e0f7fa, #ffffff);
    }
    h1, h2, h3 {
        color: #2193b0;
        font-family: 'Segoe UI', sans-serif;
    }
    .card {
        background: #ffffff;
        border-radius: 20px;
        padding: 20px;
        margin: 10px;
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
        text-align: center;
        font-size: 16px;
        font-weight: 500;
        transition: all 0.3s ease-in-out;
        cursor: pointer;
    }
    .card:hover {
        transform: translateY(-10px) scale(1.05);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    .diet-card, .product-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #2193b0;
        transition: transform 0.3s ease;
    }
    .diet-card:hover, .product-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Helper function to add to cart
def add_to_cart(product_name, price, quantity=1):
    existing = False
    for item in st.session_state.product_cart:
        if item['name'] == product_name:
            item['quantity'] += quantity
            existing = True
            break
    if not existing:
        st.session_state.product_cart.append({
            'name': product_name,
            'price': price,
            'quantity': quantity
        })
    st.success(f"✅ Added {product_name} to cart!")

# 👉 LOGIN PAGE
if not st.session_state.logged_in:
    set_bg("bg.png")
    st.title("💊 Curanova")
    st.subheader("Care Meets Innovation")
    menu = st.radio("", ["Login", "Signup"], horizontal=True)

    if menu == "Login":
        email = st.text_input("📧 Email")
        password = st.text_input("🔒 Password", type="password")
        if st.button("Login"):
            try:
                auth.sign_in_with_email_and_password(email, password)
                st.session_state.logged_in = True
                st.session_state.menu = "Home"
                st.success("Login successful 🎉")
                st.rerun()
            except:
                st.error("Invalid email or password")
    else:
        email = st.text_input("📧 Email")
        password = st.text_input("🔒 Password", type="password")
        if st.button("Signup"):
            try:
                auth.create_user_with_email_and_password(email, password)
                st.success("Account created 🎉")
            except Exception as e:
                st.error(e)

# 👉 AFTER LOGIN
else:
    # Sidebar navigation
    selected_menu = st.sidebar.radio("📌 Menu", 
        ["Home", "Gym", "Yoga", "Diet", "Kids Health", "Elderly Care", "Appointments", "Products", "Profile", "AI Assistant", "Logout"], 
        key="sidebar_menu"
    )
    
    # Update menu based on sidebar selection
    st.session_state.menu = selected_menu
    
    # Show cart summary in sidebar for Products section only
    if st.session_state.menu == "Products" and st.session_state.product_cart:
        with st.sidebar:
            st.markdown("---")
            st.markdown("### 🛒 Your Cart")
            total_items = sum(item['quantity'] for item in st.session_state.product_cart)
            total_price = sum(item['price'] * item['quantity'] for item in st.session_state.product_cart)
            st.markdown(f"**Items:** {total_items}")
            st.markdown(f"**Total:** ₹{total_price}")
            if st.button("🛍️ Checkout", use_container_width=True):
                st.session_state.show_checkout = True

    # ==================== HOME SECTION ====================
    if st.session_state.menu == "Home":
        set_home_css()
        st.markdown("<h1 style='text-align:center;'>💊 CURANOVA</h1>", unsafe_allow_html=True)
        st.markdown("<h3 style='text-align:center;'>Welcome to your personal healthcare companion 🌿</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:#2193b0;'>Where Cure Meets Innovation</p>", unsafe_allow_html=True)

        st.subheader("🧭 Explore Services")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🏋️ Gym – Workout & Diet Plans", use_container_width=True):
                st.session_state.menu = "Gym"
                st.rerun()
        with col2:
            if st.button("🧘 Yoga – Daily Routines", use_container_width=True):
                st.session_state.menu = "Yoga"
                st.rerun()
        with col3:
            if st.button("🥗 Diet – Nutrition Guidance", use_container_width=True):
                st.session_state.menu = "Diet"
                st.rerun()

        col4, col5, col6 = st.columns(3)
        with col4:
            if st.button("👶 Kids Health – Growth Tips", use_container_width=True):
                st.session_state.menu = "Kids Health"
                st.rerun()
        with col5:
            if st.button("👵 Elderly Care – Wellness", use_container_width=True):
                st.session_state.menu = "Elderly Care"
                st.rerun()
        with col6:
            if st.button("📅 Appointments – Book Doctor", use_container_width=True):
                st.session_state.menu = "Appointments"
                st.rerun()

        st.markdown("---")
        st.subheader("🛍️ Products")
        colA, colB, colC = st.columns(3)
        with colA:
            if st.button("💪 Protein Store", use_container_width=True):
                st.session_state.menu = "Products"
                st.rerun()
        with colB:
            if st.button("🌿 Organic Food", use_container_width=True):
                st.session_state.menu = "Products"
                st.rerun()
        with colC:
            if st.button("🍱 Diet Delivery", use_container_width=True):
                st.session_state.menu = "Products"
                st.rerun()

    # ==================== GYM SECTION ====================
    elif st.session_state.menu == "Gym":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>🏋️ Gym Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>📅 Workout Plan Generator</div>", unsafe_allow_html=True)
        level = st.selectbox("Choose your level:", ["Beginner", "Intermediate", "Advanced"])
        goal = st.selectbox("Your goal:", ["Weight Loss", "Muscle Gain", "General Fitness"])

        if st.button("Generate Plan"):
            if level == "Beginner":
                st.markdown("<div class='card'>Day 1: Full Body (Squats, Pushups, Plank)<br>Day 2: Rest / Cardio<br>Day 3: Upper Body (Pullups, Shoulder Press)</div>", unsafe_allow_html=True)
            elif level == "Intermediate":
                st.markdown("<div class='card'>Day 1: Push (Bench Press, Shoulder Press)<br>Day 2: Pull (Deadlift, Rows)</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='card'>Day 1: Chest & Triceps<br>Day 2: Back & Biceps<br>Day 3: Legs</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🍽️ Suggested Diet Plan</div>", unsafe_allow_html=True)
        if goal == "Weight Loss":
            st.write("Breakfast: Oats + Eggs")
            st.write("Lunch: Grilled Chicken + Salad")
            st.write("Dinner: Soup + Vegetables")
        elif goal == "Muscle Gain":
            st.write("Breakfast: Protein Shake + Banana")
            st.write("Lunch: Rice + Chicken + Veggies")
            st.write("Dinner: Fish + Sweet Potato")
        else:
            st.write("Balanced meals with carbs, protein, and healthy fats.")

        st.markdown("<div class='card'>📊 Progress Tracker</div>", unsafe_allow_html=True)
        st.info("Track your sets, reps, calories, and weekly progress here.")

    # ==================== YOGA SECTION ====================
    elif st.session_state.menu == "Yoga":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>🧘 Yoga Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>📅 Choose Your Routine</div>", unsafe_allow_html=True)
        level = st.selectbox("Select your level:", ["Beginner", "Intermediate", "Advanced"])
        
        if st.button("Generate Routine"):
            if level == "Beginner":
                st.markdown("<div class='card'>Routine: Cat-Cow, Child's Pose, Downward Dog</div>", unsafe_allow_html=True)
            elif level == "Intermediate":
                st.markdown("<div class='card'>Routine: Sun Salutation, Warrior II, Triangle Pose</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='card'>Routine: Crow Pose, Headstand Prep, Wheel Pose</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🌬️ Guided Breathing</div>", unsafe_allow_html=True)
        st.write("Try Box Breathing: Inhale 4s → Hold 4s → Exhale 4s → Hold 4s")

        st.markdown("<div class='card'>🧘 Meditation Corner</div>", unsafe_allow_html=True)
        st.info("Close your eyes, breathe deeply, and focus on the present moment for 5 minutes.")

        st.markdown("<div class='card'>💡 Benefits of Yoga</div>", unsafe_allow_html=True)
        st.write("- Reduces stress")
        st.write("- Improves flexibility and balance")
        st.write("- Enhances sleep quality")

    # ==================== DIET SECTION ====================
    elif st.session_state.menu == "Diet":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>🥗 Diet Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🧑‍⚕️ Tell us about your health</div>", unsafe_allow_html=True)
        weight = st.number_input("Enter your weight (kg):", min_value=30, max_value=200, step=1)
        height = st.number_input("Enter your height (cm):", min_value=120, max_value=220, step=1)
        workout_level = st.selectbox("Workout level:", ["Sedentary", "Lightly Active", "Moderately Active", "Highly Active"])
        goal = st.selectbox("Your goal:", ["Weight Loss", "Weight Gain", "Healthy Maintenance"])

        if st.button("Generate Diet Plan"):
            bmi = round(weight / ((height/100)**2), 2)
            st.markdown(f"<div class='card'>📊 Your BMI: {bmi}</div>", unsafe_allow_html=True)

            if goal == "Weight Loss":
                st.markdown("<div class='card'>🍽️ Weight Loss Diet Plan</div>", unsafe_allow_html=True)
                st.write("Breakfast: Oats + Eggs + Green Tea")
                st.write("Lunch: Grilled Chicken/Fish + Salad")
                st.write("Snack: Nuts + Fruit")
                st.write("Dinner: Soup + Vegetables")
                st.write("Hydration: 2.5–3L water daily")
            elif goal == "Weight Gain":
                st.markdown("<div class='card'>🍽️ Weight Gain Diet Plan</div>", unsafe_allow_html=True)
                st.write("Breakfast: Protein Shake + Banana + Peanut Butter Toast")
                st.write("Lunch: Rice + Chicken/Fish + Vegetables")
                st.write("Snack: Yogurt + Nuts")
                st.write("Dinner: Paneer/Tofu + Sweet Potato + Lentils")
                st.write("Hydration: 3L water + Milk/Protein Drinks")
            else:
                st.markdown("<div class='card'>🍽️ Healthy Maintenance Diet Plan</div>", unsafe_allow_html=True)
                st.write("Breakfast: Whole grains + Eggs/Fruit")
                st.write("Lunch: Lean protein + Vegetables + Rice/Chapati")
                st.write("Snack: Seeds + Fruit")
                st.write("Dinner: Soup + Salad + Protein source")
                st.write("Hydration: 2–3L water daily")

        st.markdown("<div class='card'>🌿 Daily Healthy Life Tips</div>", unsafe_allow_html=True)
        st.write("- Eat fresh fruits and vegetables")
        st.write("- Avoid processed foods and excess sugar")
        st.write("- Drink plenty of water")
        st.write("- Include protein in every meal")
        st.write("- Practice portion control")

    # ==================== KIDS HEALTH SECTION ====================
    elif st.session_state.menu == "Kids Health":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>👶 Kids Health Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🧑‍⚕️ Child's Details</div>", unsafe_allow_html=True)
        age = st.number_input("Enter child's age (years):", min_value=1, max_value=18, step=1)
        
        if st.button("Get Health Tips"):
            if age < 5:
                st.markdown("<div class='card'>🍼 Toddler (1-5 years): Balanced nutrition, active play, regular checkups</div>", unsafe_allow_html=True)
            elif age < 12:
                st.markdown("<div class='card'>📚 Child (6-12 years): Nutritious meals, physical activity, good sleep habits</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='card'>🎓 Teen (13-18 years): Healthy eating, exercise, mental wellness</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🥗 Healthy Eating Tips for Kids</div>", unsafe_allow_html=True)
        st.write("- Include fruits and vegetables in every meal")
        st.write("- Limit sugary snacks and drinks")
        st.write("- Encourage family meal times")
        st.write("- Make healthy food fun and colorful")
        
        st.markdown("<div class='card'>🌿 Daily Wellness Tips</div>", unsafe_allow_html=True)
        st.write("- Ensure 8–10 hours of sleep")
        st.write("- Encourage outdoor play and physical activity")
        st.write("- Limit screen time")

    # ==================== ELDERLY CARE SECTION ====================
    elif st.session_state.menu == "Elderly Care":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>👵 Elderly Care Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🧑‍⚕️ Elderly Details</div>", unsafe_allow_html=True)
        age = st.number_input("Enter age (years):", min_value=50, max_value=120, step=1)
        health_goal = st.selectbox("Health goal:", ["Healthy Aging", "Joint Care", "Heart Health", "Diabetes Management"])

        if st.button("Generate Care Plan"):
            st.markdown(f"<div class='card'>📊 Age: {age} years | Goal: {health_goal}</div>", unsafe_allow_html=True)
            
            if health_goal == "Healthy Aging":
                st.markdown("<div class='card'>🥗 Balanced nutrition with lean protein, whole grains, fruits, vegetables</div>", unsafe_allow_html=True)
            elif health_goal == "Joint Care":
                st.markdown("<div class='card'>🥗 Omega-3 rich foods, turmeric, low-impact exercises</div>", unsafe_allow_html=True)
            elif health_goal == "Heart Health":
                st.markdown("<div class='card'>🥗 Low-salt diet, whole grains, leafy greens, lean proteins</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='card'>🥗 High-fiber foods, small frequent meals, monitor blood sugar</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🏃 Recommended Activities</div>", unsafe_allow_html=True)
        st.write("- Morning walks or light yoga")
        st.write("- Breathing exercises for relaxation")
        st.write("- Gentle stretching for flexibility")

        st.markdown("<div class='card'>💊 Medical Reminders</div>", unsafe_allow_html=True)
        st.write("- Take prescribed medications on time")
        st.write("- Schedule regular health check-ups")

    # ==================== APPOINTMENTS SECTION ====================
    elif st.session_state.menu == "Appointments":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>📅 Appointments Section</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>🧑‍⚕️ Book a Doctor Appointment</div>", unsafe_allow_html=True)
        doctor_name = st.text_input("Doctor's Name:")
        specialty = st.selectbox("Specialty:", ["General Physician", "Cardiologist", "Dermatologist", "Pediatrician", "Nutritionist", "Orthopedic"])
        appointment_date = st.date_input("Select Date:")
        appointment_time = st.time_input("Select Time:")
        
        if st.button("Confirm Appointment"):
            if doctor_name:
                st.markdown("<div class='card'>✅ Appointment Confirmed</div>", unsafe_allow_html=True)
                st.write(f"**Doctor:** {doctor_name}")
                st.write(f"**Specialty:** {specialty}")
                st.write(f"**Date:** {appointment_date}")
                st.write(f"**Time:** {appointment_time}")
                st.success("Your appointment details are ready!")
            else:
                st.error("Please enter doctor's name")

    # ==================== PRODUCTS SECTION ====================
    elif st.session_state.menu == "Products":
        set_home_css()
        
        st.markdown("<h1 style='text-align:center;'>🛍️ Curanova Health Store</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color: #2193b0;'>Premium health products delivered to your doorstep</p>", unsafe_allow_html=True)
        
        # Category selection
        st.markdown("### 📂 Shop by Category")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            if st.button("💪 Protein & Supplements", use_container_width=True):
                st.session_state.product_category = "Protein"
                st.rerun()
        with col2:
            if st.button("🥗 Organic Foods", use_container_width=True):
                st.session_state.product_category = "Organic"
                st.rerun()
        with col3:
            if st.button("🍱 Diet Meals", use_container_width=True):
                st.session_state.product_category = "Diet"
                st.rerun()
        with col4:
            if st.button("🌿 Wellness & Herbal", use_container_width=True):
                st.session_state.product_category = "Wellness"
                st.rerun()
        
        st.markdown("---")
        
        # Checkout screen
        if st.session_state.show_checkout:
            st.markdown("<h2 style='text-align:center;'>🛒 Checkout</h2>", unsafe_allow_html=True)
            
            total_price = 0
            for idx, item in enumerate(st.session_state.product_cart):
                col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
                item_total = item['price'] * item['quantity']
                total_price += item_total
                with col1:
                    st.markdown(f"**{item['name']}**")
                with col2:
                    st.markdown(f"₹{item['price']}")
                with col3:
                    st.markdown(f"x {item['quantity']}")
                with col4:
                    if st.button(f"Remove", key=f"remove_{idx}"):
                        st.session_state.product_cart.pop(idx)
                        st.rerun()
            
            st.markdown(f"### Total Amount: ₹{total_price}")
            
            # Delivery details
            st.markdown("### 📍 Delivery Information")
            col1, col2 = st.columns(2)
            with col1:
                full_name = st.text_input("Full Name")
                phone = st.text_input("Phone Number")
            with col2:
                address = st.text_area("Delivery Address")
                pincode = st.text_input("Pincode")
            
            payment_method = st.selectbox("Payment Method", ["Cash on Delivery", "UPI", "Credit/Debit Card"])
            
            if st.button("💰 Place Order", use_container_width=True):
                if full_name and phone and address:
                    st.balloons()
                    st.success(f"✅ ORDER CONFIRMED! Total: ₹{total_price}")
                    st.session_state.product_cart = []
                    st.session_state.show_checkout = False
                    st.rerun()
                else:
                    st.error("Please fill all delivery details")
            
            if st.button("← Back to Shopping"):
                st.session_state.show_checkout = False
                st.rerun()
        
        # Product categories
        elif st.session_state.product_category == "Protein":
            st.markdown("<h2 style='color: #2193b0;'>💪 Protein & Supplements</h2>", unsafe_allow_html=True)
            
            protein_products = [
                {"name": "Gold Standard Whey Protein", "price": 2499, "desc": "24g protein, 30 servings"},
                {"name": "Plant-Based Protein (Vegan)", "price": 2199, "desc": "22g protein, 28 servings"},
                {"name": "Mass Gainer Extreme", "price": 2999, "desc": "50g protein, 25 servings"},
                {"name": "BCAA Powder", "price": 1499, "desc": "Muscle recovery, 30 servings"},
                {"name": "Creatine Monohydrate", "price": 999, "desc": "Strength & power, 60 servings"},
                {"name": "Whey Isolate", "price": 3299, "desc": "25g protein, lactose-free"},
            ]
            
            for product in protein_products:
                with st.container():
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    with col1:
                        st.markdown(f"**{product['name']}**")
                        st.caption(product['desc'])
                    with col2:
                        st.markdown(" ")
                    with col3:
                        qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_{product['name']}", label_visibility="collapsed")
                    with col4:
                        if st.button(f"Add ₹{product['price']}", key=f"add_{product['name']}"):
                            add_to_cart(product['name'], product['price'], qty)
                    st.markdown("---")
        
        elif st.session_state.product_category == "Organic":
            st.markdown("<h2 style='color: #2193b0;'>🥗 Organic Foods</h2>", unsafe_allow_html=True)
            
            organic_products = [
                {"name": "Organic Quinoa (1kg)", "price": 499, "desc": "High protein, gluten-free"},
                {"name": "Organic Rolled Oats (1kg)", "price": 299, "desc": "Heart healthy, fiber rich"},
                {"name": "Chia Seeds (500g)", "price": 399, "desc": "Omega-3, antioxidants"},
                {"name": "Almonds (500g)", "price": 599, "desc": "Vitamin E, brain health"},
                {"name": "Walnuts (500g)", "price": 649, "desc": "Omega-3, heart health"},
                {"name": "Mixed Nuts Combo (1kg)", "price": 1299, "desc": "Assorted premium nuts"},
            ]
            
            for product in organic_products:
                with st.container():
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    with col1:
                        st.markdown(f"**{product['name']}**")
                        st.caption(product['desc'])
                    with col2:
                        st.markdown(" ")
                    with col3:
                        qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_{product['name']}", label_visibility="collapsed")
                    with col4:
                        if st.button(f"Add ₹{product['price']}", key=f"add_{product['name']}"):
                            add_to_cart(product['name'], product['price'], qty)
                    st.markdown("---")
        
        elif st.session_state.product_category == "Diet":
            st.markdown("<h2 style='color: #2193b0;'>🍱 Diet Meals</h2>", unsafe_allow_html=True)
            
            diet_products = [
                {"name": "Weight Loss Meal Plan", "price": 2499, "desc": "7 days, 21 meals, 1400-1600 kcal"},
                {"name": "Muscle Gain Meal Plan", "price": 2999, "desc": "7 days, 21 meals, 2600-2800 kcal"},
                {"name": "Keto Diet Plan", "price": 3299, "desc": "7 days, 21 meals, low carb"},
                {"name": "Grilled Chicken Bowl", "price": 249, "desc": "Single meal, 450 kcal, 35g protein"},
                {"name": "Paneer Tikka Bowl", "price": 229, "desc": "Single meal, 420 kcal, 25g protein"},
                {"name": "Vegan Buddha Bowl", "price": 199, "desc": "Single meal, 380 kcal, 18g protein"},
            ]
            
            for product in diet_products:
                with st.container():
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    with col1:
                        st.markdown(f"**{product['name']}**")
                        st.caption(product['desc'])
                    with col2:
                        st.markdown(" ")
                    with col3:
                        qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_{product['name']}", label_visibility="collapsed")
                    with col4:
                        if st.button(f"Add ₹{product['price']}", key=f"add_{product['name']}"):
                            add_to_cart(product['name'], product['price'], qty)
                    st.markdown("---")
        
        elif st.session_state.product_category == "Wellness":
            st.markdown("<h2 style='color: #2193b0;'>🌿 Wellness & Herbal</h2>", unsafe_allow_html=True)
            
            wellness_products = [
                {"name": "Ashwagandha Capsules", "price": 499, "desc": "60 caps, stress relief, energy"},
                {"name": "Turmeric + Ginger Capsules", "price": 399, "desc": "60 caps, anti-inflammatory"},
                {"name": "Green Tea (100 bags)", "price": 299, "desc": "Antioxidants, metabolism booster"},
                {"name": "Matcha Powder (100g)", "price": 599, "desc": "Energy, focus, antioxidants"},
                {"name": "Chamomile Tea (50 bags)", "price": 249, "desc": "Sleep, relaxation"},
                {"name": "Tulsi Drops (30ml)", "price": 349, "desc": "Immunity booster"},
            ]
            
            for product in wellness_products:
                with st.container():
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    with col1:
                        st.markdown(f"**{product['name']}**")
                        st.caption(product['desc'])
                    with col2:
                        st.markdown(" ")
                    with col3:
                        qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_{product['name']}", label_visibility="collapsed")
                    with col4:
                        if st.button(f"Add ₹{product['price']}", key=f"add_{product['name']}"):
                            add_to_cart(product['name'], product['price'], qty)
                    st.markdown("---")

    # ==================== PROFILE SECTION ====================
    elif st.session_state.menu == "Profile":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>👤 Your Profile</h2>", unsafe_allow_html=True)
        st.markdown("<div class='card'>📧 User Information</div>", unsafe_allow_html=True)
        st.write("User email will appear here")
        st.markdown("<div class='card'>📊 Health Stats</div>", unsafe_allow_html=True)
        st.write("- Track your BMI")
        st.write("- Monitor daily steps")
        st.write("- Set health goals")

    # ==================== AI ASSISTANT SECTION ====================
    elif st.session_state.menu == "AI Assistant":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>🤖 AI Health Assistant</h2>", unsafe_allow_html=True)
        
        st.markdown("<div class='card'>💬 Ask me anything about health</div>", unsafe_allow_html=True)
        user_question = st.text_input("Your question:")
        
        if st.button("Get Answer"):
            if "diet" in user_question.lower():
                st.info("🥗 For personalized diet plans, visit our Diet section!")
            elif "workout" in user_question.lower() or "gym" in user_question.lower():
                st.info("🏋️ Check out our Gym section for workout plans!")
            elif "yoga" in user_question.lower():
                st.info("🧘 Visit our Yoga section for daily routines!")
            elif "protein" in user_question.lower():
                st.info("💪 Check our Products section for protein supplements!")
            else:
                st.info("🤖 Thank you for your question! A health expert will respond soon.")

    # ==================== LOGOUT ====================
    elif st.session_state.menu == "Logout":
        st.session_state.logged_in = False
        st.session_state.product_cart = []
        st.rerun()