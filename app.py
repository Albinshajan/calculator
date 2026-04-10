import streamlit as st

# Configure the page
st.set_page_config(page_title="Calculator", page_icon="🧮")
st.title("🧮 Quick Calculator")

# Create two columns for the number inputs
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("First Number", value=0.0, step=1.0)
with col2:
    num2 = st.number_input("Second Number", value=0.0, step=1.0)

# Dropdown for operations
operation = st.selectbox(
    "Select an operation", 
    ["Add ➕", "Subtract ➖", "Multiply ✖️", "Divide ➗"]
)

# Calculation logic triggered by a button
if st.button("Calculate", type="primary"):
    result = None
    
    if operation == "Add ➕":
        result = num1 + num2
    elif operation == "Subtract ➖":
        result = num1 - num2
    elif operation == "Multiply ✖️":
        result = num1 * num2
    elif operation == "Divide ➗":
        if num2 == 0:
            st.error("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            
    # Display the result
    if result is not None:
        st.success(f"**Result:** {result}")
        