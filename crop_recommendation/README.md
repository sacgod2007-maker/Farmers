# CropSense — AI Crop Recommendation

A Flask web application that uses IBM Watson Machine Learning to recommend the best crop
based on soil and climate parameters.

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the Flask server
python app.py
```

Then open your browser at **http://127.0.0.1:5000**

## Input Parameters

| Field       | Description              | Unit   |
|-------------|--------------------------|--------|
| N           | Nitrogen content         | kg/ha  |
| P           | Phosphorus content       | kg/ha  |
| K           | Potassium content        | kg/ha  |
| temperature | Air temperature          | °C     |
| humidity    | Relative humidity        | %      |
| ph          | Soil pH level            | —      |
| rainfall    | Annual rainfall          | mm     |

## Output

The model returns the **recommended crop name** for the given conditions.
