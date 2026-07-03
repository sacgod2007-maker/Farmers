from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "rS6dyTxZCNY1vWbN50Yoj6rYrItTRESIccRQ46e0jfr8"
DEPLOYMENT_URL = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/019f2121-2c19-715a-8627-d57a418b0bd4/predictions?version=2021-05-01"

def get_iam_token():
    token_response = requests.post(
        'https://iam.cloud.ibm.com/identity/token',
        data={
            "apikey": API_KEY,
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey"
        }
    )
    token_response.raise_for_status()
    return token_response.json()["access_token"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        N           = float(data["N"])
        P           = float(data["P"])
        K           = float(data["K"])
        temperature = float(data["temperature"])
        humidity    = float(data["humidity"])
        ph          = float(data["ph"])
        rainfall    = float(data["rainfall"])

        token = get_iam_token()

        payload_scoring = {
            "input_data": [
                {
                    "fields": ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"],
                    "values": [[N, P, K, temperature, humidity, ph, rainfall]]
                }
            ]
        }

        response = requests.post(
            DEPLOYMENT_URL,
            json=payload_scoring,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        )
        response.raise_for_status()
        result = response.json()

        # Extract prediction label from Watson ML response
        predictions = result.get("predictions", [])
        if predictions:
            values = predictions[0].get("values", [])
            if values:
                label = values[0][0] if isinstance(values[0], list) else values[0]
                return jsonify({"success": True, "crop": str(label)})

        return jsonify({"success": False, "error": "No prediction returned from model."})

    except requests.exceptions.HTTPError as e:
        return jsonify({"success": False, "error": f"API error: {e.response.status_code} - {e.response.text}"}), 500
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
