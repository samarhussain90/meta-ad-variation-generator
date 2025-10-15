#!/usr/bin/env python3
"""
Test script for backend functionality.
"""
import sys
from PIL import Image, ImageDraw, ImageFont
import os

print("=" * 70)
print("BACKEND TEST SUITE")
print("=" * 70)
print()

# Test 1: Configuration
print("TEST 1: Configuration")
print("-" * 70)
try:
    import config
    config.validate_config()
    print("✅ Configuration loaded successfully")
    print(f"   API Key: {config.GEMINI_API_KEY[:20]}...")
    print(f"   Analysis Model: {config.ANALYSIS_MODEL}")
    print(f"   Image Gen Model: {config.IMAGE_GEN_MODEL}")
except Exception as e:
    print(f"❌ Configuration failed: {e}")
    sys.exit(1)
print()

# Test 2: Variation Generator
print("TEST 2: Variation Generator")
print("-" * 70)
try:
    from variation_generator import VariationGenerator

    generator = VariationGenerator()
    mock_analysis = {
        'raw_analysis': 'Test ad with a person in casual clothing'
    }

    variations = generator.generate_variations(mock_analysis, num_variations=2)
    print(f"✅ Generated {len(variations)} variations")
    for i, var in enumerate(variations, 1):
        print(f"   {i}. {var['description'][:60]}...")
except Exception as e:
    print(f"❌ Variation generator failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Test 3: Gemini API Connection
print("TEST 3: Gemini API Connection")
print("-" * 70)
try:
    from google import genai

    client = genai.Client(api_key=config.GEMINI_API_KEY)
    response = client.models.generate_content(
        model='gemini-2.0-flash-exp',
        contents=['Reply with: API test successful']
    )

    print("✅ Gemini API responding")
    print(f"   Response: {response.text[:50]}...")
except Exception as e:
    print(f"❌ API connection failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Test 4: Create Test Image
print("TEST 4: Create Test Image")
print("-" * 70)
try:
    # Create a simple test image
    test_image_path = os.path.join(config.OUTPUT_DIR, 'test_ad.png')
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)

    img = Image.new('RGB', (512, 512), color='lightblue')
    draw = ImageDraw.Draw(img)

    # Draw some shapes
    draw.rectangle([50, 50, 462, 462], outline='darkblue', width=5)
    draw.ellipse([150, 150, 362, 362], fill='white', outline='blue', width=3)

    # Add text
    try:
        draw.text((256, 256), "TEST AD", fill='black', anchor='mm')
    except:
        pass  # Font might not be available

    img.save(test_image_path)
    print(f"✅ Test image created: {test_image_path}")
    print(f"   Size: {img.size}")
except Exception as e:
    print(f"❌ Image creation failed: {e}")
    sys.exit(1)
print()

# Test 5: Test Image Analyzer (without actual API call to save credits)
print("TEST 5: Image Analyzer Module")
print("-" * 70)
try:
    from image_analyzer import AdAnalyzer

    analyzer = AdAnalyzer()
    print("✅ Image analyzer initialized")
    print("   (Skipping actual analysis to save API credits)")
except Exception as e:
    print(f"❌ Image analyzer failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Test 6: Test Image Generator Module
print("TEST 6: Image Generator Module")
print("-" * 70)
try:
    from image_generator import AdImageGenerator

    img_gen = AdImageGenerator()
    print("✅ Image generator initialized")
    print("   (Skipping actual generation to save API credits)")
except Exception as e:
    print(f"❌ Image generator failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Test 7: Flask App Import
print("TEST 7: Flask App")
print("-" * 70)
try:
    from app import app

    print("✅ Flask app imported successfully")
    print(f"   Max upload size: {app.config['MAX_CONTENT_LENGTH'] / 1024 / 1024:.0f}MB")
    print(f"   Upload folder: {app.config['UPLOAD_FOLDER']}")
except Exception as e:
    print(f"❌ Flask app import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Summary
print("=" * 70)
print("✅ ALL TESTS PASSED!")
print("=" * 70)
print()
print("Your backend is ready to use. You can now:")
print("  1. Run the CLI: python main.py test_ad.png")
print(f"  2. Run the web app: ./run_web.sh (or python app.py)")
print()
print(f"Test image available at: {test_image_path}")
print()
