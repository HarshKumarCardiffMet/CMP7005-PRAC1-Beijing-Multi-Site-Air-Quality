import streamlit as st
import os
from PIL import Image

# Set page config
st.set_page_config(
    page_title="Air Quality Project Dashboard",
    page_icon="🌍",
    layout="wide",
)

# Utility function to load and display all images from a folder
def display_images(folder_path):
    image_files = sorted([
        f for f in os.listdir(folder_path) if f.endswith(".png")
    ])
    for img_file in image_files:
        img_path = os.path.join(folder_path, img_file)
        img = Image.open(img_path)
        st.image(img, caption=img_file, use_column_width=True)
        st.markdown("---")

# Sidebar navigation
st.sidebar.title("🌐 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["📁 Dataset Information", "📊 Exploratory Data Analysis", "🌲 Random Forest Model", "⚡ XGBoost Model"]
)

# Main content display
st.title("🌫️ Air Quality Classification Project")

if page == "📁 Dataset Information":
    st.header("📁 Dataset Overview")
    st.markdown("This section shows raw dataset snapshots and initial visual representations.")
    display_images("PRAC1/Dataset")

elif page == "📊 Exploratory Data Analysis":
    st.header("📊 Exploratory Data Analysis")
    st.markdown("Visualizations for understanding data distribution, outliers, and relationships.")
    display_images("PRAC1/EDA")

elif page == "🌲 Random Forest Model":
    st.header("🌲 Random Forest Model Results")
    st.markdown("Includes evaluation metrics and graphical performance of the Random Forest Classifier.")
    display_images("PRAC1/RF Model")

elif page == "⚡ XGBoost Model":
    st.header("⚡ XGBoost Model Results")
    st.markdown("Includes evaluation metrics and graphical performance of the XGBoost Classifier.")
    display_images("PRAC1/XGB Model")
