import streamlit as st
import math

# ---------- State ----------
if "memory" not in st.session_state:
    st.session_state.memory = 0.0

if "last_result" not in st.session_state:
    st.session_state.last_result = 0.0


# ---------- UI ----------
st.set_page_config(page_title="Scientific Calculator", layout="centered")

st.title("🧮 Scientific Calculator")

st.markdown("Enter values and choose an operation")

x = st.number_input("Enter X", value=0.0, format="%.6f")
y = st.number_input("Enter Y (optional)", value=0.0, format="%.6f")

operation = st.selectbox(
    "Select Operation",
    [
        "Add (+)", "Subtract (-)", "Multiply (×)", "Divide (÷)",
        "x²", "x³", "xʸ",
        "√x", "∛x",
        "sin(x)", "cos(x)", "tan(x)",
        "log₁₀(x)", "ln(x)",
        "10ˣ", "eˣ",
        "x!", "|x|", "1/x",
        "π", "e"
    ]
)

# ---------- Calculate ----------
if st.button("Calculate"):
    try:
        if operation == "Add (+)":
            result = x + y
        elif operation == "Subtract (-)":
            result = x - y
        elif operation == "Multiply (×)":
            result = x * y
        elif operation == "Divide (÷)":
            result = x / y
        elif operation == "x²":
            result = x ** 2
        elif operation == "x³":
            result = x ** 3
        elif operation == "xʸ":
            result = math.pow(x, y)
        elif operation == "√x":
            result = math.sqrt(x)
        elif operation == "∛x":
            result = x ** (1/3)
        elif operation == "sin(x)":
            result = math.sin(math.radians(x))
        elif operation == "cos(x)":
            result = math.cos(math.radians(x))
        elif operation == "tan(x)":
            result = math.tan(math.radians(x))
        elif operation == "log₁₀(x)":
            result = math.log10(x)
        elif operation == "ln(x)":
            result = math.log(x)
        elif operation == "10ˣ":
            result = 10 ** x
        elif operation == "eˣ":
            result = math.exp(x)
        elif operation == "x!":
            result = math.factorial(int(x))
        elif operation == "|x|":
            result = abs(x)
        elif operation == "1/x":
            result = 1 / x
        elif operation == "π":
            result = math.pi
        elif operation == "e":
            result = math.e

        st.session_state.last_result = result
        st.success(f"Result: {result}")

    except Exception as e:
        st.error(f"Error: {e}")

# ---------- Memory Buttons ----------
st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("M+"):
        st.session_state.memory += st.session_state.last_result
        st.info("Stored in Memory")

with col2:
    if st.button("MR"):
        st.success(f"Memory: {st.session_state.memory}")

with col3:
    if st.button("MC"):
        st.session_state.memory = 0.0
        st.warning("Memory Cleared")

# ---------- Footer ----------
st.caption("Built with Streamlit 🚀")
