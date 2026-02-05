import streamlit as st
import random
import datetime

class GamificationEngine:
    def __init__(self):
        if 'user_score' not in st.session_state:
            st.session_state['user_score'] = 1250 # Starting points
        if 'history' not in st.session_state:
            st.session_state['history'] = []
        if 'streak' not in st.session_state:
            st.session_state['streak'] = 3
        
        self.quests = [
            {"id": 1, "task": "Walk 1km", "reward": 50, "icon": "🚶"},
            {"id": 2, "task": "Eat a Plant-Based Meal", "reward": 100, "icon": "🥗"},
            {"id": 3, "task": "Use Public Transport", "reward": 30, "icon": "🚌"},
            {"id": 4, "task": "Recycle Plastic", "reward": 20, "icon": "♻️"}
        ]

    def add_points(self, points, activity):
        st.session_state['user_score'] += points
        st.session_state['history'].append({
            "time": datetime.datetime.now().strftime("%H:%M"),
            "activity": activity,
            "points": points
        })
        # Check streak
        self.check_level_up()

    def check_level_up(self):
        # Simple placeholder for level up logic
        pass

    def get_score(self):
        return st.session_state['user_score']

    def get_rank(self):
        # Fake leaderboard logic
        score = self.get_score()
        if score > 2000: return "Forest Guardian 🌳"
        if score > 1500: return "Sapling 🌿"
        return "Seedling 🌱"

    def render_leaderboard(self):
        data = [
            {"Name": "Alex J.", "Score": 2450, "Rank": "Forest Guardian"},
            {"Name": "Maria S.", "Score": 2100, "Rank": "Sapling"},
            {"Name": "You", "Score": self.get_score(), "Rank": self.get_rank()},
            {"Name": "John D.", "Score": 900, "Rank": "Seedling"},
        ]
        return sorted(data, key=lambda x: x["Score"], reverse=True)

    def get_daily_quests(self):
        return self.quests
