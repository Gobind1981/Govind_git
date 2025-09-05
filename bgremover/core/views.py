from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from rembg import remove
from PIL import Image
import os

def home(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']
        fs = FileSystemStorage()

        # Ensure the filename is safe
        filename = fs.save(image.name, image)

        # Define file paths
        uploaded_file_path = os.path.join(settings.MEDIA_ROOT, filename)
        processed_file_name = os.path.splitext(filename)[0] + "_processed.png"
        processed_file_path = os.path.join(settings.MEDIA_ROOT, processed_file_name)

        # Open the uploaded image and remove the background
        input_image = Image.open(uploaded_file_path)
        output_image = remove(input_image)

        # Save the processed image
        output_image.save(processed_file_path)

        # Get file URLs
        uploaded_file_url = fs.url(filename)
        processed_file_url = fs.url(processed_file_name)

        return render(request, 'index.html', {
            'uploaded_file_url': uploaded_file_url,
            'processed_file_url': processed_file_url
        })

    return render(request, 'index.html')
