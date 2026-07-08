import streamlit as st
from utils import check_password
from generator import generate_password

st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔒",
    layout="centered"
)

st.title("🔒 Password Strength Checker")
st.write("Check how strong your password is and get improvement suggestions.")

# ---------------- Password Generator ---------------- #

if st.button("🎲 Generate Strong Password"):
    st.success(generate_password())

# ---------------- Password Input ---------------- #

password = st.text_input("Enter Password", type="password")

if password:

    result = check_password(password)

    score = result["score"]
    feedback = result["feedback"]

    percentage = score * 20

    st.progress(percentage)

    st.metric("Password Score", f"{percentage}%")

    if score <= 2:
        st.error("🔴 Weak Password")
    elif score <= 4:
        st.warning("🟡 Medium Password")
    else:
        st.success("🟢 Strong Password")

    st.divider()

    st.subheader("Password Analysis")

    st.write("✅ Length" if result["length"] else "❌ Length")
    st.write("✅ Uppercase" if result["upper"] else "❌ Uppercase")
    st.write("✅ Lowercase" if result["lower"] else "❌ Lowercase")
    st.write("✅ Number" if result["digit"] else "❌ Number")
    st.write("✅ Special Character" if result["special"] else "❌ Special Character")

    if feedback:
        st.divider()
        st.subheader("Suggestions")

        for item in feedback:
            st.write("•", item)