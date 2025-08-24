import streamlit as st
import os
from dotenv import load_dotenv
from serpapi import GoogleSearch
import time

# Load environment variables
load_dotenv()

# Configuration
SERP_API_KEY = os.getenv("SERP_API_KEY")
APP_TITLE = os.getenv("APP_TITLE", "Google Search Engine")
APP_DESCRIPTION = os.getenv("APP_DESCRIPTION", "Search the web with Google using SerpAPI")

# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for white background and black text - Complete overrides
st.markdown("""
<style>
    /* Force white background for entire app */
    .stApp {
        background-color: white !important;
        color: black !important;
    }
    
    /* Main content area */
    .main .block-container {
        background-color: white !important;
        color: black !important;
        padding-top: 2rem !important;
    }
    
    /* Sidebar styling - Force white background */
    .css-1d391kg, .css-1cypcdb, .css-17eq0hr, section[data-testid="stSidebar"] {
        background-color: white !important;
        border-right: 2px solid black !important;
    }
    
    .css-1d391kg .css-1v0mbdj, .css-1cypcdb .css-1v0mbdj {
        color: black !important;
        background-color: white !important;
    }
    
    /* All sidebar elements */
    .css-1d391kg *, .css-1cypcdb *, .css-17eq0hr *, section[data-testid="stSidebar"] * {
        background-color: white !important;
        color: black !important;
    }
    
    /* All text elements */
    .stMarkdown, .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6, .stMarkdown div {
        color: black !important;
        background-color: white !important;
    }
    
    /* Code blocks and pre elements */
    pre, code, .stCode {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* All list elements */
    ul, ol, li {
        background-color: white !important;
        color: black !important;
    }
    
    /* Search results styling */
    .search-result {
        background-color: white !important;
        border: 2px solid black !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: black !important;
    }
    
    .search-result * {
        background-color: white !important;
        color: black !important;
    }
    
    /* Title styling */
    .search-title {
        color: #1a0dab !important;
        font-size: 18px;
        font-weight: bold;
        text-decoration: none;
        margin-bottom: 5px;
        background-color: white !important;
    }
    
    /* URL styling */
    .search-url {
        color: #006621 !important;
        font-size: 14px;
        margin-bottom: 5px;
        background-color: white !important;
    }
    
    /* Snippet styling */
    .search-snippet {
        color: black !important;
        font-size: 14px;
        line-height: 1.4;
        background-color: white !important;
    }
    
    /* Input field styling */
    .stTextInput > div > div > input {
        background-color: white !important;
        color: black !important;
        border: 2px solid black !important;
        border-radius: 5px;
    }
    
    .stTextInput label {
        color: black !important;
        font-weight: bold !important;
        background-color: white !important;
    }
    
    .stTextInput > div {
        background-color: white !important;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: white !important;
        color: black !important;
        border: 2px solid black !important;
        border-radius: 5px;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background-color: #f0f0f0 !important;
        border-color: #333 !important;
        color: black !important;
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        background-color: white !important;
        color: black !important;
        border: 2px solid black !important;
    }
    
    .stSelectbox label {
        color: black !important;
        font-weight: bold !important;
        background-color: white !important;
    }
    
    .stSelectbox > div {
        background-color: white !important;
    }
    
    /* Dropdown options */
    .stSelectbox div[data-baseweb="select"] {
        background-color: white !important;
        color: black !important;
    }
    
    /* Slider styling */
    .stSlider > div > div > div {
        color: black !important;
        background-color: white !important;
    }
    
    .stSlider label {
        color: black !important;
        font-weight: bold !important;
        background-color: white !important;
    }
    
    .stSlider > div {
        background-color: white !important;
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        color: black !important;
        border-bottom: 3px solid black;
        padding-bottom: 20px;
        margin-bottom: 30px;
        background-color: white !important;
    }
    
    /* Navigation styling */
    .nav-item {
        background-color: white !important;
        border: 1px solid black !important;
        border-radius: 5px;
        padding: 10px;
        margin: 5px 0;
        text-align: center;
        color: black !important;
    }
    
    .nav-item * {
        background-color: white !important;
        color: black !important;
    }
    
    /* Success/Error messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        background-color: white !important;
        color: black !important;
        border: 2px solid black !important;
    }
    
    .stSuccess *, .stError *, .stWarning *, .stInfo * {
        background-color: white !important;
        color: black !important;
    }
    
    /* Spinner */
    .stSpinner > div {
        color: black !important;
        background-color: white !important;
    }
    
    /* Footer and other elements */
    .css-1v0mbdj {
        color: black !important;
        background-color: white !important;
    }
    
    /* Column styling */
    .css-1r6slb0, .css-12oz5g7, .css-1kyxreq {
        background-color: white !important;
        color: black !important;
    }
    
    /* All containers and blocks */
    .block-container, .css-1y4p8pa, .css-12w0qpk {
        background-color: white !important;
        color: black !important;
    }
    
    /* Force all divs to have white background and black text */
    div {
        background-color: white !important;
        color: black !important;
    }
    
    /* Override any remaining dark theme elements */
    * {
        background-color: white !important;
        color: black !important;
    }
    
    /* Specific overrides for main content */
    .main .block-container * {
        background-color: white !important;
        color: black !important;
    }
    
    /* Override Streamlit's default dark elements */
    .css-1544g2n, .css-1d391kg, .css-1cypcdb {
        background-color: white !important;
        color: black !important;
    }
    
    /* Ensure all nested elements are white */
    .stApp * {
        background-color: white !important;
        color: black !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown('<div class="nav-item"><h2>🔍 Navigation</h2></div>', unsafe_allow_html=True)
    
    # Navigation options
    page = st.selectbox(
        "Choose a page:",
        ["🏠 Home", "🔍 Search", "⚙️ Settings", "ℹ️ About"]
    )
    
    st.markdown('<div class="nav-item"><h3>🛠️ Search Options</h3></div>', unsafe_allow_html=True)
    
    # Search filters
    num_results = st.slider("Number of results", 5, 20, 10)
    safe_search = st.selectbox("Safe Search", ["off", "moderate", "strict"])
    country = st.selectbox("Country", ["us", "in", "uk", "ca", "au"])

# Main content area
if page == "🏠 Home":
    st.markdown('<div class="main-header"><h1>🔍 Welcome to Google Search Engine</h1><p>Your gateway to web search</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div class="search-result">
            <h3>🚀 Features</h3>
            <ul>
                <li>Fast Google search results</li>
                <li>Clean, user-friendly interface</li>
                <li>Customizable search options</li>
                <li>Secure API key management</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "🔍 Search":
    st.markdown('<div class="main-header"><h1>🔍 Google Search</h1></div>', unsafe_allow_html=True)
    
    # Search input
    col1, col2 = st.columns([4, 1])
    with col1:
        query = st.text_input("Enter your search query:", placeholder="Search anything...")
    with col2:
        search_button = st.button("🔍 Search", type="primary")
    
    # Search functionality
    if (query and search_button) or query:
        if not SERP_API_KEY:
            st.error("❌ SerpAPI key not found! Please check your .env file.")
        else:
            with st.spinner("🔄 Searching..."):
                try:
                    # SerpAPI parameters
                    params = {
                        "engine": "google",
                        "q": query,
                        "api_key": SERP_API_KEY,
                        "num": num_results,
                        "safe": safe_search,
                        "gl": country
                    }
                    
                    search = GoogleSearch(params)
                    results = search.get_dict()
                    
                    if "organic_results" in results:
                        st.success(f"✅ Found {len(results['organic_results'])} results for: **{query}**")
                        
                        # Display results
                        for i, result in enumerate(results["organic_results"], 1):
                            title = result.get("title", "No title")
                            link = result.get("link", "#")
                            snippet = result.get("snippet", "No description available")
                            
                            st.markdown(f"""
                            <div class="search-result">
                                <div class="search-title">
                                    <a href="{link}" target="_blank" style="text-decoration: none; color: #1a0dab;">
                                        {i}. {title}
                                    </a>
                                </div>
                                <div class="search-url">{link}</div>
                                <div class="search-snippet">{snippet}</div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    else:
                        st.warning("⚠️ No results found. Try a different search query.")
                        
                except Exception as e:
                    st.error(f"❌ Error occurred: {str(e)}")

elif page == "⚙️ Settings":
    st.markdown('<div class="main-header"><h1>⚙️ Settings</h1></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="search-result">
            <h3>🔑 API Configuration</h3>
            <p>Your SerpAPI key is loaded from the .env file</p>
        </div>
        """, unsafe_allow_html=True)
        
        if SERP_API_KEY:
            st.success("✅ API Key loaded successfully")
            st.info(f"Key preview: {SERP_API_KEY[:10]}...")
        else:
            st.error("❌ API Key not found")
    
    with col2:
        st.markdown("""
        <div class="search-result">
            <h3>🎨 Theme</h3>
            <p>Current theme: Clean White</p>
            <ul>
                <li>White background</li>
                <li>Black text and borders</li>
                <li>User-friendly design</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "ℹ️ About":
    st.markdown('<div class="main-header"><h1>ℹ️ About</h1></div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="search-result">
        <h3>🔍 Google Search Engine</h3>
        <p>A modern, user-friendly web search interface built with Streamlit and powered by SerpAPI.</p>
        
        <h4>🛠️ Technologies Used:</h4>
        <ul>
            <li>Python & Streamlit</li>
            <li>SerpAPI for Google search</li>
            <li>Environment variables for security</li>
            <li>Custom CSS for styling</li>
        </ul>
        
        <h4>✨ Features:</h4>
        <ul>
            <li>Real-time Google search results</li>
            <li>Clean white background with black text</li>
            <li>Responsive navigation</li>
            <li>Customizable search parameters</li>
            <li>Secure API key management</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: black; padding: 20px; border-top: 2px solid black;">'
    '🔍 Google Search Engine | Built with ❤️ using Streamlit'
    '</div>', 
    unsafe_allow_html=True
)
