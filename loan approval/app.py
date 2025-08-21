import streamlit as st
import pandas as pd
import pickle as pk

model = pk.load(open('model.pkl','rb'))
scaler = pk.load(open('scaler.pkl','rb'))

st.header('Loan Prediction App')

no_of_dep = st.slider('choose no of dependents',0,5)
grad = st.selectbox('choose Education',['Graduated','Not Graduated'])
self_emp=st.selectbox('Self Employed ?',['Yes','No'])
Annual_Income = st.slider('Choose Annual Income',0,10000000)
Loan_Amount = st.slider('choose Loan Amount',0,10000000)
Loan_dur = st.slider('Choose Loan Duration',0,20)
cibil = st.slider('Choose cibil Score',0,1000)
Assets = st.slider('Choose Assets',0,10000000)

if grad=='Graduated':
    grad_s=0
else:
    grad_s=1

if self_emp=='No':
    emp_s=0
else:
    emp_s=1

if st.button("Predict"):
    pred_data = pd.DataFrame([[no_of_dep,grad_s,emp_s,Annual_Income,Loan_Amount,Loan_dur,cibil,Assets]],
                         columns=['no_of_dependents','education','self_employed','income_annum','loan_amount','loan_term','cibil_score','Assets'])
    pred_data=scaler.transform(pred_data)
    predict=model.predict(pred_data)
    if predict[0]==1:
        st.markdown('Loan is approved')
    else:
         st.markdown('Loan is rejected')
