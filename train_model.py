import pickle
from sklearn.linear_model import LinearRegression
import pandas as pd


df = pd.DataFrame({
    'area': [1200, 800, 1800],
    'bedrooms': [3, 2, 4],
    'location_Urban': [1, 0, 1],
    'location_SubUrban': [0, 1, 0],
    'price': [150000, 95000, 195000]
})

X = df[['area', 'bedrooms', 'location_Urban', 'location_SubUrban']]
y = df['price']

model = LinearRegression()
model.fit(X, y)


with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model saved as model.pkl")
