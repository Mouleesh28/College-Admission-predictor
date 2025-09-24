from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load the dataset from the CSV file
try:
    # Read the CSV with headers
    df = pd.read_csv("tnea_data.csv")

    # Standardize column names
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    # Ensure cutoff is numeric
    if "Cutoff_2024" in df.columns:
        df["Cutoff_2024"] = pd.to_numeric(df["Cutoff_2024"], errors="coerce")
    else:
        print("⚠️ Column 'Cutoff_2024' not found in CSV.")

    # Debug info
    print("✅ CSV Loaded Successfully!")
    print("Columns:", df.columns.tolist())
    print("Unique communities:", df["Community"].unique())
    print("Cutoff range:", df["Cutoff_2024"].min(), "-", df["Cutoff_2024"].max())

except FileNotFoundError:
    print("❌ Error: tnea_data.csv not found. Make sure it's in the same directory as app.py.")
    df = pd.DataFrame()  # fallback empty dataframe


@app.route("/")
def index():
    """Renders the main page with the input form."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """Filters colleges from the dataframe and shows results."""
    try:
        # 1. Get user input
        user_cutoff = float(request.form["cutoff"])
        community = request.form["community"].strip().lower()

        if not df.empty:
            # 2. Filter colleges (case-insensitive, allow partial match)
            predicted_colleges = df[
                df["Community"].str.strip().str.lower().str.contains(community) &
                (df["Cutoff_2024"].notna()) &
                (df["Cutoff_2024"] <= user_cutoff)
            ].sort_values(by="Cutoff_2024", ascending=False)

            # 3. If no colleges match, suggest nearest ones above cutoff
            if predicted_colleges.empty:
                print("⚠️ No exact matches, fetching nearest higher cutoff colleges...")
                predicted_colleges = df[
                    df["Community"].str.strip().str.lower().str.contains(community) &
                    (df["Cutoff_2024"].notna()) &
                    (df["Cutoff_2024"] > user_cutoff)
                ].sort_values(by="Cutoff_2024", ascending=True).head(10)
        else:
            predicted_colleges = pd.DataFrame()

        # Debugging
        print(f"User cutoff: {user_cutoff}")
        print(f"Community entered: {community}")
        print(f"Filtered colleges count: {len(predicted_colleges)}")

        # 4. Render results page
        return render_template(
            "result.html",
            cutoff=round(user_cutoff, 2),
            community=community.upper(),
            colleges=predicted_colleges.to_dict(orient="records")
        )

    except Exception as e:
        error_message = f"An application error occurred: {e}"
        print(error_message)
        return render_template(
            "result.html",
            colleges=[],
            cutoff="Error",
            community=error_message
        )


if __name__ == "__main__":
    app.run(debug=True)
