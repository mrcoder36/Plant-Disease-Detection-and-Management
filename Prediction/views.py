# from django.shortcuts import render
# from django.http import JsonResponse
# from django.core.files.storage import FileSystemStorage
# import tensorflow as tf
# from keras.preprocessing import image
# import numpy as np
# import os
# import cv2
# import os

# from ultralytics import YOLO
# from django.core.files.base import ContentFile
# from django.core.files.storage import default_storage

# def home(request):
#     return rend er(request, 'home.html')

# *** CNN ***
# cnn_model_path = os.path.join(os.path.dirname(__file__), 'model_files/trained_model.h5')
# cnn_model = tf.keras.models.load_model(model_path)

# class_names = [
#     'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
#     'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy',
#     'Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot', 'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight',
#     'Corn_(maize)___healthy', 'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
#     'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
#     'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 'Potato___Late_blight',
#     'Potato___healthy', 'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch',
#     'Strawberry___healthy', 'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold',
#     'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites_Two-spotted_spider_mite', 'Tomato___Target_Spot',
#     'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
# ]

# def cnn_predict(request):
#     if request.method == 'POST' and request.FILES.get('image'): 
#         uploaded_file = request.FILES['image']
#         fs = FileSystemStorage()
#         filename = fs.save(uploaded_file.name, uploaded_file)
#         file_url = fs.url(filename)

#         # Load and preprocess the image
#         img_path = f'.{file_url}'  # Image path after upload
#         img = cv2.imread(img_path)
#         img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convert the image from BGR to RGB

#         # Resize the image to match the model input (128x128 in your case)
#         img = cv2.resize(img, (128, 128))

#         # Convert the image to an array and preprocess it
#         img_array = image.img_to_array(img)
#         img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension

#         # Make prediction using the model
#         prediction = model.predict(img_array)
#         result_index = np.argmax(prediction)  # Get the index of the highest probability

#         # Map the prediction to a class name
#         model_prediction = class_names[result_index]

#         # Display the prediction on the template
#         context = {
#             'file_url': file_url,
#             'model_prediction': model_prediction,
#             'confidence': float(prediction[0][result_index]),
#         }

#         return render(request, 'predict.html', context)

#     return render(request, 'predict.html')  # If it's a GET request, just render the page


# # *** YOLO ***
# import os
# from django.shortcuts import render
# from django.core.files.storage import FileSystemStorage
# from PIL import Image
# from ultralytics import YOLO
# from django.core.files.storage import default_storage
# from django.core.files.base import ContentFile
# from django.conf import settings 

# # Load YOLO model (ensure correct path)
# model_path = os.path.join(os.path.dirname(__file__), 'model_files/best.pt')
# model = YOLO(model_path)  # No 'force_reload'

# # def predict(request):
#     # if request.method == 'POST' and request.FILES['image']:
#     #     uploaded_file = request.FILES['image']
#     #     fs = FileSystemStorage(location='media/uploads/')
#     #     filename = fs.save(uploaded_file.name, uploaded_file)
#     #     file_url = fs.url(filename)

#         # Load image for prediction
#         # img_path = os.path.join('media/uploads', filename)

#         # Run YOLO prediction
#         # results = model(img_path)

#         # Extract top prediction (YOLOv8 format)
#         # if results and results[0].probs:
#         #     top_index = results[0].probs.top1  # Get highest confidence index
#         #     disease_name = model.names[top_index]
#         #     confidence = round(float(results[0].probs.top1conf) * 100, 2)  # ✅ Fix

#         # else:
#         #     disease_name = "No Disease Detected"
#         #     confidence = 0.0

#         # Pass result to template
#     #     return render(request, 'predict.html', {
#     #         'file_url': file_url,
#     #         'model_prediction': disease_name,
#     #         'confidence': confidence
#     #     })

#     # return render(request, 'predict.html')


# def predict(request):
#     file_url = None  # Initialize file_url

#     if request.method == 'POST' and request.FILES.get('image'):
#         uploaded_file = request.FILES['image']
#         file_name = uploaded_file.name  # Get original filename
        
#         # Save file to MEDIA_ROOT/uploads/ (avoid saving in "media/media/")
#         save_path = os.path.join("uploads", file_name)  
#         file_path = default_storage.save(save_path, ContentFile(uploaded_file.read()))

#         # Get full path for model prediction
#         full_file_path = os.path.join(settings.MEDIA_ROOT, file_path)

#         # Ensure file URL is correct (for displaying in HTML)
#         file_url = f"{settings.MEDIA_URL}{file_path}"

#         # Run YOLO classification
#         results = model(full_file_path, conf=0.6)
#         top_prediction = results[0].probs.top1
#         class_name = results[0].names[top_prediction]
#         confidence = results[0].probs.data[top_prediction].item()

#         # Pass data to template
#         context = {
#             'model_prediction': class_name,
#             'confidence': round(confidence, 2),
#             'file_url': file_url,  # Corrected file URL for display
#         }
#         return render(request, 'predict.html', context)

#     return render(request, 'predict.html', {'file_url': file_url})

# # *** Pages ***

# def about(request):
#     return render(request,'about.html') 

# def contact(request):
#     return render(request,'contact.html') 

# import requests
# # from django.shortcuts import render

# def news(request):
#     API_KEY = "36368c8c79fb41f8ae028660bbc06fc1"  # Your API Key
#     url = f"https://newsapi.org/v2/everything?q=indian+agriculture&language=en&apiKey={API_KEY}"
        
#     response = requests.get(url)
#     data = response.json()

#     articles = data.get("articles", [])  # Fetch articles list from API

#     return render(request, 'news.html', {'news': articles})
    

# def hindi_news(request):
#     API_KEY = "36368c8c79fb41f8ae028660bbc06fc1"  # Your API Key
#     url = f"https://newsapi.org/v2/everything?q=कृषि OR खेती OR किसान&language=hi&apiKey={API_KEY}"
    
#     response = requests.get(url)
#     data = response.json()

#     articles = data.get("articles", [])  # Fetch articles list from API

#     return render(request, 'news.html', {'news': articles})


# def plant_info(request):
#     return render(request,'plant_info.html')

# def is_leaf_image(image_path):
#     """Check if an image has leaf-like characteristics using edge detection"""
#     img = cv2.imread(image_path)
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     edges = cv2.Canny(gray, 50, 150)  # Apply edge detection
#     edge_ratio = np.sum(edges > 0) / edges.size  # Ratio of edges in the image

#     return edge_ratio > 0.05

import os
import requests
import numpy as np
import cv2
import google.generativeai as genai
from django.shortcuts import render, redirect
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.conf import settings
from ultralytics import YOLO
from django.contrib import messages
from .forms import ContactForm
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# Load YOLO model
model_path = os.path.join(os.path.dirname(__file__), 'model_files/best.pt')
model = YOLO(model_path)

# Get API key from environment variable
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set")
print(f"Using API Key: {api_key[:10]}...")  # Debugging (partial key only)

genai.configure(api_key=api_key)

def get_disease_solution(disease_name):
    """ Calls Gemini AI to get disease info and solution """
    
    model = genai.GenerativeModel("gemini-1.5-pro")
    # print(f"Received Disease Name: {disease_name}")  # Debugging


    # prompt = f"What are the symptoms and treatments for {disease_name} in plants? Provide a short 3-4 line summary."
    # disease_info_prompt = f"What are the symptoms and causes of {disease_name} in plants? Provide a short 3 to  4 line summary"
    # disease_solution_prompt = f"What are the treatments for {disease_name} in plants? Provide a short 3 to 4 line summary"
    # disease_info_prompt = f"Briefly list the key symptoms and causes of {disease_name} in plants in **under 30 words**."
    disease_info_prompt = f"List the key symptoms of {disease_name} in plants first, then mention its causes on a new line. Keep it under 30 words."
    disease_solution_prompt = f"Provide a **short and direct** treatment method for {disease_name} in plants in **under 30 words**."
    

    try:
        disease_info = model.generate_content(disease_info_prompt).text
        disease_solution = model.generate_content(disease_solution_prompt).text
        # print("AI Response:", response.text)  # Debugging
        return {"disease_info": disease_info, "disease_solution": disease_solution}

    except Exception as e:
        # print("Error:", e)  # Debugging
        return f"No solution available due to an error: {e}"


def predict(request):
    file_url = None  
    disease_solution = None  

    if request.method == 'POST' and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        file_name = uploaded_file.name  

        # Save file to MEDIA_ROOT/uploads/
        save_path = os.path.join("uploads", file_name)
        file_path = default_storage.save(save_path, ContentFile(uploaded_file.read()))

        # Get full path for YOLO model
        full_file_path = os.path.join(settings.MEDIA_ROOT, file_path)

        # Ensure file URL is correct (for displaying in HTML)
        file_url = f"{settings.MEDIA_URL}{file_path}"

        try:
            results = model(full_file_path, conf=0.6)
            top_prediction = results[0].probs.top1
            class_name = results[0].names[top_prediction]
            confidence = round(results[0].probs.data[top_prediction].item(), 2)
            
            # Breaking Class Name
            
            if "___" in class_name:
                plant_name, disease_name = class_name.split("___")
                plant_name = plant_name.replace("_", " ").title()  # Convert to title case
                disease_name = disease_name.replace("_", " ").title()  # Convert to title case
            else:
                plant_name = "Unknown"
                disease_name = class_name.replace("_", " ").title()
            
            # Fetch disease info & solution in a single call
            disease_data = get_disease_solution(class_name)
            disease_info = disease_data["disease_info"]
            disease_solution = disease_data["disease_solution"]

        except Exception as e:
            class_name = "Prediction Error"
            plant_name = "Error"
            disease_name = "Prediction Failed"
            confidence = 0.0
            disease_info = "There was an error processing the image."
            disease_solution = "There was an error processing the image."

        context = {
            'model_prediction': class_name,
            'plant_name': plant_name,
            'disease_name': disease_name,
            'confidence': confidence,
            'file_url': file_url,
            'disease_info': disease_info,
            'disease_solution': disease_solution,  
}
        return render(request, 'predict.html', context)
        

    return render(request, 'predict.html', {'file_url': file_url})


def about(request):
    return render(request, 'about.html')



def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            messages.success(request, "Your message has been sent successfully!")
            return redirect("contact")  # Redirect to the same page after submission
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})




def news(request):
    API_KEY = os.getenv('NEWS_API_KEY')
    if not API_KEY:
        return render(request, 'news.html', {'news': [], 'error': 'News API key not configured'})

    # URL for English news related to Indian agriculture
    url_english = f"https://newsapi.org/v2/everything?q=indian+agriculture&language=en&apiKey={API_KEY}"
    response_english = requests.get(url_english)
    data_english = response_english.json()
    articles_english = data_english.get("articles", [])

    # Define the keywords to filter English news
    filter_keywords_english = ['plant disease', 'crop disease', 'farmer']

    # Filter English articles based on the defined keywords
    filtered_english_articles = [
        article for article in articles_english 
        if any(keyword.lower() in (article['title'] + article['description']).lower() for keyword in filter_keywords_english)
    ]
    return render(request, 'news.html', {'news': filtered_english_articles})



def hindi_news(request):
    API_KEY = os.getenv('NEWS_API_KEY')
    if not API_KEY:
        return render(request, 'hindi_news.html', {'news': [], 'error': 'News API key not configured'})

    # URL for Hindi news related to Indian agriculture
    url_hindi = f"https://newsapi.org/v2/everything?q=कृषि OR खेती OR किसान&language=hi&apiKey={API_KEY}"
    response_hindi = requests.get(url_hindi)
    data_hindi = response_hindi.json()
    articles_hindi = data_hindi.get("articles", [])

    # Define the keywords to filter Hindi news
    filter_keywords_hindi = ['फसल', 'पौधे की बीमारी', 'फसल रोग']

    # Filter Hindi articles based on the defined keywords
    filtered_hindi_articles = [
        article for article in articles_hindi
        if any(keyword in (article['title'] + article['description']) for keyword in filter_keywords_hindi)
    ]
    return render(request, 'hindi_news.html', {'news': filtered_hindi_articles})

def plant_info(request):
    return render(request, 'plant_info.html')

def quick_links(request):
    return render(request, 'quick_links.html')


def is_leaf_image(image_path):
    """Check if an image has leaf-like characteristics using edge detection"""
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    edge_ratio = np.sum(edges > 0) / edges.size  
    return edge_ratio > 0.05  
