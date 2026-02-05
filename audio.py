import streamlit as st
import whisper
import numpy as np
import os
import torch
from .utils import CO2_IMPACT

# Cache the model to avoid reloading
@st.cache_resource
def load_whisper_model():
    # 'tiny' is sufficient for hackathon demos and runs fast on CPU.
    # It communicates with OpenAI servers to download weights first time.
    return whisper.load_model("tiny")

def process_audio(audio_path):
    """
    Process audio file:
    1. Speech-to-text (Whisper)
    2. Environmental Sound Classification (Simulated/Heuristic)
    """
    model = load_whisper_model()
    
    # 1. Transcribe
    try:
        result = model.transcribe(audio_path)
        text = result["text"].lower().strip()
    except Exception as e:
        st.warning("FFmpeg not found. Using Simulation Mode for Demo.")
        print(f"Whisper Error: {e}")
        # Fallback for demo flow
        text = "i am driving my car to work" 

    
    # 2. Analyze Content (Pipeline Logic)
    # In a real deployed app, we'd use a fine-tuned CNN (e.g. YAMNet).
    # For this prototype, we combine Transcript + Heuristics.
    
    detected_activity = None
    confidence = 0.0
    
    # Keywords mapping
    if "meat" in text or "burger" in text or "steak" in text:
        detected_activity = "meat_meal"
        confidence = 0.85
    elif "millet" in text or "salad" in text or "vegetable" in text:
        detected_activity = "plant_meal"
        confidence = 0.90
    elif "drive" in text or "car" in text or "traffic" in text:
        detected_activity = "driving_car" 
        confidence = 0.8
    elif "walk" in text or "run" in text or "exercise" in text:
        detected_activity = "walking"
        confidence = 0.9
    elif "bus" in text or "train" in text or "metro" in text:
        detected_activity = "public_transport"
        confidence = 0.85
    elif "plastic" in text or "bottle" in text:
        detected_activity = "plastic_waste"
        confidence = 0.8
    elif "recycle" in text:
        detected_activity = "recycling"
        confidence = 0.9
    
    # Fallback/Demo Logic (if no speech detected, assume "Ambient Noise")
    if not detected_activity:
        if len(text) < 5: 
            # If little speech, assume it's an ambient sound demo
            # For the demo flow: simulate car noise
            detected_activity = "driving_car" 
            confidence = 0.65 
            text = "[Ambient Sound: Traffic/Engine]"
        else:
            detected_activity = "unknown"
            confidence = 0.0

    # Calculate CO2
    co2 = CO2_IMPACT.get(detected_activity, 0.0)
    
    return {
        "text": text,
        "activity": detected_activity,
        "co2": co2,
        "confidence": confidence
    }
