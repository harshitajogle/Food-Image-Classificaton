# 🍽️ Food Nutrition Detection using YOLOv11

An AI-powered Food Nutrition Detection System that classifies food images using **YOLOv11 Classification** and displays detailed nutritional information from a nutrition database. Users can upload a food image through a **Streamlit** web application and instantly receive the predicted food name along with calories and other nutrients.

---

## 📌 Features

- 📤 Upload a food image
- 🤖 Food classification using YOLOv11
- 🎯 High-confidence food prediction
- 🍎 Nutrition information lookup
- 📊 Displays calories, protein, carbohydrates, fat, fiber, sugar, sodium, and more
- 🌐 User-friendly Streamlit interface

---

## 🛠️ Technologies Used

- Python
- YOLOv11 (Ultralytics)
- Streamlit
- Pandas
- NumPy
- OpenCV
- Pillow
- PyTorch
- Matplotlib

---

## 📂 Project Structure

```
Food-Nutrition-AI/
│── app.py
│── best.pt
│── nutrition_table.xlsx
│── requirements.txt
│── README.md
└── assets/
```

---

## 📊 Workflow

```
Upload Food Image
        │
        ▼
YOLOv11 Classification Model
        │
        ▼
Predict Food Name
        │
        ▼
Nutrition Database Lookup
        │
        ▼
Display Nutrition Information
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Food-Nutrition-AI.git
```

Go to the project directory

```bash
cd Food-Nutrition-AI
```

Install the required libraries

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📷 How It Works

1. Upload a food image.
2. The YOLOv11 model predicts the food item.
3. The application searches the nutrition database.
4. Nutritional values are displayed in a structured table.

---

## 📈 Output

The application displays:

- Food Name
- Prediction Confidence
- Calories
- Protein
- Carbohydrates
- Fat
- Fiber
- Sugar
- Sodium
- Nutrition Table

---

## 🎯 Future Improvements

- Multi-food detection in a single image
- Portion size estimation
- Total meal calorie calculation
- Personalized diet recommendations
- Mobile application integration

---

## 📜 License

This project is developed for educational and learning purposes.

---

## 👩‍💻 Author

**Harshita**
