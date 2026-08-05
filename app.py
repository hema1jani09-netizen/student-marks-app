import streamlit as st
import pandas as pd
import joblib

# ૧. પેજ સેટઅપ
st.set_page_config(page_title="Student Result Predictor", page_icon="🎓")
st.title("🎓 Student Result & Performance Analytics")
st.write("વિદ્યાર્થીના ગુણ ઉમેરો અને ML મોડેલ દ્વારા પરિણામ જુઓ:")

# ૨. Machine Learning મોડેલ લોડ કરવું
@st.cache_resource
def load_model():
    return joblib.load('result_model.pkl')

try:
    model = load_model()
except Exception as e:
    st.error("મશીન લર્નિંગ મોડેલ (`result_model.pkl`) લોડ કરવામાં ભૂલ આવી છે.")

# ૩. ઈનપુટ બોક્સ
marks = st.number_input("કુલ માર્ક્સ (Marks Obtained out of 200):", min_value=0, max_value=200, value=120)

st.divider()

# ૪. પ્રિડિક્શન અને આલેખ
if st.button("પરિણામ અને એનાલિસિસ જુઓ (Predict Result)"):
    # મોડેલ વડે પ્રિડિક્શન
    prediction = model.predict([[marks]])[0]
    
    # ટકાવારી (%)
    percentage = (marks / 200) * 100
    
    # ગ્રેડ
    if percentage >= 80:
        grade = "A+ (ઉત્કૃષ્ટ)"
    elif percentage >= 60:
        grade = "A (ખૂબ સરસ)"
    elif percentage >= 50:
        grade = "B (મધ્યમ)"
    else:
        grade = "F (સુધારાની જરૂર)"

    # પરિણામ બતાવો
    if prediction == 1 or prediction == "Pass" or marks >= 100:
        st.success(f"🎉 **પાસ (PASS)!**")
        st.balloons()
    else:
        st.error(f"❌ **નાપાસ (FAIL)!**")

    # મેટ્રિક્સ કાર્ડ્સ
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="મેળવેલ ટકાવારી (%)", value=f"{percentage:.1f}%")
    with col2:
        st.metric(label="ગ્રેડ (Grade)", value=grade)

    st.divider()

    # પરફોર્મન્સ ચાર્ટ
    st.subheader("📊 પરફોર્મન્સ એનાલિસિસ ગ્રાફ")
    chart_data = pd.DataFrame({
        'Category': ['તમારા માર્ક્સ', 'પાસિંગ માર્ક્સ', 'એવરેજ માર્ક્સ', 'ટોપર માર્ક્સ'],
        'Marks': [marks, 100, 135, 190]
    })
    st.bar_chart(chart_data.set_index('Category'))import streamlit as st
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
import streamlit as st
import pandas as pd

# ૧. એપનું ટાઈટલ અને પેજ સેટઅપ
st.set_page_config(page_title="Student Result Predictor", page_icon="🎓")
st.title("🎓 Student Result & Performance Analytics")
st.write("વિદ્યાર્થીના ગુણ ઉમેરો અને પરિણામ, ટકાવારી તથા આલેખ જુઓ:")

# ૨. ઈનપુટ બોક્સ (કુલ ૨૦૦ માંથી મેળવેલ માર્ક્સ)
marks = st.number_input("કુલ માર્ક્સ (Marks Obtained out of 200):", min_value=0, max_value=200, value=120)

st.divider()

# ૩. બટન અને કેલ્ક્યુલેશન
if st.button("પરિણામ અને એનાલિસિસ જુઓ (Check Result)"):
    # ટકાવારી (%) કેલ્ક્યુલેશન
    percentage = (marks / 200) * 100
    
    # ગ્રેડ ગણતરી
    if percentage >= 80:
        grade = "A+ (ઉત્કૃષ્ટ)"
    elif percentage >= 60:
        grade = "A (ખૂબ સરસ)"
    elif percentage >= 50:
        grade = "B (મધ્યમ)"
    else:
        grade = "F (સુધારાની જરૂર)"

    # પરિણામ ડિસ્પ્લે
    if marks >= 100:
        st.success(f"🎉 **પાસ (PASS)!**")
        st.balloons()
    else:
        st.error(f"❌ **નાપાસ (FAIL)!**")

    # મેટ્રિક્સ કાર્ડ્સ (ટકાવારી અને ગ્રેડ)
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="મેળવેલ ટકાવારી (%)", value=f"{percentage:.1f}%")
    with col2:
        st.metric(label="ગ્રેડ (Grade)", value=grade)

    st.divider()

    # ૪. પરફોર્મન્સ એનાલિસિસ ગ્રાફ (Bar Chart)
    st.subheader("📊 પરફોર્મન્સ એનાલિસિસ ગ્રાફ")
    
    chart_data = pd.DataFrame({
        'Category': ['તમારા માર્ક્સ', 'પાસિંગ માર્ક્સ', 'એવરેજ માર્ક્સ', 'ટોપર માર્ક્સ'],
        'Marks': [marks, 100, 135, 190]
    })
    
    st.bar_chart(chart_data.set_index('Category'))
