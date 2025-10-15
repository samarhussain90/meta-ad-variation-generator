"""Configuration management for the ad variation application."""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Supabase Configuration
SUPABASE_URL = os.getenv("SUPABASE_URL", "https://rpkiqfolbdybuzgxbjcu.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJwa2lxZm9sYmR5YnV6Z3hiamN1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjA1NTI2ODgsImV4cCI6MjA3NjEyODY4OH0.TOiq0_zJh3rR7MRn8_Sfa855XMOkj9MCCmV-EUnXDTc")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")  # For admin operations

# Model Configuration
ANALYSIS_MODEL = "gemini-2.0-flash-exp"  # For analyzing ads
IMAGE_GEN_MODEL = "gemini-2.5-flash-image"  # For generating images

# Generation Settings
NUM_VARIATIONS = 5  # Number of variations to generate per input image
DEFAULT_ASPECT_RATIO = "1:1"  # Default aspect ratio for generated images
DEFAULT_CREDITS = 10  # Free credits for new users
CREDITS_PER_VARIATION = 1  # Credits cost per variation

# Output Configuration
OUTPUT_DIR = "output"
GENERATED_IMAGES_DIR = os.path.join(OUTPUT_DIR, "generated_images")
UPLOAD_FOLDER = os.path.join(OUTPUT_DIR, "uploads")
STORAGE_BUCKET = "ad-uploads"  # Supabase storage bucket name

# Ensure output directories exist
os.makedirs(GENERATED_IMAGES_DIR, exist_ok=True)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def validate_config():
    """Validate that all required configuration is present."""
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY not found in environment variables. "
            "Please create a .env file with your API key."
        )
    if not SUPABASE_URL:
        raise ValueError("SUPABASE_URL not found in environment variables.")
    if not SUPABASE_KEY:
        raise ValueError("SUPABASE_KEY not found in environment variables.")
    return True
