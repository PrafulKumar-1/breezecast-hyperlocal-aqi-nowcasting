import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from datetime import datetime, timedelta

# Generate synthetic data
def generate_synthetic_data(num_samples=100):
    data = {
        'timestamp': [datetime.now() - timedelta(hours=i) for i in range(num_samples)],
        'latitude': np.random.uniform(34.0, 34.1, num_samples),  # Example latitude
        'longitude': np.random.uniform(-118.2, -118.1, num_samples), # Example longitude
        'PM2.5': np.random.uniform(5, 50, num_samples),  # PM2.5 concentration
        'PM10': np.random.uniform(10, 75, num_samples), # PM10 concentration
        'O3': np.random.uniform(10, 60, num_samples),   # Ozone concentration
        'temperature': np.random.uniform(15, 30, num_samples), # Temperature (Celsius)
        'humidity': np.random.uniform(40, 80, num_samples),   # Relative humidity (%)
        'wind_speed': np.random.uniform(0, 10, num_samples)    # Wind speed (m/s)
    }
    df = pd.DataFrame(data)
    return df

# Function to calculate AQI (simplified for demonstration)
def calculate_aqi(pm25):
    if pm25 <= 12.0:
        return int((50/12.0) * pm25)
    elif pm25 <= 35.4:
        return int(((100-51)/(35.4-12.1)) * (pm25-12.1) + 51)
    elif pm25 <= 55.4:
        return int(((150-101)/(55.4-35.5)) * (pm25-35.5) + 101)
    elif pm25 <= 150.4:
        return int(((200-151)/(150.4-55.5)) * (pm25-55.5) + 151)
    elif pm25 <= 250.4:
        return int(((300-201)/(250.4-150.5)) * (pm25-150.5) + 201)
    elif pm25 <= 350.4:
        return int(((400-301)/(350.4-250.5)) * (pm25-250.5) + 301)
    elif pm25 <= 500.4:
        return int(((500-401)/(500.4-350.5)) * (pm25-350.5) + 401)
    else:
        return 500

# Main script
if __name__ == "__main__":
    # 1. Data Generation
    df = generate_synthetic_data()

    # 2. Feature Engineering (example: hour of day)
    df['hour'] = df['timestamp'].apply(lambda x: x.hour)

    # 3. AQI Calculation (target variable)
    df['AQI'] = df['PM2.5'].apply(calculate_aqi)

    # 4. Data Preprocessing
    features = ['PM2.5', 'PM10', 'O3', 'temperature', 'humidity', 'wind_speed', 'hour']
    X = df[features]
    y = df['AQI']

    # 5. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 6. Model Training (Random Forest Regressor)
    model = RandomForestRegressor(n_estimators=100, random_state=42)  # You can tune hyperparameters
    model.fit(X_train, y_train)

    # 7. Model Evaluation
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    print(f"Root Mean Squared Error: {rmse}")

    # 8. Prediction (example: predict AQI for the next hour)
    last_data_point = df.iloc[-1][features].to_dict()
    last_data_point['hour'] = (last_data_point['hour'] + 1) % 24 # next hour
    new_data = pd.DataFrame([last_data_point])
    predicted_aqi = model.predict(new_data[features])[0]
    print(f"Predicted AQI for next hour: {predicted_aqi:.2f}")