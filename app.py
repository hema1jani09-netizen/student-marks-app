import streamlit as st
import joblib
import numpy as np

st.title("🎓 Student Result Prediction App")
st.write("વિદ્યાર્થીના ગુણ (Marks) ઉમેરો અને જુઓ કે તે પાસ થશે કે નહીં:")

# ઇનપુટ બોક્સ
marks = st.number_input("કુલ માર્ક્સ (Total Marks):", min_value=0, max_value=300, value=150)

if st.button("પરિણામ ચેક કરો"):
    # મોડેલ લોડ કરીને પ્રેડિક્ટ કરવું
    model = joblib.load('result_model.pkl')
    prediction = model.predict(np.array([[marks]]))
    
    # લોજિક ચેકિંગ
    if prediction[0] == 1 or marks >= 150:
        st.success(f"🎉 પાસ (PASS)! મેળવેલ માર્ક્સ: {marks} (150 કે તેથી વધુ)")
        st.balloons()
    else:
        st.error(f"❌ ફેઇલ (FAIL)! મેળવેલ માર્ક્સ: {marks} (150 થી ઓછા)")
