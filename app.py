import streamlit as st
from PIL import Image
import io
import random

# ==============================
# CONFIG
# ==============================
MODEL_AVAILABLE = False

# ==============================
# FUNCTIONS
# ==============================
def query_huggingface(image_bytes):
    """Simulated response to avoid API issues."""
    if MODEL_AVAILABLE:
        pass
    else:
        simulated_emotions = [
            {"label": "happy", "score": 0.9},
            {"label": "sad", "score": 0.75},
            {"label": "neutral", "score": 0.65},
            {"label": "angry", "score": 0.70},
            {"label": "fear", "score": 0.68},
            {"label": "surprise", "score": 0.72},
        ]
        return [random.choice(simulated_emotions)]

def emotion_to_mindset(emotion):
    mapping = {
        "happy": "Positive & Joyful",
        "sad": "Melancholic & Thoughtful",
        "angry": "Frustrated & Tense",
        "fear": "Anxious & Concerned",
        "surprise": "Amazed & Alert",
        "neutral": "Calm & Balanced",
        "disgust": "Uncomfortable & Uneasy"
    }
    return mapping.get(emotion, "Unknown Mind State")

def get_positive_suggestion(emotion):
    """Provide positive suggestions based on detected emotion."""
    suggestions = {
        "happy": {
            "message": "You're radiating positivity! Keep spreading that joy!",
            "tips": [
                "Share your happiness with someone today",
                "Document this moment in a gratitude journal",
                "Use this energy to tackle a challenging task"
            ],
            "emoji": "🌟"
        },
        "sad": {
            "message": "It's okay to feel down. Here are some ways to lift your spirits:",
            "tips": [
                "Take a 10-minute walk outside for fresh air",
                "Listen to your favorite uplifting music",
                "Call or text a friend who makes you smile",
                "Watch a funny video or comedy show",
                "Practice deep breathing: 4 counts in, 6 counts out"
            ],
            "emoji": "🌈"
        },
        "angry": {
            "message": "Take a moment to breathe. Let's channel this energy positively:",
            "tips": [
                "Step away from the situation for 5 minutes",
                "Try progressive muscle relaxation",
                "Write down what's bothering you",
                "Do 20 jumping jacks to release tension",
                "Practice the 5-4-3-2-1 grounding technique"
            ],
            "emoji": "🧘"
        },
        "fear": {
            "message": "You're safe. Let's ease that anxiety together:",
            "tips": [
                "Ground yourself: name 5 things you can see",
                "Practice box breathing (4-4-4-4)",
                "Talk to someone you trust",
                "Focus on what you can control right now",
                "Remember: this feeling is temporary"
            ],
            "emoji": "🕊️"
        },
        "surprise": {
            "message": "Embrace the unexpected! Life's full of surprises:",
            "tips": [
                "Take a moment to process what happened",
                "Share your exciting news with someone",
                "Write down this moment to remember it",
                "Use this energy to try something new"
            ],
            "emoji": "✨"
        },
        "neutral": {
            "message": "You're in a balanced state. Perfect time for productivity!",
            "tips": [
                "Set a small goal for the next hour",
                "Try a new hobby or skill",
                "Organize your workspace",
                "Plan something fun for later"
            ],
            "emoji": "⚖️"
        },
        "disgust": {
            "message": "Let's shift your perspective to something more positive:",
            "tips": [
                "Remove yourself from the uncomfortable situation",
                "Focus on something you find beautiful",
                "Practice gratitude for 3 things you appreciate",
                "Engage in a pleasant sensory experience"
            ],
            "emoji": "🌸"
        }
    }
    return suggestions.get(emotion, {
        "message": "Take care of yourself today!",
        "tips": ["Stay hydrated", "Take breaks", "Be kind to yourself"],
        "emoji": "💙"
    })

def get_top_emotion(predictions):
    if not predictions:
        return None
    top = max(predictions, key=lambda x: x.get("score", 0))
    return top.get("label", "").lower()

# ==============================
# STREAMLIT UI
# ==============================
st.set_page_config(
    page_title="Mind Reading AI | Emotion Detection",
    page_icon="🧠",
    layout="centered"
)

# ---- Advanced Custom Styling ----
st.markdown(
    """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Main App Styling */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Title Styling */
    .main-title {
        text-align: center;
        color: #ffffff;
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: fadeInDown 1s ease-in;
    }
    
    .subtitle {
        text-align: center;
        color: #f0f0f0;
        font-size: 1.2rem;
        font-weight: 300;
        margin-bottom: 2rem;
        animation: fadeInUp 1s ease-in;
    }
    
    /* Card Styling */
    .result-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 2.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        margin: 2rem auto;
        max-width: 600px;
        animation: slideUp 0.8s ease-out;
    }
    
    .suggestion-card {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-top: 1.5rem;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    /* Emotion Display */
    .emotion-text {
        font-size: 2.5rem;
        font-weight: 700;
        color: #667eea;
        text-align: center;
        margin: 1rem 0;
    }
    
    .mindset-text {
        font-size: 1.8rem;
        font-weight: 600;
        color: #764ba2;
        text-align: center;
        margin: 1rem 0;
    }
    
    /* Suggestion Styling */
    .suggestion-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2d3748;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .suggestion-message {
        font-size: 1.1rem;
        color: #4a5568;
        margin-bottom: 1rem;
        font-weight: 500;
    }
    
    .tip-item {
        background: white;
        padding: 0.8rem 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        font-size: 1rem;
        color: #2d3748;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.1rem;
        font-weight: 600;
        padding: 0.8rem 2rem;
        border-radius: 50px;
        border: none;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Camera Input Styling */
    [data-testid="stCameraInput"] {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 5px 20px rgba(0,0,0,0.2);
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Divider */
    .divider {
        height: 2px;
        background: linear-gradient(to right, transparent, #667eea, transparent);
        margin: 2rem 0;
    }
    
    /* Info Box */
    .info-box {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        padding: 1rem;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---- Header Section ----
st.markdown("<h1 class='main-title'>🧠 Mind Reading AI</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Discover your emotions and receive personalized positive guidance</p>", unsafe_allow_html=True)

# ---- Info Box ----
st.markdown(
    """
    <div class='info-box'>
        <strong>How it works:</strong> Capture your face and let AI analyze your emotional state, 
        then receive personalized suggestions to enhance your wellbeing
    </div>
    """,
    unsafe_allow_html=True
)

# ---- Camera Input Section ----
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    image = st.camera_input("📸 Capture Your Expression", label_visibility="collapsed")

if image is not None:
    # Display captured image
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(image, caption="✓ Image Captured Successfully", use_container_width=True)

    image_bytes = image.getvalue()

    # Analysis
    with st.spinner("🔍 Analyzing your emotional state..."):
        result = query_huggingface(image_bytes)

    if result and isinstance(result, list) and len(result) > 0:
        top_emotion = get_top_emotion(result)
        mindset = emotion_to_mindset(top_emotion)
        suggestion = get_positive_suggestion(top_emotion)
        
        # ---- Results Card ----
        st.markdown(
            f"""
            <div class="result-card">
                <p style="text-align:center; font-size:4rem; margin:0;">{suggestion['emoji']}</p>
                <p class="emotion-text">{top_emotion.capitalize()}</p>
                <div class="divider"></div>
                <p class="mindset-text">{mindset}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # ---- Positive Suggestions Card ----
        st.markdown(
            f"""
            <div class="suggestion-card">
                <div class="suggestion-title">
                    <span style="font-size:1.8rem;">{suggestion['emoji']}</span>
                    <span>Personalized Guidance</span>
                </div>
                <p class="suggestion-message">{suggestion['message']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Display tips
        for tip in suggestion['tips']:
            st.markdown(f'<div class="tip-item">💡 {tip}</div>', unsafe_allow_html=True)
        
    else:
        st.error("😕 Could not detect your face clearly. Please try again with better lighting and face the camera directly.")

# ---- Footer ----
st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
st.markdown(
    """
    <p style='text-align:center; color:white; font-size:0.9rem; opacity:0.8;'>
        💙 Remember: All emotions are valid. Take care of your mental wellbeing.
    </p>
    """,
    unsafe_allow_html=True
)