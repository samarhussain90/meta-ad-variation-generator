"""
Flask web application for Meta Ad Variation Generator.
"""
import os
import json
import base64
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from datetime import datetime
from io import BytesIO
from PIL import Image

from image_analyzer import AdAnalyzer
from variation_generator import VariationGenerator
from image_generator import AdImageGenerator
import config

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = os.path.join(config.OUTPUT_DIR, 'uploads')
app.config['SECRET_KEY'] = 'your-secret-key-change-this'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize components
analyzer = AdAnalyzer()
variation_generator = VariationGenerator()
image_generator = AdImageGenerator()

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def image_to_base64(image_path):
    """Convert image to base64 for display."""
    try:
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    except Exception as e:
        print(f"Error converting image to base64: {e}")
        return None


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload PNG, JPG, or WEBP'}), 400

    # Save the uploaded file
    filename = secure_filename(file.filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{filename}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    return jsonify({
        'success': True,
        'filename': filename,
        'filepath': filepath
    })


@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze the uploaded ad."""
    data = request.json
    filepath = data.get('filepath')
    ad_context = data.get('context', '')

    if not filepath or not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 400

    try:
        # Analyze the ad
        analysis = analyzer.analyze_ad(filepath, ad_context)

        return jsonify({
            'success': True,
            'analysis': analysis['raw_analysis'],
            'parsed_insights': analysis['parsed_insights']
        })
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/generate', methods=['POST'])
def generate():
    """Generate variations of the ad."""
    data = request.json
    filepath = data.get('filepath')
    ad_context = data.get('context', '')
    num_variations = int(data.get('num_variations', 5))
    aspect_ratio = data.get('aspect_ratio', '1:1')
    variation_types = data.get('variation_types', ['clothing', 'lighting', 'background', 'mood'])
    use_reference = data.get('use_reference', True)

    if not filepath or not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 400

    try:
        # Step 1: Analyze
        analysis = analyzer.analyze_ad(filepath, ad_context)

        # Step 2: Generate variation prompts
        variations = variation_generator.generate_variations(
            base_analysis=analysis,
            num_variations=num_variations,
            variation_types=variation_types
        )

        # Step 3: Generate images
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = os.path.join(config.OUTPUT_DIR, f"run_{timestamp}")
        os.makedirs(run_dir, exist_ok=True)

        reference_image = filepath if use_reference else None

        results = image_generator.generate_variations(
            variations=variations,
            reference_image=reference_image,
            aspect_ratio=aspect_ratio,
            output_prefix=f"run_{timestamp}/variation"
        )

        # Step 4: Prepare response with base64 images
        response_data = {
            'success': True,
            'analysis': analysis['raw_analysis'],
            'parsed_insights': analysis['parsed_insights'],
            'variations': []
        }

        for i, result in enumerate(results):
            if 'error' not in result and result.get('path'):
                img_base64 = image_to_base64(result['path'])
                response_data['variations'].append({
                    'id': result['variation_id'],
                    'description': result['variation']['description'],
                    'elements': result['variation']['elements'],
                    'image': img_base64,
                    'path': result['path']
                })
            else:
                response_data['variations'].append({
                    'id': result.get('variation_id', i + 1),
                    'description': result['variation']['description'],
                    'error': result.get('error', 'Unknown error')
                })

        # Save metadata
        metadata = {
            'timestamp': timestamp,
            'input_image': filepath,
            'ad_context': ad_context,
            'num_variations': num_variations,
            'aspect_ratio': aspect_ratio,
            'analysis': analysis,
            'variations': response_data['variations']
        }

        metadata_path = os.path.join(run_dir, 'metadata.json')
        with open(metadata_path, 'w') as f:
            # Don't save base64 images in metadata (too large)
            metadata_copy = metadata.copy()
            metadata_copy['variations'] = [
                {k: v for k, v in var.items() if k != 'image'}
                for var in metadata_copy['variations']
            ]
            json.dump(metadata_copy, f, indent=2)

        response_data['run_id'] = timestamp
        response_data['output_dir'] = run_dir

        return jsonify(response_data)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Generation failed: {str(e)}'}), 500


@app.route('/output/<path:filename>')
def serve_output(filename):
    """Serve generated images."""
    return send_from_directory(config.OUTPUT_DIR, filename)


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'})


if __name__ == '__main__':
    print("=" * 70)
    print("🚀 Meta Ad Variation Generator - Web Interface")
    print("=" * 70)
    print(f"\n📂 Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"📂 Output folder: {config.OUTPUT_DIR}")
    print(f"\n🌐 Starting server at http://localhost:5000")
    print("\nPress Ctrl+C to stop the server\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
