import streamlit as st

st.set_page_config(page_title="Planet Weight App", page_icon="🪐", layout="centered")

st.title("🪐 Weight, Height & Mass on Other Planets")
st.write("Enter your Earth weight and height to see how you'd change across the Solar System!")

# --- User Inputs ---
weight = st.number_input("Enter your weight on Earth (kg):", min_value=1.0, step=0.1)
height = st.number_input("Enter your height on Earth (m):", min_value=0.5, step=0.01)

# --- Planetary Gravity Data (m/s²) ---
planets = {
    "Mercury": 3.7,
    "Venus": 8.87,
    "Earth": 9.81,
    "Mars": 3.71,
    "Jupiter": 24.79,
    "Saturn": 10.44,
    "Uranus": 8.69,
    "Neptune": 11.15,
    "Pluto": 0.62
}

# --- Select Planets ---
selected_planets = st.multiselect("🌌 Choose the planets you want to compare:", list(planets.keys()), default=["Mars", "Jupiter", "Pluto"])

# --- Show Results ---
if st.button("🚀 Calculate"):
    st.subheader("Results:")
    mass = weight  # mass is the same everywhere (in kg)
    st.write(f"**Your mass:** {mass:.2f} kg (same on all planets)")

    for planet in selected_planets:
        gravity = planets[planet]
        planet_weight = weight * gravity / 9.81

        # Simulate height change: low gravity = taller, high gravity = shorter
        if gravity < 9.81:
            planet_height = height + (height * (9.81 - gravity) / 200)
        else:
            planet_height = height - (height * (gravity - 9.81) / 400)

        st.markdown(f"""
        🪐 **{planet}**
        - Gravity: `{gravity:.2f} m/s²`
        - Weight: **{planet_weight:.2f} kg**
        - Height: **{planet_height:.2f} m**
        """)

st.caption("Made by Ali 🚀 | Built with Streamlit")
