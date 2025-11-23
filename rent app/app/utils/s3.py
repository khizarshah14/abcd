import cloudinary
import cloudinary.uploader
from flask import current_app

def upload_file_to_s3(file, acl="public-read"):
    """
    Uploads a file to Cloudinary (replaces S3 functionality).
    Keeps the function name 'upload_file_to_s3' to avoid breaking imports.
    """
    # Configure Cloudinary
    cloudinary.config(
        cloud_name=current_app.config.get('CLOUDINARY_CLOUD_NAME'),
        api_key=current_app.config.get('CLOUDINARY_API_KEY'),
        api_secret=current_app.config.get('CLOUDINARY_API_SECRET')
    )

    try:
        # Upload the file to Cloudinary
        # file is a FileStorage object from Flask
        upload_result = cloudinary.uploader.upload(
            file,
            public_id=file.filename.split('.')[0], # Optional: use filename as public_id
            resource_type="auto"
        )
        
        # Return the secure URL
        return upload_result.get('secure_url')

    except Exception as e:
        print("Cloudinary Upload Error: ", e)
        return None
