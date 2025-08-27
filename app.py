import streamlit as st
import subprocess

st.title("SoulGenesis CA Runner")

mode = st.selectbox(
    "Choose mode",
    ["demo_known_rule", "train_rule", "demo_learned_rule"]
)

if st.button("Run SoulGenesis"):
    cmd = ["python3", "sg_ca.py", "--mode", mode]
    result = subprocess.run(cmd, capture_output=True, text=True)

    st.subheader("Output")
    st.text(result.stdout)

    if result.stderr:
        st.subheader("Errors")
        st.text(result.stderr)
