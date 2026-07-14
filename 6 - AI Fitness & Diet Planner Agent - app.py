import streamlit as st
from openai import OpenAI
import base64
from dotenv import load_dotenv
load_dotenv()

# Initialize OpenAI client
client = OpenAI()

def encode_image(uploaded_file):
    return base64.b64encode(uploaded_file.getvalue()).decode('utf-8')

def get_ai_suggestions(image_base64):
    prompt = '''
    You are an AI fitness coach, your job is to suggest personalized fitness and diet plans based on user inputs.
    You have to analyze the image provided by the user and analyze the image and give suggestions on how to reduce weight, gain muscle or maintain the current weight based on the user's goal.
    '''
    
    response = client.chat.completions.create(
        model="gpt-5",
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

st.title("AI Fitness Coach")

uploaded_file = st.file_uploader("Upload your image", type=['png', 'jpg', 'jpeg'])

goal = st.selectbox("What's your fitness goal?", 
                    ['Select your goal', 'Weight Loss', 'Muscle Gain', 'Maintain Weight'])

if uploaded_file and goal != 'Select your goal':
    if st.button("Get Personalized Suggestions"):
        with st.spinner("Analyzing your image..."):
            col1, col2, col3 = st.columns([1,2,1])
            with col2:
                st.image(uploaded_file, 
                        caption="Uploaded Image", 
                        width=400)  
            
            image_base64 = encode_image(uploaded_file)
            
            suggestions = get_ai_suggestions(image_base64)
            
            st.subheader("Your Personalized Plan:")
            st.write(suggestions)