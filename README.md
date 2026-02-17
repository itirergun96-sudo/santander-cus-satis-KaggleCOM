---
title: Santander Customer Satisfaction
emoji: 💳
colorFrom: blue
colorTo: indigo
sdk: streamlit
sdk_version: 1.30.0
app_file: src/app.py
pinned: false
---

# 💳 Santander Customer Satisfaction Prediction

Bu proje finansal müşteri verilerinden memnuniyet durumunu tahmin eden uçtan uca bir makine öğrenmesi pipeline’ıdır. Kaggle yarışması kapsamında geliştirilmiş olup veri analizi, model eğitimi ve deploy adımlarını içeren tekrar üretilebilir bir yapı sunar.

---

## 🎯 Amaç

Müşteri memnuniyetsizliğini erken aşamada tahmin ederek veri temelli müşteri analitiği modeli geliştirmek.

---

## 📊 Veri Seti

Veri seti müşterilere ait yüksek boyutlu finansal özellikler içerir. Her satır bir müşteriyi temsil eder ve hedef değişken:

**TARGET → müşteri memnuniyet durumu (binary)**

---

## 🧠 Model

Baseline model: **Random Forest Classifier**

Model:

- yüksek boyutlu veride stabil çalışır  
- hızlı eğitilir  
- güçlü bir referans baseline sağlar  

---

## ⚙️ Pipeline

1. Data Loading  
2. Exploratory Data Analysis  
3. Feature Engineering  
4. Model Training  
5. Validation  
6. Submission Generation  
7. Model Saving  

---

## Demo

https://huggingface.co/spaces/abmias/santander-customer-satisfaction-KaggleCOM
