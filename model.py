import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pickle

# This is a mock model trainer. 
# For a real-world scenario, you would use a comprehensive dataset of TNEA past data.
# The dataset should contain cutoff scores, communities, and the colleges they got admitted to.

# Create a dummy dataset
data = {
    'Cutoff': [199.5, 198.0, 195.0, 190.0, 185.0, 180.0, 175.0, 170.0, 160.0, 150.0, 140.0, 130.0, 120.0, 199.0, 197.5, 194.0, 188.0, 182.0, 178.0, 172.0, 165.0, 155.0, 145.0, 135.0, 125.0],
    'Community': ['OC', 'OC', 'BC', 'BC', 'MBC', 'MBC', 'SC', 'SC', 'ST', 'ST', 'BCM', 'BCM', 'SCA', 'OC', 'BC', 'BC', 'MBC', 'MBC', 'SC', 'SC', 'ST', 'ST', 'BCM', 'BCM', 'SCA'],
    'College_Tier': ['Top-Tier', 'Top-Tier', 'Top-Tier', 'Mid-Tier', 'Mid-Tier', 'Mid-Tier', 'Low-Tier', 'Low-Tier', 'Low-Tier', 'Low-Tier', 'Mid-Tier', 'Low-Tier', 'Low-Tier', 'Top-Tier', 'Top-Tier', 'Mid-Tier', 'Mid-Tier', 'Mid-Tier', 'Low-Tier', 'Low-Tier', 'Low-Tier', 'Low-Tier', 'Mid-Tier', 'Low-Tier', 'Low-Tier']
}
df = pd.DataFrame(data)

# Define features and target
X = df[['Cutoff', 'Community']]
y = df['College_Tier']

# Create a preprocessor for categorical features
categorical_features = ['Community']
one_hot_encoder = OneHotEncoder(handle_unknown='ignore')

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', one_hot_encoder, categorical_features)
    ],
    remainder='passthrough'
)

# Create the model pipeline
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', DecisionTreeClassifier(random_state=42))
])

# Train the model
model.fit(X, y)

# Save the model
with open('tnea_model.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)

print("TNEA model trained and saved as tnea_model.pkl")
