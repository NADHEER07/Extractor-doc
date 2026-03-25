# 📄 AI Document Verification System (Fake Report Detection)

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.10-blue)
![ML](https://img.shields.io/badge/ML-model-green)

---

## 🎯 Project Overview

This project is an **AI/ML-based Document Verification System** that extracts information from documents and determines whether a report is **Fake or Genuine**.

It automates document analysis using **OCR, data extraction, and machine learning models** to assist in fraud detection and decision-making.

---

## 🚨 Problem Statement

* ❌ Manual verification of documents is slow
* ❌ High risk of fake reports
* ❌ Human errors in validation
* ❌ No automated fraud detection system

---

## 💡 Solution

This system provides:

* ✅ Automated document data extraction
* ✅ AI-based fake/genuine classification
* ✅ Fast and accurate decision-making
* ✅ Reduced manual effort

---

## ⚡ Key Features

### 📄 Document Processing

* Extracts text from document images
* Processes structured & unstructured data
* Converts extracted data into JSON format

---

### 🤖 AI/ML Classification

* Detects whether a report is **Fake or Real**
* Uses trained machine learning model
* Provides decision output with confidence

---

### 🗺️ Visualization (Optional)

* Generates GeoJSON data
* Displays results on map (HTML visualization)

---

## 🛠️ Tech Stack

* Python
* Machine Learning (scikit-learn / custom model)
* OCR (Tesseract or similar)
* JSON processing
* HTML (for map visualization)

---

## 📁 Project Structure

```
doc_extractor/
├── api.py
├── extractor.py
├── make_geojson.py
├── extracted_info.json
├── map.html
├── patta_map.html
├── sample_doc.png
├── sample_doc3.png
└── venv/
```

---

## ⚡ How It Works

1. Upload / provide document image
2. Extract text using OCR
3. Process and structure data
4. Apply ML model for classification
5. Output result → Fake / Genuine

---

## ▶️ Run the Project

```bash
pip install -r requirements.txt
python api.py
```

---

## 📊 Output

* Extracted data → JSON format
* Classification → Fake / Real
* Visualization → Map (HTML)

---

## 🧠 Future Improvements

* Deep Learning model (CNN)
* Web interface (Flask UI)
* Real-time API deployment
* Accuracy improvements

---

## 🤝 Contributing

Pull requests are welcome!

---

## ⭐ Support

If you like this project, give it a ⭐
