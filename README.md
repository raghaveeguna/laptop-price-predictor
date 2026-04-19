# Laptop Price Predictor

This project implements a machine learning model to predict laptop prices based on various specifications. It includes a data preprocessing pipeline, a trained model, and a simple Flask web application for interactive predictions.

## Project Structure

```
laptop-price-predictor/
│
├── app.py                  # Flask web application
├── model.pkl               # Trained machine learning model
├── requirements.txt        # Python dependencies
├── README.md               # Project README file
│
├── data/
│   └── laptop_data.csv     # Synthetic dataset for training
│
├── notebooks/
│   └── model_training.ipynb # Jupyter notebook for model exploration and training
│
├── src/
│   ├── preprocessing.py    # Data preprocessing functions
│   └── predict.py          # Prediction functions
│
├── static/                 # Static files for the web UI (CSS)
│   └── style.css
│
└── templates/
    └── index.html          # HTML template for the web UI
```

## Features

- **Data Generation**: A script to generate a synthetic dataset of laptop specifications and prices.
- **Data Preprocessing**: Functions to clean and transform raw laptop data into a format suitable for machine learning.
- **Model Training**: A script to train a Random Forest Regressor model and save it.
- **Price Prediction**: Functions to load the trained model and make predictions on new laptop data.
- **Web Application**: A Flask-based web interface to interact with the prediction model.
- **Jupyter Notebook**: An exploratory notebook for understanding the data, preprocessing steps, and model training in detail.

## Setup and Installation

To set up and run this project locally, follow these steps:

1.  **Clone the repository (if applicable):**

    ```bash
    git clone <repository_url>
    cd laptop-price-predictor
    ```

2.  **Create a virtual environment (recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Generate the dataset:**

    The `laptop_data.csv` file is generated automatically when the project is initialized. If you need to regenerate it or understand how it's created, you can refer to the `data/generate_data.py` script (which is removed after initial generation).

5.  **Train the model:**

    The `model.pkl` file is generated automatically when the project is initialized. If you need to retrain the model, you can run the `train_model.py` script (which is removed after initial training).

    Alternatively, you can run the `notebooks/model_training.ipynb` notebook to train the model interactively and explore the data.

## Running the Web Application

To start the Flask web application:

```bash
python app.py
```

The application will be accessible at `http://127.0.0.1:5000/` in your web browser.

## Usage

1.  Open your web browser and navigate to `http://127.0.0.1:5000/`.
2.  Fill in the laptop specifications in the form.
3.  Click the "Predict Price" button to get the estimated price of the laptop.

## Technologies Used

-   Python 3.x
-   Flask
-   Pandas
-   NumPy
-   Scikit-learn
-   Jupyter Notebook

## Contributing

Feel free to fork this repository, open issues, or submit pull requests. Any contributions are welcome!

## License

This project is open-source and available under the MIT License.
