"""
Meta Ad Variation Generator - Flask Web Application with Supabase Authentication
"""
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import uuid
from datetime import datetime, timedelta
import base64
from functools import wraps
from supabase import create_client, Client
import json

# Import our modules
import config
from image_analyzer import AdAnalyzer
from variation_generator import VariationGenerator
from image_generator import AdImageGenerator

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', os.urandom(24).hex())
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = config.UPLOAD_FOLDER
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

CORS(app)

# Initialize Supabase client
supabase: Client = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)

# Initialize our AI modules
analyzer = AdAnalyzer()
variation_gen = VariationGenerator()
image_gen = AdImageGenerator()

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def require_auth(f):
    """Decorator to require authentication."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is authenticated
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Authentication required'}), 401

        token = auth_header.split(' ')[1]

        try:
            # Verify the token with Supabase
            user = supabase.auth.get_user(token)
            request.user = user.user
            return f(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': 'Invalid token', 'details': str(e)}), 401

    return decorated_function


def check_credits(user_id: str, required_credits: int) -> bool:
    """Check if user has enough credits."""
    try:
        result = supabase.table('user_profiles').select('credits').eq('id', user_id).single().execute()
        if result.data:
            return result.data['credits'] >= required_credits
        return False
    except Exception as e:
        print(f"Error checking credits: {e}")
        return False


def deduct_credits(user_id: str, amount: int):
    """Deduct credits from user account."""
    try:
        supabase.rpc('deduct_credits', {'user_uuid': user_id, 'amount': amount}).execute()

        # Log usage
        supabase.table('usage_logs').insert({
            'user_id': user_id,
            'action_type': 'generate_variations',
            'credits_used': amount
        }).execute()
    except Exception as e:
        print(f"Error deducting credits: {e}")
        raise


@app.route('/')
def index():
    """Render the main application page."""
    return render_template('index_auth.html')


@app.route('/api/signup', methods=['POST'])
def signup():
    """Handle user signup."""
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name', '')

        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400

        # Sign up the user
        auth_response = supabase.auth.sign_up({
            'email': email,
            'password': password,
            'options': {
                'data': {
                    'full_name': full_name
                }
            }
        })

        return jsonify({
            'success': True,
            'message': 'Account created successfully! Please check your email to verify your account.',
            'user': {
                'id': auth_response.user.id,
                'email': auth_response.user.email
            }
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/login', methods=['POST'])
def login():
    """Handle user login."""
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400

        # Sign in the user
        auth_response = supabase.auth.sign_in_with_password({
            'email': email,
            'password': password
        })

        # Get user profile
        profile = supabase.table('user_profiles').select('*').eq('id', auth_response.user.id).single().execute()

        return jsonify({
            'success': True,
            'session': {
                'access_token': auth_response.session.access_token,
                'refresh_token': auth_response.session.refresh_token,
                'expires_at': auth_response.session.expires_at
            },
            'user': {
                'id': auth_response.user.id,
                'email': auth_response.user.email,
                'credits': profile.data['credits'] if profile.data else 0
            }
        })

    except Exception as e:
        return jsonify({'error': 'Invalid credentials', 'details': str(e)}), 401


@app.route('/api/logout', methods=['POST'])
@require_auth
def logout():
    """Handle user logout."""
    try:
        supabase.auth.sign_out()
        return jsonify({'success': True, 'message': 'Logged out successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/profile', methods=['GET'])
@require_auth
def get_profile():
    """Get user profile."""
    try:
        user_id = request.user.id

        # Get profile
        profile = supabase.table('user_profiles').select('*').eq('id', user_id).single().execute()

        # Get recent uploads
        uploads = supabase.table('ad_uploads').select('*').eq('user_id', user_id).order('created_at', desc=True).limit(10).execute()

        return jsonify({
            'success': True,
            'profile': profile.data,
            'recent_uploads': uploads.data
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/upload', methods=['POST'])
@require_auth
def upload_file():
    """Handle file upload."""
    try:
        user_id = request.user.id

        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400

        # Generate unique filename
        file_ext = file.filename.rsplit('.', 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{file_ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)

        # Save file locally
        file.save(filepath)

        # Get file size
        file_size = os.path.getsize(filepath)

        # Save to database
        upload_record = supabase.table('ad_uploads').insert({
            'user_id': user_id,
            'original_filename': secure_filename(file.filename),
            'storage_path': filepath,
            'file_size': file_size,
            'campaign_context': request.form.get('context', ''),
            'status': 'uploaded'
        }).execute()

        return jsonify({
            'success': True,
            'upload_id': upload_record.data[0]['id'],
            'filepath': filepath,
            'filename': unique_filename
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/analyze', methods=['POST'])
@require_auth
def analyze_ad():
    """Analyze an uploaded ad."""
    try:
        user_id = request.user.id
        data = request.json

        upload_id = data.get('upload_id')
        filepath = data.get('filepath')
        context = data.get('context', '')

        if not filepath or not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404

        # Perform analysis
        print(f"Analyzing ad: {filepath}")
        analysis_result = analyzer.analyze_ad(filepath, context)

        # Save analysis to database
        analysis_record = supabase.table('ad_analyses').insert({
            'ad_upload_id': upload_id,
            'user_id': user_id,
            'raw_analysis': analysis_result['raw_analysis'],
            'visual_elements': json.dumps(analysis_result.get('parsed_insights', {}).get('visual_elements', [])),
            'color_scheme': analysis_result.get('parsed_insights', {}).get('color_scheme', ''),
            'composition': analysis_result.get('parsed_insights', {}).get('composition', ''),
            'target_audience': analysis_result.get('parsed_insights', {}).get('target_audience', ''),
            'effectiveness_factors': json.dumps(analysis_result.get('parsed_insights', {}).get('effectiveness_factors', [])),
            'variation_opportunities': json.dumps(analysis_result.get('parsed_insights', {}).get('variation_opportunities', []))
        }).execute()

        # Update upload status
        supabase.table('ad_uploads').update({'status': 'analyzed'}).eq('id', upload_id).execute()

        return jsonify({
            'success': True,
            'analysis_id': analysis_record.data[0]['id'],
            'analysis': analysis_result['raw_analysis'],
            'insights': analysis_result.get('parsed_insights', {})
        })

    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate', methods=['POST'])
@require_auth
def generate_variations():
    """Generate ad variations."""
    try:
        user_id = request.user.id
        data = request.json

        analysis_id = data.get('analysis_id')
        upload_id = data.get('upload_id')
        num_variations = int(data.get('num_variations', 3))
        aspect_ratio = data.get('aspect_ratio', '1:1')

        # Calculate credits needed
        credits_needed = num_variations * config.CREDITS_PER_VARIATION

        # Check credits
        if not check_credits(user_id, credits_needed):
            return jsonify({
                'error': f'Insufficient credits. You need {credits_needed} credits but don\'t have enough.'
            }), 402

        # Get analysis
        analysis = supabase.table('ad_analyses').select('*').eq('id', analysis_id).single().execute()

        if not analysis.data:
            return jsonify({'error': 'Analysis not found'}), 404

        # Generate variation prompts
        print(f"Generating {num_variations} variations...")
        variations = variation_gen.generate_variations(
            {'raw_analysis': analysis.data['raw_analysis']},
            num_variations=num_variations
        )

        # Create unique run directory
        run_id = datetime.now().strftime("run_%Y%m%d_%H%M%S")
        run_dir = os.path.join(config.GENERATED_IMAGES_DIR, run_id)
        os.makedirs(run_dir, exist_ok=True)

        # Generate images
        results = []
        for i, variation in enumerate(variations):
            print(f"Generating variation {i+1}/{num_variations}...")

            output_filename = f"variation_{i+1}.png"
            output_path = os.path.join(run_dir, output_filename)

            try:
                # Generate image
                result = image_gen.generate_image(
                    prompt=variation['prompt'],
                    aspect_ratio=aspect_ratio,
                    output_path=output_path
                )

                # Convert image to base64
                with open(output_path, 'rb') as img_file:
                    img_base64 = base64.b64encode(img_file.read()).decode('utf-8')

                # Save variation to database
                variation_record = supabase.table('ad_variations').insert({
                    'analysis_id': analysis_id,
                    'ad_upload_id': upload_id,
                    'user_id': user_id,
                    'variation_number': i + 1,
                    'description': variation['description'],
                    'prompt': variation['prompt'],
                    'elements': json.dumps(variation['elements']),
                    'storage_path': output_path,
                    'file_size': os.path.getsize(output_path),
                    'aspect_ratio': aspect_ratio
                }).execute()

                results.append({
                    'id': variation_record.data[0]['id'],
                    'variation_number': i + 1,
                    'description': variation['description'],
                    'image': f'data:image/png;base64,{img_base64}',
                    'path': output_path,
                    'elements': variation['elements']
                })

            except Exception as e:
                print(f"Error generating variation {i+1}: {e}")
                results.append({
                    'variation_number': i + 1,
                    'error': str(e),
                    'description': variation['description']
                })

        # Deduct credits
        deduct_credits(user_id, credits_needed)

        # Update upload status
        supabase.table('ad_uploads').update({'status': 'completed'}).eq('id', upload_id).execute()

        return jsonify({
            'success': True,
            'variations': results,
            'credits_used': credits_needed
        })

    except Exception as e:
        print(f"Generation error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/history', methods=['GET'])
@require_auth
def get_history():
    """Get user's generation history."""
    try:
        user_id = request.user.id

        # Get uploads with analyses and variations
        uploads = supabase.table('ad_uploads')\
            .select('*, ad_analyses(*, ad_variations(*))')\
            .eq('user_id', user_id)\
            .order('created_at', desc=True)\
            .limit(20)\
            .execute()

        return jsonify({
            'success': True,
            'history': uploads.data
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    # Validate configuration
    config.validate_config()

    # Run the app
    print("=" * 70)
    print("META AD VARIATION GENERATOR - WEB APP WITH AUTHENTICATION")
    print("=" * 70)
    print(f"Supabase URL: {config.SUPABASE_URL}")
    print(f"Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"Max file size: {app.config['MAX_CONTENT_LENGTH'] / 1024 / 1024}MB")
    print("=" * 70)
    print()
    print("Starting server on http://localhost:5000")
    print()

    app.run(debug=True, host='0.0.0.0', port=5000)
