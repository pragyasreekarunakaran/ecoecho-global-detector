import cv2
import numpy as np
import av
from .utils import CO2_IMPACT

class ARProcessor:
    def __init__(self):
        self.frame_count = 0
        # Simulated object states for demo flow
        self.objects = [
            {"name": "High Carbon Food", "aura": (0, 0, 255), "co2": "2.5kg (High)"},    # Red/BGR
            {"name": "Eco-Friendly Meal", "aura": (0, 255, 0), "co2": "0.5kg (Low)"},    # Green
            {"name": "Plastic Bottle", "aura": (0, 0, 255), "co2": "0.5kg (Bad)"},       # Red
            {"name": "Reusable Bag", "aura": (255, 0, 0), "co2": "Neutral"},             # Blue
        ]
        self.current_obj_idx = 0

    def process(self, frame):
        img = frame.to_ndarray(format="bgr24")
        h, w = img.shape[:2]
        self.frame_count += 1
        
        # --- SIMPLE AR LOGIC FOR PROTOTYPE ---
        # In a real app, we would use:
        # results = object_detector.detect(img)
        
        # For Hackathon Demo: Cycle objects every 100 frames (~3-4s)
        # or stick to one based on external selection.
        if self.frame_count % 100 == 0:
            self.current_obj_idx = (self.current_obj_idx + 1) % len(self.objects)
            
        obj = self.objects[self.current_obj_idx]
        
        # Draw Aura (Pulsing Circle)
        center = (w // 2, h // 2)
        radius = 100 + int(10 * np.sin(self.frame_count * 0.1)) # Breathing effect
        
        # Draw Glow
        overlay = img.copy()
        cv2.circle(overlay, center, radius, obj["aura"], -1)
        alpha = 0.4
        img = cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0)
        
        # Draw Border
        cv2.circle(img, center, radius, obj["aura"], 3)
        
        # Draw Text/Tag
        label = f"{obj['name']} | CO2: {obj['co2']}"
        cv2.rectangle(img, (center[0]-100, center[1]+110), (center[0]+100, center[1]+150), (0,0,0), -1)
        cv2.putText(img, label, (center[0]-90, center[1]+135), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        return av.VideoFrame.from_ndarray(img, format="bgr24")

vision_processor = ARProcessor()
