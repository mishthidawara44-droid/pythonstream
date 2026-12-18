import streamlit as st
st.title("Simple Calculator")
num1=st.number_input("Enter First Number")
num2=st.number_input("Enter Second Number")
operation=st.selectbox(
    "Select Operation",
    ["Add","Subtract","Multiply","Divide"]
)
result=0
if st.button("Calculate"):
    if operation=="Add":
        result=num1+num2
    elif operation=="Subtract":
        result=num1-num2
    elif operation=="Multiply":
        result=num1*num2
    elif operation=="Divide":
        result=num1/num2

st.write(result)


































































































