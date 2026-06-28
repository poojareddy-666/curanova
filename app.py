import streamlit as st
import pyrebase
import base64
from datetime import date
import math

if "menu" not in st.session_state:
    st.session_state.menu = "Home"


# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Curanova", page_icon="💚")

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "menu" not in st.session_state:
    st.session_state.menu = "Home"   # default to Home after login
if "product_cart" not in st.session_state:
    st.session_state.product_cart = []
if "show_checkout" not in st.session_state:
    st.session_state.show_checkout = False
if "product_category" not in st.session_state:
    st.session_state.product_category = "Protein"
if "workout_history" not in st.session_state:
    st.session_state.workout_history = []
if "yoga_streak" not in st.session_state:
    st.session_state.yoga_streak = 0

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
    
    /* Diet Card Styles */
    .diet-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #2193b0;
        transition: transform 0.3s ease;
        font-size: 16px;
    }
    
    .diet-card:hover {
        transform: translateX(5px);
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
    }
    
    /* Yoga Section Specific Styles */
    .yoga-card {
        background: linear-gradient(135deg, #f5f0e8 0%, #e8f0f5 100%);
        border-radius: 25px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 16px rgba(0,0,0,0.08);
        border-left: 8px solid #2193b0;
        transition: all 0.3s ease;
    }
    
    .yoga-card:hover {
        transform: translateX(5px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.12);
    }
    
    .asana-name {
        font-size: 1.3rem;
        font-weight: bold;
        color: #2193b0;
    }
    
    .sanskrit-name {
        font-size: 0.9rem;
        color: #6c757d;
        font-style: italic;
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
    st.toast(f"✨ Added!", icon="✅")

# 👉 LOGIN PAGE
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
            except Exception as e:
                error_msg = str(e)
                if "INVALID_PASSWORD" in error_msg or "EMAIL_NOT_FOUND" in error_msg:
                    st.error("❌ Invalid email or password. Please try again.")
                elif "TOO_MANY_ATTEMPTS" in error_msg:
                    st.error("❌ Too many failed attempts. Please try again later.")
                else:
                    st.error("❌ Login failed. Please check your credentials.")

    else:
        email = st.text_input("📧 Email")
        password = st.text_input("🔒 Password", type="password")

        if st.button("Signup"):
            try:
                auth.create_user_with_email_and_password(email, password)
                st.success("✅ Account created successfully! Please login.")
            except Exception as e:
                error_msg = str(e)
                if "EMAIL_EXISTS" in error_msg:
                    st.error("❌ Email already exists. Please login instead.")
                elif "WEAK_PASSWORD" in error_msg:
                    st.error("❌ Password is too weak. Use at least 6 characters.")
                else:
                    st.error("❌ Signup failed. Please try again.")
# 👉 AFTER LOGIN
else:
    menu = st.sidebar.radio("📌 Menu", 
    ["Home","Profile", "Gym", "Yoga", "Diet", "Kids Health", "Elderly Care", "Appointments", "Products", "AI Assistant", "Logout"], 
    key="sidebar_menu"
)

    # ---------------- HOME ----------------
    if menu == "Home":
        set_home_css()
        st.markdown("<h1 style='text-align:center;'>💚 CURANOVA</h1>", unsafe_allow_html=True)
        st.markdown("<h3 style='text-align:center;'>Welcome to your personal healthcare companion 🌿</h3>", unsafe_allow_html=True)

        # --- Explore Services ---
        st.subheader("🧭 Explore Services")

        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🏋️ Gym – Workout & Diet Plans"):
                st.session_state.menu = "Gym"
                st.rerun()
        with col2:
            if st.button("🧘 Yoga – Daily Routines"):
                st.session_state.menu = "Yoga"
                st.rerun()
        with col3:
            if st.button("🥗 Diet – Nutrition Guidance"):
                st.session_state.menu = "Diet"
                st.rerun()

        col4, col5, col6 = st.columns(3)
        with col4:
            if st.button("👶 Kids Health – Growth & Diet Tips"):
                st.session_state.menu = "Kids Health"
                st.rerun()
        with col5:
            if st.button("👵 Elderly Care – Wellness & Support"):
                st.session_state.menu = "Elderly Care"
                st.rerun()
        with col6:
            if st.button("📅 Appointments – Book Doctor Visits"):
                st.session_state.menu = "Appointments"
                st.rerun()
        st.markdown("---")
        st.subheader("🛍️ Products")

        colA, colB, colC = st.columns(3)
        with colA: 
            if st.button("💪 Protein Store"):
                st.session_state.menu = "Products"
                st.session_state.product_category = "Protein"
                st.rerun()
        with colB: 
            if st.button("🌿 Organic Food"):
                st.session_state.menu = "Products"
                st.session_state.product_category = "Organic"
                st.rerun()
        with colC: 
            if st.button("🍱 Diet Delivery"):
                st.session_state.menu = "Products"
                st.session_state.product_category = "Diet"
                st.rerun()
    elif menu == "Profile":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>👤 Profile Section</h2>", unsafe_allow_html=True)

        # Basic Info Card
        st.markdown("<div class='card'>📋 Personal Information</div>", unsafe_allow_html=True)
        name = st.text_input("Full Name:")
        age = st.number_input("Age:", min_value=1, max_value=120, step=1)
        gender = st.selectbox("Gender:", ["Male", "Female", "Other"])
        email = st.text_input("Email Address:")
        phone = st.text_input("Phone Number:")

        # Health Info Card
        st.markdown("<div class='card'>🧑‍⚕️ Health Information</div>", unsafe_allow_html=True)
        weight = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1)
        
        height = st.number_input("Height (cm):", min_value=120, max_value=220, step=1)
        goal = st.selectbox("Health Goal:", ["Weight Loss", "Weight Gain", "Healthy Maintenance", "Fitness", "Wellness"])

        # Preferences Card
        st.markdown("<div class='card'>⚙️ Preferences</div>", unsafe_allow_html=True)
        diet_pref = st.selectbox("Diet Preference:", ["Vegetarian", "Non-Vegetarian", "Vegan", "Balanced"])
        workout_pref = st.selectbox("Workout Preference:", ["Gym", "Yoga", "Home Workouts", "Outdoor Activities"])
        notify_pref = st.selectbox("Notifications:", ["Email", "SMS", "App Only"])

        # Save Profile
        if st.button("Save Profile"):
            st.success("✅ Profile saved successfully!")
            st.write(f"**Name:** {name}")
            st.write(f"**Age:** {age}")
            st.write(f"**Gender:** {gender}")
            st.write(f"**Email:** {email}")
            st.write(f"**Phone:** {phone}")
            st.write(f"**Weight:** {weight} kg | **Height:** {height} cm")
            st.write(f"**Goal:** {goal}")
            st.write(f"**Diet Preference:** {diet_pref}")
            st.write(f"**Workout Preference:** {workout_pref}")
            st.write(f"**Notifications:** {notify_pref}")

        # Future Features Card
        st.markdown("<div class='card'>🚀 Coming Soon</div>", unsafe_allow_html=True)
        st.info("Profile sync with cloud storage, personalized recommendations, and appointment history.")


    # ---------------- ENHANCED GYM SECTION ----------------
    elif menu == "Gym":
        set_home_css()
        
        # Create tabs for different features
        tab1, tab2, tab3, tab4 = st.tabs(["💪 Workout Plan", "📊 Progress Tracker", "🧮 Calculators", "🏆 Achievements"])
        
        # ========== TAB 1: WORKOUT PLAN ==========
        with tab1:
            st.markdown("<h2 style='text-align:center;'>🏋️ Workout Plan Generator</h2>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                level = st.selectbox("Choose your level:", ["Beginner", "Intermediate", "Advanced"])
                goal = st.selectbox("Your goal:", ["Weight Loss", "Muscle Gain", "General Fitness"])
                workout_days = st.slider("How many days can you workout per week?", 1, 6, 3)
            
            with col2:
                workout_duration = st.selectbox("Workout duration:", ["30 mins", "45 mins", "60 mins", "90 mins"])
                equipment = st.multiselect("Equipment available:", ["Dumbbells", "Barbell", "Resistance Bands", "Pull-up Bar", "Bench", "None (Bodyweight)"])
            
            if st.button("🎯 Generate My Custom Plan", use_container_width=True):
                st.markdown("### 📋 Your Personalized Workout Plan")
                
                if goal == "Weight Loss":
                    st.markdown("""
                    <div class='card'>
                        <h3>🔥 HIIT Cardio Focus (Weight Loss)</h3>
                        <p><strong>Monday:</strong> 30 mins HIIT + 15 mins core</p>
                        <p><strong>Tuesday:</strong> 45 mins steady state cardio</p>
                        <p><strong>Wednesday:</strong> Full body circuit (3 rounds)</p>
                        <p><strong>Thursday:</strong> Rest / Active recovery</p>
                        <p><strong>Friday:</strong> 30 mins HIIT + strength</p>
                        <p><strong>Saturday:</strong> Outdoor activity (walking/cycling)</p>
                        <p><strong>Sunday:</strong> Rest</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                elif goal == "Muscle Gain":
                    st.markdown("""
                    <div class='card'>
                        <h3>💪 Push/Pull/Legs Split (Muscle Gain)</h3>
                        <p><strong>Monday - Push:</strong> Bench Press, Shoulder Press, Triceps</p>
                        <p><strong>Tuesday - Pull:</strong> Deadlifts, Pull-ups, Bicep Curls</p>
                        <p><strong>Wednesday - Legs:</strong> Squats, Lunges, Leg Press</p>
                        <p><strong>Thursday - Rest</strong></p>
                        <p><strong>Friday - Upper Body:</strong> Focus on weak points</p>
                        <p><strong>Saturday - Lower Body:</strong> Glutes & Hamstrings focus</p>
                        <p><strong>Sunday - Rest</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class='card'>
                        <h3>🏃 Full Body Fitness (General Health)</h3>
                        <p><strong>Monday:</strong> Full body strength</p>
                        <p><strong>Tuesday:</strong> Cardio + core</p>
                        <p><strong>Wednesday:</strong> Rest / Yoga</p>
                        <p><strong>Thursday:</strong> Full body strength</p>
                        <p><strong>Friday:</strong> Active recovery (walking/swimming)</p>
                        <p><strong>Saturday:</strong> HIIT + mobility</p>
                        <p><strong>Sunday:</strong> Rest</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Diet plan based on goal and workout plan
                st.markdown("### 🍽️ Personalized Diet Plan According to Your Workout")
                
                if goal == "Weight Loss":
                    st.markdown("""
                    <div class='card'>
                        <h3>🥗 Weight Loss Diet Plan (Calorie Deficit: 1800-2000 kcal)</h3>
                        <p><strong>Pre-Workout Meal (30 mins before):</strong> Banana + Black coffee</p>
                        <p><strong>Post-Workout Meal (within 1 hour):</strong> Protein shake + Apple</p>
                        <p><strong>Breakfast:</strong> Oats with berries + 2 egg whites + Green tea</p>
                        <p><strong>Lunch:</strong> Grilled chicken/fish + Brown rice + Steamed vegetables</p>
                        <p><strong>Evening Snack:</strong> Greek yogurt + Handful of almonds</p>
                        <p><strong>Dinner:</strong> Vegetable soup + Grilled paneer/tofu + Salad</p>
                        <p><strong>Hydration:</strong> 2.5-3L water + Green tea</p>
                        <p><strong>Protein Target:</strong> 1.6g per kg bodyweight</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                elif goal == "Muscle Gain":
                    st.markdown("""
                    <div class='card'>
                        <h3>💪 Muscle Gain Diet Plan (Calorie Surplus: 2600-2800 kcal)</h3>
                        <p><strong>Pre-Workout Meal (45 mins before):</strong> Peanut butter sandwich + Banana</p>
                        <p><strong>Post-Workout Meal (within 1 hour):</strong> Whey protein + Creatine + Dates</p>
                        <p><strong>Breakfast:</strong> 4 egg omelet + Whole grain toast + Protein shake + Fruits</p>
                        <p><strong>Lunch:</strong> Brown rice + Chicken breast + Lentils + Vegetables</p>
                        <p><strong>Evening Snack:</strong> Sweet potato + Greek yogurt + Mixed nuts</p>
                        <p><strong>Dinner:</strong> Salmon/Paneer + Quinoa + Green vegetables</p>
                        <p><strong>Before Bed:</strong> Casein protein or Cottage cheese</p>
                        <p><strong>Hydration:</strong> 3-3.5L water + Milk</p>
                        <p><strong>Protein Target:</strong> 2.0g per kg bodyweight</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class='card'>
                        <h3>🥩 General Fitness Diet Plan (Maintenance: 2200-2400 kcal)</h3>
                        <p><strong>Pre-Workout Meal:</strong> Apple or Banana</p>
                        <p><strong>Post-Workout Meal:</strong> Protein shake or Eggs</p>
                        <p><strong>Breakfast:</strong> Whole grain cereal + Milk + Mixed fruits + Nuts</p>
                        <p><strong>Lunch:</strong> Lean protein + Brown rice/Chapati + Vegetables</p>
                        <p><strong>Evening Snack:</strong> Fruit + Yogurt + Seeds</p>
                        <p><strong>Dinner:</strong> Fish/Chicken/Tofu + Salad + Soup</p>
                        <p><strong>Hydration:</strong> 2.5-3L water</p>
                        <p><strong>Protein Target:</strong> 1.4g per kg bodyweight</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Additional nutrition tips
                st.info("💡 **Pro Tip:** Eat your post-workout meal within 1 hour of training for optimal recovery and muscle growth!")
        
        # ========== TAB 2: PROGRESS TRACKER ==========
        with tab2:
            st.markdown("<h2 style='text-align:center;'>📊 Progress Tracker</h2>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                exercise_name = st.text_input("Exercise name:", placeholder="e.g., Bench Press")
                weight_lifted = st.number_input("Weight lifted (kg):", min_value=0, max_value=500, step=5)
            
            with col2:
                reps_done = st.number_input("Reps completed:", min_value=1, max_value=50, step=1)
                sets_done = st.number_input("Sets completed:", min_value=1, max_value=10, step=1)
            
            if st.button("💾 Log This Workout"):
                st.session_state.workout_history.append({
                    "date": str(date.today()),
                    "exercise": exercise_name,
                    "weight": weight_lifted,
                    "reps": reps_done,
                    "sets": sets_done
                })
                st.success("✅ Workout logged successfully!")
            
            # Display workout history
            if st.session_state.workout_history:
                st.markdown("### 📜 Recent Workouts")
                for log in st.session_state.workout_history[-5:]:  # Show last 5
                    st.markdown(f"**{log['date']}** - {log['exercise']}: {log['weight']}kg × {log['reps']} reps × {log['sets']} sets")
            else:
                st.info("No workouts logged yet. Start tracking your progress!")
        
        # ========== TAB 3: CALCULATORS ==========
        with tab3:
            st.markdown("<h2 style='text-align:center;'>🧮 Fitness Calculators</h2>", unsafe_allow_html=True)
            
            calc_type = st.radio("Select calculator:", ["1RM Calculator", "BMR Calculator", "Calorie Burn", "BMI Calculator"], horizontal=True)
            
            if calc_type == "1RM Calculator":
                st.markdown("<div class='card'>🏋️ One Rep Max Calculator</div>", unsafe_allow_html=True)
                weight = st.number_input("Weight lifted (kg):", min_value=1, max_value=500, step=5)
                reps = st.number_input("Number of reps:", min_value=1, max_value=15, step=1)
                if st.button("Calculate 1RM"):
                    one_rm = weight * (1 + reps / 30)
                    st.success(f"🎯 Your estimated 1 Rep Max is: **{one_rm:.1f} kg**")
                    
                    if one_rm < 60:
                        st.info("📊 Level: Beginner - Keep training!")
                    elif one_rm < 100:
                        st.info("📊 Level: Intermediate - Good progress!")
                    elif one_rm < 140:
                        st.info("📊 Level: Advanced - Great strength!")
                    else:
                        st.info("📊 Level: Elite - Excellent work!")
            
            elif calc_type == "BMR Calculator":
                st.markdown("<div class='card'>🔥 Basal Metabolic Rate Calculator</div>", unsafe_allow_html=True)
                weight_bmr = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1)
                height_bmr = st.number_input("Height (cm):", min_value=100, max_value=250, step=1)
                age_bmr = st.number_input("Age (years):", min_value=15, max_value=100, step=1)
                gender = st.radio("Gender:", ["Male", "Female"])
                
                if st.button("Calculate BMR"):
                    if gender == "Male":
                        bmr = 88.362 + (13.397 * weight_bmr) + (4.799 * height_bmr) - (5.677 * age_bmr)
                    else:
                        bmr = 447.593 + (9.247 * weight_bmr) + (3.098 * height_bmr) - (4.330 * age_bmr)
                    st.success(f"🔥 Your BMR is: **{bmr:.0f} kcal/day**")
                    st.info("This is the calories your body needs at complete rest")
            
            elif calc_type == "BMI Calculator":
                st.markdown("<div class='card'>📊 BMI Calculator</div>", unsafe_allow_html=True)
                weight_bmi = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1, key="bmi_weight")
                height_bmi = st.number_input("Height (cm):", min_value=100, max_value=250, step=1, key="bmi_height")
                if st.button("Calculate BMI"):
                    bmi = weight_bmi / ((height_bmi/100) ** 2)
                    st.success(f"🎯 Your BMI is: **{bmi:.1f}**")
                    if bmi < 18.5:
                        st.info("📊 Category: Underweight")
                    elif bmi < 25:
                        st.info("📊 Category: Normal weight")
                    elif bmi < 30:
                        st.info("📊 Category: Overweight")
                    else:
                        st.info("📊 Category: Obese")
            
            else:  # Calorie Burn
                st.markdown("<div class='card'>🔥 Calorie Burn Calculator</div>", unsafe_allow_html=True)
                activity = st.selectbox("Activity:", ["Running (10 min/km)", "Cycling", "Swimming", "Walking", "HIIT", "Weight Training"])
                duration = st.number_input("Duration (minutes):", min_value=5, max_value=180, step=5)
                weight_cal = st.number_input("Your weight (kg):", min_value=30, max_value=200, step=1)
                
                if st.button("Calculate Calories Burned"):
                    calories_per_min = {
                        "Running (10 min/km)": 10,
                        "Cycling": 8,
                        "Swimming": 9,
                        "Walking": 5,
                        "HIIT": 12,
                        "Weight Training": 7
                    }
                    calories_burned = calories_per_min[activity] * duration * (weight_cal / 70)
                    st.success(f"🔥 You burned approximately **{calories_burned:.0f} calories**!")
        
        # ========== TAB 4: ACHIEVEMENTS ==========
        with tab4:
            st.markdown("<h2 style='text-align:center;'>🏆 Your Achievements</h2>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown("""
                <div class='card'>
                    🎯 <strong>First Workout</strong><br>
                    Complete your first workout
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div class='card'>
                    💪 <strong>7-Day Streak</strong><br>
                    Workout for 7 days straight
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown("""
                <div class='card'>
                    🏋️ <strong>100kg Club</strong><br>
                    Lift 100kg in any exercise
                </div>
                """, unsafe_allow_html=True)
            
            # Check if user has logged any workouts
            if len(st.session_state.workout_history) > 0:
                st.balloons()
                st.success(f"🎉 Great job! You've completed {len(st.session_state.workout_history)} workouts so far!")
            
            st.markdown("""
            <div class='card'>
                🌟 <strong>Coming Soon</strong><br>
                More achievements unlocked as you progress!
            </div>
            """, unsafe_allow_html=True)

    # ---------------- YOGA SECTION WITH WEIGHT LOSS & WEIGHT GAIN ASANAS ----------------
    elif menu == "Yoga":
        set_home_css()
        
        # Create tabs for different yoga features
        tab1, tab2, tab3, tab4, tab5, tab6 ,tab7= st.tabs(["🧘 Daily Routine", "📚 Asanas Library", "🔥 Weight Loss Asanas", "💪 Weight Gain Asanas", "🌬️ Pranayama", "🧠 Meditation", "🏆 Yoga Challenges"])
        
        # ========== TAB 1: DAILY ROUTINE ==========
        with tab1:
            st.markdown("<h2 style='text-align:center;'>🧘 Your Daily Yoga Routine</h2>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                time_of_day = st.selectbox("Select time of day:", ["Morning (Sunrise)", "Evening (Sunset)", "Before Bed"])
                level = st.selectbox("Your experience level:", ["Beginner", "Intermediate", "Advanced"])
                duration = st.selectbox("Duration:", ["15 mins", "30 mins", "45 mins", "60 mins"])
            
            with col2:
                focus_area = st.multiselect("Focus areas:", ["Full Body", "Flexibility", "Strength", "Back Care", "Neck & Shoulders", "Hip Opening", "Stress Relief"])
            
            if st.button("✨ Generate My Routine", use_container_width=True):
                st.markdown("### 📋 Your Personalized Yoga Routine")
                
                if time_of_day == "Morning (Sunrise)":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>🌅 Morning Energy Flow</h3>
                        <p><strong>1. Tadasana (Mountain Pose)</strong> - 1 min → Grounding and centering</p>
                        <p><strong>2. Surya Namaskar (Sun Salutation)</strong> - 5 rounds → Full body warm-up</p>
                        <p><strong>3. Trikonasana (Triangle Pose)</strong> - 1 min each side → Side body stretch</p>
                        <p><strong>4. Bhujangasana (Cobra Pose)</strong> - 1 min → Backbend, chest opening</p>
                        <p><strong>5. Adho Mukha Svanasana (Downward Dog)</strong> - 2 min → Full body stretch</p>
                        <p><strong>6. Savasana (Corpse Pose)</strong> - 3 min → Deep relaxation</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                elif time_of_day == "Evening (Sunset)":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>🌙 Evening Wind Down</h3>
                        <p><strong>1. Balasana (Child's Pose)</strong> - 2 min → Gentle hip opening</p>
                        <p><strong>2. Marjaryasana/Bitilasana (Cat-Cow)</strong> - 2 min → Spine mobility</p>
                        <p><strong>3. Paschimottanasana (Seated Forward Fold)</strong> - 2 min → Hamstring stretch</p>
                        <p><strong>4. Supta Matsyendrasana (Supine Twist)</strong> - 1 min each side → Spinal twist</p>
                        <p><strong>5. Viparita Karani (Legs Up Wall)</strong> - 5 min → Relaxation, circulation</p>
                        <p><strong>6. Savasana (Corpse Pose)</strong> - 5 min → Deep rest</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>🛌 Bedtime Relaxation</h3>
                        <p><strong>1. Sukhasana (Easy Pose)</strong> - 2 min → Seated meditation</p>
                        <p><strong>2. Ananda Balasana (Happy Baby)</strong> - 2 min → Hip opening, relaxation</p>
                        <p><strong>3. Supta Baddha Konasana (Reclining Bound Angle)</strong> - 3 min → Inner thigh stretch</p>
                        <p><strong>4. Jathara Parivartanasana (Reclining Twist)</strong> - 1 min each side → Spinal release</p>
                        <p><strong>5. Yoga Nidra (Yogic Sleep)</strong> - 10 min → Deep relaxation</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                if "Back Care" in focus_area:
                    st.info("💡 **For Back Care:** Add Cat-Cow pose, Child's pose, and gentle twists to your routine")
                if "Stress Relief" in focus_area:
                    st.info("💡 **For Stress Relief:** Focus on deep breathing and longer Savasana")
                
                st.success("🌟 Remember to listen to your body and breathe deeply throughout the practice!")
        
        # ========== TAB 2: ASANAS LIBRARY ==========
        with tab2:
            st.markdown("<h2 style='text-align:center;'>📚 Yoga Asanas Library</h2>", unsafe_allow_html=True)
            
            # Category filter
            asana_category = st.selectbox("Filter by category:", ["All", "Standing Poses", "Sitting Poses", "Forward Bends", "Backbends", "Balancing Poses"])
            
            # Asanas database
            all_asanas = {
                "Standing Poses": [
                    {"name": "Tadasana", "sanskrit": "Mountain Pose", "benefits": "Improves posture, strengthens thighs and core", "instructions": "Stand tall with feet together, arms at sides, weight evenly distributed"},
                    {"name": "Vrksasana", "sanskrit": "Tree Pose", "benefits": "Improves balance, strengthens legs and core", "instructions": "Place one foot on opposite thigh, hands at heart center"},
                    {"name": "Trikonasana", "sanskrit": "Triangle Pose", "benefits": "Stretches hamstrings, opens chest, improves digestion", "instructions": "Extend arms, hinge at hip, reach one hand to shin"},
                    {"name": "Veerabhadrasana", "sanskrit": "Warrior Pose", "benefits": "Builds leg strength, opens hips, improves stamina", "instructions": "Lunge position, arms extended overhead, gaze forward"},
                ],
                "Sitting Poses": [
                    {"name": "Padmasana", "sanskrit": "Lotus Pose", "benefits": "Calms mind, improves posture, opens hips", "instructions": "Cross legs with feet on opposite thighs"},
                    {"name": "Sukhasana", "sanskrit": "Easy Pose", "benefits": "Great for meditation, opens hips", "instructions": "Simple cross-legged sitting position"},
                    {"name": "Dandasana", "sanskrit": "Staff Pose", "benefits": "Improves posture, strengthens back", "instructions": "Sit with legs straight, back tall, hands by hips"},
                    {"name": "Baddha Konasana", "sanskrit": "Butterfly Pose", "benefits": "Opens hips, stretches inner thighs", "instructions": "Soles of feet together, knees drop to sides"},
                ],
                "Forward Bends": [
                    {"name": "Paschimottanasana", "sanskrit": "Seated Forward Fold", "benefits": "Calms mind, stretches spine", "instructions": "Fold forward from hips, reach for feet"},
                    {"name": "Uttanasana", "sanskrit": "Standing Forward Fold", "benefits": "Releases back tension, calms nervous system", "instructions": "Fold forward from hips, bend knees if needed"},
                    {"name": "Balasana", "sanskrit": "Child's Pose", "benefits": "Restorative, releases back", "instructions": "Kneel and fold forward, arms extended or by sides"},
                ],
                "Backbends": [
                    {"name": "Bhujangasana", "sanskrit": "Cobra Pose", "benefits": "Strengthens spine, opens chest", "instructions": "Lie on stomach, press up keeping pelvis on floor"},
                    {"name": "Urdhva Mukha Svanasana", "sanskrit": "Upward Dog", "benefits": "Strengthens arms, opens chest", "instructions": "Straighten arms, tops of feet on floor"},
                    {"name": "Setu Bandhasana", "sanskrit": "Bridge Pose", "benefits": "Strengthens glutes, opens heart", "instructions": "Lie on back, lift hips toward ceiling"},
                ],
                "Balancing Poses": [
                    {"name": "Natarajasana", "sanskrit": "Dancer's Pose", "benefits": "Improves balance, opens chest", "instructions": "Stand on one leg, hold opposite foot behind you"},
                    {"name": "Garudasana", "sanskrit": "Eagle Pose", "benefits": "Balances energy, opens shoulders", "instructions": "Cross legs and arms, hook feet and hands"},
                    {"name": "Bakasana", "sanskrit": "Crow Pose", "benefits": "Builds arm strength, improves focus", "instructions": "Balance on hands with knees on triceps"},
                ],
            }
            
            # Display asanas based on category
            asanas_to_show = []
            if asana_category == "All":
                for category in all_asanas:
                    asanas_to_show.extend(all_asanas[category])
            else:
                if asana_category in all_asanas:
                    asanas_to_show = all_asanas[asana_category]
            
            # Display asanas in a grid
            cols = st.columns(2)
            for idx, asana in enumerate(asanas_to_show):
                with cols[idx % 2]:
                    with st.expander(f"🧘 {asana['name']} - {asana['sanskrit']}"):
                        st.markdown(f"**Benefits:** {asana['benefits']}")
                        st.markdown(f"**How to do:** {asana['instructions']}")
                        st.markdown("---")
                        if st.button(f"Add to Today's Routine", key=f"add_{asana['name']}"):
                            st.success(f"✅ {asana['name']} added to your routine!")
        
        # ========== TAB 3: WEIGHT LOSS ASANAS ==========
        with tab3:
            st.markdown("<h2 style='text-align:center;'>🔥 Yoga for Weight Loss</h2>", unsafe_allow_html=True)
            st.markdown("<p style='text-align:center;'>These dynamic yoga poses help burn calories and boost metabolism</p>", unsafe_allow_html=True)
            
            weight_loss_asanas = [
                {"name": "Surya Namaskar", "sanskrit": "Sun Salutation", "benefits": "Burns 200-300 calories in 15 minutes, full body workout", "duration": "12 rounds", "intensity": "High"},
                {"name": "Chakrasana", "sanskrit": "Wheel Pose", "benefits": "Strengthens arms, legs, and core; boosts metabolism", "duration": "5-8 breaths", "intensity": "Advanced"},
                {"name": "Paripurna Navasana", "sanskrit": "Boat Pose", "benefits": "Strengthens core, improves digestion, burns belly fat", "duration": "30-60 seconds", "intensity": "Medium"},
                {"name": "Ustrasana", "sanskrit": "Camel Pose", "benefits": "Opens chest, improves posture, stimulates thyroid", "duration": "30 seconds", "intensity": "Medium"},
                {"name": "Adho Mukha Svanasana", "sanskrit": "Downward Dog", "benefits": "Full body stretch, improves circulation", "duration": "1-2 minutes", "intensity": "Medium"},
                {"name": "Utkatasana", "sanskrit": "Chair Pose", "benefits": "Strengthens thighs, burns calories, improves stamina", "duration": "30-60 seconds", "intensity": "High"},
                {"name": "Trikonasana", "sanskrit": "Triangle Pose", "benefits": "Tones waist, improves digestion, reduces belly fat", "duration": "30 seconds each side", "intensity": "Medium"},
                {"name": "Dhanurasana", "sanskrit": "Bow Pose", "benefits": "Strengthens back, burns abdominal fat", "duration": "30 seconds", "intensity": "Medium"},
                {"name": "Kumbhakasana", "sanskrit": "Plank Pose", "benefits": "Strengthens core, burns calories, builds endurance", "duration": "30-60 seconds", "intensity": "High"},
                {"name": "Virabhadrasana", "sanskrit": "Warrior Pose", "benefits": "Builds leg strength, improves stamina, burns calories", "duration": "30-60 seconds each side", "intensity": "Medium-High"},
            ]
            
            col1, col2 = st.columns(2)
            for idx, asana in enumerate(weight_loss_asanas):
                with col1 if idx % 2 == 0 else col2:
                    with st.expander(f"🔥 {asana['name']} - {asana['sanskrit']}"):
                        st.markdown(f"**Benefits:** {asana['benefits']}")
                        st.markdown(f"**Hold Duration:** {asana['duration']}")
                        st.markdown(f"**Intensity Level:** {asana['intensity']}")
                        st.markdown("---")
                        if st.button(f"Add to Weight Loss Routine", key=f"wl_{asana['name']}"):
                            st.success(f"✅ {asana['name']} added to your weight loss routine!")
            
            st.markdown("""
            <div class='yoga-card'>
                <h3>📋 Sample Weight Loss Yoga Routine</h3>
                <p><strong>Morning Routine (30 mins):</strong></p>
                <p>1. 5 rounds of Surya Namaskar (10 mins) → Full body warm-up</p>
                <p>2. Utkatasana (1 min) → Thigh strengthening</p>
                <p>3. Trikonasana (1 min each side) → Waist toning</p>
                <p>4. Navasana (1 min) → Core strengthening</p>
                <p>5. Kumbhakasana (1 min) → Full body engagement</p>
                <p>6. Savasana (5 mins) → Relaxation</p>
                <p>🔥 Practice daily for best results!</p>
            </div>
            """, unsafe_allow_html=True)
        
        # ========== TAB 4: WEIGHT GAIN ASANAS ==========
        with tab4:
            st.markdown("<h2 style='text-align:center;'>💪 Yoga for Weight Gain</h2>", unsafe_allow_html=True)
            st.markdown("<p style='text-align:center;'>These yoga poses help build muscle mass and improve appetite</p>", unsafe_allow_html=True)
            
            weight_gain_asanas = [
                {"name": "Virabhadrasana", "sanskrit": "Warrior Pose", "benefits": "Builds leg and arm muscles, increases appetite", "duration": "45-60 seconds each side", "intensity": "High"},
                {"name": "Chaturanga Dandasana", "sanskrit": "Four-Limbed Staff Pose", "benefits": "Strengthens arms, chest, and core; builds upper body mass", "duration": "30 seconds", "intensity": "Advanced"},
                {"name": "Pincha Mayurasana", "sanskrit": "Feathered Peacock Pose", "benefits": "Builds shoulder and arm strength, improves balance", "duration": "30-60 seconds", "intensity": "Advanced"},
                {"name": "Salabhasana", "sanskrit": "Locust Pose", "benefits": "Strengthens back muscles, improves posture", "duration": "30-45 seconds", "intensity": "Medium"},
                {"name": "Bhujangasana", "sanskrit": "Cobra Pose", "benefits": "Strengthens spine and back muscles", "duration": "30 seconds", "intensity": "Medium"},
                {"name": "Dhanurasana", "sanskrit": "Bow Pose", "benefits": "Strengthens back and leg muscles", "duration": "30 seconds", "intensity": "Medium"},
                {"name": "Setu Bandhasana", "sanskrit": "Bridge Pose", "benefits": "Strengthens glutes, thighs, and back", "duration": "30-60 seconds", "intensity": "Medium"},
                {"name": "Adho Mukha Vrksasana", "sanskrit": "Handstand", "benefits": "Builds shoulder and arm strength, improves circulation", "duration": "30 seconds", "intensity": "Advanced"},
                {"name": "Purvottanasana", "sanskrit": "Upward Plank Pose", "benefits": "Strengthens arms, wrists, and legs", "duration": "30 seconds", "intensity": "Medium-High"},
                {"name": "Vasisthasana", "sanskrit": "Side Plank Pose", "benefits": "Builds oblique and arm strength", "duration": "30 seconds each side", "intensity": "High"},
            ]
            
            col1, col2 = st.columns(2)
            for idx, asana in enumerate(weight_gain_asanas):
                with col1 if idx % 2 == 0 else col2:
                    with st.expander(f"💪 {asana['name']} - {asana['sanskrit']}"):
                        st.markdown(f"**Benefits:** {asana['benefits']}")
                        st.markdown(f"**Hold Duration:** {asana['duration']}")
                        st.markdown(f"**Intensity Level:** {asana['intensity']}")
                        st.markdown("---")
                        if st.button(f"Add to Weight Gain Routine", key=f"wg_{asana['name']}"):
                            st.success(f"✅ {asana['name']} added to your weight gain routine!")
            
            st.markdown("""
            <div class='yoga-card'>
                <h3>📋 Sample Weight Gain Yoga Routine</h3>
                <p><strong>Morning Routine (45 mins):</strong></p>
                <p>1. Surya Namaskar (3 rounds) → Warm-up (10 mins)</p>
                <p>2. Virabhadrasana Series (10 mins) → Build leg muscles</p>
                <p>3. Chaturanga Dandasana (1 min) → Upper body strength</p>
                <p>4. Salabhasana (2 mins) → Back strengthening</p>
                <p>5. Dhanurasana (1 min) → Full body engagement</p>
                <p>6. Setu Bandhasana (2 mins) → Glute and core work</p>
                <p>7. Savasana (5 mins) → Recovery</p>
                <p>💪 Combine with protein-rich diet for muscle gain!</p>
            </div>
            """, unsafe_allow_html=True)
        
        # ========== TAB 5: PRANAYAMA (BREATHING) ==========
        with tab5:
            st.markdown("<h2 style='text-align:center;'>🌬️ Pranayama - Breathing Exercises</h2>", unsafe_allow_html=True)
            
            breathing_technique = st.selectbox("Select breathing technique:", [
                "Anulom Vilom (Alternate Nostril)",
                "Kapalbhati (Skull Shining)",
                "Bhastrika (Bellows Breath)",
                "Ujjayi (Ocean Breath)",
                "Bhramari (Bee Breath)"
            ])
            
            breathing_duration = st.slider("Duration (minutes):", 1, 20, 5)
            
            if st.button("🌊 Start Breathing Exercise", use_container_width=True):
                if breathing_technique == "Anulom Vilom (Alternate Nostril)":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>🌿 Anulom Vilom - Alternate Nostril Breathing</h3>
                        <p><strong>Benefits:</strong> Balances left and right brain, reduces stress, improves respiratory function</p>
                        <p><strong>Instructions:</strong></p>
                        <p>1. Sit comfortably with straight spine</p>
                        <p>2. Close right nostril with thumb, inhale through left - 4 seconds</p>
                        <p>3. Close left nostril with ring finger, exhale through right - 4 seconds</p>
                        <p>4. Inhale through right - 4 seconds</p>
                        <p>5. Close right, exhale through left - 4 seconds</p>
                        <p>6. Repeat for selected duration</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                elif breathing_technique == "Kapalbhati (Skull Shining)":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>💨 Kapalbhati - Skull Shining Breath</h3>
                        <p><strong>Benefits:</strong> Detoxifies lungs, strengthens diaphragm, improves digestion</p>
                        <p><strong>Instructions:</strong></p>
                        <p>1. Sit in comfortable position, spine straight</p>
                        <p>2. Take a deep inhale</p>
                        <p>3. Exhale forcefully through nose, pulling navel toward spine</p>
                        <p>4. Let inhale happen naturally</p>
                        <p>5. Repeat 20-30 pumps per round</p>
                        <p>⚠️ Avoid if pregnant or have high blood pressure</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                else:
                    st.markdown(f"""
                    <div class='yoga-card'>
                        <h3>🧘 {breathing_technique}</h3>
                        <p>Practice for {breathing_duration} minutes with proper posture.</p>
                        <p>Focus on your breath. Sit comfortably with spine straight.</p>
                        <p>Close your eyes and breathe naturally.</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.info(f"⏰ Practice for {breathing_duration} minutes. Focus on your breath.")
        
        # ========== TAB 6: MEDITATION ==========
        with tab6:
            st.markdown("<h2 style='text-align:center;'>🧠 Meditation Corner</h2>", unsafe_allow_html=True)
            
            meditation_type = st.selectbox("Choose meditation type:", [
                "Mindfulness Meditation",
                "Loving-Kindness (Metta)",
                "Body Scan",
                "Visualization",
                "Mantra Meditation"
            ])
            
            meditation_duration = st.select_slider("Meditation duration:", options=["5 mins", "10 mins", "15 mins", "20 mins", "30 mins"])
            
            if st.button("🎧 Start Meditation Session", use_container_width=True):
                st.balloons()
                st.success(f"🧘 Starting {meditation_duration} {meditation_type} meditation...")
                st.markdown("""
                <div class='yoga-card'>
                    <h3>✨ Find a comfortable position</h3>
                    <p>• Sit with spine straight but not rigid</p>
                    <p>• Close your eyes gently</p>
                    <p>• Take 3 deep breaths to settle in</p>
                    <p>• Set an intention for your practice</p>
                </div>
                """, unsafe_allow_html=True)
                
                if meditation_type == "Mindfulness Meditation":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>🧘 Mindfulness Meditation Guide</h3>
                        <p>1. Bring attention to your natural breath</p>
                        <p>2. Notice sensations without judgment</p>
                        <p>3. When mind wanders, gently return to breath</p>
                        <p>4. Expand awareness to whole body</p>
                        <p>5. Slowly bring awareness back when time ends</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                elif meditation_type == "Loving-Kindness (Metta)":
                    st.markdown("""
                    <div class='yoga-card'>
                        <h3>💖 Loving-Kindness Meditation Guide</h3>
                        <p>1. Start with yourself: "May I be happy, safe, and healthy"</p>
                        <p>2. Extend to loved ones: "May you be happy, safe, and healthy"</p>
                        <p>3. Extend to neutral people: "May you be happy, safe, and healthy"</p>
                        <p>4. Extend to all beings everywhere: "May all beings be happy, safe, and healthy"</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        # ========== TAB 7: YOGA CHALLENGES ==========
        with tab7:
            st.markdown("<h2 style='text-align:center;'>🏆 Yoga Challenges</h2>", unsafe_allow_html=True)
            
            st.markdown("### Join a Challenge and Transform Your Practice!")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("""
                <div class='card'>
                    <h3>🧘 7-Day Flexibility</h3>
                    <p>Daily 15-min routines</p>
                    <p>Focus: Hamstrings, hips, spine</p>
                    <p>Level: Beginner</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Join 7-Day Challenge", key="challenge1", use_container_width=True):
                    st.success("🎉 You've joined the 7-Day Flexibility Challenge! Day 1 starts tomorrow!")
            
            with col2:
                st.markdown("""
                <div class='card'>
                    <h3>💪 30-Day Strength</h3>
                    <p>Daily 30-min practices</p>
                    <p>Focus: Arm balances, core, backbends</p>
                    <p>Level: Intermediate</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Join 30-Day Challenge", key="challenge2", use_container_width=True):
                    st.success("🎉 You've joined the 30-Day Strength Challenge! Get ready to build power!")
            
            with col3:
                st.markdown("""
                <div class='card'>
                    <h3>🌞 21-Day Morning Flow</h3>
                    <p>Daily 20-min sunrise practice</p>
                    <p>Focus: Energy, focus, flexibility</p>
                    <p>Level: All levels</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Join 21-Day Challenge", key="challenge3", use_container_width=True):
                    st.success("🎉 You've joined the 21-Day Morning Flow Challenge! Rise and shine!")
            
            # Daily Check-in
            st.markdown("---")
            st.markdown("### 📝 Daily Practice Check-in")
            
            today_feeling = st.select_slider("How was your practice today?", options=["😔 Not great", "😐 Okay", "🙂 Good", "😊 Great", "🌟 Amazing"])
            practice_minutes = st.number_input("Minutes practiced today:", min_value=0, max_value=180, step=5)
            
            if st.button("Log Today's Practice"):
                st.success(f"✅ Logged! {practice_minutes} minutes of yoga. Keep up the great work!")
                st.session_state.yoga_streak += 1
                st.balloons()
                st.markdown(f"<div class='card'><h3>🔥 Current Streak: {st.session_state.yoga_streak} days!</h3><p>You're building a beautiful practice!</p></div>", unsafe_allow_html=True)

    # ---------------- ENHANCED DIET SECTION WITH DETAILS ----------------
    elif menu == "Diet":
        set_home_css()
        
        # Create tabs for different diet features
        diet_tab1, diet_tab2, diet_tab3, diet_tab4, diet_tab5, diet_tab6 = st.tabs(["🥗 Diet Plan", "📅 Meal Planner", "📚 Recipe Library", "🧮 Calculators", "💧 Health Trackers", "🍽️ Food Journal"])
        
        # ========== TAB 1: DIET PLAN ==========
        with diet_tab1:
            st.markdown("<h2 style='text-align:center;'>🥗 Personalized Diet Plan</h2>", unsafe_allow_html=True)

            # User Input Card
            st.markdown("<div class='card'>🧑‍⚕️ Tell us about your health</div>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                weight = st.number_input("⚖️ Enter your weight (kg):", min_value=30, max_value=200, step=1, value=70)
                height = st.number_input("📏 Enter your height (cm):", min_value=120, max_value=220, step=1, value=170)
                age = st.number_input("🎂 Your age (years):", min_value=15, max_value=100, step=1, value=25)
            
            with col2:
                gender = st.selectbox("👤 Gender:", ["Male", "Female", "Other"])
                workout_level = st.selectbox("🏃‍♂️ Activity level:", ["Sedentary", "Lightly Active", "Moderately Active", "Highly Active", "Extremely Active"])
                goal = st.selectbox("🎯 Your goal:", ["Weight Loss", "Weight Gain", "Healthy Maintenance", "Muscle Building", "Detox/Cleanse"])
            
            # Diet preference
            diet_type = st.selectbox("🥘 Diet preference:", ["Balanced", "Vegetarian", "Vegan", "Keto", "Mediterranean", "Low Carb", "High Protein"])
            
            # Allergies/restrictions
            allergies = st.multiselect("🚫 Food allergies/restrictions:", ["None", "Gluten Free", "Lactose Free", "Nut Free", "Egg Free", "Soy Free", "Shellfish Free"])
            
            if st.button("🔄 Generate My Diet Plan", use_container_width=True):
                # Calculate BMI
                bmi = round(weight / ((height/100) ** 2), 2)
                
                # BMI Category with color
                if bmi < 18.5:
                    bmi_category = "Underweight"
                    bmi_color = "#F59E0B"
                    bmi_advice = "Focus on nutrient-dense foods to gain healthy weight"
                elif bmi < 25:
                    bmi_category = "Normal weight"
                    bmi_color = "#10B981"
                    bmi_advice = "Maintain your healthy lifestyle"
                elif bmi < 30:
                    bmi_category = "Overweight"
                    bmi_color = "#F59E0B"
                    bmi_advice = "Focus on portion control and balanced nutrition"
                else:
                    bmi_category = "Obese"
                    bmi_color = "#EF4444"
                    bmi_advice = "Consult a nutritionist for a personalized plan"
                
                st.markdown(f"""
                <div class='diet-card' style='text-align: center; background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);'>
                    <h3>📊 Your Health Summary</h3>
                    <p><strong>BMI:</strong> <span style='color: {bmi_color}; font-size: 24px;'>{bmi}</span></p>
                    <p><strong>Category:</strong> {bmi_category}</p>
                    <p><strong>Advice:</strong> {bmi_advice}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Calculate BMR and daily calories
                if gender == "Male":
                    bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
                else:
                    bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
                
                # Activity multiplier
                activity_multipliers = {
                    "Sedentary": 1.2,
                    "Lightly Active": 1.375,
                    "Moderately Active": 1.55,
                    "Highly Active": 1.725,
                    "Extremely Active": 1.9
                }
                
                daily_calories = bmr * activity_multipliers[workout_level]
                
                # Adjust based on goal
                if goal == "Weight Loss":
                    daily_calories -= 300
                    calorie_advice = "Calorie Deficit for Weight Loss"
                elif goal == "Weight Gain":
                    daily_calories += 300
                    calorie_advice = "Calorie Surplus for Weight Gain"
                elif goal == "Muscle Building":
                    daily_calories += 200
                    calorie_advice = "Slight surplus for Muscle Growth"
                else:
                    calorie_advice = "Maintenance Calories"
                
                # Calculate macros
                if goal == "Weight Loss":
                    protein_ratio = 0.35
                    carbs_ratio = 0.35
                    fats_ratio = 0.30
                elif goal == "Muscle Building":
                    protein_ratio = 0.40
                    carbs_ratio = 0.35
                    fats_ratio = 0.25
                elif goal == "Weight Gain":
                    protein_ratio = 0.30
                    carbs_ratio = 0.45
                    fats_ratio = 0.25
                else:
                    protein_ratio = 0.30
                    carbs_ratio = 0.40
                    fats_ratio = 0.30
                
                protein_g = (daily_calories * protein_ratio) / 4
                carbs_g = (daily_calories * carbs_ratio) / 4
                fats_g = (daily_calories * fats_ratio) / 9
                
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🔥 Daily Nutrition Target</h3>
                    <p><strong>Calories:</strong> {daily_calories:.0f} kcal ({calorie_advice})</p>
                    <p><strong>Protein:</strong> {protein_g:.0f}g | <strong>Carbs:</strong> {carbs_g:.0f}g | <strong>Fats:</strong> {fats_g:.0f}g</p>
                    <p><strong>Water intake:</strong> {round(weight * 0.033, 1)}L per day</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Diet Plan based on goal and diet type
                st.markdown("<h3 style='text-align:center;'>🍽️ Your Personalized Meal Plan</h3>", unsafe_allow_html=True)
                
                if goal == "Weight Loss":
                    st.markdown("""
                    <div class='diet-card'>
                        <h3>🥗 Weight Loss Meal Plan (Calorie Deficit)</h3>
                        <p><strong>🌅 Breakfast (7:00 AM - 350 kcal):</strong><br>
                        • Oats with berries and chia seeds<br>
                        • 2 boiled egg whites<br>
                        • Green tea or black coffee</p>
                        
                        <p><strong>☕ Mid-Morning Snack (10:30 AM - 100 kcal):</strong><br>
                        • Greek yogurt (100g) or Apple with cinnamon</p>
                        
                        <p><strong>🍱 Lunch (1:00 PM - 450 kcal):</strong><br>
                        • Grilled chicken/fish (150g) or Paneer tikka<br>
                        • Large salad with olive oil dressing<br>
                        • Brown rice (small portion - 100g) or Quinoa</p>
                        
                        <p><strong>🥗 Evening Snack (4:00 PM - 120 kcal):</strong><br>
                        • Handful of almonds (5-6) + Green tea<br>
                        • Or Vegetable sticks with hummus</p>
                        
                        <p><strong>🌙 Dinner (7:30 PM - 400 kcal):</strong><br>
                        • Vegetable soup (1 bowl)<br>
                        • Steamed vegetables + Grilled tofu/paneer<br>
                        • Lentil soup (dal) without butter</p>
                        
                        <p><strong>💧 Hydration:</strong> 2.5-3L water + Herbal teas</p>
                        <p><strong>🚫 Avoid:</strong> Sugary drinks, fried foods, processed snacks</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                elif goal == "Weight Gain":
                    st.markdown("""
                    <div class='diet-card'>
                        <h3>🍚 Weight Gain Meal Plan (Calorie Surplus)</h3>
                        <p><strong>🌅 Breakfast (7:00 AM - 550 kcal):</strong><br>
                        • Protein shake with banana + peanut butter (2 scoops)<br>
                        • 4 egg omelet with cheese and vegetables<br>
                        • Whole grain toast with avocado (2 slices)</p>
                        
                        <p><strong>☕ Mid-Morning Snack (10:30 AM - 250 kcal):</strong><br>
                        • Full-fat yogurt with honey and granola<br>
                        • Mixed nuts (1/4 cup) + Dates (3-4)</p>
                        
                        <p><strong>🍱 Lunch (1:00 PM - 650 kcal):</strong><br>
                        • Chicken/fish curry (250g) or Paneer butter masala<br>
                        • White rice (2 cups) or 3 chapatis<br>
                        • Mixed vegetable sabzi + Dal</p>
                        
                        <p><strong>🥗 Evening Snack (4:00 PM - 300 kcal):</strong><br>
                        • Sweet potato (200g) with butter<br>
                        • Glass of whole milk + Peanut butter sandwich</p>
                        
                        <p><strong>🌙 Dinner (7:30 PM - 600 kcal):</strong><br>
                        • Salmon/Paneer (200g)<br>
                        • Quinoa or Brown rice (1.5 cups)<br>
                        • Green vegetables + Salad</p>
                        
                        <p><strong>🌙 Before Bed (10:00 PM - 200 kcal):</strong><br>
                        • Casein protein shake or Cottage cheese (200g)</p>
                        
                        <p><strong>💧 Hydration:</strong> 3-3.5L water + 2 glasses of milk</p>
                        <p><strong>💪 Tip:</strong> Eat every 2-3 hours to meet calorie goals</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                elif goal == "Muscle Building":
                    st.markdown("""
                    <div class='diet-card'>
                        <h3>💪 Muscle Building Meal Plan (High Protein)</h3>
                        <p><strong>🌅 Breakfast (7:00 AM - 500 kcal):</strong><br>
                        • Whey protein shake + Oats + Banana<br>
                        • 3 whole eggs + 2 egg whites<br>
                        • Whole grain toast with peanut butter</p>
                        
                        <p><strong>☕ Pre-Workout (10:00 AM - 200 kcal):</strong><br>
                        • Apple + Black coffee + Dates (3-4)</p>
                        
                        <p><strong>🍱 Post-Workout Lunch (1:00 PM - 600 kcal):</strong><br>
                        • Chicken breast (200g) or Lean red meat<br>
                        • Brown rice (1.5 cups) + Sweet potato<br>
                        • Broccoli + Spinach</p>
                        
                        <p><strong>🥗 Evening Snack (4:00 PM - 300 kcal):</strong><br>
                        • Greek yogurt + Mixed nuts + Protein bar</p>
                        
                        <p><strong>🌙 Dinner (7:30 PM - 550 kcal):</strong><br>
                        • Fish/Tofu (200g)<br>
                        • Quinoa + Vegetables<br>
                        • Lentils or Beans</p>
                        
                        <p><strong>🌙 Before Bed (10:00 PM - 150 kcal):</strong><br>
                        • Casein protein or Cottage cheese</p>
                        
                        <p><strong>💧 Hydration:</strong> 3-3.5L water</p>
                        <p><strong>💪 Protein Target:</strong> 2.0-2.2g per kg bodyweight</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                else:  # Healthy Maintenance
                    st.markdown("""
                    <div class='diet-card'>
                        <h3>🥩 Healthy Maintenance Meal Plan (Balanced)</h3>
                        <p><strong>🌅 Breakfast (7:00 AM - 400 kcal):</strong><br>
                        • Whole grain cereal with milk + Mixed berries<br>
                        • 2 boiled eggs + Multigrain toast<br>
                        • Green tea</p>
                        
                        <p><strong>☕ Mid-Morning Snack (10:30 AM - 150 kcal):</strong><br>
                        • Fruit (banana/apple) + Handful of almonds</p>
                        
                        <p><strong>🍱 Lunch (1:00 PM - 500 kcal):</strong><br>
                        • Lean protein (chicken/fish/paneer 150g)<br>
                        • Brown rice or Quinoa (1 cup)<br>
                        • Mixed vegetables + Salad</p>
                        
                        <p><strong>🥗 Evening Snack (4:00 PM - 150 kcal):</strong><br>
                        • Greek yogurt + Seeds (pumpkin/sunflower)</p>
                        
                        <p><strong>🌙 Dinner (7:30 PM - 450 kcal):</strong><br>
                        • Grilled fish/tofu (150g)<br>
                        • Large salad with olive oil<br>
                        • Soup (1 bowl)</p>
                        
                        <p><strong>💧 Hydration:</strong> 2.5-3L water</p>
                        <p><strong>✨ Tip:</strong> Include colorful vegetables in every meal</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        # ========== TAB 2: MEAL PLANNER ==========
        with diet_tab2:
            st.markdown("<h2 style='text-align:center;'>📅 Weekly Meal Planner</h2>", unsafe_allow_html=True)
            
            # Day selector
            day = st.selectbox("Select day:", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
            
            col1, col2 = st.columns(2)
            with col1:
                breakfast = st.text_area(f"🍳 Breakfast for {day}:", placeholder="e.g., Oats with berries and nuts", height=80)
                lunch = st.text_area(f"🍱 Lunch for {day}:", placeholder="e.g., Grilled chicken with quinoa", height=80)
            with col2:
                dinner = st.text_area(f"🌙 Dinner for {day}:", placeholder="e.g., Salmon with vegetables", height=80)
                snacks = st.text_area(f"🥗 Snacks for {day}:", placeholder="e.g., Greek yogurt, apple", height=80)
            
            if st.button("💾 Save Meal Plan"):
                st.success(f"✅ Meal plan for {day} saved successfully!")
            
            # Sample meal plan
            st.markdown("### 📋 Sample Weekly Meal Plan")
            sample_plan = {
                "Monday": "Breakfast: Oats + Fruits | Lunch: Rice + Dal + Veggies | Dinner: Soup + Salad",
                "Tuesday": "Breakfast: Smoothie bowl | Lunch: Roti + Sabzi + Curd | Dinner: Grilled fish + Vegetables",
                "Wednesday": "Breakfast: Poha + Nuts | Lunch: Brown rice + Chicken curry | Dinner: Vegetable soup + Toast",
                "Thursday": "Breakfast: Idli + Sambar | Lunch: Quinoa + Paneer | Dinner: Omelet + Salad",
                "Friday": "Breakfast: Paratha + Curd | Lunch: Fish + Brown rice | Dinner: Stir fry vegetables + Tofu",
                "Saturday": "Breakfast: Pancakes + Berries | Lunch: Burrito bowl | Dinner: Pizza (healthy version)",
                "Sunday": "Breakfast: Eggs + Avocado toast | Lunch: Brunch style | Dinner: Light soup + Salad"
            }
            
            for d, meals in sample_plan.items():
                with st.expander(f"📅 {d}"):
                    st.write(meals)
        
        # ========== TAB 3: RECIPE LIBRARY ==========
        with diet_tab3:
            st.markdown("<h2 style='text-align:center;'>📚 Healthy Recipe Library</h2>", unsafe_allow_html=True)
            
            recipe_category = st.selectbox("Recipe category:", ["Breakfast", "Lunch", "Dinner", "Snacks", "Smoothies", "Desserts"])
            
            recipes = {
                "Breakfast": [
                    {"name": "Protein Oats", "calories": 350, "protein": "18g", "time": "10 min", "ingredients": ["Oats 50g", "Protein powder 1 scoop", "Milk 200ml", "Banana 1", "Nuts 10g"], "instructions": "Mix all ingredients and cook for 5 minutes. Top with banana and nuts."},
                    {"name": "Avocado Toast with Eggs", "calories": 420, "protein": "22g", "time": "15 min", "ingredients": ["Whole grain bread 2 slices", "Avocado 1", "Eggs 2", "Cherry tomatoes", "Salt & pepper"], "instructions": "Toast bread, mash avocado, top with fried eggs and tomatoes."},
                    {"name": "Green Smoothie Bowl", "calories": 280, "protein": "12g", "time": "5 min", "ingredients": ["Spinach 1 cup", "Banana 1", "Milk 150ml", "Chia seeds 1 tbsp", "Granola 20g"], "instructions": "Blend spinach, banana, milk. Top with chia seeds and granola."},
                ],
                "Lunch": [
                    {"name": "Quinoa Bowl", "calories": 450, "protein": "20g", "time": "20 min", "ingredients": ["Quinoa 100g", "Chicken 150g", "Broccoli", "Avocado", "Lemon dressing"], "instructions": "Cook quinoa, grill chicken, assemble bowl with vegetables."},
                    {"name": "Vegetable Stir Fry", "calories": 320, "protein": "15g", "time": "15 min", "ingredients": ["Tofu 150g", "Bell peppers", "Broccoli", "Carrots", "Soy sauce"], "instructions": "Stir fry vegetables and tofu in sesame oil. Add soy sauce."},
                ],
                "Dinner": [
                    {"name": "Grilled Salmon", "calories": 480, "protein": "35g", "time": "25 min", "ingredients": ["Salmon 200g", "Asparagus", "Sweet potato", "Lemon", "Herbs"], "instructions": "Grill salmon for 10-12 minutes. Roast vegetables."},
                    {"name": "Chicken Soup", "calories": 250, "protein": "25g", "time": "30 min", "ingredients": ["Chicken 150g", "Vegetables", "Broth", "Herbs", "Noodles optional"], "instructions": "Boil chicken and vegetables in broth for 20 minutes."},
                ],
                "Snacks": [
                    {"name": "Energy Balls", "calories": 120, "protein": "5g", "time": "10 min", "ingredients": ["Dates 5", "Oats 50g", "Peanut butter 2 tbsp", "Cocoa powder 1 tbsp"], "instructions": "Blend all ingredients, roll into balls, refrigerate."},
                    {"name": "Roasted Chickpeas", "calories": 150, "protein": "7g", "time": "20 min", "ingredients": ["Chickpeas 1 can", "Olive oil", "Paprika", "Garlic powder"], "instructions": "Season chickpeas, roast at 200°C for 15 minutes."},
                ],
                "Smoothies": [
                    {"name": "Berry Protein Smoothie", "calories": 280, "protein": "25g", "time": "5 min", "ingredients": ["Mixed berries 1 cup", "Protein powder 1 scoop", "Milk 200ml", "Greek yogurt 50g"], "instructions": "Blend all ingredients until smooth."},
                    {"name": "Green Detox", "calories": 180, "protein": "8g", "time": "5 min", "ingredients": ["Spinach 2 cups", "Cucumber 1", "Apple 1", "Lemon juice", "Ginger"], "instructions": "Blend all ingredients with water."},
                ],
                "Desserts": [
                    {"name": "Chia Pudding", "calories": 200, "protein": "6g", "time": "5 min + chilling", "ingredients": ["Chia seeds 3 tbsp", "Milk 200ml", "Honey 1 tbsp", "Vanilla extract"], "instructions": "Mix all ingredients, refrigerate overnight."},
                    {"name": "Banana Ice Cream", "calories": 150, "protein": "3g", "time": "10 min", "ingredients": ["Frozen bananas 3", "Cocoa powder 1 tbsp", "Peanut butter 1 tbsp"], "instructions": "Blend frozen bananas until creamy. Add cocoa and peanut butter."},
                ],
            }
            
            selected_recipes = recipes.get(recipe_category, [])
            
            for recipe in selected_recipes:
                with st.expander(f"🍽️ {recipe['name']} - {recipe['calories']} kcal | {recipe['protein']} protein | {recipe['time']}"):
                    st.markdown(f"**Ingredients:**")
                    for ing in recipe['ingredients']:
                        st.markdown(f"- {ing}")
                    st.markdown(f"**Instructions:** {recipe['instructions']}")
                    if st.button(f"Add to Meal Plan", key=f"recipe_{recipe['name']}"):
                        st.success(f"✅ {recipe['name']} added to your meal plan!")
        
        # ========== TAB 4: CALCULATORS ==========
        with diet_tab4:
            st.markdown("<h2 style='text-align:center;'>🧮 Nutrition Calculators</h2>", unsafe_allow_html=True)
            
            calc_option = st.radio("Select calculator:", ["Macro Calculator", "Calorie Counter", "Water Intake Calculator", "Body Fat Calculator"], horizontal=True)
            
            if calc_option == "Macro Calculator":
                st.markdown("<div class='card'>📊 Calculate Your Macros</div>", unsafe_allow_html=True)
                weight_macro = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1, key="macro_weight")
                goal_macro = st.selectbox("Your goal:", ["Weight Loss", "Muscle Gain", "Maintenance"], key="macro_goal")
                
                if st.button("Calculate Macros"):
                    if goal_macro == "Weight Loss":
                        protein = weight_macro * 1.8
                        carbs = weight_macro * 2.5
                        fats = weight_macro * 0.8
                        calories = (protein * 4) + (carbs * 4) + (fats * 9)
                    elif goal_macro == "Muscle Gain":
                        protein = weight_macro * 2.2
                        carbs = weight_macro * 4
                        fats = weight_macro * 1
                        calories = (protein * 4) + (carbs * 4) + (fats * 9)
                    else:
                        protein = weight_macro * 1.6
                        carbs = weight_macro * 3
                        fats = weight_macro * 0.9
                        calories = (protein * 4) + (carbs * 4) + (fats * 9)
                    
                    st.markdown(f"""
                    <div class='diet-card'>
                        <h3>🎯 Your Daily Macros</h3>
                        <p><strong>Calories:</strong> {calories:.0f} kcal</p>
                        <p><strong>Protein:</strong> {protein:.0f}g ({(protein * 4 / calories * 100):.0f}%)</p>
                        <p><strong>Carbs:</strong> {carbs:.0f}g ({(carbs * 4 / calories * 100):.0f}%)</p>
                        <p><strong>Fats:</strong> {fats:.0f}g ({(fats * 9 / calories * 100):.0f}%)</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            elif calc_option == "Calorie Counter":
                st.markdown("<div class='card'>🔥 Log Your Daily Calories</div>", unsafe_allow_html=True)
                food_item = st.text_input("Food item:")
                calories_food = st.number_input("Calories:", min_value=0, max_value=2000, step=10)
                
                if "daily_calories" not in st.session_state:
                    st.session_state.daily_calories = 0
                    st.session_state.food_log = []
                
                if st.button("➕ Add to Log"):
                    st.session_state.food_log.append({"item": food_item, "calories": calories_food})
                    st.session_state.daily_calories += calories_food
                    st.success(f"✅ Added {food_item} ({calories_food} kcal)")
                
                if st.session_state.food_log:
                    st.markdown("### 📝 Today's Food Log")
                    for log in st.session_state.food_log:
                        st.write(f"- {log['item']}: {log['calories']} kcal")
                    st.markdown(f"**Total Calories:** {st.session_state.daily_calories} kcal")
                    
                    if st.button("🔄 Reset Today's Log"):
                        st.session_state.daily_calories = 0
                        st.session_state.food_log = []
                        st.rerun()
            
            elif calc_option == "Water Intake Calculator":
                st.markdown("<div class='card'>💧 Calculate Your Water Needs</div>", unsafe_allow_html=True)
                weight_water = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1, key="water_weight")
                activity_water = st.selectbox("Activity level:", ["Low", "Moderate", "High"])
                
                if st.button("Calculate Water Intake"):
                    water_needed = weight_water * 0.033
                    if activity_water == "Moderate":
                        water_needed += 0.5
                    elif activity_water == "High":
                        water_needed += 1
                    st.success(f"💧 You should drink {water_needed:.1f} liters of water per day")
                    st.info("🚰 Tip: Keep a water bottle at your desk to stay hydrated!")
            
            else:  # Body Fat Calculator
                st.markdown("<div class='card'>📏 Body Fat Percentage Calculator</div>", unsafe_allow_html=True)
                gender_bf = st.radio("Gender:", ["Male", "Female"], horizontal=True)
                neck = st.number_input("Neck circumference (cm):", min_value=30, max_value=60, step=1)
                waist = st.number_input("Waist circumference (cm):", min_value=50, max_value=150, step=1)
                if gender_bf == "Female":
                    hip = st.number_input("Hip circumference (cm):", min_value=50, max_value=150, step=1)
                
                if st.button("Calculate Body Fat"):
                    if gender_bf == "Male":
                        body_fat = 86.010 * math.log10(waist - neck) - 70.041 * math.log10(height) + 36.76
                    else:
                        body_fat = 163.205 * math.log10(waist + hip - neck) - 97.684 * math.log10(height) - 78.387
                    st.success(f"🎯 Your estimated body fat percentage: {body_fat:.1f}%")
        
        # ========== TAB 5: HEALTH TRACKERS ==========
        with diet_tab5:
            st.markdown("<h2 style='text-align:center;'>💧 Health Trackers</h2>", unsafe_allow_html=True)
            
            tracker_type = st.radio("Select tracker:", ["Water Intake", "Fasting Timer", "Sleep Tracker"], horizontal=True)
            
            if tracker_type == "Water Intake":
                st.markdown("<div class='card'>💧 Daily Water Intake Tracker</div>", unsafe_allow_html=True)
                
                if "water_intake" not in st.session_state:
                    st.session_state.water_intake = 0
                
                water_goal = 2.5  # liters
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button("🥤 Add 250ml", use_container_width=True):
                        st.session_state.water_intake += 0.25
                with col2:
                    if st.button("🧴 Add 500ml", use_container_width=True):
                        st.session_state.water_intake += 0.5
                with col3:
                    if st.button("🔄 Reset", use_container_width=True):
                        st.session_state.water_intake = 0
                
                progress = min(st.session_state.water_intake / water_goal, 1.0)
                st.progress(progress)
                st.markdown(f"**Today's intake:** {st.session_state.water_intake:.1f}L / {water_goal}L")
                
                if st.session_state.water_intake >= water_goal:
                    st.success("🎉 Congratulations! You've reached your water goal!")
            
            elif tracker_type == "Fasting Timer":
                st.markdown("<div class='card'>⏰ Intermittent Fasting Timer</div>", unsafe_allow_html=True)
                fasting_type = st.selectbox("Choose fasting schedule:", ["16:8", "14:10", "12:12"])
                
                if st.button("Start Fasting Timer"):
                    if fasting_type == "16:8":
                        st.info("🕐 Fast for 16 hours, eat during 8-hour window (e.g., 12 PM - 8 PM)")
                    elif fasting_type == "14:10":
                        st.info("🕐 Fast for 14 hours, eat during 10-hour window")
                    else:
                        st.info("🕐 Fast for 12 hours, eat during 12-hour window")
                    st.success("⏰ Timer started! Stay hydrated during fasting window.")
            
            else:  # Sleep Tracker
                st.markdown("<div class='card'>😴 Sleep Tracker</div>", unsafe_allow_html=True)
                sleep_hours = st.slider("Hours of sleep last night:", 0, 12, 7)
                sleep_quality = st.select_slider("Sleep quality:", options=["Poor", "Fair", "Good", "Very Good", "Excellent"])
                
                if st.button("Log Sleep"):
                    st.success(f"✅ Logged {sleep_hours} hours of sleep. Quality: {sleep_quality}")
                    if sleep_hours < 7:
                        st.warning("😴 Try to get 7-8 hours of sleep for optimal health!")
        
        # ========== TAB 6: FOOD JOURNAL ==========
        with diet_tab6:
            st.markdown("<h2 style='text-align:center;'>📝 Food & Mood Journal</h2>", unsafe_allow_html=True)
            
            if "journal_entries" not in st.session_state:
                st.session_state.journal_entries = []
            
            meal_time = st.selectbox("Meal time:", ["Breakfast", "Lunch", "Dinner", "Snack"])
            food_ate = st.text_area("What did you eat?", placeholder="List all foods and portions...")
            mood_before = st.select_slider("Mood before eating:", options=["😔 Very Low", "😐 Neutral", "🙂 Happy", "😊 Very Happy"])
            mood_after = st.select_slider("Mood after eating:", options=["😔 Very Low", "😐 Neutral", "🙂 Happy", "😊 Very Happy"])
            notes = st.text_area("Additional notes (hunger level, cravings, etc.)", height=80)
            
            if st.button("💾 Save Journal Entry"):
                st.session_state.journal_entries.append({
                    "date": str(date.today()),
                    "meal": meal_time,
                    "food": food_ate,
                    "mood_before": mood_before,
                    "mood_after": mood_after,
                    "notes": notes
                })
                st.success("✅ Journal entry saved!")
            
            if st.session_state.journal_entries:
                st.markdown("### 📋 Your Recent Entries")
                for entry in st.session_state.journal_entries[-5:]:
                    with st.expander(f"📅 {entry['date']} - {entry['meal']}"):
                        st.markdown(f"**Food:** {entry['food']}")
                        st.markdown(f"**Mood:** {entry['mood_before']} → {entry['mood_after']}")
                        st.markdown(f"**Notes:** {entry['notes']}")

    # ---------------- KIDS HEALTH SECTION ----------------
        # ---------------- ENHANCED KIDS HEALTH SECTION ----------------
    elif menu == "Kids Health":
        set_home_css()
        
        # Create tabs for different kids health features
        kid_tab1, kid_tab2, kid_tab3, kid_tab4, kid_tab5, kid_tab6 = st.tabs(["👶 Age Guide", "🍎 Food & Nutrition", "📈 Growth Tracker", "💉 Health & Vaccines", "🎮 Activities & Sleep", "🚨 Safety Guide"])
        
        # ========== TAB 1: AGE GUIDE ==========
        with kid_tab1:
            st.markdown("<h2 style='text-align:center;'>👶 Child Development by Age</h2>", unsafe_allow_html=True)
            
            age_group = st.selectbox("Select age group:", [
                "Newborn (0-3 months)",
                "Infant (4-6 months)",
                "Baby (7-12 months)",
                "Toddler (1-2 years)",
                "Preschooler (3-5 years)",
                "School Age (6-12 years)",
                "Teen (13-18 years)"
            ])
            
            age_guides = {
                "Newborn (0-3 months)": {
                    "milestones": "Lifts head, follows faces, responds to sounds",
                    "food": "Only breast milk or formula (60-90ml per feed, 8-12 feeds/day)",
                    "sleep": "14-17 hours (wakes every 2-3 hours for feeding)",
                    "play": "Tummy time, black & white cards, gentle massage",
                    "warning": "⚠️ Support head always, no honey, no solids"
                },
                "Infant (4-6 months)": {
                    "milestones": "Rolls over, laughs, reaches for objects, sits with support",
                    "food": "Breast milk/formula + start semi-solid foods (mashed banana, rice cereal)",
                    "sleep": "12-15 hours (2-3 naps during day)",
                    "play": "Reach and grab toys, peek-a-boo, reading books",
                    "warning": "⚠️ No whole nuts, honey, or cow's milk yet"
                },
                "Baby (7-12 months)": {
                    "milestones": "Crawls, stands with support, says mama/dada, picks up small objects",
                    "food": "3 meals + 2 snacks. Mashed/pureed foods, soft fruits, cooked vegetables",
                    "sleep": "12-14 hours (2 naps during day)",
                    "play": "Stacking cups, push toys, musical instruments, crawling games",
                    "warning": "⚠️ Cut food into small pieces to prevent choking"
                },
                "Toddler (1-2 years)": {
                    "milestones": "Walks alone, says 10-50 words, follows simple commands, scribbles",
                    "food": "3 meals + 2-3 snacks. Family foods cut into small pieces",
                    "sleep": "11-14 hours (1-2 naps)",
                    "play": "Push/pull toys, balls, building blocks, simple puzzles",
                    "warning": "⚠️ Avoid small toys, supervise during meals, no popcorn or hard candy"
                },
                "Preschooler (3-5 years)": {
                    "milestones": "Speaks in sentences, hops, dresses self, knows colors/numbers",
                    "food": "3 meals + 2 snacks. All foods but watch portion sizes",
                    "sleep": "10-13 hours (may stop napping)",
                    "play": "Pretend play, tricycle, drawing, simple board games",
                    "warning": "⚠️ Limit screen time to 1 hour/day, supervise outdoor play"
                },
                "School Age (6-12 years)": {
                    "milestones": "Reads/writes, makes friends, sports skills, problem-solving",
                    "food": "3 balanced meals + healthy snacks. Involve in meal planning",
                    "sleep": "9-12 hours",
                    "play": "Team sports, bicycle, board games, reading, arts/crafts",
                    "warning": "⚠️ Monitor screen time, encourage physical activity daily"
                },
                "Teen (13-18 years)": {
                    "milestones": "Abstract thinking, independence, social awareness, planning future",
                    "food": "3 meals + snacks. Focus on protein, calcium, iron-rich foods",
                    "sleep": "8-10 hours",
                    "play": "Sports, exercise, hobbies, social activities",
                    "warning": "⚠️ Mental health awareness, body image, peer pressure"
                }
            }
            
            guide = age_guides.get(age_group, age_guides["Preschooler (3-5 years)"])
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🎯 Developmental Milestones</h3>
                    <p>{guide['milestones']}</p>
                </div>
                
                <div class='diet-card'>
                    <h3>😴 Sleep Requirements</h3>
                    <p>{guide['sleep']} per day</p>
                </div>
                
                <div class='diet-card'>
                    <h3>🎮 Play & Activities</h3>
                    <p>{guide['play']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🍎 Nutrition Guide</h3>
                    <p>{guide['food']}</p>
                </div>
                
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>⚠️ Safety Warning</h3>
                    <p>{guide['warning']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # ========== TAB 2: FOOD & NUTRITION (Safe Feeding Guide) ==========
        with kid_tab2:
            st.markdown("<h2 style='text-align:center;'>🍎 Safe Food & Nutrition Guide</h2>", unsafe_allow_html=True)
            
            st.markdown("### 👶 Food Guide for Children Under 5 Years")
            
            # Age selector for food guide
            food_age = st.selectbox("Select child's age for specific food guide:", 
                ["0-6 months", "6-12 months", "1-2 years", "2-3 years", "3-5 years", "5+ years"])
            
            food_guides = {
                "0-6 months": {
                    "safe_foods": ["Breast milk only", "Formula milk", "Vitamin D drops (as advised by doctor)"],
                    "avoid_foods": ["❌ No water (unless prescribed)", "❌ No honey (risk of infant botulism)", "❌ No cow's milk", "❌ No solid foods", "❌ No fruit juices", "❌ No nuts or seeds"],
                    "tips": ["Feed on demand (8-12 times/day)", "Burp baby after each feed", "Watch for hunger cues (sucking fists, rooting)", "No bottles in bed"],
                    "portion": "60-90ml per feed, increasing as baby grows",
                    "choking": "Baby is only on liquids - no choking risk from foods"
                },
                "6-12 months": {
                    "safe_foods": ["✅ Mashed bananas", "✅ Cooked & mashed sweet potato", "✅ Pureed apples/pears", "✅ Rice cereal", "✅ Mashed avocado", "✅ Pureed lentils (dal)", "✅ Soft cooked carrots", "✅ Yogurt (plain, full-fat)"],
                    "avoid_foods": ["❌ Honey (risk of botulism)", "❌ Whole grapes", "❌ Cherry tomatoes", "❌ Nuts & seeds", "❌ Popcorn", "❌ Hard candies", "❌ Raw vegetables", "❌ Cow's milk as main drink", "❌ Chunks of peanut butter"],
                    "tips": ["Introduce one new food at a time (wait 3 days)", "Mash foods to soft consistency", "Cut food into pea-sized pieces", "Always supervise during meals", "No screens during feeding"],
                    "portion": "Start with 1-2 tbsp, gradually increase to 1/4 cup",
                    "choking": "🚨 Choking hazards: whole grapes, cherry tomatoes, hot dogs, raw carrots, popcorn"
                },
                "1-2 years": {
                    "safe_foods": ["✅ Soft cooked vegetables (broccoli, cauliflower)", "✅ Small pasta shapes", "✅ Scrambled eggs", "✅ Small pieces of soft fruit", "✅ Cheese cubes", "✅ Small meatballs", "✅ Fish (boneless)", "✅ Tofu pieces", "✅ Cooked beans"],
                    "avoid_foods": ["❌ Whole nuts", "❌ Popcorn", "❌ Hard candy", "❌ Marshmallows", "❌ Whole grapes", "❌ Cherry tomatoes", "❌ Hot dogs (unless cut lengthwise)", "❌ Sticky foods (caramel, gummy candy)"],
                    "tips": ["Cut food into small, bite-sized pieces (1/2 inch)", "Encourage self-feeding with fingers or spoon", "Family mealtime together", "No pressure to finish food", "Offer water in a cup"],
                    "portion": "1 tbsp of food per year of age (e.g., 2 tbsp for 2 year old)",
                    "choking": "🚨 Always cut round foods (grapes, cherry tomatoes) into quarters lengthwise"
                },
                "2-3 years": {
                    "safe_foods": ["✅ Most family foods cut appropriately", "✅ Sandwiches (cut into small triangles)", "✅ Fruit pieces (grapes cut in quarters)", "✅ Cooked vegetables", "✅ Rice and pasta", "✅ Small pieces of meat", "✅ Yogurt tubes", "✅ Cheese sticks"],
                    "avoid_foods": ["❌ Whole nuts", "❌ Popcorn", "❌ Hard candy", "❌ Whole hot dogs", "❌ Large chunks of meat/cheese", "❌ Sticky candy"],
                    "tips": ["Involve child in simple meal prep", "Offer choices ('apple or banana?')", "Be patient with picky eating", "Keep offering rejected foods (may take 10-15 tries)", "No bribing or forcing"],
                    "portion": "About 1/4 to 1/2 cup per meal",
                    "choking": "🚨 Always supervise meals, child should be sitting upright"
                },
                "3-5 years": {
                    "safe_foods": ["✅ Most foods in age-appropriate sizes", "✅ Nuts (finely ground or nut butter)", "✅ Whole fruits (with supervision)", "✅ Raw vegetables (cut into sticks)", "✅ All family meals"],
                    "avoid_foods": ["❌ Whole grapes (still cut into quarters)", "❌ Hard candies", "❌ Popcorn (risk still present)", "❌ Large chunks"],
                    "tips": ["Let child help with grocery shopping", "Teach about healthy food choices", "Family meals without distractions", "Limit sugary drinks", "Water and milk only"],
                    "portion": "Use child's fist as portion guide for carbs, palm for protein",
                    "choking": "🚨 Child should always sit while eating, no running with food"
                },
                "5+ years": {
                    "safe_foods": ["✅ All healthy foods", "✅ Can introduce nuts whole (if no allergy)", "✅ Popcorn in moderation", "✅ All fruits and vegetables"],
                    "avoid_foods": ["❌ Excessive sugary foods", "❌ Too much processed food", "❌ Caffeinated drinks"],
                    "tips": ["Teach balanced eating", "Pack healthy lunches", "Limit screen time during meals", "Encourage trying new foods"],
                    "portion": "Use MyPlate method: 1/2 plate veggies, 1/4 protein, 1/4 carbs",
                    "choking": "Risk decreases significantly, but still supervise younger children"
                }
            }
            
            guide = food_guides.get(food_age, food_guides["3-5 years"])
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>✅ Safe Foods to Offer</h3>
                    {' '.join([f'<p>{item}</p>' for item in guide['safe_foods']])}
                </div>
                
                <div class='diet-card'>
                    <h3>💡 Feeding Tips</h3>
                    {' '.join([f'<p>• {item}</p>' for item in guide['tips']])}
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>❌ Foods to AVOID</h3>
                    {' '.join([f'<p>{item}</p>' for item in guide['avoid_foods']])}
                </div>
                
                <div class='diet-card' style='border-left-color: #F59E0B;'>
                    <h3>📏 Portion Size Guide</h3>
                    <p>{guide['portion']}</p>
                </div>
                
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>🚨 Choking Prevention</h3>
                    <p>{guide['choking']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Sample Daily Meal Schedule
            st.markdown("### 📅 Sample Daily Meal Schedule for Toddlers (1-3 years)")
            st.markdown("""
            <div class='diet-card'>
                <p><strong>7:30 AM - Breakfast:</strong> 1/2 cup oatmeal with mashed banana + 1/4 cup whole milk</p>
                <p><strong>9:30 AM - Morning Snack:</strong> Small yogurt + 2-3 strawberry slices</p>
                <p><strong>12:00 PM - Lunch:</strong> 1/4 cup rice with soft dal + 2 tbsp steamed vegetables</p>
                <p><strong>3:00 PM - Afternoon Snack:</strong> Cheese stick + 4-5 apple slices</p>
                <p><strong>6:00 PM - Dinner:</strong> 2 small chapati pieces + 2 tbsp paneer + 2 tbsp cooked carrots</p>
                <p><strong>7:30 PM - Bedtime:</strong> 1/2 cup warm milk</p>
                <p><strong>💧 Throughout day:</strong> Water offered with meals and between meals</p>
            </div>
            """, unsafe_allow_html=True)
        
        # ========== TAB 3: GROWTH TRACKER ==========
        with kid_tab3:
            st.markdown("<h2 style='text-align:center;'>📈 Child Growth Tracker</h2>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                child_age = st.number_input("Child's age (years):", min_value=0, max_value=18, step=1, value=5)
                child_weight = st.number_input("Weight (kg):", min_value=2, max_value=100, step=1, value=18)
                child_gender = st.selectbox("Gender:", ["Boy", "Girl"])
            
            with col2:
                child_height = st.number_input("Height (cm):", min_value=45, max_value=200, step=1, value=110)
                if st.button("📊 Calculate Growth Percentile", use_container_width=True):
                    # Simple growth assessment
                    bmi_child = round(child_weight / ((child_height/100) ** 2), 1)
                    
                    if bmi_child < 14:
                        bmi_status = "Underweight"
                        bmi_color = "#F59E0B"
                        advice = "Focus on nutrient-rich foods, add healthy fats (ghee, avocado, nuts paste)"
                    elif bmi_child < 18:
                        bmi_status = "Healthy Weight"
                        bmi_color = "#10B981"
                        advice = "Great job! Continue balanced nutrition and regular physical activity"
                    elif bmi_child < 22:
                        bmi_status = "Overweight"
                        bmi_color = "#F59E0B"
                        advice = "Encourage more physical activity, reduce sugary snacks, focus on portion control"
                    else:
                        bmi_status = "Obese"
                        bmi_color = "#EF4444"
                        advice = "Consult pediatrician, increase outdoor play, limit screen time"
                    
                    st.markdown(f"""
                    <div class='diet-card' style='text-align: center;'>
                        <h3>📊 Growth Assessment</h3>
                        <p><strong>Age:</strong> {child_age} years | <strong>BMI:</strong> <span style='color: {bmi_color}; font-size: 20px;'>{bmi_child}</span></p>
                        <p><strong>Status:</strong> {bmi_status}</p>
                        <p><strong>Recommendation:</strong> {advice}</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Growth expectations
            st.markdown("### 📏 Expected Growth by Age")
            growth_data = {
                "Age": ["1 year", "2 years", "3 years", "4 years", "5 years", "6 years", "7 years", "8 years", "9 years", "10 years"],
                "Avg Height (cm)": [75, 87, 96, 103, 110, 116, 122, 128, 133, 138],
                "Avg Weight (kg)": [10, 12, 14, 16, 18, 20, 23, 25, 28, 31]
            }
            
            import pandas as pd
            growth_df = pd.DataFrame(growth_data)
            st.dataframe(growth_df, use_container_width=True, hide_index=True)
            
            st.info("💡 **Note:** Every child grows at their own pace. These are average reference values. Consult your pediatrician for concerns.")
        
        # ========== TAB 4: HEALTH & VACCINES ==========
        with kid_tab4:
            st.markdown("<h2 style='text-align:center;'>💉 Health & Vaccination Guide</h2>", unsafe_allow_html=True)
            
            vaccine_age = st.selectbox("Select age for vaccine schedule:", 
                ["Birth", "6 weeks", "10 weeks", "14 weeks", "6 months", "9 months", "12 months", "15-18 months", "4-6 years", "10-12 years"])
            
            vaccine_schedule = {
                "Birth": ["BCG", "Hepatitis B (Hep B1)", "OPV (Zero dose)"],
                "6 weeks": ["DTwP/DTaP-1", "Hib-1", "IPV-1", "Hepatitis B-2", "Rotavirus-1", "PCV-1"],
                "10 weeks": ["DTwP/DTaP-2", "Hib-2", "IPV-2", "Rotavirus-2", "PCV-2"],
                "14 weeks": ["DTwP/DTaP-3", "Hib-3", "IPV-3", "Rotavirus-3", "PCV-3"],
                "6 months": ["Hepatitis B-3", "Influenza (annual)"],
                "9 months": ["Measles & Rubella (MR-1)", "JE-1", "Vitamin A (1st dose)"],
                "12 months": ["Hepatitis A-1", "PCV Booster", "MMR-1"],
                "15-18 months": ["DTwP/DTaP Booster-1", "Hib Booster", "IPV Booster", "MMR-2", "Varicella", "Hepatitis A-2"],
                "4-6 years": ["DTwP/DTaP Booster-2", "OPV", "MMR-3", "Varicella-2"],
                "10-12 years": ["Tdap/Td", "HPV (girls)", "Meningococcal"]
            }
            
            vaccines = vaccine_schedule.get(vaccine_age, ["Consult your pediatrician for vaccine schedule"])
            
            st.markdown(f"""
            <div class='diet-card'>
                <h3>💉 Vaccines at {vaccine_age}</h3>
                {' '.join([f'<p>✅ {vaccine}</p>' for vaccine in vaccines])}
            </div>
            """, unsafe_allow_html=True)
            
            # Common Illness Guide
            st.markdown("### 🤒 Common Illness Guide")
            illness = st.selectbox("Select symptom:", ["Fever", "Cold & Cough", "Diarrhea", "Vomiting", "Constipation", "Teething"])
            
            illness_guides = {
                "Fever": {
                    "home_care": "Keep child hydrated, dress lightly, give sponge bath with lukewarm water",
                    "medication": "Paracetamol as per weight (consult doctor for dose)",
                    "warning": "Seek doctor if: fever >104°F, seizure, difficulty breathing, stiff neck, inconsolable crying",
                    "when_to_see_doctor": "Infant <3 months with fever >100.4°F, fever lasting >3 days"
                },
                "Cold & Cough": {
                    "home_care": "Honey (for >1 year), steam inhalation, saline nasal drops, elevate head while sleeping",
                    "medication": "Avoid OTC cough medicines for children under 6 years",
                    "warning": "Seek doctor if: fast breathing, grunting, unable to feed, blue lips",
                    "when_to_see_doctor": "Fever with cough >5 days, wheezing, difficulty breathing"
                },
                "Diarrhea": {
                    "home_care": "Continue feeding, give ORS solution, zinc supplements, probiotic yogurt",
                    "medication": "ORS (Oral Rehydration Solution) - small sips frequently",
                    "warning": "Seek doctor if: blood in stool, not urinating for 6 hours, sunken eyes, dry mouth",
                    "when_to_see_doctor": "More than 3 loose stools in 24 hours, vomiting with diarrhea"
                },
                "Vomiting": {
                    "home_care": "Stop feeds for 1 hour, then give small sips of ORS every 10 minutes",
                    "medication": "Only ORS, no anti-vomiting medication without doctor",
                    "warning": "Seek doctor if: green vomit, blood in vomit, severe abdominal pain",
                    "when_to_see_doctor": "Unable to keep any fluids down for 6 hours"
                },
                "Constipation": {
                    "home_care": "Increase water intake, offer prunes/pears, tummy massage, bicycle legs",
                    "medication": "Prune juice for >6 months, glycerin suppository (doctor's advice)",
                    "warning": "Seek doctor if: blood in stool, severe pain, no bowel movement for 5 days",
                    "when_to_see_doctor": "Constipation lasting >2 weeks"
                },
                "Teething": {
                    "home_care": "Teething rings (chilled), gum massage with clean finger, cold washcloth to chew",
                    "medication": "Teething gel (consult doctor), paracetamol for severe discomfort",
                    "warning": "Teething doesn't cause high fever (>101°F) or diarrhea",
                    "when_to_see_doctor": "Fever with teething symptoms"
                }
            }
            
            guide = illness_guides.get(illness, illness_guides["Fever"])
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🏠 Home Care</h3>
                    <p>{guide['home_care']}</p>
                </div>
                <div class='diet-card'>
                    <h3>💊 Medication</h3>
                    <p>{guide['medication']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>⚠️ Warning Signs</h3>
                    <p>{guide['warning']}</p>
                </div>
                <div class='diet-card' style='border-left-color: #F59E0B;'>
                    <h3>🏥 When to See Doctor</h3>
                    <p>{guide['when_to_see_doctor']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # ========== TAB 5: ACTIVITIES & SLEEP ==========
        with kid_tab5:
            st.markdown("<h2 style='text-align:center;'>🎮 Activities & Sleep Guide</h2>", unsafe_allow_html=True)
            
            activity_age = st.selectbox("Select age for activity guide:", 
                ["0-6 months", "6-12 months", "1-2 years", "2-3 years", "3-5 years", "5-8 years", "8-12 years"])
            
            activity_guides = {
                "0-6 months": {
                    "activities": ["Tummy time (2-3 minutes, 3-4 times daily)", "Reach and grab toys", "Black and white cards", "Gentle baby massage", "Singing and talking to baby"],
                    "screen_time": "NO screen time recommended",
                    "sleep": "14-17 hours (including naps)",
                    "physical": "Supervised floor play, rolling practice"
                },
                "6-12 months": {
                    "activities": ["Crawling games", "Stacking cups", "Peek-a-boo", "Reading board books", "Musical instruments", "Water play"],
                    "screen_time": "NO screen time for babies under 18 months",
                    "sleep": "12-15 hours (2-3 naps)",
                    "physical": "Sitting practice, crawling, pulling to stand"
                },
                "1-2 years": {
                    "activities": ["Push/pull toys", "Ball play", "Building blocks (2-4 pieces)", "Simple puzzles", "Coloring with large crayons", "Pretend play"],
                    "screen_time": "Limit to video chatting only",
                    "sleep": "11-14 hours (1-2 naps)",
                    "physical": "Walking practice, climbing (supervised), dancing"
                },
                "2-3 years": {
                    "activities": ["Play-doh", "Simple board games", "Memory card games", "Dress-up", "Drawing", "Playground time", "Puzzles (4-8 pieces)"],
                    "screen_time": "Maximum 1 hour/day of high-quality programming",
                    "sleep": "10-13 hours (may stop napping)",
                    "physical": "Running, jumping, kicking ball, tricycle"
                },
                "3-5 years": {
                    "activities": ["Arts and crafts", "Building sets (Lego Duplo)", "Matching games", "Role play", "Simple science experiments", "Gardening"],
                    "screen_time": "1 hour/day of educational content",
                    "sleep": "10-13 hours (most stop napping by 5)",
                    "physical": "Hopscotch, catch, balance bike, swimming lessons"
                },
                "5-8 years": {
                    "activities": ["Board games", "Reading", "Drawing/writing", "Simple cooking", "Building kits", "Musical instrument"],
                    "screen_time": "1-2 hours/day of quality content",
                    "sleep": "9-12 hours",
                    "physical": "Team sports, bicycle, swimming,跳绳"
                },
                "8-12 years": {
                    "activities": ["Strategy board games", "Reading novels", "Coding for kids", "Science experiments", "Art projects"],
                    "screen_time": "1-2 hours/day, prioritize active play",
                    "sleep": "9-11 hours",
                    "physical": "Sports practice, martial arts, dance, hiking"
                }
            }
            
            guide = activity_guides.get(activity_age, activity_guides["3-5 years"])
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🎨 Play & Activity Ideas</h3>
                    {' '.join([f'<p>• {item}</p>' for item in guide['activities']])}
                </div>
                <div class='diet-card'>
                    <h3>😴 Sleep Recommendations</h3>
                    <p>{guide['sleep']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>📱 Screen Time Guidelines</h3>
                    <p>{guide['screen_time']}</p>
                    <p>📵 No screens during meals or 1 hour before bedtime</p>
                </div>
                <div class='diet-card'>
                    <h3>🏃 Physical Activity</h3>
                    <p>{guide['physical']}</p>
                    <p>🎯 Goal: 60+ minutes of active play daily</p>
                </div>
                """, unsafe_allow_html=True)
        
        # ========== TAB 6: SAFETY GUIDE ==========
        with kid_tab6:
            st.markdown("<h2 style='text-align:center;'>🚨 Child Safety Guide</h2>", unsafe_allow_html=True)
            
            safety_topic = st.selectbox("Select safety topic:", 
                ["Choking First Aid", "Fever Management", "Allergy Signs", "Emergency Numbers", "Car Seat Safety", "Home Safety", "Water Safety"])
            
            if safety_topic == "Choking First Aid":
                st.markdown("""
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>🚨 Choking First Aid for Children (1-8 years)</h3>
                    <p><strong>Step 1 - Check:</strong> Can child cough/cry? If yes, encourage coughing.</p>
                    <p><strong>Step 2 - If can't breathe/cough:</strong></p>
                    <p>• Call emergency services immediately</p>
                    <p>• Give 5 back blows between shoulder blades with heel of hand</p>
                    <p>• Give 5 chest thrusts (2 fingers on breastbone)</p>
                    <p>• Repeat until object comes out or help arrives</p>
                    <p><strong>⚠️ Prevention:</strong></p>
                    <p>• Cut food into small pieces (1/2 inch or smaller)</p>
                    <p>• No running while eating</p>
                    <p>• Always supervise meals</p>
                    <p>• Avoid choking hazards: popcorn, nuts, whole grapes, hard candy</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif safety_topic == "Fever Management":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🌡️ Fever Management in Children</h3>
                    <p><strong>Normal Temperature:</strong> 97°F - 100.4°F (36.1°C - 38°C)</p>
                    <p><strong>Low-Grade Fever:</strong> 100.4°F - 102°F - Monitor at home</p>
                    <p><strong>High Fever:</strong> 102°F - 104°F - Give medication if uncomfortable</p>
                    <p><strong>Emergency:</strong> >104°F - Seek medical attention</p>
                    
                    <p><strong>✅ DO's:</strong></p>
                    <p>• Dress child lightly</p>
                    <p>• Offer plenty of fluids</p>
                    <p>• Sponge bath with lukewarm water</p>
                    <p>• Give paracetamol as per weight (consult doctor)</p>
                    
                    <p><strong>❌ DON'Ts:</strong></p>
                    <p>• Never give aspirin</p>
                    <p>• Don't bundle in blankets</p>
                    <p>• Don't use cold water/ice baths</p>
                    <p>• Don't alternate medications without doctor's advice</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif safety_topic == "Allergy Signs":
                st.markdown("""
                <div class='diet-card' style='border-left-color: #EF4444;'>
                    <h3>⚠️ Signs of Allergic Reaction (Anaphylaxis)</h3>
                    <p><strong>MILD Symptoms:</strong></p>
                    <p>• Hives or rash</p>
                    <p>• Itching</p>
                    <p>• Runny nose</p>
                    <p>• Sneezing</p>
                    
                    <p><strong>SEVERE Symptoms (Emergency):</strong></p>
                    <p>• Difficulty breathing</p>
                    <p>• Swelling of lips/tongue/throat</p>
                    <p>• Wheezing</p>
                    <p>• Vomiting or diarrhea</p>
                    <p>• Loss of consciousness</p>
                    
                    <p><strong>Common Food Allergens:</strong> Peanuts, tree nuts, milk, eggs, wheat, soy, fish, shellfish</p>
                    
                    <p><strong>🚨 If severe reaction:</strong> Call emergency immediately, use epinephrine if prescribed</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif safety_topic == "Emergency Numbers":
                st.markdown("""
                <div class='diet-card'>
                    <h3>📞 Emergency Contact Numbers</h3>
                    <p><strong>INDIA:</strong></p>
                    <p>🚑 Ambulance: 102 / 108</p>
                    <p>🚓 Police: 100</p>
                    <p>🔥 Fire: 101</p>
                    <p>👶 Child Helpline: 1098</p>
                    <p>💊 Poison Control: 1800-180-1100</p>
                    
                    <p><strong>INTERNATIONAL:</strong></p>
                    <p>🚑 Ambulance: 911 (USA/Canada)</p>
                    <p>🚑 Ambulance: 999 (UK)</p>
                    
                    <p><strong>Family Doctor:</strong> _________________</p>
                    <p><strong>Nearest Hospital:</strong> _________________</p>
                    <p><strong>Pediatrician:</strong> _________________</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif safety_topic == "Car Seat Safety":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🚗 Car Seat Guidelines</h3>
                    <p><strong>Infants (0-1 year, <20 lbs):</strong> Rear-facing only</p>
                    <p><strong>Toddlers (1-4 years, 20-40 lbs):</strong> Rear-facing as long as possible, then forward-facing with harness</p>
                    <p><strong>Preschoolers (4-7 years):</strong> Forward-facing with 5-point harness</p>
                    <p><strong>School Age (7-12 years):</strong> Booster seat until seat belt fits properly</p>
                    <p><strong>Teens (12+ years):</strong> Seat belt always</p>
                    
                    <p><strong>⚠️ Important:</strong></p>
                    <p>• Never place rear-facing seat in front of airbag</p>
                    <p>• Car seat should not move more than 1 inch side-to-side</p>
                    <p>• Harness straps at or below shoulders (rear-facing)</p>
                    <p>• Harness straps at or above shoulders (forward-facing)</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif safety_topic == "Home Safety":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🏠 Home Safety Checklist</h3>
                    <p><strong>Kitchen:</strong></p>
                    <p>• Use back burners on stove</p>
                    <p>• Keep handles turned inward</p>
                    <p>• Install cabinet locks</p>
                    
                    <p><strong>Living Areas:</strong></p>
                    <p>• Cover electrical outlets</p>
                    <p>• Secure furniture to wall (anti-tip)</p>
                    <p>• Use corner guards on sharp edges</p>
                    <p>• Keep cords out of reach</p>
                    
                    <p><strong>Bathroom:</strong></p>
                    <p>• Set water heater to 120°F (49°C)</p>
                    <p>• Never leave child alone in bath</p>
                    <p>• Use non-slip mat in tub</p>
                    <p>• Keep medications locked away</p>
                    
                    <p><strong>Stairs:</strong></p>
                    <p>• Install safety gates at top and bottom</p>
                    <p>• Keep stairs clear of clutter</p>
                </div>
                """, unsafe_allow_html=True)
                
            else:  # Water Safety
                st.markdown("""
                <div class='diet-card'>
                    <h3>💧 Water Safety</h3>
                    <p><strong>Pool Safety:</strong></p>
                    <p>• Install 4-sided fence with self-latching gate</p>
                    <p>• Never leave child unattended near water</p>
                    <p>• Use life jacket for young children</p>
                    <p>• Learn CPR</p>
                    
                    <p><strong>Bath Safety:</strong></p>
                    <p>• Always supervise during bath time</p>
                    <p>• Drain tub immediately after use</p>
                    <p>• Use non-slip mat</p>
                    <p>• Check water temperature before placing child</p>
                    
                    <p><strong>Beach/Lake:</strong></p>
                    <p>• Stay within arm's reach</p>
                    <p>• Watch for rip currents</p>
                    <p>• Apply waterproof sunscreen</p>
                    <p>• Use UVA/UVB protective clothing</p>
                </div>
                """, unsafe_allow_html=True)

    # ---------------- REST OF YOUR CODE CONTINUES ----------------

    # ---------------- ELDERLY CARE SECTION ----------------
        # ---------------- ENHANCED ELDERLY CARE SECTION ----------------
    elif menu == "Elderly Care":
        set_home_css()
        
        # Create tabs for different elderly care features
        elder_tab1, elder_tab2, elder_tab3, elder_tab4, elder_tab5, elder_tab6, elder_tab7 = st.tabs([
            "👨‍⚕️ Health Monitor", "🥗 Nutrition Guide", "🧘 Gentle Exercise", "🧠 Mental Wellness", 
            "💊 Medication", "🏠 Safety & Falls", "📞 Emergency Ready"
        ])
        
        # ========== TAB 1: HEALTH MONITOR ==========
        with elder_tab1:
            st.markdown("<h2 style='text-align:center;'>👨‍⚕️ Daily Health Monitoring</h2>", unsafe_allow_html=True)
            
            # Input Card
            st.markdown("<div class='card'>📊 Track Your Health Today</div>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                bp_systolic = st.number_input("Blood Pressure (Systolic - upper number):", min_value=80, max_value=250, value=120, step=5)
                bp_diastolic = st.number_input("Blood Pressure (Diastolic - lower number):", min_value=50, max_value=150, value=80, step=5)
                blood_sugar = st.number_input("Blood Sugar (mg/dL):", min_value=50, max_value=500, value=110, step=10)
            
            with col2:
                weight = st.number_input("Weight (kg):", min_value=30, max_value=150, value=65, step=1)
                oxygen_level = st.number_input("Oxygen Level (%):", min_value=70, max_value=100, value=97, step=1)
                pulse = st.number_input("Pulse Rate (beats/min):", min_value=40, max_value=150, value=75, step=5)
            
            # BP Assessment
            if bp_systolic < 90:
                bp_status = "Low Blood Pressure"
                bp_color = "#F59E0B"
                bp_advice = "⚠️ Stay hydrated, avoid sudden position changes, consult doctor"
            elif bp_systolic < 120:
                bp_status = "Normal Blood Pressure"
                bp_color = "#10B981"
                bp_advice = "✅ Excellent! Maintain healthy lifestyle"
            elif bp_systolic < 130:
                bp_status = "Elevated Blood Pressure"
                bp_color = "#F59E0B"
                bp_advice = "⚠️ Reduce salt intake, exercise regularly, monitor weekly"
            elif bp_systolic < 140:
                bp_status = "High Blood Pressure (Stage 1)"
                bp_color = "#EF4444"
                bp_advice = "⚠️ Consult doctor, reduce salt, take medications as prescribed"
            else:
                bp_status = "High Blood Pressure (Stage 2)"
                bp_color = "#EF4444"
                bp_advice = "🚨 Consult doctor immediately, take prescribed medications"
            
            # Blood Sugar Assessment
            if blood_sugar < 70:
                sugar_status = "Low Blood Sugar (Hypoglycemia)"
                sugar_color = "#EF4444"
                sugar_advice = "🚨 Eat something sweet immediately (candy, juice, glucose tablet)"
            elif blood_sugar < 100:
                sugar_status = "Normal Fasting Blood Sugar"
                sugar_color = "#10B981"
                sugar_advice = "✅ Good control! Keep monitoring"
            elif blood_sugar < 126:
                sugar_status = "Prediabetes"
                sugar_color = "#F59E0B"
                sugar_advice = "⚠️ Reduce sugar intake, exercise regularly, consult doctor"
            else:
                sugar_status = "High Blood Sugar (Diabetes)"
                sugar_color = "#EF4444"
                sugar_advice = "⚠️ Take medications as prescribed, monitor regularly, follow diet plan"
            
            # Oxygen Assessment
            if oxygen_level >= 95:
                oxygen_status = "Normal Oxygen Level"
                oxygen_color = "#10B981"
            elif oxygen_level >= 90:
                oxygen_status = "Low Oxygen - Monitor"
                oxygen_color = "#F59E0B"
            else:
                oxygen_status = "Critical Oxygen - Seek Help"
                oxygen_color = "#EF4444"
            
            if st.button("💾 Save Today's Health Log", use_container_width=True):
                st.success("✅ Health data saved! Track your progress over time.")
            
            st.markdown(f"""
            <div class='diet-card'>
                <h3>📊 Health Assessment</h3>
                <p><strong>Blood Pressure:</strong> {bp_systolic}/{bp_diastolic} mmHg - <span style='color: {bp_color};'>{bp_status}</span><br>{bp_advice}</p>
                <p><strong>Blood Sugar:</strong> {blood_sugar} mg/dL - <span style='color: {sugar_color};'>{sugar_status}</span><br>{sugar_advice}</p>
                <p><strong>Oxygen Level:</strong> {oxygen_level}% - <span style='color: {oxygen_color};'>{oxygen_status}</span></p>
                <p><strong>Pulse Rate:</strong> {pulse} bpm - {'Normal (60-100 bpm)' if 60 <= pulse <= 100 else '⚠️ Consult doctor'}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Weekly Health Log (simple)
            if "health_log" not in st.session_state:
                st.session_state.health_log = []
            
            if st.button("📅 Add to Weekly Log"):
                from datetime import date
                st.session_state.health_log.append({
                    "date": str(date.today()),
                    "bp": f"{bp_systolic}/{bp_diastolic}",
                    "sugar": blood_sugar,
                    "weight": weight
                })
                st.success("✅ Added to weekly log!")
            
            if st.session_state.health_log:
                st.markdown("### 📋 Recent Health Records")
                for log in st.session_state.health_log[-5:]:
                    st.markdown(f"**{log['date']}** - BP: {log['bp']} | Sugar: {log['sugar']} mg/dL | Weight: {log['weight']} kg")
        
        # ========== TAB 2: NUTRITION GUIDE ==========
        with elder_tab2:
            st.markdown("<h2 style='text-align:center;'>🥗 Senior Nutrition Guide</h2>", unsafe_allow_html=True)
            
            health_condition = st.selectbox("Select health condition for personalized diet:", 
                ["General Wellness", "High Blood Pressure", "Diabetes", "Arthritis/Joint Pain", "Osteoporosis", "Digestive Issues", "Heart Health"])
            
            diet_plans = {
                "General Wellness": {
                    "breakfast": "Oatmeal with berries + 1 boiled egg + Green tea",
                    "lunch": "Grilled fish/chicken + Brown rice + Steamed vegetables",
                    "snack": "Greek yogurt + Handful of almonds",
                    "dinner": "Vegetable soup + Lentil dal + Soft chapati",
                    "tips": ["Drink 6-8 glasses of water daily", "Include protein in every meal", "Eat colorful vegetables", "Take calcium supplements"]
                },
                "High Blood Pressure": {
                    "breakfast": "Low-sodium oatmeal + Banana + Herbal tea",
                    "lunch": "Grilled salmon + Quinoa + Steamed broccoli (no salt)",
                    "snack": "Unsalted nuts + Fresh fruit",
                    "dinner": "Lentil soup + Steamed vegetables + Brown rice",
                    "tips": ["❌ Avoid salt, processed foods, canned goods", "✅ Use herbs and spices instead of salt", "Eat potassium-rich foods (banana, sweet potato)", "Limit alcohol"]
                },
                "Diabetes": {
                    "breakfast": "Besan chilla + Mint chutney + Green tea",
                    "lunch": "Brown rice + Dal + Vegetable sabzi + Salad",
                    "snack": "Roasted chana + Cucumber slices",
                    "dinner": "Grilled chicken/fish + Stir-fried vegetables + Soup",
                    "tips": ["✅ Low glycemic index foods", "❌ Avoid sugar, white rice, white bread", "Eat small frequent meals", "Monitor blood sugar regularly"]
                },
                "Arthritis/Joint Pain": {
                    "breakfast": "Turmeric milk + Oats with berries + Walnuts",
                    "lunch": "Salmon (rich in Omega-3) + Brown rice + Ginger tea",
                    "snack": "Fruit smoothie with turmeric",
                    "dinner": "Vegetable soup + Soft khichdi + Steamed vegetables",
                    "tips": ["✅ Anti-inflammatory foods: turmeric, ginger, berries", "❌ Avoid fried foods, processed meats", "Include Omega-3 fatty acids", "Stay hydrated"]
                },
                "Osteoporosis": {
                    "breakfast": "Calcium-rich milk + Ragi porridge + Dates",
                    "lunch": "Paneer/tofu + Green leafy vegetables + Brown rice",
                    "snack": "Yogurt + Mixed seeds (sesame, flax)",
                    "dinner": "Fish curry + Vegetable soup + Soft chapati",
                    "tips": ["✅ Calcium-rich foods: milk, ragi, paneer", "✅ Vitamin D: sunlight exposure 15 mins daily", "Include protein for bone health", "Limit caffeine and salt"]
                },
                "Digestive Issues": {
                    "breakfast": "Soaked raisins + Rice porridge (kanji) + Mashed banana",
                    "lunch": "Steamed vegetables + Lentil soup + Soft rice",
                    "snack": "Yogurt + Papaya pieces",
                    "dinner": "Vegetable khichdi + Buttermilk",
                    "tips": ["✅ High-fiber foods in small portions", "❌ Avoid spicy, oily, gas-forming foods", "Drink warm water throughout day", "Eat slowly and chew well"]
                },
                "Heart Health": {
                    "breakfast": "Oats with flaxseeds + Apple + Green tea",
                    "lunch": "Grilled fish + Quinoa + Steamed vegetables",
                    "snack": "Walnuts + Fresh berries",
                    "dinner": "Vegetable soup + Lentils + Brown rice",
                    "tips": ["✅ Heart-healthy fats: olive oil, nuts, avocados", "❌ Avoid saturated fats, fried foods", "Limit salt and sugar", "Eat more fiber-rich foods"]
                }
            }
            
            plan = diet_plans.get(health_condition, diet_plans["General Wellness"])
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🌅 Breakfast</h3>
                    <p>{plan['breakfast']}</p>
                </div>
                <div class='diet-card'>
                    <h3>🍱 Lunch</h3>
                    <p>{plan['lunch']}</p>
                </div>
                <div class='diet-card'>
                    <h3>🥗 Evening Snack</h3>
                    <p>{plan['snack']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='diet-card'>
                    <h3>🌙 Dinner</h3>
                    <p>{plan['dinner']}</p>
                </div>
                <div class='diet-card'>
                    <h3>💡 Important Tips</h3>
                    {' '.join([f'<p>• {tip}</p>' for tip in plan['tips']])}
                </div>
                """, unsafe_allow_html=True)
            
            # Hydration Reminder
            st.markdown("### 💧 Daily Hydration Tracker")
            if "water_intake_elder" not in st.session_state:
                st.session_state.water_intake_elder = 0
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                if st.button("💧 Add 250ml", use_container_width=True):
                    st.session_state.water_intake_elder += 0.25
            with col_b:
                if st.button("🧴 Add 500ml", use_container_width=True):
                    st.session_state.water_intake_elder += 0.5
            with col_c:
                if st.button("🔄 Reset", use_container_width=True):
                    st.session_state.water_intake_elder = 0
            
            water_goal = 2.0
            progress = min(st.session_state.water_intake_elder / water_goal, 1.0)
            st.progress(progress)
            st.markdown(f"**Today's water intake:** {st.session_state.water_intake_elder:.1f}L / {water_goal}L")
            if st.session_state.water_intake_elder >= water_goal:
                st.success("🎉 Great! You've met your hydration goal!")
            else:
                st.info(f"💪 Need {water_goal - st.session_state.water_intake_elder:.1f}L more to reach goal")
        
        # ========== TAB 3: GENTLE EXERCISE ==========
        with elder_tab3:
            st.markdown("<h2 style='text-align:center;'>🧘 Gentle Exercise for Seniors</h2>", unsafe_allow_html=True)
            
            exercise_type = st.selectbox("Select exercise type:", 
                ["Morning Stretches", "Chair Yoga", "Walking Program", "Balance Exercises", "Strength Training (Light)"])
            
            exercises = {
                "Morning Stretches": {
                    "routine": [
                        "1. Neck rotations - 5 times each side (slowly)",
                        "2. Shoulder rolls - 10 times forward/backward",
                        "3. Arm raises - 10 times",
                        "4. Ankle rotations - 10 times each foot",
                        "5. Gentle side bends - 5 times each side",
                        "6. Deep breathing - 5 breaths"
                    ],
                    "duration": "10-15 minutes",
                    "benefits": "Improves flexibility, reduces stiffness, energizes body",
                    "warning": "Move slowly, don't force any movement, stop if pain occurs"
                },
                "Chair Yoga": {
                    "routine": [
                        "1. Seated Cat-Cow - 5 breaths",
                        "2. Seated Twist - 5 times each side",
                        "3. Seated Forward Fold - 30 seconds",
                        "4. Ankle to Knee pose - 30 seconds each side",
                        "5. Seated Mountain pose - 1 minute",
                        "6. Seated Arm raises - 10 times"
                    ],
                    "duration": "15-20 minutes",
                    "benefits": "Improves mobility, reduces joint pain, gentle on knees",
                    "warning": "Keep back straight, breathe deeply, use chair with armrests if needed"
                },
                "Walking Program": {
                    "routine": [
                        "Week 1-2: 10 minutes slow walking",
                        "Week 3-4: 15 minutes moderate walking",
                        "Week 5-6: 20 minutes brisk walking",
                        "Always start with 5-minute warm-up",
                        "End with 5-minute cool-down stretches"
                    ],
                    "duration": "Start with 10 mins, increase gradually",
                    "benefits": "Improves heart health, strengthens legs, boosts mood",
                    "warning": "Wear supportive shoes, walk on flat surface, carry water"
                },
                "Balance Exercises": {
                    "routine": [
                        "1. Standing on one leg (hold chair) - 10 seconds each side",
                        "2. Heel-to-toe walk - 10 steps",
                        "3. Sit-to-stand - 5 times",
                        "4. Side leg raises - 5 times each side",
                        "5. Back leg raises - 5 times each side"
                    ],
                    "duration": "10-15 minutes",
                    "benefits": "Prevents falls, improves stability, strengthens legs",
                    "warning": "Always hold onto a chair or wall for support"
                },
                "Strength Training (Light)": {
                    "routine": [
                        "1. Wall push-ups - 8-10 times",
                        "2. Seated leg lifts - 10 times each leg",
                        "3. Bicep curls (light weights or water bottles) - 10 times",
                        "4. Seated rows (resistance band) - 10 times",
                        "5. Calf raises - 10 times"
                    ],
                    "duration": "15-20 minutes, 2-3 times per week",
                    "benefits": "Maintains muscle mass, strengthens bones, improves metabolism",
                    "warning": "Start with light weights (1-2 kg), breathe properly, rest between sets"
                }
            }
            
            ex = exercises.get(exercise_type, exercises["Morning Stretches"])
            
            st.markdown(f"""
            <div class='diet-card'>
                <h3>📋 {exercise_type} Routine</h3>
                {' '.join([f'<p>{step}</p>' for step in ex['routine']])}
                <p><strong>⏰ Duration:</strong> {ex['duration']}</p>
                <p><strong>✨ Benefits:</strong> {ex['benefits']}</p>
                <p><strong>⚠️ Warning:</strong> {ex['warning']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Exercise Log
            if st.button("✅ Log Today's Exercise"):
                st.success("🎉 Great job! Keep moving daily!")
            
            st.info("💡 **Tip:** Always consult your doctor before starting any new exercise routine. Listen to your body and stop if you feel pain.")
        
        # ========== TAB 4: MENTAL WELLNESS ==========
        with elder_tab4:
            st.markdown("<h2 style='text-align:center;'>🧠 Mental Wellness & Brain Health</h2>", unsafe_allow_html=True)
            
            activity_type = st.selectbox("Choose activity:", 
                ["Memory Games", "Brain Training", "Social Connection", "Stress Relief", "Daily Journal"])
            
            if activity_type == "Memory Games":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🎮 Memory Game - Recall Exercise</h3>
                    <p><strong>Game 1 - Shopping List:</strong> Try to remember these 5 items:</p>
                    <p>🍎 Apple | 🥛 Milk | 🍞 Bread | 🥚 Eggs | 🧀 Cheese</p>
                    <p><em>Cover the list and try to recall after 1 minute</em></p>
                    
                    <p><strong>Game 2 - Number Sequence:</strong> Remember this number: 8-3-5-9-2</p>
                    <p>Try to recall in reverse order</p>
                    
                    <p><strong>Game 3 - Picture Description:</strong> Look at a photo for 30 seconds, then describe all details</p>
                    
                    <p>💡 Play these games daily to keep your memory sharp!</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif activity_type == "Brain Training":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🧩 Brain Training Activities</h3>
                    <p><strong>1. Crossword Puzzles:</strong> Do daily newspaper crossword</p>
                    <p><strong>2. Sudoku:</strong> Start with easy levels</p>
                    <p><strong>3. Learn New Skill:</strong> Try learning a new language or musical instrument</p>
                    <p><strong>4. Read Daily:</strong> Read newspaper or book for 30 minutes</p>
                    <p><strong>5. Math Challenge:</strong> Calculate grocery bills mentally</p>
                    
                    <p>🎯 <strong>Daily Challenge:</strong> Learn 3 new words today!</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif activity_type == "Social Connection":
                st.markdown("""
                <div class='diet-card'>
                    <h3>👥 Stay Connected - Social Activities</h3>
                    <p><strong>Today's Social Ideas:</strong></p>
                    <p>📞 Call a family member or friend (10 mins)</p>
                    <p>👥 Join a senior community group online or offline</p>
                    <p>🎯 Volunteer at local temple/community center</p>
                    <p>♟️ Play board games with grandchildren</p>
                    <p>☕ Visit a neighbor for tea</p>
                    
                    <p><strong>Weekly Goal:</strong> Have at least 3 meaningful conversations</p>
                    <p>💡 Social connection reduces depression and improves brain health!</p>
                </div>
                """, unsafe_allow_html=True)
                
            elif activity_type == "Stress Relief":
                st.markdown("""
                <div class='diet-card'>
                    <h3>🌿 Stress Relief Techniques</h3>
                    <p><strong>1. Deep Breathing:</strong> Inhale for 4 seconds, hold for 4, exhale for 6 - repeat 5 times</p>
                    <p><strong>2. Gratitude Journal:</strong> Write 3 things you're grateful for today</p>
                    <p><strong>3. Listen to Calming Music:</strong> 15 minutes of instrumental or nature sounds</p>
                    <p><strong>4. Gentle Walking:</strong> 10-15 minutes in fresh air</p>
                    <p><strong>5. Meditation:</strong> Sit quietly for 5 minutes, focus on breathing</p>
                    
                    <p>🎧 <strong>Try this:</strong> Close your eyes and imagine a peaceful garden for 2 minutes</p>
                </div>
                """, unsafe_allow_html=True)
                
            else:  # Daily Journal
                st.markdown("""
                <div class='diet-card'>
                    <h3>📝 Daily Gratitude Journal</h3>
                    <p>Take a moment to reflect and write:</p>
                </div>
                """, unsafe_allow_html=True)
                
                gratitude = st.text_area("What are you grateful for today?", height=80, placeholder="I am grateful for...")
                achievement = st.text_area("What did you achieve today?", height=80, placeholder="Today I accomplished...")
                mood = st.select_slider("How was your mood today?", options=["😔 Low", "😐 Okay", "🙂 Good", "😊 Great", "🌟 Excellent"])
                
                if st.button("💾 Save Journal Entry"):
                    st.success("✅ Journal saved! Reflecting on positive moments improves mental health!")
            
            # Depression Warning Signs
            st.markdown("""
            <div class='diet-card' style='border-left-color: #EF4444;'>
                <h3>⚠️ Warning Signs of Depression in Seniors</h3>
                <p>• Persistent sadness or empty feeling</p>
                <p>• Loss of interest in hobbies</p>
                <p>• Changes in appetite or weight</p>
                <p>• Trouble sleeping or sleeping too much</p>
                <p>• Loss of energy or fatigue</p>
                <p>• Feeling worthless or guilty</p>
                <p>• Difficulty concentrating</p>
                <p>• Thoughts of death or suicide</p>
                <p><strong>If you notice these signs, talk to a doctor or call helpline: 1098 (India)</strong></p>
            </div>
            """, unsafe_allow_html=True)
        
        # ========== TAB 5: MEDICATION MANAGEMENT ==========
        with elder_tab5:
            st.markdown("<h2 style='text-align:center;'>💊 Medication Management</h2>", unsafe_allow_html=True)
            
            st.markdown("""
            <div class='diet-card'>
                <h3>📋 Daily Medication Tracker</h3>
                <p>Keep track of your medications to ensure you never miss a dose</p>
            </div>
            """, unsafe_allow_html=True)
            
            if "medications" not in st.session_state:
                st.session_state.medications = []
            
            col1, col2 = st.columns(2)
            with col1:
                med_name = st.text_input("Medication name:")
                med_dose = st.text_input("Dosage (e.g., 500mg):")
            with col2:
                med_time = st.selectbox("Time to take:", ["Morning", "Afternoon", "Evening", "Night", "With Food"])
                med_notes = st.text_input("Special instructions:")
            
            if st.button("➕ Add Medication"):
                if med_name:
                    st.session_state.medications.append({
                        "name": med_name,
                        "dose": med_dose,
                        "time": med_time,
                        "notes": med_notes
                    })
                    st.success(f"✅ Added {med_name} to your medication list!")
            
            if st.session_state.medications:
                st.markdown("### 📋 Your Medication List")
                for idx, med in enumerate(st.session_state.medications):
                    st.markdown(f"""
                    <div class='diet-card'>
                        <p><strong>💊 {med['name']}</strong> - {med['dose']}</p>
                        <p>⏰ Take: {med['time']} | 📝 {med['notes']}</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Medication Safety Tips
            st.markdown("""
            <div class='diet-card'>
                <h3>⚠️ Medication Safety Tips</h3>
                <p>✅ Always take medications as prescribed by doctor</p>
                <p>✅ Use a pill organizer to avoid missing doses</p>
                <p>✅ Set alarms on phone for medication times</p>
                <p>✅ Keep a list of all medications (including supplements)</p>
                <p>✅ Never share medications with others</p>
                <p>✅ Check expiration dates regularly</p>
                <p>✅ Tell doctor about all medications you're taking</p>
                <p>❌ Don't crush or break pills unless instructed</p>
                <p>❌ Don't stop antibiotics early even if feeling better</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Side Effects to Watch
            with st.expander("⚠️ Common Side Effects to Watch For"):
                st.markdown("""
                - Dizziness or fainting
                - Unusual tiredness or weakness
                - Skin rash or itching
                - Swelling of face, lips, tongue
                - Difficulty breathing
                - Severe stomach pain
                - Black or bloody stools
                - Yellowing of skin/eyes
                
                **If you experience any severe side effects, contact doctor immediately!**
                """)
        
        # ========== TAB 6: SAFETY & FALLS ==========
        with elder_tab6:
            st.markdown("<h2 style='text-align:center;'>🏠 Home Safety & Fall Prevention</h2>", unsafe_allow_html=True)
            
            # Fall Risk Assessment
            st.markdown("<div class='card'>📋 Fall Risk Self-Assessment</div>", unsafe_allow_html=True)
            
            fall_questions = [
                "Have you fallen in the past year?",
                "Do you feel unsteady when walking?",
                "Do you need to hold walls/furniture for support?",
                "Do you have difficulty stepping over objects?",
                "Do you have vision problems?",
                "Do you take medications that make you dizzy?",
                "Do you have rugs or loose carpets at home?",
                "Do you have poor lighting in hallways/bathrooms?"
            ]
            
            risk_score = 0
            for q in fall_questions:
                if st.checkbox(q):
                    risk_score += 1
            
            if risk_score >= 3:
                st.warning(f"⚠️ Your fall risk score: {risk_score}/8 - High risk. Please review safety tips below!")
            elif risk_score >= 1:
                st.info(f"📊 Your fall risk score: {risk_score}/8 - Moderate risk. Take preventive measures.")
            else:
                st.success(f"✅ Your fall risk score: {risk_score}/8 - Low risk. Keep maintaining safety!")
            
            # Home Safety Checklist
            st.markdown("""
            <div class='diet-card'>
                <h3>🏠 Home Safety Checklist</h3>
                <p><strong>✅ Living Areas:</strong></p>
                <p>• Remove loose rugs and carpets</p>
                <p>• Keep pathways clear of cords and clutter</p>
                <p>• Ensure adequate lighting (use night lights)</p>
                <p>• Secure furniture that could tip over</p>
                
                <p><strong>✅ Bathroom Safety:</strong></p>
                <p>• Install grab bars near toilet and shower</p>
                <p>• Use non-slip mats in bathtub and floor</p>
                <p>• Use shower chair if needed</p>
                <p>• Keep a night light in bathroom</p>
                
                <p><strong>✅ Kitchen Safety:</strong></p>
                <p>• Keep frequently used items at waist level</p>
                <p>• Use a stool with handle to reach high shelves</p>
                <p>• Install good lighting over work areas</p>
                
                <p><strong>✅ Stairs:</strong></p>
                <p>• Install handrails on both sides</p>
                <p>• Ensure stairs are well-lit</p>
                <p>• Mark edges of steps with contrasting tape</p>
                <p>• Keep stairs free of objects</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Balance Exercises for Fall Prevention
            st.markdown("""
            <div class='diet-card'>
                <h3>⚖️ Balance Exercises to Prevent Falls</h3>
                <p><strong>Exercise 1 - Heel-to-Toe Walk:</strong> Walk in straight line, placing heel directly in front of toe (10 steps)</p>
                <p><strong>Exercise 2 - One Leg Stand:</strong> Hold onto chair, stand on one leg for 10 seconds, switch (repeat 5 times)</p>
                <p><strong>Exercise 3 - Sit-to-Stand:</strong> From seated position, stand up without using hands (5-10 times)</p>
                <p><strong>Exercise 4 - Side Leg Raises:</strong> Hold chair, lift leg to side slowly (10 times each leg)</p>
                <p><strong>💡 Practice these daily to improve balance and prevent falls!</strong></p>
            </div>
            """, unsafe_allow_html=True)
        
        # ========== TAB 7: EMERGENCY READY ==========
        with elder_tab7:
            st.markdown("<h2 style='text-align:center;'>📞 Emergency Preparedness</h2>", unsafe_allow_html=True)
            
            st.markdown("""
            <div class='diet-card' style='border-left-color: #EF4444;'>
                <h3>🚨 Emergency Contact Numbers</h3>
                <p><strong>INDIA:</strong></p>
                <p>🚑 Ambulance: 102 / 108</p>
                <p>🚓 Police: 100</p>
                <p>🔥 Fire: 101</p>
                <p>👵 Senior Helpline: 14567</p>
                <p>💊 Poison Control: 1800-180-1100</p>
                
                <p><strong>INTERNATIONAL:</strong></p>
                <p>🚑 Ambulance: 911 (USA/Canada)</p>
                <p>🚑 Ambulance: 999 (UK)</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Emergency Contact List
            st.markdown("<div class='card'>📱 Your Emergency Contacts</div>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                emergency_name = st.text_input("Emergency Contact Name:")
                emergency_relation = st.text_input("Relationship:")
            with col2:
                emergency_phone = st.text_input("Phone Number:")
                doctor_name = st.text_input("Doctor's Name:")
                doctor_phone = st.text_input("Doctor's Phone:")
            
            if st.button("💾 Save Emergency Contacts"):
                st.success("✅ Emergency contacts saved! Keep this list handy.")
            
            # Medical Information Card
            st.markdown("""
            <div class='diet-card'>
                <h3>🆔 Medical Information Card</h3>
                <p>Keep this information in your wallet:</p>
                <p>• Name: _________________</p>
                <p>• Blood Type: _________________</p>
                <p>• Allergies: _________________</p>
                <p>• Medical Conditions: _________________</p>
                <p>• Current Medications: _________________</p>
                <p>• Emergency Contact: _________________</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Medical Alert Systems
            st.markdown("""
            <div class='diet-card'>
                <h3>📟 Medical Alert Systems</h3>
                <p>Consider getting a medical alert device:</p>
                <p>✅ Wearable pendant or wristband with emergency button</p>
                <p>✅ Automatic fall detection devices</p>
                <p>✅ Smartwatch with fall detection (Apple Watch, etc.)</p>
                <p>✅ Keep phone accessible at all times</p>
                <p>✅ Consider a home monitoring system</p>
            </div>
            """, unsafe_allow_html=True)
            
            # What to Do in Emergency
            with st.expander("🚨 What to Do in a Medical Emergency"):
                st.markdown("""
                **Step 1 - Stay Calm:** Take deep breaths
                
                **Step 2 - Call for Help:** Dial emergency number (102/108)
                
                **Step 3 - Provide Information:**
                - Your name and address
                - What happened
                - Your medical conditions
                - Current medications
                
                **Step 4 - Follow Instructions:** Do what the operator says
                
                **Step 5 - Unlock Door:** Ensure emergency services can enter
                
                **Step 6 - Don't Move:** If injured, wait for help to arrive
                
                **Keep emergency numbers near every phone!**
                """)

    # ---------------- APPOINTMENTS SECTION ----------------
    elif menu == "Appointments":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>📅 Appointments Section</h2>", unsafe_allow_html=True)

        # Input Card
        st.markdown("<div class='card'>🧑‍⚕️ Book a Doctor Appointment</div>", unsafe_allow_html=True)
        doctor_name = st.text_input("Doctor's Name:")
        appointment_date = st.date_input("Select Date:")
        appointment_time = st.time_input("Select Time:")
        location = st.text_input("Location / Clinic Address:")
        notes = st.text_area("Additional Notes (reason for visit, symptoms, etc.):")

        if st.button("Confirm Appointment"):
            st.markdown("<div class='card'>✅ Appointment Confirmed</div>", unsafe_allow_html=True)
            st.write(f"**Doctor:** {doctor_name}")
            st.write(f"**Date:** {appointment_date}")
            st.write(f"**Time:** {appointment_time}")
            st.write(f"**Location:** {location}")
            st.write(f"**Notes:** {notes}")

            # Optional: Create a calendar event (Google/Outlook integration)
            st.success("Your appointment details are ready. You can add this to your calendar.")

            # Example: You can integrate with calendar APIs here
            # (Google Calendar or Outlook) using create_calendar_event tool
            # For now, we just show confirmation inside the app.
        
        # Upcoming Appointments Card (placeholder for future database integration)
        st.markdown("<div class='card'>📋 Upcoming Appointments</div>", unsafe_allow_html=True)
        st.info("Feature coming soon: View and manage your scheduled appointments here.")

    # ---------------- PRODUCTS SECTION ----------------
        # ---------------- IMPROVED PRODUCTS SECTION WITH NICE CART ----------------
    elif menu == "Products":
        set_home_css()
        
        # Initialize session state
        if "product_cart" not in st.session_state:
            st.session_state.product_cart = []
        if "show_cart" not in st.session_state:
            st.session_state.show_cart = False
        if "product_category" not in st.session_state:
            st.session_state.product_category = "Protein"
        
        st.markdown("<h1 style='text-align:center;'>🛍️ Curanova Health Store</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color: #2193b0;'>Premium health products delivered to your doorstep</p>", unsafe_allow_html=True)
        
        # Offer Banner
        st.markdown("""
        <div style='background: linear-gradient(135deg, #2B6E4F, #1A4D3E); border-radius: 15px; padding: 15px; text-align: center; margin-bottom: 20px;'>
            <p style='color: white; margin: 0;'>🎉 Special Offer: Free shipping on orders above ₹999 | 10% off on first order</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Category Selection - 4 main buttons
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
        
        # Cart Button in Sidebar
        with st.sidebar:
            st.markdown("---")
            if st.session_state.product_cart:
                cart_total_items = sum(item['quantity'] for item in st.session_state.product_cart)
                cart_total_price = sum(item['price'] * item['quantity'] for item in st.session_state.product_cart)
                st.markdown(f"""
                <div style='background: #f0fdf4; padding: 15px; border-radius: 15px; text-align: center;'>
                    <h3>🛒 Your Cart</h3>
                    <p style='font-size: 24px; font-weight: bold; color: #2B6E4F;'>{cart_total_items} items</p>
                    <p style='font-size: 18px;'>Total: ₹{cart_total_price}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("📦 View Cart & Checkout", use_container_width=True):
                    st.session_state.show_cart = True
                    st.rerun()
            else:
                st.markdown("""
                <div style='background: #f8fafc; padding: 15px; border-radius: 15px; text-align: center;'>
                    <h3>🛒 Your Cart</h3>
                    <p>Your cart is empty</p>
                    <p>Add some healthy products!</p>
                </div>
                """, unsafe_allow_html=True)
        
        # ========== CART & CHECKOUT SECTION ==========
        if st.session_state.show_cart:
            st.markdown("<h2 style='text-align:center; color: #2B6E4F;'>🛒 Your Shopping Cart</h2>", unsafe_allow_html=True)
            
            if not st.session_state.product_cart:
                st.info("Your cart is empty. Add some products to continue shopping!")
                if st.button("← Continue Shopping"):
                    st.session_state.show_cart = False
                    st.rerun()
            else:
                # Display Cart Items in a nice table
                st.markdown("### Cart Items")
                
                # Create a nice table header
                col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])
                with col1:
                    st.markdown("**Product**")
                with col2:
                    st.markdown("**Price**")
                with col3:
                    st.markdown("**Quantity**")
                with col4:
                    st.markdown("**Total**")
                with col5:
                    st.markdown("**Action**")
                st.markdown("---")
                
                # Display each cart item
                for idx, item in enumerate(st.session_state.product_cart):
                    col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])
                    with col1:
                        st.markdown(f"**{item['name']}**")
                    with col2:
                        st.markdown(f"₹{item['price']}")
                    with col3:
                        new_qty = st.number_input("Qty", min_value=1, max_value=10, value=item['quantity'], key=f"cart_qty_{idx}", label_visibility="collapsed")
                        if new_qty != item['quantity']:
                            item['quantity'] = new_qty
                            st.rerun()
                    with col4:
                        st.markdown(f"**₹{item['price'] * item['quantity']}**")
                    with col5:
                        if st.button("🗑️ Remove", key=f"remove_{idx}"):
                            st.session_state.product_cart.pop(idx)
                            st.rerun()
                    st.markdown("---")
                
                # Calculate totals
                subtotal = sum(item['price'] * item['quantity'] for item in st.session_state.product_cart)
                shipping = 0 if subtotal > 999 else 49
                gst = subtotal * 0.05
                grand_total = subtotal + shipping + gst
                
                # Display Order Summary in a nice card
                st.markdown("### 📝 Order Summary")
                st.markdown(f"""
                <div style='background: #f8fafc; padding: 20px; border-radius: 15px; margin: 10px 0;'>
                    <div style='display: flex; justify-content: space-between; margin-bottom: 10px;'>
                        <span>Subtotal:</span>
                        <span><strong>₹{subtotal}</strong></span>
                    </div>
                    <div style='display: flex; justify-content: space-between; margin-bottom: 10px;'>
                        <span>Shipping:</span>
                        <span><strong>₹{shipping}</strong> {'(Free on orders above ₹999)' if shipping == 0 else ''}</span>
                    </div>
                    <div style='display: flex; justify-content: space-between; margin-bottom: 10px;'>
                        <span>GST (5%):</span>
                        <span><strong>₹{gst:.0f}</strong></span>
                    </div>
                    <hr>
                    <div style='display: flex; justify-content: space-between; font-size: 20px; font-weight: bold; color: #2B6E4F;'>
                        <span>Grand Total:</span>
                        <span>₹{grand_total:.0f}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Delivery Information Form
                st.markdown("### 📍 Delivery Information")
                
                col1, col2 = st.columns(2)
                with col1:
                    full_name = st.text_input("Full Name *", placeholder="Enter your full name")
                    phone = st.text_input("Phone Number *", placeholder="Enter your mobile number")
                    city = st.text_input("City *", placeholder="Enter your city")
                
                with col2:
                    email = st.text_input("Email Address", placeholder="Enter your email")
                    address = st.text_area("Delivery Address *", placeholder="Enter your complete address", height=100)
                    pincode = st.text_input("Pincode *", placeholder="Enter pincode")
                
                payment_method = st.selectbox("Payment Method *", ["Cash on Delivery", "UPI", "Credit/Debit Card", "Net Banking"])
                
                if payment_method == "UPI":
                    st.info("📱 Scan QR code or pay to: curanova@okhcbank")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    if st.button("💰 PLACE ORDER", use_container_width=True):
                        if full_name and phone and address and pincode and city:
                            st.balloons()
                            st.success(f"""
                            🎉 **ORDER CONFIRMED!** 
                            
                            Thank you for shopping with Curanova!
                            
                            📦 Order Summary:
                            - Items: {cart_total_items}
                            - Total Amount: ₹{grand_total:.0f}
                            - Payment Method: {payment_method}
                            - Delivery to: {full_name}, {address}, {city} - {pincode}
                            
                            You will receive a confirmation SMS shortly.
                            """)
                            # Clear cart after order
                            st.session_state.product_cart = []
                            st.session_state.show_cart = False
                            st.rerun()
                        else:
                            st.error("❌ Please fill all required fields (*)")
                
                if st.button("← Continue Shopping"):
                    st.session_state.show_cart = False
                    st.rerun()
        
        # ========== PRODUCT DISPLAY SECTION ==========
        else:
            # ========== PROTEIN & SUPPLEMENTS ==========
            if st.session_state.product_category == "Protein":
                st.markdown("<h2 style='color: #2193b0;'>💪 Protein & Supplements</h2>", unsafe_allow_html=True)
                st.markdown("<p>Premium quality supplements for your fitness journey</p>", unsafe_allow_html=True)
                
                protein_products = [
                    {"name": "Gold Standard Whey Protein", "price": 2499, "desc": "24g protein, 30 servings", "badge": "🔥 Bestseller"},
                    {"name": "Plant-Based Protein (Vegan)", "price": 2199, "desc": "22g protein, 28 servings", "badge": "🌱 Vegan"},
                    {"name": "Mass Gainer Extreme", "price": 2999, "desc": "50g protein, 25 servings", "badge": "💪 Mass Gainer"},
                    {"name": "BCAA Powder", "price": 1499, "desc": "Muscle recovery, 30 servings", "badge": "⚡ Recovery"},
                    {"name": "Creatine Monohydrate", "price": 999, "desc": "Strength & power, 60 servings", "badge": "🏆 Top Rated"},
                    {"name": "Whey Isolate", "price": 3299, "desc": "25g protein, lactose-free", "badge": "⭐ Premium"},
                ]
                
                for product in protein_products:
                    with st.container():
                        col1, col2, col3, col4, col5 = st.columns([3, 2, 1, 1, 1])
                        with col1:
                            st.markdown(f"**{product['name']}**")
                            st.caption(f"{product['desc']}")
                            st.caption(f"🏷️ {product['badge']}")
                        with col2:
                            st.markdown(f"**₹{product['price']}**")
                        with col3:
                            qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_protein_{product['name']}", label_visibility="collapsed")
                        with col4:
                            if st.button(f"🛒 Add", key=f"add_protein_{product['name']}"):
                                existing = False
                                for item in st.session_state.product_cart:
                                    if item['name'] == product['name']:
                                        item['quantity'] += qty
                                        existing = True
                                        break
                                if not existing:
                                    st.session_state.product_cart.append({
                                        'name': product['name'],
                                        'price': product['price'],
                                        'quantity': qty
                                    })
                                st.toast(f"✅ Added!", icon="🎉")
                        st.markdown("---")
            
            # ========== ORGANIC FOODS ==========
            elif st.session_state.product_category == "Organic":
                st.markdown("<h2 style='color: #2193b0;'>🥗 Organic Foods</h2>", unsafe_allow_html=True)
                st.markdown("<p>100% organic, chemical-free products for healthy living</p>", unsafe_allow_html=True)
                
                organic_products = [
                    {"name": "Organic Quinoa (1kg)", "price": 499, "desc": "High protein, gluten-free", "badge": "🌾 Organic"},
                    {"name": "Organic Rolled Oats (1kg)", "price": 299, "desc": "Heart healthy, fiber rich", "badge": "❤️ Heart Health"},
                    {"name": "Chia Seeds (500g)", "price": 399, "desc": "Omega-3, antioxidants", "badge": "⭐ Superfood"},
                    {"name": "Almonds (500g)", "price": 599, "desc": "Vitamin E, brain health", "badge": "🧠 Brain Food"},
                    {"name": "Walnuts (500g)", "price": 649, "desc": "Omega-3, heart health", "badge": "❤️ Heart Health"},
                    {"name": "Mixed Nuts Combo (1kg)", "price": 1299, "desc": "Assorted premium nuts", "badge": "🎁 Gift Pack"},
                    {"name": "Flax Seeds (500g)", "price": 199, "desc": "Fiber, lignans, omega-3", "badge": "🌱 Organic"},
                    {"name": "Millets Combo (5kg)", "price": 899, "desc": "Ancient grains, nutritious", "badge": "🌾 Traditional"},
                ]
                
                for product in organic_products:
                    with st.container():
                        col1, col2, col3, col4, col5 = st.columns([3, 2, 1, 1, 1])
                        with col1:
                            st.markdown(f"**{product['name']}**")
                            st.caption(f"{product['desc']}")
                            st.caption(f"🏷️ {product['badge']}")
                        with col2:
                            st.markdown(f"**₹{product['price']}**")
                        with col3:
                            qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_organic_{product['name']}", label_visibility="collapsed")
                        with col4:
                            if st.button(f"🛒 Add", key=f"add_organic_{product['name']}"):
                                existing = False
                                for item in st.session_state.product_cart:
                                    if item['name'] == product['name']:
                                        item['quantity'] += qty
                                        existing = True
                                        break
                                if not existing:
                                    st.session_state.product_cart.append({
                                        'name': product['name'],
                                        'price': product['price'],
                                        'quantity': qty
                                    })
                                st.toast(f"✅ Added!", icon="🎉")
                        st.markdown("---")
            
            # ========== DIET MEALS ==========
            elif st.session_state.product_category == "Diet":
                st.markdown("<h2 style='color: #2193b0;'>🍱 Diet Meals</h2>", unsafe_allow_html=True)
                st.markdown("<p>Healthy, chef-prepared meals delivered fresh to your door</p>", unsafe_allow_html=True)
                
                st.markdown("### 📋 Meal Plans (Weekly Subscription)")
                meal_plans = [
                    {"name": "Weight Loss Meal Plan", "price": 2499, "desc": "7 days, 21 meals, 1400-1600 kcal", "badge": "🔥 Weight Loss"},
                    {"name": "Muscle Gain Meal Plan", "price": 2999, "desc": "7 days, 21 meals, 2600-2800 kcal", "badge": "💪 Muscle Gain"},
                    {"name": "Keto Diet Plan", "price": 3299, "desc": "7 days, 21 meals, low carb", "badge": "🥑 Keto"},
                    {"name": "Balanced Lifestyle Plan", "price": 2199, "desc": "7 days, 21 meals, 2000-2200 kcal", "badge": "⚖️ Balanced"},
                    {"name": "Diabetic Friendly Plan", "price": 2699, "desc": "7 days, 21 meals, sugar-free", "badge": "🩺 Diabetic"},
                    {"name": "Vegan/Vegetarian Plan", "price": 2399, "desc": "7 days, 21 meals, plant-based", "badge": "🌱 Vegan"},
                ]
                
                for product in meal_plans:
                    with st.container():
                        col1, col2, col3, col4, col5 = st.columns([3, 2, 1, 1, 1])
                        with col1:
                            st.markdown(f"**{product['name']}**")
                            st.caption(f"{product['desc']}")
                            st.caption(f"🏷️ {product['badge']}")
                        with col2:
                            st.markdown(f"**₹{product['price']}**")
                        with col3:
                            qty = st.number_input("Qty", min_value=1, max_value=4, value=1, key=f"qty_meal_{product['name']}", label_visibility="collapsed")
                        with col4:
                            if st.button(f"🛒 Add", key=f"add_meal_{product['name']}"):
                                existing = False
                                for item in st.session_state.product_cart:
                                    if item['name'] == product['name']:
                                        item['quantity'] += qty
                                        existing = True
                                        break
                                if not existing:
                                    st.session_state.product_cart.append({
                                        'name': product['name'],
                                        'price': product['price'],
                                        'quantity': qty
                                    })
                                st.toast(f"✅ Added!", icon="🎉")
                        st.markdown("---")
                
                st.markdown("### 🍽️ Individual Meals (Order Daily)")
                individual_meals = [
                    {"name": "Grilled Chicken Bowl", "price": 249, "desc": "450 kcal, 35g protein", "badge": "🍗 High Protein"},
                    {"name": "Paneer Tikka Bowl", "price": 229, "desc": "420 kcal, 25g protein", "badge": "🧀 Veg"},
                    {"name": "Salmon Rice Bowl", "price": 349, "desc": "520 kcal, 40g protein", "badge": "🐟 Omega-3"},
                    {"name": "Vegan Buddha Bowl", "price": 199, "desc": "380 kcal, 18g protein", "badge": "🌱 Vegan"},
                    {"name": "High Protein Salad", "price": 179, "desc": "320 kcal, 22g protein", "badge": "🥗 Fresh"},
                    {"name": "Overnight Oats Jar", "price": 149, "desc": "350 kcal, 15g protein", "badge": "🌅 Breakfast"},
                ]
                
                for product in individual_meals:
                    with st.container():
                        col1, col2, col3, col4, col5 = st.columns([3, 2, 1, 1, 1])
                        with col1:
                            st.markdown(f"**{product['name']}**")
                            st.caption(f"{product['desc']}")
                            st.caption(f"🏷️ {product['badge']}")
                        with col2:
                            st.markdown(f"**₹{product['price']}**")
                        with col3:
                            qty = st.number_input("Qty", min_value=1, max_value=10, value=1, key=f"qty_ind_{product['name']}", label_visibility="collapsed")
                        with col4:
                            if st.button(f"🛒 Add", key=f"add_ind_{product['name']}"):
                                existing = False
                                for item in st.session_state.product_cart:
                                    if item['name'] == product['name']:
                                        item['quantity'] += qty
                                        existing = True
                                        break
                                if not existing:
                                    st.session_state.product_cart.append({
                                        'name': product['name'],
                                        'price': product['price'],
                                        'quantity': qty
                                    })
                                st.toast(f"✅ Added!", icon="🎉")
                        st.markdown("---")
            
            # ========== WELLNESS & HERBAL ==========
            elif st.session_state.product_category == "Wellness":
                st.markdown("<h2 style='color: #2193b0;'>🌿 Wellness & Herbal Products</h2>", unsafe_allow_html=True)
                st.markdown("<p>Natural remedies for holistic health and wellness</p>", unsafe_allow_html=True)
                
                wellness_products = [
                    {"name": "Ashwagandha Capsules", "price": 499, "desc": "60 caps, stress relief, energy", "badge": "🌿 Ayurvedic"},
                    {"name": "Turmeric + Ginger Capsules", "price": 399, "desc": "60 caps, anti-inflammatory", "badge": "✨ Anti-inflammatory"},
                    {"name": "Green Tea (100 bags)", "price": 299, "desc": "Antioxidants, metabolism booster", "badge": "🍵 Antioxidant"},
                    {"name": "Matcha Powder (100g)", "price": 599, "desc": "Energy, focus, antioxidants", "badge": "⭐ Premium"},
                    {"name": "Chamomile Tea (50 bags)", "price": 249, "desc": "Sleep, relaxation", "badge": "😴 Sleep Aid"},
                    {"name": "Tulsi Drops (30ml)", "price": 349, "desc": "Immunity booster", "badge": "🛡️ Immunity"},
                    {"name": "Brahmi Capsules", "price": 449, "desc": "60 caps, brain health, memory", "badge": "🧠 Brain Health"},
                    {"name": "Triphala Powder", "price": 299, "desc": "250g, digestion, detox", "badge": "💚 Detox"},
                    {"name": "Peppermint Tea (50 bags)", "price": 249, "desc": "Digestion, fresh breath", "badge": "🌿 Digestive"},
                    {"name": "Detox Herbal Blend", "price": 279, "desc": "50 bags, cleanse, immunity", "badge": "🧹 Detox"},
                ]
                
                for product in wellness_products:
                    with st.container():
                        col1, col2, col3, col4, col5 = st.columns([3, 2, 1, 1, 1])
                        with col1:
                            st.markdown(f"**{product['name']}**")
                            st.caption(f"{product['desc']}")
                            st.caption(f"🏷️ {product['badge']}")
                        with col2:
                            st.markdown(f"**₹{product['price']}**")
                        with col3:
                            qty = st.number_input("Qty", min_value=1, max_value=5, value=1, key=f"qty_wellness_{product['name']}", label_visibility="collapsed")
                        with col4:
                            if st.button(f"🛒 Add", key=f"add_wellness_{product['name']}"):
                                existing = False
                                for item in st.session_state.product_cart:
                                    if item['name'] == product['name']:
                                        item['quantity'] += qty
                                        existing = True
                                        break
                                if not existing:
                                    st.session_state.product_cart.append({
                                        'name': product['name'],
                                        'price': product['price'],
                                        'quantity': qty
                                    })
                                st.toast(f"✅ Added!", icon="🎉")
                        st.markdown("---")

    # ---------------- PROFILE SECTION ----------------
    elif menu == "Profile":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>👤 Profile Section</h2>", unsafe_allow_html=True)

        # Basic Info Card
        st.markdown("<div class='card'>📋 Personal Information</div>", unsafe_allow_html=True)
        name = st.text_input("Full Name:")
        age = st.number_input("Age:", min_value=1, max_value=120, step=1)
        gender = st.selectbox("Gender:", ["Male", "Female", "Other"])
        email = st.text_input("Email Address:")
        phone = st.text_input("Phone Number:")

        # Health Info Card
        st.markdown("<div class='card'>🧑‍⚕️ Health Information</div>", unsafe_allow_html=True)
        weight = st.number_input("Weight (kg):", min_value=30, max_value=200, step=1)
        height = st.number_input("Height (cm):", min_value=120, max_value=220, step=1)
        goal = st.selectbox("Health Goal:", ["Weight Loss", "Weight Gain", "Healthy Maintenance", "Fitness", "Wellness"])

        # Preferences Card
        st.markdown("<div class='card'>⚙️ Preferences</div>", unsafe_allow_html=True)
        diet_pref = st.selectbox("Diet Preference:", ["Vegetarian", "Non-Vegetarian", "Vegan", "Balanced"])
        workout_pref = st.selectbox("Workout Preference:", ["Gym", "Yoga", "Home Workouts", "Outdoor Activities"])
        notify_pref = st.selectbox("Notifications:", ["Email", "SMS", "App Only"])

        # Save Profile
        if st.button("Save Profile"):
            st.success("✅ Profile saved successfully!")
            st.write(f"**Name:** {name}")
            st.write(f"**Age:** {age}")
            st.write(f"**Gender:** {gender}")
            st.write(f"**Email:** {email}")
            st.write(f"**Phone:** {phone}")
            st.write(f"**Weight:** {weight} kg | **Height:** {height} cm")
            st.write(f"**Goal:** {goal}")
            st.write(f"**Diet Preference:** {diet_pref}")
            st.write(f"**Workout Preference:** {workout_pref}")
            st.write(f"**Notifications:** {notify_pref}")

        # Future Features Card
        st.markdown("<div class='card'>🚀 Coming Soon</div>", unsafe_allow_html=True)
        st.info("Profile sync with cloud storage, personalized recommendations, and appointment history.")

    # ---------------- AI ASSISTANT SECTION ----------------
        # ---------------- ENHANCED AI ASSISTANT SECTION ----------------
    elif menu == "AI Assistant":
        set_home_css()
        
        # Create tabs for different AI features
        ai_tab1, ai_tab2, ai_tab3, ai_tab4 = st.tabs(["💬 Health Chatbot", "🩺 Symptom Checker", "📊 Health Calculators", "📝 Health Tips"])
        
        # ========== TAB 1: HEALTH CHATBOT ==========
        with ai_tab1:
            st.markdown("<h2 style='text-align:center;'>🤖 Curanova Health Assistant</h2>", unsafe_allow_html=True)
            st.markdown("<p style='text-align:center; color: #2193b0;'>Ask me anything about health, fitness, diet, or wellness!</p>", unsafe_allow_html=True)
            
            # Initialize chat history
            if "chat_history" not in st.session_state:
                st.session_state.chat_history = []
            
            # Display chat history
            for message in st.session_state.chat_history:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div style='background: #e0f7fa; padding: 10px; border-radius: 15px; margin: 5px 0; text-align: right;'>
                        <strong>👤 You:</strong> {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style='background: #f0fdf4; padding: 10px; border-radius: 15px; margin: 5px 0; border-left: 4px solid #2B6E4F;'>
                        <strong>🤖 Curanova AI:</strong> {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
            
            # User input
            user_question = st.text_area("Type your question here:", height=80, placeholder="e.g., How can I lose weight? What foods are good for diabetes? How to reduce stress?")
            
            # Function to get AI response
            def get_ai_response(question):
                q = question.lower()
                
                # Weight Loss responses
                if "weight loss" in q or "lose weight" in q or "fat loss" in q:
                    return """🎯 **Weight Loss Tips:**
                    
1. **Create a calorie deficit** - Eat 300-500 calories less than your maintenance
2. **Increase protein intake** - Helps feel full and preserve muscle
3. **Drink water before meals** - Reduces calorie intake
4. **Eat more fiber** - Vegetables, fruits, whole grains
5. **Exercise regularly** - 150 mins moderate activity per week
6. **Get enough sleep** - 7-8 hours helps weight loss
7. **Reduce processed foods** and sugar

💡 **Try our Diet section for a personalized meal plan!**"""
                
                # Muscle Gain responses
                elif "muscle gain" in q or "build muscle" in q or "gain weight" in q:
                    return """💪 **Muscle Gain Tips:**
                    
1. **Calorie surplus** - Eat 300-500 calories above maintenance
2. **High protein intake** - 1.6-2.2g per kg bodyweight
3. **Progressive overload** - Gradually increase weights
4. **Compound exercises** - Squats, deadlifts, bench press
5. **Eat every 3-4 hours** - Don't skip meals
6. **Get 7-9 hours of sleep** - Muscle repairs during sleep
7. **Stay consistent** - Results take time

💪 **Check our Gym section for workout plans!**"""
                
                # Diabetes responses
                elif "diabetes" in q or "blood sugar" in q or "sugar" in q:
                    return """🩺 **Diabetes Management Tips:**
                    
1. **Monitor blood sugar regularly**
2. **Eat low glycemic index foods** - Whole grains, legumes
3. **Avoid sugary drinks and refined carbs**
4. **Include protein in every meal** - Helps stabilize blood sugar
5. **Exercise regularly** - Improves insulin sensitivity
6. **Stay hydrated** - Drink plenty of water
7. **Take medications as prescribed**

⚠️ **Always consult your doctor before making changes!**"""
                
                # Heart Health responses
                elif "heart" in q or "blood pressure" in q or "bp" in q:
                    return """❤️ **Heart Health Tips:**
                    
1. **Reduce salt intake** - Less than 5g per day
2. **Eat more fruits and vegetables**
3. **Choose whole grains** over refined
4. **Limit saturated and trans fats**
5. **Exercise 30 mins daily** - Walking, swimming, cycling
6. **Maintain healthy weight**
7. **Don't smoke** and limit alcohol
8. **Manage stress** - Meditation, deep breathing

📊 **Track your BP in Elderly Care section!**"""
                
                # Yoga/Meditation responses
                elif "yoga" in q or "meditation" in q or "stress" in q:
                    return """🧘 **Yoga & Stress Relief Tips:**
                    
1. **Start with 5-10 mins daily** - Consistency matters
2. **Try deep breathing** - Inhale 4s, hold 4s, exhale 6s
3. **Morning yoga** - Sun salutations for energy
4. **Evening meditation** - Wind down before bed
5. **Child's pose** - Great for stress relief
6. **Practice gratitude** - Write 3 things daily

🧘 **Visit our Yoga section for detailed routines!**"""
                
                # Diet/Nutrition responses
                elif "diet" in q or "nutrition" in q or "eat" in q or "food" in q:
                    return """🥗 **Healthy Eating Tips:**
                    
1. **Eat a rainbow** - Different colored fruits & vegetables
2. **Include protein** in every meal
3. **Choose healthy fats** - Nuts, avocados, olive oil
4. **Limit processed foods and sugar**
5. **Drink 8-10 glasses of water daily**
6. **Eat mindfully** - No screens during meals
7. **Plan your meals** ahead of time

🥑 **Visit our Diet section for personalized meal plans!**"""
                
                # Exercise/Fitness responses
                elif "exercise" in q or "workout" in q or "fitness" in q or "gym" in q:
                    return """🏋️ **Fitness Tips:**
                    
1. **Start slowly** - Don't overdo it initially
2. **Warm-up before** and cool-down after
3. **Mix cardio and strength training**
4. **Rest days are important** - Muscles need recovery
5. **Stay hydrated** during workouts
6. **Listen to your body** - Pain is a warning
7. **Track your progress** to stay motivated

💪 **Visit our Gym section for workout plans!**"""
                
                # Sleep responses
                elif "sleep" in q or "insomnia" in q or "tired" in q:
                    return """😴 **Sleep Improvement Tips:**
                    
1. **Stick to a schedule** - Same bedtime & wake time
2. **Create a bedtime routine** - Read, stretch, meditate
3. **No screens 1 hour before bed**
4. **Keep room dark, quiet, and cool**
5. **Avoid caffeine after 2 PM**
6. **Don't eat heavy meals before bed**
7. **Exercise regularly** - But not right before bed
8. **Try chamomile tea** before sleeping

💡 **Aim for 7-8 hours of quality sleep!**"""
                
                # General greeting
                elif "hello" in q or "hi" in q or "hey" in q:
                    return """👋 **Hello! I'm Curanova AI, your health assistant!**

I can help you with:
• 💪 Weight loss & muscle gain tips
• 🥗 Diet & nutrition advice
• 🧘 Yoga & meditation guidance
• 🏋️ Exercise & fitness recommendations
• 🩺 General health information

What would you like to know today?"""
                
                # Default response
                else:
                    return """🤔 **I'm here to help with health questions!**

You can ask me about:
• Weight loss or muscle gain
• Diet and nutrition
• Yoga and meditation
• Exercise and fitness
• Diabetes, heart health, blood pressure
• Sleep improvement
• Stress management

💡 **For personalized plans, visit our Gym, Diet, or Yoga sections!**"""
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("💬 Get Answer", use_container_width=True):
                    if user_question.strip():
                        # Add user question to chat
                        st.session_state.chat_history.append({"role": "user", "content": user_question})
                        # Get AI response
                        ai_response = get_ai_response(user_question)
                        # Add AI response to chat
                        st.session_state.chat_history.append({"role": "assistant", "content": ai_response})
                        st.rerun()
                    else:
                        st.warning("Please enter a question first!")
            
            # Clear chat button
            if st.session_state.chat_history:
                if st.button("🗑️ Clear Chat History"):
                    st.session_state.chat_history = []
                    st.rerun()
            
            st.markdown("---")
            st.info("💡 **Note:** I'm an AI health assistant. For serious medical concerns, please consult a doctor.")
        
        # ========== TAB 2: SYMPTOM CHECKER ==========
        with ai_tab2:
            st.markdown("<h2 style='text-align:center;'>🩺 Symptom Checker</h2>", unsafe_allow_html=True)
            st.markdown("<p style='text-align:center; color: #2193b0;'>Check your symptoms and get basic guidance</p>", unsafe_allow_html=True)
            
            st.warning("⚠️ **Disclaimer:** This is not a medical diagnosis. Always consult a doctor for serious concerns.")
            
            col1, col2 = st.columns(2)
            with col1:
                symptom = st.selectbox("Select your symptom:", [
                    "Headache",
                    "Fever",
                    "Cough",
                    "Cold / Runny nose",
                    "Sore throat",
                    "Stomach pain",
                    "Nausea",
                    "Joint pain",
                    "Back pain",
                    "Fatigue",
                    "Dizziness",
                    "Shortness of breath"
                ])
                
                duration = st.selectbox("How long have you had this symptom?", [
                    "Less than 24 hours",
                    "1-3 days",
                    "3-7 days",
                    "More than a week"
                ])
            
            with col2:
                severity = st.select_slider("How severe is it?", options=["Mild", "Moderate", "Severe", "Very Severe"])
                age_group = st.selectbox("Age group:", ["Adult (18-60)", "Senior (60+)", "Child (under 18)"])
            
            # Symptom advice dictionary
            symptom_advice = {
                "Headache": {
                    "mild": "💡 **Home Care:** Rest in a dark room, stay hydrated, apply cold compress. Take paracetamol if needed.",
                    "moderate": "💡 **Home Care:** Rest, hydrate, avoid screens. Take pain reliever. Consult doctor if persists >3 days.",
                    "severe": "⚠️ **Seek medical attention** if headache is sudden and severe, accompanied by confusion, vision changes, or stiff neck.",
                    "when_to_see_doctor": "• Headache with fever\n• Headache after head injury\n• Sudden severe headache\n• Headache with vision changes"
                },
                "Fever": {
                    "mild": "💡 **Home Care:** Rest, drink fluids, sponge bath with lukewarm water. Monitor temperature.",
                    "moderate": "💡 **Home Care:** Take paracetamol, rest, stay hydrated. Consult doctor if fever >101°F for 3 days.",
                    "severe": "⚠️ **Seek medical attention immediately** if fever >104°F, difficulty breathing, confusion, or stiff neck.",
                    "when_to_see_doctor": "• Fever >101°F for 3+ days\n• Infant <3 months with fever\n• Fever with rash\n• Difficulty breathing"
                },
                "Cough": {
                    "mild": "💡 **Home Care:** Drink warm honey lemon water, use humidifier, rest. Avoid irritants.",
                    "moderate": "💡 **Home Care:** Steam inhalation, stay hydrated, cough drops. Consult doctor if persists >1 week.",
                    "severe": "⚠️ **Seek medical attention** if coughing blood, difficulty breathing, chest pain, or persistent fever.",
                    "when_to_see_doctor": "• Cough >2 weeks\n• Cough with blood\n• Difficulty breathing\n• Wheezing"
                },
                "Cold / Runny nose": {
                    "mild": "💡 **Home Care:** Rest, drink warm fluids, saline nasal spray, honey for cough (if >1 year).",
                    "moderate": "💡 **Home Care:** Continue home care, use decongestants if needed. Consult doctor if symptoms worsen.",
                    "severe": "⚠️ **Seek medical attention** if fever >101°F for 3+ days, severe sinus pain, or difficulty breathing.",
                    "when_to_see_doctor": "• Symptoms >10 days\n• High fever\n• Severe sinus pain\n• Ear pain"
                },
                "Sore throat": {
                    "mild": "💡 **Home Care:** Gargle with warm salt water, drink warm honey lemon tea, rest voice.",
                    "moderate": "💡 **Home Care:** Continue gargling, throat lozenges, rest. Consult doctor if persists >3 days.",
                    "severe": "⚠️ **Seek medical attention** if difficulty swallowing, difficulty breathing, or white patches on tonsils.",
                    "when_to_see_doctor": "• Sore throat >3 days\n• Difficulty swallowing\n• Fever >101°F\n• Swollen lymph nodes"
                },
                "Stomach pain": {
                    "mild": "💡 **Home Care:** Rest, drink clear fluids, eat bland foods (bananas, rice, toast). Avoid spicy food.",
                    "moderate": "💡 **Home Care:** Continue bland diet, use heating pad. Consult doctor if pain persists.",
                    "severe": "⚠️ **Seek emergency care** if severe sudden pain, blood in stool/vomit, or unable to keep food down.",
                    "when_to_see_doctor": "• Pain >24 hours\n• Blood in stool\n• Vomiting\n• Fever with pain"
                }
            }
            
            # Get advice for selected symptom (with fallback)
            advice = symptom_advice.get(symptom, symptom_advice["Headache"])
            
            if severity == "Mild":
                advice_text = advice["mild"]
            elif severity == "Moderate":
                advice_text = advice["moderate"]
            else:
                advice_text = advice["severe"]
            
            st.markdown(f"""
            <div class='diet-card'>
                <h3>📋 Symptom Analysis</h3>
                <p><strong>Symptom:</strong> {symptom}</p>
                <p><strong>Duration:</strong> {duration}</p>
                <p><strong>Severity:</strong> {severity}</p>
                <p><strong>Age group:</strong> {age_group}</p>
                <hr>
                {advice_text}
                <hr>
                <p><strong>⚠️ When to see a doctor:</strong><br>{advice['when_to_see_doctor']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("🏥 **Remember:** For emergency situations (chest pain, difficulty breathing, severe bleeding, loss of consciousness), call emergency services immediately!")
        
        # ========== TAB 3: HEALTH CALCULATORS ==========
        with ai_tab3:
            st.markdown("<h2 style='text-align:center;'>📊 Health Calculators</h2>", unsafe_allow_html=True)
            
            calc_choice = st.radio("Select calculator:", ["BMI Calculator", "Daily Water Need", "Calorie Need", "Ideal Weight"], horizontal=True)
            
            if calc_choice == "BMI Calculator":
                st.markdown("<div class='card'>📏 BMI Calculator</div>", unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    weight_bmi = st.number_input("Weight (kg):", min_value=20, max_value=200, value=70, step=1)
                with col2:
                    height_bmi = st.number_input("Height (cm):", min_value=100, max_value=250, value=170, step=1)
                
                if st.button("Calculate BMI"):
                    bmi = weight_bmi / ((height_bmi/100) ** 2)
                    if bmi < 18.5:
                        category = "Underweight"
                        color = "#F59E0B"
                        advice = "Focus on nutrient-rich foods, add healthy fats"
                    elif bmi < 25:
                        category = "Normal weight"
                        color = "#10B981"
                        advice = "Great! Maintain healthy lifestyle"
                    elif bmi < 30:
                        category = "Overweight"
                        color = "#F59E0B"
                        advice = "Focus on portion control and exercise"
                    else:
                        category = "Obese"
                        color = "#EF4444"
                        advice = "Consult a nutritionist for guidance"
                    
                    st.markdown(f"""
                    <div class='diet-card' style='text-align: center;'>
                        <h3>📊 Your BMI: <span style='color: {color};'>{bmi:.1f}</span></h3>
                        <p><strong>Category:</strong> {category}</p>
                        <p><strong>Recommendation:</strong> {advice}</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            elif calc_choice == "Daily Water Need":
                st.markdown("<div class='card'>💧 Daily Water Intake Calculator</div>", unsafe_allow_html=True)
                weight_water = st.number_input("Your weight (kg):", min_value=30, max_value=200, value=70, step=1)
                activity_water = st.selectbox("Activity level:", ["Sedentary", "Moderately Active", "Very Active"])
                
                if st.button("Calculate Water Need"):
                    water = weight_water * 0.033
                    if activity_water == "Moderately Active":
                        water += 0.5
                    elif activity_water == "Very Active":
                        water += 1
                    st.success(f"💧 You should drink {water:.1f} liters of water per day")
                    st.info("🚰 Tip: Keep a water bottle handy and sip throughout the day!")
            
            elif calc_choice == "Calorie Need":
                st.markdown("<div class='card'>🔥 Daily Calorie Need Calculator</div>", unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    weight_cal = st.number_input("Weight (kg):", min_value=30, max_value=200, value=70, step=1)
                    height_cal = st.number_input("Height (cm):", min_value=100, max_value=250, value=170, step=1)
                with col2:
                    age_cal = st.number_input("Age (years):", min_value=15, max_value=100, value=30, step=1)
                    gender_cal = st.selectbox("Gender:", ["Male", "Female"])
                    activity_cal = st.selectbox("Activity level:", ["Sedentary", "Lightly Active", "Moderately Active", "Very Active"])
                
                if st.button("Calculate Calories"):
                    if gender_cal == "Male":
                        bmr = 88.362 + (13.397 * weight_cal) + (4.799 * height_cal) - (5.677 * age_cal)
                    else:
                        bmr = 447.593 + (9.247 * weight_cal) + (3.098 * height_cal) - (4.330 * age_cal)
                    
                    multipliers = {"Sedentary": 1.2, "Lightly Active": 1.375, "Moderately Active": 1.55, "Very Active": 1.725}
                    calories = bmr * multipliers[activity_cal]
                    
                    st.success(f"🔥 Your daily calorie need is approximately **{calories:.0f} kcal**")
                    st.info("💡 For weight loss, subtract 300-500 calories. For muscle gain, add 300-500 calories.")
            
            else:  # Ideal Weight
                st.markdown("<div class='card'>⚖️ Ideal Weight Calculator</div>", unsafe_allow_html=True)
                height_ideal = st.number_input("Height (cm):", min_value=100, max_value=250, value=170, step=1)
                gender_ideal = st.selectbox("Gender:", ["Male", "Female"])
                
                if st.button("Calculate Ideal Weight"):
                    if gender_ideal == "Male":
                        ideal_weight = 50 + 0.91 * (height_ideal - 152.4)
                    else:
                        ideal_weight = 45.5 + 0.91 * (height_ideal - 152.4)
                    
                    st.success(f"⚖️ Your ideal weight range is approximately **{ideal_weight:.0f} - {ideal_weight + 5:.0f} kg**")
                    st.info("📊 This is a reference range. Healthy weight varies by body composition.")
        
        # ========== TAB 4: HEALTH TIPS ==========
        with ai_tab4:
            st.markdown("<h2 style='text-align:center;'>📝 Daily Health Tips</h2>", unsafe_allow_html=True)
            
            import random
            tips = [
                "💧 **Drink water first thing in the morning** - Helps kickstart your metabolism",
                "🥗 **Eat a rainbow** - Different colored fruits and vegetables provide different nutrients",
                "😴 **Get 7-8 hours of sleep** - Essential for physical and mental health",
                "🚶 **Take 10,000 steps daily** - Improves heart health and burns calories",
                "🍎 **Eat an apple a day** - Rich in fiber and antioxidants",
                "🧘 **Practice deep breathing** - 5 minutes of deep breathing reduces stress",
                "📵 **No screens 1 hour before bed** - Improves sleep quality",
                "💪 **Strength train twice a week** - Maintains muscle mass and bone density",
                "🥑 **Include healthy fats** - Avocados, nuts, olive oil are good for heart health",
                "🌿 **Add turmeric to meals** - Has anti-inflammatory properties",
                "🍵 **Drink green tea** - Rich in antioxidants and boosts metabolism",
                "☀️ **Get morning sunlight** - Helps regulate circadian rhythm",
                "📝 **Keep a gratitude journal** - Improves mental well-being",
                "🧠 **Do puzzles or brain games** - Keeps your mind sharp",
                "👥 **Stay socially connected** - Reduces risk of depression"
            ]
            
            # Daily tip
            tip_of_day = random.choice(tips)
            st.markdown(f"""
            <div class='card'>
                <h3>🌟 Tip of the Day</h3>
                <p style='font-size: 18px;'>{tip_of_day}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Quick tips grid
            st.markdown("### 💡 Quick Health Tips")
            col1, col2 = st.columns(2)
            with col1:
                st.info("🥗 **Breakfast**\nDon't skip breakfast - it's the most important meal")
                st.info("💧 **Hydration**\nDrink water before meals to control portion size")
                st.info("🏃 **Movement**\nTake stairs instead of elevator")
            with col2:
                st.info("😴 **Sleep**\nKeep bedroom dark and cool for better sleep")
                st.info("🍽️ **Mindful Eating**\nEat slowly without distractions")
                st.info("🧘 **Stress**\nTake 5-minute breaks to stretch and breathe")
            
            # Weekly challenge
            st.markdown("### 🎯 Weekly Health Challenge")
            challenges = [
                "Drink 8 glasses of water every day this week",
                "Walk 30 minutes daily for 7 days",
                "Eat 5 servings of vegetables daily",
                "Get 7+ hours of sleep each night",
                "No screens 1 hour before bedtime",
                "Practice 10 minutes of meditation daily"
            ]
            weekly_challenge = random.choice(challenges)
            st.markdown(f"""
            <div class='diet-card'>
                <h3>🎯 This Week's Challenge</h3>
                <p style='font-size: 18px;'>{weekly_challenge}</p>
                <p>✅ Check off each day you complete the challenge!</p>
            </div>
            """, unsafe_allow_html=True)

    # ---------------- REST OF YOUR CODE CONTINUES ----------------
    # ---------------- LOGOUT SECTION ----------------
    elif menu == "Logout":
        set_home_css()
        st.markdown("<h2 style='text-align:center;'>🔒 Logout</h2>", unsafe_allow_html=True)

        st.markdown("<div class='card'>Are you sure you want to log out?</div>", unsafe_allow_html=True)

        if st.button("Confirm Logout"):
            # Clear session state
            for key in list(st.session_state.keys()):
                del st.session_state[key]

            st.success("✅ You have been logged out successfully.")
            st.info("Please close the tab or log in again to continue.")