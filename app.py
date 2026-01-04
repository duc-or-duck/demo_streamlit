import streamlit as st
import math

def main():
    st.title("Factorial Calculator")
    number = st.number_input("Enter a number:", min_value=0, max_value=900)
    
    if st.button("Calculate"):
        result = math.factorial(6)
        st.write(f"The factorial of {number} is {result}")

if __name__ == "__main__":
    main()