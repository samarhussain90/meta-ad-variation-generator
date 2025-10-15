# Meta Ad Variation Generator

Automatically analyze your winning Meta ads and generate creative variations using Google's Gemini AI.

## 🎯 What It Does

1. **Analyzes** your winning ads to understand why they work
2. **Generates** intelligent variation prompts (different colors, lighting, backgrounds, moods)
3. **Creates** 5 high-quality image variations using Gemini's image generation
4. **Maintains** the core elements that make your ad successful

## 🌐 Web Interface (Recommended)

**Beautiful web UI for easy ad generation!**

```bash
./run_web.sh
```

Then open **http://localhost:5000** in your browser.

See [WEB_README.md](WEB_README.md) for full web interface documentation.

## 🚀 Quick Start (Command Line)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Pipeline

```bash
python main.py path/to/your/winning-ad.jpg --context "CTR: 2.3%, CPC: $0.45"
```

That's it! The script will:
- Analyze why your ad is working
- Generate 5 creative variations
- Save all images to the `output/` directory

## 📋 Requirements

- Python 3.8+
- Gemini API key (already configured in `.env`)

## 🎨 Usage Examples

### Basic Usage
```bash
python main.py my-winning-ad.jpg
```

### With Campaign Context
```bash
python main.py ad.jpg --context "Facebook ad, 2.3% CTR, $0.45 CPC, targeting 25-34"
```

### Generate 10 Variations
```bash
python main.py ad.jpg --num-variations 10
```

### Different Aspect Ratio (Instagram Story)
```bash
python main.py ad.jpg --aspect-ratio 9:16
```

### Only Vary Specific Elements
```bash
python main.py ad.jpg --variation-types clothing lighting
```

### Generate from Scratch (No Reference Image)
```bash
python main.py ad.jpg --no-reference
```

## 🎛️ Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `input_image` | Path to your winning ad | Required |
| `--context` | Campaign context/metrics | Empty |
| `--num-variations` | Number of variations | 5 |
| `--aspect-ratio` | Image aspect ratio | 1:1 |
| `--variation-types` | Types to vary | clothing, lighting, background, mood |
| `--no-reference` | Generate without reference | False |

## 📁 Output Structure

```
output/
└── run_20250115_143022/
    ├── metadata.json          # Full analysis and settings
    ├── variation_1.png        # Generated variation 1
    ├── variation_2.png        # Generated variation 2
    ├── variation_3.png        # Generated variation 3
    ├── variation_4.png        # Generated variation 4
    └── variation_5.png        # Generated variation 5
```

## 🔧 Programmatic Usage

```python
from main import AdVariationPipeline

pipeline = AdVariationPipeline()

results = pipeline.run(
    input_image_path="my-ad.jpg",
    ad_context="High-performing ad, 3.1% CTR",
    num_variations=5,
    aspect_ratio="1:1"
)

# Access results
print(results['analysis']['raw_analysis'])
for result in results['results']:
    print(f"Saved to: {result['path']}")
```

## 🎨 Variation Types

The generator can vary:

- **Clothing**: Colors and styles (red, blue, casual, formal, etc.)
- **Lighting**: Mood and quality (golden hour, studio, natural, etc.)
- **Background**: Settings and environments (minimal, outdoor, urban, etc.)
- **Mood**: Overall atmosphere (energetic, calm, professional, etc.)

## 📊 Metadata

Each run saves a `metadata.json` file containing:

```json
{
  "timestamp": "20250115_143022",
  "input_image": "ad.jpg",
  "analysis": {
    "raw_analysis": "Detailed analysis of why the ad works...",
    "parsed_insights": {...}
  },
  "variations": [
    {
      "variation_id": 1,
      "description": "Variation 1: red clothing, warm lighting...",
      "elements": {
        "clothing_color": "red",
        "lighting": "warm golden hour lighting",
        ...
      },
      "output_path": "output/run_20250115_143022/variation_1.png"
    }
  ]
}
```

## 🔐 Security Note

Your API key is stored in `.env` and is already configured. The `.gitignore` file ensures it won't be committed to version control.

**Important**: Never share your API key publicly or commit it to repositories.

## 💡 Tips for Best Results

1. **Use High-Quality Input Images**: Better input = better variations
2. **Provide Context**: Campaign metrics help the AI understand what's working
3. **Iterate**: Run multiple times with different variation types
4. **Test Systematically**: Generate variations in batches and A/B test them

## 📈 Pricing

Gemini image generation costs approximately **$0.04 per image**:
- Each image = 1290 tokens
- $30 per 1M tokens
- 5 variations = ~$0.20 per run

## 🛠️ Advanced Configuration

Edit `config.py` to customize:

```python
NUM_VARIATIONS = 10              # Default number of variations
DEFAULT_ASPECT_RATIO = "16:9"    # Default aspect ratio
ANALYSIS_MODEL = "gemini-2.0-flash-exp"
IMAGE_GEN_MODEL = "gemini-2.5-flash-image"
```

## 🤝 Support

For issues or questions:
1. Check the Gemini API docs: https://ai.google.dev/gemini-api/docs/image-generation
2. Review the error messages in the console
3. Check the `metadata.json` file for detailed run information

## 📝 License

MIT License - Feel free to use this for your ad campaigns!

---

**Built with Google Gemini** 🚀
