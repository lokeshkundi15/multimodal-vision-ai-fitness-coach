# ==============================================================================
# INSTALLATION NOTE: 
# Run this in your terminal before executing the code:
# pip install -U streamlit openai python-dotenv Pillow
# ==============================================================================

import os
import base64
import streamlit as st
from PIL import Image
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuring OpenAI client with OpenRouter base URL and key just like your previous project
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def encode_image(uploaded_file):
    """Encodes the uploaded file into a base64 string"""
    return base64.b64encode(uploaded_file.getvalue()).decode('utf-8')

def get_ai_suggestions(image_base64, user_goal):
    """Sends prompt and base64 image to OpenRouter using OpenAI client structure"""
    
    prompt = f'''
    You are an AI fitness coach, your job is to suggest personalized fitness and diet plans based on user inputs.
    You have to analyze the image provided by the user and give suggestions on how to reduce weight, gain muscle or maintain the current weight based on the user's goal.
    
    User's Selected Goal: {user_goal}
    '''
    
    # Using the exact same openrouter/auto model from your previous file
    response = client.chat.completions.create(
        model="openrouter/auto",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
    )
    return response.choices[0].message.content

# --- Streamlit UI Setup ---
st.set_page_config(
    page_title="AI Fitness Coach",
    page_icon="🏋️‍♂️"
)

st.title("AI Fitness Coach")

# File uploader widget for user image
uploaded_file = st.file_uploader("Upload your image", type=['png', 'jpg', 'jpeg'])

# Dropdown menu for fitness goals
goal = st.selectbox("What's your fitness goal?", 
                    ['Select your goal', 'Weight Loss', 'Muscle Gain', 'Maintain Weight'])

# Action trigger when file is uploaded and a valid goal is selected
if uploaded_file and goal != 'Select your goal':
    if st.button("Get Personalized Suggestions"):
        with st.spinner("Analyzing your image..."):
            
            # Displaying the image in the UI using columns
            col1, col2, col3 = st.columns([1,2,1])
            with col2:
                st.image(uploaded_file, 
                         caption="Uploaded Image", 
                         width=400)  
            
            # Convert image to base64 format
            image_base64 = encode_image(uploaded_file)
            
            # Fetch response from OpenRouter client
            try:
                suggestions = get_ai_suggestions(image_base64, goal)
                
                st.subheader("Your Personalized Plan:")
                st.write(suggestions)
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")