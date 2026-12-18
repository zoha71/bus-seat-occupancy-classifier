 #  Bus Seat Occupancy Classifier

An interactive Machine Learning application that predicts bus occupancy levels based on trip-related factors and helps determine the appropriate number of buses required for a journey.

The application uses historical bus trip data to classify expected occupancy into **Low, Medium, and High** categories, providing recommendations to support better public transportation planning.

##  Features

- **Occupancy Prediction:** Predicts bus occupancy levels using a trained Machine Learning model.
- **Route Selection:** Supports Main, Feeder, and Express routes.
- **Day-Based Analysis:** Considers Weekdays, Weekends, and Holidays.
- **Time-Based Prediction:** Uses the selected hour of the day as an input.
- **Weather Consideration:** Takes rainy weather conditions into account.
- **Festival Detection:** Considers whether a trip takes place on a festival day.
- **Bus Recommendations:** Suggests the number of buses based on predicted occupancy.
- **Model Confidence:** Displays prediction probabilities for Low, Medium, and High occupancy.
- **Interactive Dashboard:** Provides a simple and user-friendly interface built with Streamlit.

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and preprocessing |
| Scikit-learn | Machine Learning model support |
| Joblib | Saving and loading the trained model |
| Streamlit | Interactive web application |
| Jupyter Notebook | Model development and experimentation |

##  Project Structure

```text
bus-seat-occupancy-classifier/
│
├── .streamlit/                # Streamlit configuration
│
├── app.py                     # Main Streamlit application
│
├── bus_model.pkl              # Trained ML model
│
├── bus_occupancy_ml.ipynb     # Model development notebook
│
├── bus_trips.csv              # Training dataset
│
├── test_table.csv             # Testing dataset
│
├── .gitignore                 # Git ignore configuration
│
└── README.md                  # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zoha71/bus-seat-occupancy-classifier.git
```

### 2. Navigate to the project directory

```bash
cd bus-seat-occupancy-classifier
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install streamlit pandas scikit-learn joblib
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 💻 How It Works

The application takes the following inputs:

| Input Feature | Description |
|---|---|
| Route Type | Main, Feeder, or Express |
| Hour | Hour of the day (5–23) |
| Day Type | Weekday, Weekend, or Holiday |
| Festival Flag | Indicates whether it is a festival day |
| Rain Flag | Indicates whether it is raining |

Based on these inputs, the trained model predicts one of three occupancy levels:

| Occupancy Level | Recommendation |
|---|---|
| 🟢 Low | Regular service is enough. |
| 🟡 Medium | Add one extra bus. |
| 🔴 High | Add two extra buses. |

The application also displays the model's prediction probabilities through a bar chart.

## 📊 Machine Learning Workflow

1. **Data Collection:** Load historical bus trip data from the CSV dataset.
2. **Data Preprocessing:** Prepare the input features for model training.
3. **Model Training:** Train a Machine Learning classification model using the prepared data.
4. **Model Evaluation:** Evaluate the model using testing data.
5. **Model Serialization:** Save the trained model using Joblib.
6. **Deployment:** Load the saved model into the Streamlit application.
7. **Prediction:** Generate occupancy predictions based on user-provided trip details.

##  Project Objective

The main objective of this project is to demonstrate how Machine Learning can be used to support public transportation planning.

By predicting expected bus occupancy, the application aims to help transportation planners:

- Allocate buses more efficiently.
- Anticipate passenger demand.
- Reduce overcrowding during busy periods.
- Improve public transportation resource planning.

##  Future Improvements

- Integrate real-time passenger counting using computer vision.
- Incorporate GPS and live bus tracking.
- Use real-world transportation datasets.
- Add interactive occupancy trends and analytics.
- Improve predictions using additional passenger demand features.
- Deploy the application to a cloud platform.

##  Author

**Zoha Shaikh**

GitHub: [@zoha71](https://github.com/zoha71)


*Built with Python, Machine Learning, and Streamlit.*
