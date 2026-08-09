\# 🌸 Iris Flower Classification



A machine learning project that classifies Iris flowers into \*\*Setosa, Versicolor, and Virginica\*\* using a \*\*Random Forest Classifier\*\*.



\## 📌 Project Overview



This project demonstrates a complete machine learning workflow:



\* Dataset loading and preprocessing

\* Missing-value analysis

\* Exploratory data analysis

\* Train-test splitting

\* Random Forest model training

\* Model evaluation

\* Flower species prediction

\* Feature importance analysis

\* Confusion matrix visualization

\* Automatic generation of analysis graphs

\* Trained model serialization using Joblib



\## 📊 Dataset



The project uses the classic \*\*Iris dataset\*\* containing:



\* 150 flower samples

\* 4 numerical features

\* 3 target species



\### Features



\* Sepal Length

\* Sepal Width

\* Petal Length

\* Petal Width



\### Classes



\* Setosa

\* Versicolor

\* Virginica



\## 🤖 Machine Learning Model



\*\*Algorithm:\*\* Random Forest Classifier



Configuration:



\* Number of estimators: 100

\* Random state: 42

\* Test size: 20%

\* Stratified train-test split



\## 📈 Results



\*\*Accuracy: 90.00%\*\*



The model successfully classifies the Iris species with 90% accuracy on the test dataset.



\### Example Prediction



Input:



```text

Sepal Length: 5.1 cm

Sepal Width: 3.5 cm

Petal Length: 1.4 cm

Petal Width: 0.2 cm

```



Prediction:



```text

Setosa

```



\## 🔍 Feature Importance



The Random Forest model identified the following features as important:



| Feature      | Importance |

| ------------ | ---------: |

| Petal Width  |      0.437 |

| Petal Length |      0.431 |

| Sepal Length |      0.116 |

| Sepal Width  |      0.015 |



This shows that \*\*petal measurements contribute most strongly to the classification\*\*.



\## 📊 Visualizations



The project automatically generates:



1\. Species Distribution

2\. Sepal Length vs Sepal Width

3\. Petal Length vs Petal Width

4\. Random Forest Feature Importance

5\. Confusion Matrix



\## 📁 Project Structure



```text

Iris\_Flower\_Classification/

│

├── iris\_classification.py

├── Iris.csv

├── iris\_model.pkl

├── species\_distribution.png

├── sepal\_scatter.png

├── petal\_scatter.png

├── feature\_importance.png

├── confusion\_matrix.png

├── README.md

└── .gitignore

```



\## ⚙️ Technologies Used



\* Python

\* Pandas

\* NumPy

\* Scikit-learn

\* Matplotlib

\* Seaborn

\* Joblib



\## 🚀 How to Run



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



Navigate to the project folder:



```bash

cd Iris\_Flower\_Classification

```



Install the required libraries:



```bash

pip install pandas matplotlib seaborn scikit-learn joblib

```



Run the project:



```bash

python iris\_classification.py

```



The program will:



\* Train the Random Forest model

\* Display evaluation results

\* Save the trained model

\* Generate visualization files

\* Automatically open the generated graphs



\## 🎯 Learning Outcome



This project demonstrates practical knowledge of:



\* Data preprocessing

\* Exploratory data analysis

\* Supervised machine learning

\* Classification algorithms

\* Model evaluation

\* Data visualization

\* Feature importance

\* Model persistence



\## 👩‍💻 Author



\*\*Parameshwari Chand\*\*



Computer Science Engineering (AI \& ML)



