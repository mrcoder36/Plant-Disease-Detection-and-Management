# Plant Disease Detection and Management System

A Django-based web application that uses deep learning models to detect and identify plant diseases from uploaded images. The system provides disease detection, plant information, agricultural news, and management recommendations to help farmers and gardeners maintain healthy crops.

## Features

-   **Disease Detection**: Upload plant images to detect diseases using trained deep learning models
-   **Plant Information**: Access comprehensive information about various plants and their care
-   **Agricultural News**: Stay updated with the latest agricultural news and developments
-   **Hindi News Support**: Agricultural news available in Hindi for better accessibility
-   **Quick Links**: Easy access to useful agricultural resources
-   **Contact Page**: Get in touch for support and queries
-   **About Section**: Learn more about the project and its mission

## Technologies Used

-   **Backend**: Django (Python Web Framework)
-   **Machine Learning**:
    -   TensorFlow/Keras (trained_model.h5)
    -   YOLO (best.pt)
-   **Frontend**: HTML, CSS, JavaScript
-   **Database**: SQLite3
-   **File Upload**: Django Media handling

## Prerequisites

Before running this project, ensure you have the following installed:

-   Python 3.7 or higher
-   pip (Python package installer)
-   Git

## Installation Steps

1. **Clone the Repository**

    ```bash
    git clone https://github.com/mrcoder36/Plant-Disease-Detection-and-Management.git
    cd Plant-Disease-Detection-and-Management
    ```

2. **Create a Virtual Environment** (Recommended)

    ```bash
    # On Windows
    python -m venv venv
    venv\Scripts\activate

    # On macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3. **Install Required Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4. **Set Up Environment Variables**

    Create a `.env` file in the project root directory and add your API keys:

    ```bash
    # Copy the example file
    cp .env.example .env
    ```

    Then edit the `.env` file and add your actual API keys:

    ```
    GOOGLE_API_KEY=your_google_api_key_here
    NEWS_API_KEY=your_news_api_key_here
    ```

    **Where to get API keys:**

    - **Google Generative AI (Gemini)**: https://makersuite.google.com/app/apikey
    - **News API**: https://newsapi.org/register

5. **Apply Database Migrations**

    ```bash
    python manage.py migrate
    ```

6. **Create a Superuser** (Optional, for admin access)

    ```bash
    python manage.py createsuperuser
    ```

    Follow the prompts to set up admin credentials.

7. **Collect Static Files** (If needed)
    ```bash
    python manage.py collectstatic
    ```

## Running the Project

1. **Start the Development Server**

    ```bash
    python manage.py runserver
    ```

2. **Access the Application**

    - Open your web browser and navigate to: `http://127.0.0.1:8000/`
    - Admin panel: `http://127.0.0.1:8000/admin/`

3. **Using the Application**
    - Navigate to the prediction page
    - Upload an image of a plant leaf
    - The system will analyze the image and detect any diseases
    - View the results along with management recommendations

## Project Structure

```
PlantDiseaseDetection/
├── manage.py                  # Django management script
├── requirements.txt           # Project dependencies
├── db.sqlite3                # SQLite database
├── .gitignore                # Git ignore file
├── media/                    # User uploaded files
│   └── uploads/
├── static/                   # Static files (CSS, JS, images)
│   └── img/
├── PlantDiseaseDetection/    # Main project configuration
│   ├── settings.py           # Django settings
│   ├── urls.py              # URL routing
│   └── wsgi.py              # WSGI configuration
└── Prediction/               # Main application
    ├── models.py            # Database models
    ├── views.py             # View logic
    ├── forms.py             # Form definitions
    ├── urls.py              # App URL routing
    ├── model_files/         # Trained ML models
    │   ├── best.pt          # YOLO model
    │   └── trained_model.h5 # Keras model
    └── templates/           # HTML templates
        ├── predict.html
        ├── plant_info.html
        ├── news.html
        └── ...
```

## Model Files

The application uses two pre-trained models for disease detection:

-   **trained_model.h5**: TensorFlow/Keras deep learning model
-   **best.pt**: YOLO object detection model

_Note: Model files are excluded from version control due to their large size. Ensure you have the trained models in the `Prediction/model_files/` directory._

## Troubleshooting

### Common Issues

1. **Module Not Found Error**

    - Ensure all dependencies are installed: `pip install -r requirements.txt`
    - Verify virtual environment is activated

2. **Database Errors**

    - Run migrations: `python manage.py migrate`
    - Delete `db.sqlite3` and run migrations again

3. **Static Files Not Loading**

    - Run: `python manage.py collectstatic`
    - Check `STATIC_URL` and `STATIC_ROOT` in settings.py

4. **Model Files Missing**
    - Ensure model files are present in `Prediction/model_files/`
    - Download or train the models if necessary

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available for educational purposes.

## Contact

For any queries or support, please use the contact page in the application or create an issue on GitHub.

## Acknowledgments

-   Thanks to the agricultural research community for disease classification data
-   Built with Django and modern machine learning frameworks
-   Designed to help farmers and gardeners worldwide

---

**Note**: Make sure to keep your dependencies updated and follow security best practices when deploying to production.
