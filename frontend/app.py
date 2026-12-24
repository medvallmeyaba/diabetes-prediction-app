
import streamlit as st
import requests

import os

<<<<<<< HEAD
# FastAPI connection
API_URL = os.getenv(
    "BACKEND_URL",
    "http://backend:8000"
).rstrip("/")

# Page configuration
=======
API_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000"
)                            # to communicate with FastAPI 
# set configuration
>>>>>>> 48fca6533523e05705b511a8dfa2fae4988c537d
st.set_page_config(
    page_title="Diabetes Prediction App",
    page_icon="🩺",
    layout="centered"
)

# Language selector
languages = {
    "English 🇬🇧": "en",
    "Français 🇫🇷": "fr",
    "العربية 🇲🇦": "ar"
}

selected_language = st.sidebar.selectbox(
    "🌍 Language / Langue / اللغة",
    list(languages.keys())
)

lang = languages[selected_language]

# Translations
translations = {
    "en": {
        "title": "Diabetes Prediction App",
        "description": "Enter patient information to get a prediction.",
        "details": "Patient Details",
        "pregnancies": "Pregnancies",
        "glucose": "Glucose",
        "bp": "Blood Pressure",
        "skin": "Skin Thickness",
        "insulin": "Insulin",
        "bmi": "BMI",
        "dpf": "Diabetes Pedigree Function",
        "age": "Age",
        "predict": "Predict",
        "error": "Something went wrong. Please try again!",
        "positive": "Diabetes detected (+ve)",
        "negative": "No diabetes detected (-ve)",
        "probability": "Diabetes Probability",
        "connection": "Cannot connect to prediction server."
    },

    "fr": {
        "title": "Application de prédiction du diabète",
        "description": "Entrez les informations du patient pour obtenir une prédiction.",
        "details": "Informations du patient",
        "pregnancies": "Grossesses",
        "glucose": "Glucose",
        "bp": "Pression artérielle",
        "skin": "Épaisseur de la peau",
        "insulin": "Insuline",
        "bmi": "IMC",
        "dpf": "Fonction généalogique du diabète",
        "age": "Âge",
        "predict": "Prédire",
        "error": "Une erreur est survenue. Veuillez réessayer !",
        "positive": "Diabète détecté (+ve)",
        "negative": "Aucun diabète détecté (-ve)",
        "probability": "Probabilité du diabète",
        "connection": "Impossible de contacter le serveur de prédiction."
    },

    "ar": {
        "title": "تطبيق التنبؤ بمرض السكري",
        "description": "أدخل معلومات المريض للحصول على نتيجة التنبؤ.",
        "details": "معلومات المريض",
        "pregnancies": "عدد مرات الحمل",
        "glucose": "الجلوكوز",
        "bp": "ضغط الدم",
        "skin": "سماكة الجلد",
        "insulin": "الأنسولين",
        "bmi": "مؤشر كتلة الجسم",
        "dpf": "مؤشر التاريخ العائلي للسكري",
        "age": "العمر",
        "predict": "توقع",
        "error": "حدث خطأ. حاول مرة أخرى!",
        "positive": "تم اكتشاف السكري (+)",
        "negative": "لم يتم اكتشاف السكري (-)",
        "probability": "احتمالية الإصابة بالسكري",
        "connection": "تعذر الاتصال بخادم التنبؤ."
    }
}

t = translations[lang]

# Arabic text direction
if lang == "ar":
    st.markdown("""
        <style>
        .stApp {
            direction: rtl;
            text-align: right;
        }
        </style>
    """, unsafe_allow_html=True)

# Application interface
st.title("🩺 " + t["title"])
st.write(t["description"])

st.subheader(t["details"])

col1, col2 = st.columns(2)

with col1:
    Pregnancies = st.number_input(t["pregnancies"], 0, 20, 2)
    Glucose = st.number_input(t["glucose"], 0, 300, 120)
    BloodPressure = st.number_input(t["bp"], 0, 200, 70)
    SkinThickness = st.number_input(t["skin"], 0, 100, 20)

with col2:
    Insulin = st.number_input(t["insulin"], 0, 900, 80)
    BMI = st.number_input(t["bmi"], 0.0, 70.0, 25.0)
    Dpf = st.number_input(t["dpf"], 0.0, 3.0, 0.5)
    Age = st.number_input(t["age"], 1, 120, 30)

# Prediction
if st.button(t["predict"], use_container_width=True):

    diabetes_input = {
<<<<<<< HEAD
        "Pregnancies": Pregnancies,
        "Glucose": Glucose,
        "BloodPressure": BloodPressure,
        "SkinThickness": SkinThickness,
        "Insulin": Insulin,
        "BMI": BMI,
        "DiabetesPedigreeFunction": Dpf,
        "Age": Age
    }
=======
                    "Pregnancies":Pregnancies ,
                    "Glucose": Glucose,
                    "BloodPressure": BloodPressure,
                    "SkinThickness": SkinThickness,
                    "Insulin": Insulin,
                    "BMI": BMI,
                    "DiabetesPedigreeFunction": Dpf,
                    "Age": Age
                }
    response = requests.post(
        f"{API_URL}/predict",
        json=diabetes_input
    )    
    if response.status_code !=200:
        st.error("somthing went wrong , try again !")
        st.stop()  # Stop streamlit script if API request fails 
>>>>>>> 48fca6533523e05705b511a8dfa2fae4988c537d

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=diabetes_input,
            timeout=30
        )

        response.raise_for_status()

        results = response.json()

<<<<<<< HEAD
        prediction = results["prediction"]
        probability = results["probability"]

        st.divider()

        if prediction == 1:
            st.error(t["positive"])
        else:
            st.success(t["negative"])

        st.metric(
            label=t["probability"],
            value=f"{probability:.2%}"
        )

    except requests.exceptions.RequestException:
        st.error(t["connection"])

    except (KeyError, ValueError, TypeError):
        st.error(t["error"])
=======
    if prediction == 1:
        st.error("Diabtes **(+ve)**")
    else:
        st.success("no Diabtes **(-ve)**")
    
    st.metric(
            label="diabetes Probability ",
            value=f"{probability:.2%}"    )
    
>>>>>>> 48fca6533523e05705b511a8dfa2fae4988c537d
