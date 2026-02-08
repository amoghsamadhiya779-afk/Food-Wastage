import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu
import os
import sys

# --- Setup Path to import src modules ---
# Ensure we can import from src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import Analytics Logic (Mocking connection if DB not ready)
try:
    from src.analytics import FoodAnalytics
    analytics = FoodAnalytics()
    db_connected = True
except Exception as e:
    db_connected = False
    st.error(f"Database Connection Error: {e}")

# --- Page Configuration ---
st.set_page_config(
    page_title="Food Connect | Waste Management",
    page_icon="🍲",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for Professional Dark/Turquoise Theme ---
st.markdown("""
    <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
        
        /* Global Styles */
        .stApp {
            background-color: #0E1117;
            color: #E0E0E0;
            font-family: 'Inter', sans-serif;
        }
        
        /* Navbar Styling */
        .nav-container {
            background-color: #161B22;
            padding: 1rem 2rem;
            border-bottom: 1px solid #00E5FF;
            margin-bottom: 2rem;
            border-radius: 0 0 15px 15px;
            box-shadow: 0 4px 20px rgba(0, 229, 255, 0.1);
        }
        
        /* Metric Cards (Glassmorphism) */
        .metric-card {
            background: rgba(22, 27, 34, 0.7);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(0, 229, 255, 0.2);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0, 229, 255, 0.15);
            border-color: #00E5FF;
        }
        
        .metric-value {
            font-size: 2.5rem;
            font-weight: 700;
            color: #00E5FF;
            margin-bottom: 5px;
        }
        
        .metric-label {
            font-size: 1rem;
            color: #A0AAB5;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        /* Buttons */
        .stButton > button {
            background: transparent;
            border: 1px solid #00E5FF;
            color: #00E5FF;
            border-radius: 8px;
            padding: 0.5rem 1.5rem;
            transition: all 0.3s ease;
            font-weight: 600;
        }
        
        .stButton > button:hover {
            background: #00E5FF;
            color: #0E1117;
            box-shadow: 0 0 15px rgba(0, 229, 255, 0.4);
        }
        
        /* Input Fields */
        .stTextInput > div > div > input, .stSelectbox > div > div > div {
            background-color: #161B22;
            color: white;
            border: 1px solid #30363D;
            border-radius: 8px;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #00E5FF;
            box-shadow: 0 0 0 1px #00E5FF;
        }
        
        /* Headers */
        h1, h2, h3 {
            color: white;
            font-weight: 700;
        }
        
        h1 span, h2 span {
            color: #00E5FF;
        }
        
        /* Dataframes */
        .dataframe {
            background-color: #161B22;
            color: white;
        }
        
        /* Divider */
        hr {
            border-color: #30363D;
        }
        
        /* Plotly Fix */
        .js-plotly-plot .plotly .main-svg {
            background: transparent !important;
        }
    </style>
""", unsafe_allow_html=True)

# --- Navigation Bar (Horizontal) ---
selected = option_menu(
    menu_title=None,
    options=["Home", "Provider Portal", "Receiver Portal", "Analytics"],
    icons=["house", "box-seam", "people", "graph-up-arrow"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#161B22", "border-radius": "10px"},
        "icon": {"color": "#00E5FF", "font-size": "18px"}, 
        "nav-link": {"font-size": "16px", "text-align": "center", "margin": "0px", "--hover-color": "#21262D", "color": "#E0E0E0"},
        "nav-link-selected": {"background-color": "#00E5FF", "color": "#0E1117", "font-weight": "bold"},
    }
)

# --- Helper Function for Cards ---
def display_metric_card(col, title, value, icon):
    col.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 2rem; margin-bottom: 10px;">{icon}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-label">{title}</div>
    </div>
    """, unsafe_allow_html=True)

# --- PAGE: HOME ---
if selected == "Home":
    st.markdown("<h1 style='text-align: center; margin-bottom: 30px;'>Food Connect <span>System</span></h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #A0AAB5; font-size: 1.2rem; max-width: 700px; margin: 0 auto 50px auto;'>Bridging the gap between surplus food and those in need. Join our mission to reduce waste and fight hunger through smart distribution.</p>", unsafe_allow_html=True)
    
    # KPIs Row
    if db_connected:
        kpis = analytics.get_kpis()
        c1, c2, c3, c4 = st.columns(4)
        display_metric_card(c1, "Active Providers", kpis.get('total_providers', 0), "🏪")
        display_metric_card(c2, "Receivers", kpis.get('total_receivers', 0), "🤝")
        display_metric_card(c3, "Meals Listed", kpis.get('active_listings', 0), "🍲")
        display_metric_card(c4, "Saved Meals", kpis.get('meals_saved', 0), "💚")
    
    st.markdown("---")
    
    # Hero Section / Call to Action
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("### 🏪 For Providers")
        st.info("Restaurants, Grocery Stores, and Event Planners can list surplus food instantly.")
        if st.button("List Food Now"):
            st.toast("Please navigate to the Provider Portal tab!")
            
    with col2:
        st.markdown("### 🤝 For Receivers")
        st.info("NGOs, Shelters, and Community Centers can browse and claim food in real-time.")
        if st.button("Find Food Nearby"):
            st.toast("Please navigate to the Receiver Portal tab!")

# --- PAGE: PROVIDER PORTAL ---
elif selected == "Provider Portal":
    st.title("📦 Provider <span>Portal</span>")
    st.markdown("Manage your food listings and inventory.")
    
    tab1, tab2 = st.tabs(["➕ Add New Listing", "📋 My Active Listings"])
    
    with tab1:
        st.markdown("#### List Surplus Food")
        with st.form("listing_form"):
            c1, c2 = st.columns(2)
            food_name = c1.text_input("Food Item Name")
            quantity = c2.number_input("Quantity (Servings)", min_value=1, value=10)
            
            c3, c4 = st.columns(2)
            food_type = c3.selectbox("Dietary Type", ["Vegetarian", "Non-Vegetarian", "Vegan"])
            meal_type = c4.selectbox("Meal Category", ["Breakfast", "Lunch", "Dinner", "Snacks"])
            
            expiry = st.date_input("Expiry Date")
            
            submitted = st.form_submit_button("Publish Listing")
            if submitted:
                st.success(f"✅ Successfully listed {quantity} servings of {food_name}!")
                # In real app: Call db.insert_listing(...)
    
    with tab2:
        st.markdown("#### Manage Inventory")
        if db_connected:
            # Mock data for UI demo
            listings = analytics.get_food_distribution_by_type() # Just fetching some data for display
            st.dataframe(listings, use_container_width=True)
            
            c1, c2 = st.columns(2)
            if c1.button("🗑️ Delete Selected"):
                st.warning("Feature coming soon.")
            if c2.button("✏️ Edit Listing"):
                st.info("Select a row to edit.")

# --- PAGE: RECEIVER PORTAL ---
elif selected == "Receiver Portal":
    st.title("🤝 Receiver <span>Portal</span>")
    st.markdown("Find available food in your area.")
    
    # Filter Section
    with st.container():
        st.markdown("#### 🔍 Search Filters")
        c1, c2, c3 = st.columns(3)
        city_filter = c1.selectbox("Filter by City", ["All Cities", "New York", "Chicago", "San Francisco"])
        type_filter = c2.multiselect("Food Preference", ["Veg", "Non-Veg", "Vegan"], default=["Veg", "Non-Veg"])
        sort_by = c3.selectbox("Sort By", ["Expiry Date (Soonest)", "Quantity (Highest)"])
    
    st.markdown("---")
    st.markdown("#### 🍲 Available Donations")
    
    # Mock Cards for Listings
    cols = st.columns(3)
    for i in range(3): # Creating 3 dummy cards
        with cols[i]:
            st.markdown(f"""
            <div class="metric-card" style="text-align: left;">
                <h3 style="color: #00E5FF; margin:0;">Fresh Pasta</h3>
                <p style="color: #A0AAB5; font-size: 0.9rem;">Italian Bistro • {10 + i*5} servings</p>
                <div style="background: rgba(0,229,255,0.1); padding: 5px 10px; border-radius: 5px; display: inline-block; margin: 10px 0;">
                    <small>🥗 Vegetarian</small>
                </div>
                <p>Expires: Today, 8 PM</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Claim Item {i+1}", key=f"btn_{i}"):
                st.success("Claim request sent! Waiting for provider approval.")

# --- PAGE: ANALYTICS ---
elif selected == "Analytics":
    st.title("📈 Impact <span>Analytics</span>")
    st.markdown("Real-time insights on food waste reduction.")
    
    if db_connected:
        # 1. Top Donors Chart
        c1, c2 = st.columns([2, 1])
        
        with c1:
            st.subheader("Top Contributing Providers")
            df_donors = analytics.get_top_donors()
            fig_donors = px.bar(
                df_donors, 
                x='Name', 
                y='Successful_Donations',
                color='Successful_Donations',
                color_continuous_scale=['#161B22', '#00E5FF'],
                template="plotly_dark"
            )
            fig_donors.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#E0E0E0")
            st.plotly_chart(fig_donors, use_container_width=True)
            
        with c2:
            st.markdown("""
            <div class="metric-card">
                <h4>🏆 Insight</h4>
                <p>Restaurants contribute 60% of all successful donations, with lunch hours seeing the highest activity.</p>
            </div>
            <br>
            """, unsafe_allow_html=True)
            
            # Claim Status Donut
            st.subheader("Claim Success Rate")
            df_claims = analytics.get_claim_status_distribution()
            fig_claims = px.pie(
                df_claims, 
                names='Status', 
                values='Count', 
                hole=0.6,
                color_discrete_sequence=['#00E5FF', '#238636', '#DA3633'],
                template="plotly_dark"
            )
            fig_claims.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#E0E0E0", showlegend=False)
            st.plotly_chart(fig_claims, use_container_width=True)

        # 2. Map or Location Chart (Mock Map if no lat/long, or Bar chart)
        st.subheader("Regional Activity Hotspots")
        df_loc = analytics.get_providers_by_city()
        fig_loc = px.scatter(
            df_loc, 
            x='City', 
            y='Count', 
            size='Count', 
            color='Count',
            color_continuous_scale=['#161B22', '#00E5FF'],
            template="plotly_dark",
            title="Provider Density by City"
        )
        fig_loc.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#E0E0E0")
        st.plotly_chart(fig_loc, use_container_width=True)
    
    else:
        st.warning("Connect to database to view live analytics.")