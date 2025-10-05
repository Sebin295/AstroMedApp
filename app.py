import streamlit as st
import numpy as np
import time

st.set_page_config(page_title="AstroMed: Astronaut Safety Dashboard", page_icon="🚀")
st.title("🚀 AstroMed: Astronaut Safety Monitoring System")

# --- Function to simulate astronaut vitals ---
def simulate_vitals():
    hr = np.random.randint(55, 110)      # Heart Rate
    spo2 = np.random.randint(88, 100)    # Oxygen Saturation
    stress = np.random.randint(0, 10)    # Stress Level
    return {"HR": hr, "SpO2": spo2, "Stress": stress}

# --- Function to detect emergency ---
def detect_emergency(vitals):
    if vitals["HR"] < 60 or vitals["HR"] > 100:
        return True
    if vitals["SpO2"] < 92:
        return True
    if vitals["Stress"] > 8:
        return True
    return False

# --- Initialize dashboard elements ---
status_text = st.empty()
chart = st.line_chart({"HR": [], "SpO2": [], "Stress": []})

st.markdown("**Simulated CPR Robot Output:**")
robot_progress = st.progress(0)
robot_status = st.empty()

# --- Main Loop ---
for _ in range(200):  # runs ~200 iterations, adjust as needed
    vitals = simulate_vitals()
    
    # Update chart
    chart.add_rows([vitals])
    
    # Update status text
    status_text.text(f"💓 Heart Rate: {vitals['HR']} | 🫁 O2: {vitals['SpO2']} | 😰 Stress: {vitals['Stress']}")
    
    # Check for emergency
    if detect_emergency(vitals):
        st.error("🚨 Emergency Detected! Triggering CPR Robot Simulation 🚨")
        robot_status.markdown("🤖 CPR Robot performing chest compressions in microgravity!")
        
        # Simulate robot action with progress bar
        for i in range(101):
            time.sleep(0.02)  # speed of CPR simulation
            robot_progress.progress(i)
        st.success("✅ CPR Complete. Vitals Stabilized!")
        robot_progress.progress(0)  # reset progress bar
        robot_status.empty()  # clear robot text after completion
        
    time.sleep(0.5)  # simulate real-time updates
