# 🌸 Iris Flower Classification

A machine learning project that classifies Iris flowers into **Setosa, Versicolor, and Virginica** using a **Random Forest Classifier**.

---

## 📌 Project Overview

This project demonstrates a complete **machine learning workflow**:

* Dataset loading and preprocessing
* Missing-value analysis
* Exploratory data analysis
* Train-test splitting
* Random Forest model training
* Model evaluation
* Flower species prediction
* Feature importance analysis
* Confusion matrix visualization
* Automatic generation of analysis graphs
* Trained model serialization using Joblib

---

## 📊 Dataset

The project uses the classic **Iris dataset** containing:

* **150 flower samples**
* **4 numerical features**
* **3 target species**

### Features

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

### Classes

* Setosa
* Versicolor
* Virginica

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

| Parameter            | Value         |
| -------------------- | ------------- |
| Algorithm            | Random Forest |
| Number of Estimators | 100           |
| Random State         | 42            |
| Test Size            | 20%           |
| Split Strategy       | Stratified    |

---

## 📈 Results

### Model Accuracy

# **90.00%**

The Random Forest model successfully classifies Iris flower species with **90% accuracy** on the test dataset.

### Classification Report

| Species    | Precision | Recall | F1-Score |
| ---------- | --------: | -----: | -------: |
| Setosa     |      1.00 |   1.00 |     1.00 |
| Versicolor |      0.82 |   0.90 |     0.86 |
| Virginica  |      0.89 |   0.80 |     0.84 |

---

## 🌸 Example Prediction

### Input

```text
Sepal Length: 5.1 cm
Sepal Width: 3.5 cm
Petal Length: 1.4 cm
Petal Width: 0.2 cm
```

### Prediction

```text
Setosa
```

---

## 🔍 Feature Importance

The Random Forest model identified the following features as important:

| Feature      | Importance |
| ------------ | ---------: |
| Petal Width  |      0.437 |
| Petal Length |      0.431 |
| Sepal Length |      0.116 |
| Sepal Width  |      0.015 |

**Petal Width and Petal Length contribute most strongly to the classification.**

---

# 📊 Visualizations

The following visualizations were generated automatically during the machine learning workflow.

---

## 1. 🌺 Species Distribution

This chart shows the number of samples belonging to each Iris species.

![Species Distribution](species_distribution.png)

---

## 2. 🌿 Sepal Length vs Sepal Width

This visualization shows the relationship between sepal length and sepal width for the three Iris species.

![Sepal Length vs Sepal Width](sepal_scatter.png)

---

## 3. 🌸 Petal Length vs Petal Width

This visualization shows how petal measurements differ between the three Iris species.

![Petal Length vs Petal Width](petal_scatter.png)

---

## 4. 🔍 Random Forest Feature Importance

This chart shows the contribution of each feature to the Random Forest classification model.

![Random Forest Feature Importance](feature_importance.png)

---

## 5. 🎯 Confusion Matrix

The confusion matrix shows the model's classification performance across the three Iris species.

![Confusion Matrix](confusion_matrix.png)

---

## 📁 Project Structure

```text
Iris_Flower_Classification/
│
├── iris_classification.py
├── Iris.csv
├── iris_model.pkl
│
├── species_distribution.png
├── sepal_scatter.png
├── petal_scatter.png
├── feature_importance.png
├── confusion_matrix.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Joblib

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/parameshwarichand58-creator/Iris_Flower_Classification.git
```

### 2. Navigate to the project folder

```bash
cd Iris_Flower_Classification
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python iris_classification.py
```

The program will:

* Load and analyze the Iris dataset
* Check for missing values
* Train the Random Forest model
* Evaluate model performance
* Predict an example flower species
* Calculate feature importance
* Save the trained model
* Generate visualization files
* Automatically open the generated graphs

---

## 🎯 Learning Outcomes

This project demonstrates practical knowledge of:

* Data preprocessing
* Exploratory data analysis
* Supervised machine learning
* Classification algorithms
* Train-test splitting
* Model evaluation
* Data visualization
* Feature importance
* Confusion matrix analysis
* Model persistence

---

## 👩‍💻 Author

**Parameshwari Chand**

Computer Science Engineering (AI & ML)

---

## 🔗 Repository

**GitHub:**
https://github.com/parameshwarichand58-creator/Iris_Flower_Classification



