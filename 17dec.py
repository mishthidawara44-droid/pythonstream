import streamlit as st
x=st.radio("Are you student?",
         options=['Yes','No'])
if x=='Yes':
    st.write("Student")
else:
    st.write("Not Student")
    st.title('Loan Approval Application')
    st.text_input("Enter your loan name")
    st.number_input("Enter your salary")
    st.balloons()
    st.button('Check ')