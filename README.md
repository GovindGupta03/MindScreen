# 🧠 MindScreen — Mental Health Score Prediction

**An Interactive Machine Learning Application for Predicting and Understanding Mental Health Scores**

### 🚀 Live Demo

**[Open MindScreen Application](https://mindscreen.streamlit.app/)** | **[GitHub Repository](https://github.com/GovindGupta03/MindScreen)**

---

## 📌 Overview

**MindScreen** is a machine learning-powered web application designed to predict mental health scores based on students' lifestyle, social media usage, and behavioral patterns.

The project explores the relationship between factors such as daily social media usage, study hours, sleep duration, physical activity, and stress levels to estimate mental health scores.

Beyond prediction, MindScreen focuses on making machine learning results more understandable through SHAP-based explainability, interactive visualizations, personalized recommendations, and what-if analysis.

The application transforms a trained machine learning model into an interactive web experience using Python and Streamlit.

## 🎯 Project Objectives

- Develop a machine learning model to predict mental health scores.
- Analyze the relationship between social media usage and student lifestyle factors.
- Apply data preprocessing and feature engineering techniques.
- Compare different regression algorithms and evaluate their performance.
- Improve prediction interpretability using Explainable AI.
- Build an interactive application with personalized insights.
- Deploy the complete application using Streamlit Community Cloud.

## ✨ Key Features

### 1. Mental Health Score Prediction
Predicts mental health scores using a trained Random Forest regression model and user-provided information.

### 2. Interactive Dashboard
Provides an intuitive interface for entering lifestyle and behavioral information.

### 3. Explainable AI with SHAP
Helps users understand how different input features contribute to model predictions.

### 4. Personalized Recommendations
Provides suggestions based on prediction results and relevant user inputs.

### 5. What-If Analysis
Allows users to modify input values and explore how changes influence predicted scores.

### 6. Interactive Visualizations
Presents prediction insights and feature contributions through graphical representations.

### 7. Modular Architecture
Separates model operations, calculations, recommendations, UI components, and styling into dedicated modules.

## 🧰 Tech Stack

| Technology                | Purpose                               |
|---------------------------|---------------------------------------|
| Python                    | Core programming language             |
| Pandas                    | Data manipulation and analysis        |
| NumPy                     | Numerical computations                |
| Matplotlib & Seaborn      | Exploratory data analysis             |
| Scikit-learn              | Model training and evaluation         |
| Random Forest Regressor   | Predictive modeling                   |
| SHAP                      | Model explainability                  |
| Joblib                    | Model serialization                   |
| Streamlit                 | Interactive web application           |
| Plotly / Matplotlib       | Data visualization                    |
| Jupyter Notebook          | Model development and experimentation |
| Streamlit Community Cloud | Deployment                            |

## 📊 Dataset

The project uses the **Student Social Media and Mental Health Impact** dataset from Kaggle.

**Dataset:** [Student Social Media and Mental Health Impact](https://www.kaggle.com/datasets/shivasingh4945/student-social-media-and-mental-health-impact)

| Dataset Information    | Details               |
|----------------------- | --------------------- |
| Total Records          | 5,000                 |
| Total Original Columns | 13                    |
| Target Variable        | `Mental_Health_Score` |
| Data Source            | Kaggle                |

### Features Used

The dataset contains information about:

- **Demographics:** Age, Gender, Country, Academic Level.
- **Social Media Usage:** Most Used Platform, Purpose of Use, Average Daily Usage Hours, Daily Unlocks.
- **Lifestyle:** Study Hours, Physical Activity Hours, Sleep Hours per Night.
- **Behavioral Factor:** Stress Level.

**Target:** `Mental_Health_Score`

## 🔬 Machine Learning Workflow

The model development process follows these stages:

### 1. Exploratory Data Analysis (EDA)

- Examined dataset structure and statistical information.
- Checked missing values and duplicate records.
- Analyzed numerical feature distributions.
- Studied correlations between numerical variables.
- Explored relationships between stress levels, social media usage, sleep, and mental health scores.
- Investigated outliers using the Interquartile Range (IQR) method.

### 2. Data Cleaning

- Removed duplicate records.
- Checked missing values.
- Handled negative physical activity values using lower-bound clipping.
- Examined numerical feature distributions and skewness.

### 3. Feature Engineering

Applied different preprocessing strategies based on feature types:

| Feature Type        | Preprocessing Technique               |
|-------------------- |------------------------------------   |
| Skewed Numerical    | Log1p Transformation + StandardScaler |
| Other Numerical     | StandardScaler                        |
| Ordinal Categorical | OrdinalEncoder + StandardScaler       |
| Nominal Categorical | OneHotEncoder                         |

Additional feature engineering included grouping less frequent countries into an `Other` category to manage categorical variation.

### 4. Model Training

Two regression algorithms were experimented with:

- Linear Regression
- Random Forest Regressor

The dataset was divided into training and testing sets using a 70:30 split with `random_state=42`.

### 5. Hyperparameter Tuning

RandomizedSearchCV was used to experiment with Random Forest hyperparameters.

- Cross-validation: 5-fold
- Number of iterations: 15
- Evaluation metric: R² Score

The tuned model parameters obtained were:

| Hyperparameter    | Selected Value |
|---------------    | -------------- |
| n_estimators      | 200            |
| max_depth         | 15             |
| min_samples_split | 5              |
| min_samples_leaf  | 2              |

### 6. Model Evaluation

Models were evaluated using:

- **R² Score:** Measures the proportion of target variance explained by the model.
- **MAE:** Measures the average absolute prediction error.
- **RMSE:** Measures prediction error while giving greater weight to larger errors.

## 📈 Model Performance

The following results were obtained from the notebook's 30% test split.

|         Model           |   Test R²  |    MAE     |    RMSE    |
|      ----------         |  --------  |  -------   |  --------  |
| Linear Regression       | 0.7398     | 0.5362     |     0.6760 |
| Random Forest (Default) | **0.8780** | **0.3465** | **0.4629** |
| Random Forest (Tuned)   | 0.8652     |     0.3687 |     0.4865 |

### Selected Model: Random Forest Regressor

The default Random Forest Regressor achieved the strongest test-set performance among the evaluated models.

- Test R² Score: **0.8780**
- Mean Absolute Error: **0.3465**
- Root Mean Squared Error: **0.4629**

The tuned Random Forest did not improve the test-set results in this experiment. Therefore, the notebook saves the default Random Forest pipeline as the final model artifact.

*Note: R² is a regression evaluation metric, not classification accuracy.*

## 🧠 Explainable AI

MindScreen integrates SHAP (SHapley Additive exPlanations) to improve the interpretability of machine learning predictions.

SHAP helps explain how individual input features contribute to a model's output.

This provides additional insight into model behavior instead of presenting predictions as unexplained numerical results.

## 🔄 Application Workflow

```text
User Input
    |
    v
Input Processing
    |
    v
Trained ML Model
    |
    v
Mental Health Score Prediction
    |
    v
SHAP Explainability
    |
    v
Visualizations & Recommendations
    |
    v
What-If Analysis
```

## 🏗️ Project Structure

```text
MindScreen/
│
├── app.py
│
├── models/
│   └── Mental_Health_Model.pkl
│
├── utils/
│   ├── config.py
│   ├── model.py
│   ├── explainability.py
│   ├── recommendations.py
│   └── calculations.py
│
├── components/
│   ├── styles.py
│   ├── inputs.py
│   ├── charts.py
│   └── results.py
│
├── Mental_Health_Score.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

### Module Description

| File                        | Responsibility                                               |
|---------------------------  |--- ----------------------------------------------------      |
| `app.py`                    | Main Streamlit application and workflow                      |
| `models/`                   | Stores the trained machine learning model                    |
| `utils/config.py`           | Configuration, constants, and input options                  |
| `utils/model.py`            | Model loading and prediction                                 |
| `utils/explainability.py`   | SHAP-based model interpretation                              |
| `utils/recommendations.py`  | Personalized recommendations and what-if analysis            |
| `utils/calculations.py`     |  Supporting calculations                                     |
| `components/styles.py`      | Application styling                                          |
| `components/inputs.py`      | User input components                                        |
| `components/charts.py`      | Data visualizations                                          |
| `components/results.py`     | Prediction results and insights                              |
| `Mental_Health_Score.ipynb` | Data analysis, preprocessing, model training, and evaluation |

## 🚀 Getting Started

Follow these steps to run MindScreen locally.

### Prerequisites

- Python 3.12 recommended
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/GovindGupta03/MindScreen.git
```

### 2. Navigate to the Project Directory

```bash
cd MindScreen
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## ☁️ Deployment

MindScreen is deployed on **Streamlit Community Cloud**.

The application is connected to the GitHub repository, making it possible to maintain and update the deployed application through repository changes.

🔗 **Live Application:** [https://mindscreen.streamlit.app/](https://mindscreen.streamlit.app/)


## 🔮 Future Improvements

- Experiment with additional regression algorithms.
- Improve generalization through further model evaluation and tuning.
- Explore additional explainability techniques.
- Enhance personalized recommendation logic.
- Add more interactive visual analytics.
- Improve accessibility and application performance.

## ⚠️ Disclaimer

MindScreen is an educational machine learning project. The predictions are estimates generated by a trained model and should not be interpreted as a clinical diagnosis, medical advice, or a substitute for professional mental health assessment.

## 👨‍💻 Author

**Govind Gupta**

- GitHub: [GovindGupta03](https://github.com/GovindGupta03)
- Project: [MindScreen](https://github.com/GovindGupta03/MindScreen)
- Live Demo: [MindScreen Application](https://mindscreen.streamlit.app/)

---

⭐ If you find this project interesting, consider giving the repository a star!
