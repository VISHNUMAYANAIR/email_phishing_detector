# 📧 Email Phishing Detector

A machine learning project that detects phishing emails using Natural Language Processing (NLP) techniques.  
The app is deployed with **Gradio** for interactive predictions.

---

## 🚀 Features
- **Algorithms Used**: 
  - Support Vector Machine (SVM)
  - Multinomial Naive Bayes
- **Vectorization**: TF-IDF
- **Evaluation Metrics**: Accuracy, ROC-AUC, Confusion Matrix
- **Interactive UI**: Gradio app with light theme

---

## 📂 Project Structure

```
Email-Phishing-Detector/
│── app.py                # Gradio app
│── phishing_detector.ipynb # Jupyter Notebook (EDA + Training)
│── models/               # Saved models (Naive Bayes & SVM)
│── datasets/             # Dataset folder (sample + instructions)
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation
│── .gitignore            # Ignored files (cache, venv, etc.)
```

---

## 📂 Dataset  

This project is trained on the **Email Phishing Dataset** from [Kaggle](https://www.kaggle.com/datasets/subhajournal/phishingemails) (≈ 50 MB).  

⚠️ The **full dataset is not included** in this repository to keep the size lightweight.  
Instead:  

1. **Sample Data Provided**  
   - You’ll find a small file `datasets/sample.csv` in this repo.  
   - It contains a few hundred rows so you can quickly test the notebook and app.  

2. **Download Full Dataset**  
   - To reproduce full training, download from Kaggle using the API:  https://www.kaggle.com/datasets/subhajournal/phishingemails

   ```bash
   kaggle datasets download -d <Phishing Email Detection>
   unzip <Phishing Email Detection>.zip -d datasets/
   ```


3. **How it’s used here**  
   - Text preprocessing (cleaning, TF-IDF vectorization)  
   - Model training (Naive Bayes, SVM)  
   - Model evaluation (ROC, AUC, Accuracy)  

💡 **Pro tip for recruiters/colleagues:**  
If you just want to test the app without full training, the Gradio interface in this repo already works with the pretrained models — no dataset download required.

---

## ⚙️ Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/VISHNUMAYANAIR/Email-Phishing-Detector.git
   cd Email-Phishing-Detector
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python app.py
   ```

---

## 📊 Results

- **Naive Bayes**:  
  - Accuracy: ~92%  
  - ROC-AUC: ~0.90  

- **SVM**:  
  - Accuracy: ~98%  
  - ROC-AUC: ~0.97  

---

## 🌐 Deployment

- Locally with Gradio  
- Hugging Face Spaces : https://huggingface.co/spaces/VishnumayaR/email-phishing-detector

---

## 📜 License
This project is licensed under the MIT License.

---

## 👩‍💻 Author
**Vishnumaya R Nair**  
_Data Science & AI Enthusiast_  
[LinkedIn](https://www.linkedin.com/in/vishnumaya-r-nair-658523202) | [GitHub](https://github.com/VISHNUMAYANAIR)
