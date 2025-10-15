# Meta Ad Variation Generator - Web Interface 🎨

Beautiful web interface for analyzing Meta ads and generating creative variations with AI.

## 🌐 Quick Start

### Option 1: Auto Setup & Run

```bash
./run_web.sh
```

Then open your browser to **http://localhost:5000**

### Option 2: Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the web app
python app.py
```

## ✨ Features

### 🎯 Upload & Analyze
- **Drag & Drop** - Simply drag your winning ad into the browser
- **Instant Preview** - See your image before processing
- **Context Input** - Add campaign metrics (CTR, CPC, etc.)

### ⚙️ Customization Options
- **Number of Variations** - Generate 3, 5, 7, or 10 variations
- **Aspect Ratios** - Square (1:1), Landscape (16:9), Portrait (9:16), Instagram (4:5)
- **Variation Types** - Choose what to vary:
  - Clothing colors
  - Lighting styles
  - Backgrounds
  - Moods

### 📊 Beautiful Results Display
- **Detailed Analysis** - See why your ad is working
- **Visual Grid** - All variations displayed beautifully
- **Tagged Elements** - Each variation shows what was changed
- **One-Click Download** - Download any variation instantly

## 🎨 Interface Preview

The web interface includes:

1. **Upload Section** - Drag-and-drop file upload with preview
2. **Settings Panel** - Customize generation parameters
3. **Loading State** - Real-time progress updates
4. **Analysis Display** - Full ad analysis with insights
5. **Variations Grid** - Beautiful card layout of all variations
6. **Download Buttons** - Save any variation with one click

## 🚀 How to Use

1. **Upload Your Ad**
   - Drag and drop or click to browse
   - Supports PNG, JPG, WEBP (up to 16MB)

2. **Add Context** (Optional)
   - Campaign metrics: "CTR: 2.3%, CPC: $0.45"
   - Target audience info
   - Platform details

3. **Configure Settings**
   - Choose number of variations (default: 5)
   - Select aspect ratio (default: 1:1)
   - Pick variation types to apply
   - Toggle reference image usage

4. **Generate**
   - Click "Generate Variations"
   - Watch the progress (takes ~30-60 seconds)

5. **Review & Download**
   - Read the detailed analysis
   - Browse all variations
   - Download your favorites

## 📁 Project Structure

```
mastersessioncode/
├── app.py                     # Flask web application
├── templates/
│   └── index.html            # Main web interface
├── static/
│   ├── css/
│   │   └── style.css         # Beautiful modern styling
│   └── js/
│       └── app.js            # Interactive functionality
├── output/
│   ├── uploads/              # Uploaded files
│   └── run_TIMESTAMP/        # Generated variations
├── image_analyzer.py         # Analysis engine
├── variation_generator.py    # Prompt generator
└── image_generator.py        # AI image generation
```

## 🎯 API Endpoints

### `POST /upload`
Upload an ad image

**Request:**
- `file`: Image file (multipart/form-data)

**Response:**
```json
{
  "success": true,
  "filename": "20250115_143022_ad.jpg",
  "filepath": "/path/to/file"
}
```

### `POST /generate`
Generate variations

**Request:**
```json
{
  "filepath": "/path/to/uploaded/file",
  "context": "CTR: 2.3%",
  "num_variations": 5,
  "aspect_ratio": "1:1",
  "variation_types": ["clothing", "lighting"],
  "use_reference": true
}
```

**Response:**
```json
{
  "success": true,
  "analysis": "Full analysis text...",
  "variations": [
    {
      "id": 1,
      "description": "Variation 1: red clothing, warm lighting",
      "elements": {
        "clothing_color": "red",
        "lighting": "warm golden hour"
      },
      "image": "base64_encoded_image...",
      "path": "/output/run_123/variation_1.png"
    }
  ],
  "run_id": "20250115_143022",
  "output_dir": "/output/run_20250115_143022"
}
```

## 🎨 Customization

### Change Theme Colors
Edit `static/css/style.css`:

```css
:root {
    --primary: #667eea;      /* Main brand color */
    --secondary: #764ba2;    /* Accent color */
    /* ... */
}
```

### Modify Variation Logic
Edit `variation_generator.py` to add custom variation types:

```python
CUSTOM_VARIATIONS = [
    "option1", "option2", "option3"
]
```

## 🔒 Security Notes

- Maximum file upload size: 16MB
- Allowed file types: PNG, JPG, WEBP
- Files are stored in `output/uploads/`
- Generated images in timestamped folders
- API key stored securely in `.env`

## 💡 Tips

1. **Better Results** - Provide campaign context for better analysis
2. **Batch Testing** - Generate multiple variations and A/B test
3. **Reference Mode** - Keep "use reference" checked for similar variations
4. **Aspect Ratios** - Match your target platform (Instagram Story = 9:16)

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or change port in app.py
app.run(port=8000)
```

### Upload Fails
- Check file size (must be < 16MB)
- Verify file type (PNG, JPG, WEBP only)
- Ensure `output/uploads/` directory exists

### Generation Fails
- Verify API key in `.env` file
- Check internet connection
- Review console logs for errors

## 🚀 Deployment

### Local Network Access
```python
# In app.py
app.run(host='0.0.0.0', port=5000)
```
Access from other devices: `http://YOUR_IP:5000`

### Production Deployment

Use a production WSGI server:

```bash
pip install gunicorn

gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📊 Performance

- Analysis: ~2-5 seconds
- Image Generation: ~5-10 seconds per variation
- 5 variations total: ~30-60 seconds

## 🆘 Support

Issues? Check:
1. Console logs in browser (F12)
2. Terminal output from Flask
3. `output/` folder for generated files
4. API key is set correctly

## 📝 License

MIT License - Use freely for your ad campaigns!

---

**Built with Flask + Gemini AI** 🚀
