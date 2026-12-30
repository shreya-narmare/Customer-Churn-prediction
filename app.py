import pandas as pd
import joblib
from pathlib import Path

# Load dataset
files = list(Path("data").glob("*.xlsx"))
df = pd.read_excel(files[0])

print("Original Dataset Shape:", df.shape)

# Convert Total Charges to numeric
df["Total Charges"] = pd.to_numeric(
    df["Total Charges"], errors="coerce"
)

# Check missing values
print("\nMissing Values After Conversion:")
print(df.isnull().sum())

# Remove unnecessary columns
columns_to_drop = [
    "CustomerID",
    "Count",
    "Country",
    "State",
    "City",
    "Zip Code",
    "Lat Long",
    "Latitude",
    "Longitude",
    "Churn Label",
    "Churn Score",
    "Churn Reason"
]

df.drop(columns=columns_to_drop, inplace=True)

# Remove rows with missing Total Charges
df.dropna(subset=["Total Charges"], inplace=True)

print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df.isnull().sum())
print("\nData Cleaning Completed!")
# Separate features and target
X = df.drop("Churn Value", axis=1)
y = df["Churn Value"]
# Save categorical values
categorical_columns = X.select_dtypes(
    include=["object", "str"]
).columns

category_levels = {
    col: X[col].unique().tolist()
    for col in categorical_columns
}

joblib.dump(category_levels, "models/category_levels.pkl")
# Convert categorical columns into numerical columns
X = pd.get_dummies(X, drop_first=True)
joblib.dump(X.columns.tolist(), "models/model_columns.pkl")

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nData Preparation Completed!")

from sklearn.model_selection import train_test_split

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining and Testing Data:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Create improved model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        max_iter=2000,
        class_weight="balanced"
    )
)
 
# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("\nIMPROVED MODEL PERFORMANCE")
print("--------------------------")

print("Accuracy:",
      round(accuracy_score(y_test, y_pred) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

from pathlib import Path

# Create models folder if it doesn't exist
Path("models").mkdir(exist_ok=True)

# Save balanced model
joblib.dump(model, "models/churn_model.pkl")

print("\nModel saved successfully!")