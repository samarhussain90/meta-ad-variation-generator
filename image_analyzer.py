"""Analyze winning ads using Gemini to understand why they work."""
from google import genai
from google.genai import types
from PIL import Image
import config


class AdAnalyzer:
    """Analyzes winning ads to understand their effectiveness."""

    def __init__(self):
        """Initialize the analyzer with Gemini client."""
        config.validate_config()
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)

    def analyze_ad(self, image_path: str, ad_context: str = "") -> dict:
        """
        Analyze a winning ad to understand why it's working.

        Args:
            image_path: Path to the ad image
            ad_context: Optional context about the ad (campaign details, metrics, etc.)

        Returns:
            dict containing analysis results with keys:
                - visual_elements: List of key visual elements
                - color_scheme: Description of colors used
                - composition: Layout and composition analysis
                - target_audience: Inferred target audience
                - effectiveness_factors: Why the ad likely works
                - suggestions: Areas that could be varied
        """
        # Load the image
        image = Image.open(image_path)

        # Create analysis prompt - AGGRESSIVE AND DEEP
        prompt = f"""You are an expert advertising analyst. Analyze this WINNING ad with brutal honesty and creative depth.

{f'Campaign Performance: {ad_context}' if ad_context else ''}

CRITICAL ANALYSIS REQUIRED:

1. **VISUAL HOOK** - What makes someone STOP scrolling?
   - Primary subject (person/product/scene)
   - Body language, facial expression, pose
   - What emotion is being triggered?
   - Eye-catching elements

2. **COMPOSITION & FRAMING**
   - Camera angle (eye-level, high, low, dutch angle?)
   - Rule of thirds, symmetry, or chaos?
   - Foreground/background relationship
   - Negative space usage
   - What guides the eye flow?

3. **COLOR PSYCHOLOGY**
   - Dominant colors and their emotional impact
   - Contrast ratios (high/low)
   - Color temperature (warm/cool)
   - How colors drive action

4. **LIGHTING & ATMOSPHERE**
   - Natural vs artificial lighting
   - Hard vs soft shadows
   - Time of day feel
   - Mood created (energetic/calm/mysterious/urgent)

5. **SUBJECT DETAILS** (if people present)
   - Age, gender, ethnicity, body type
   - Clothing style (casual/formal/athletic/trendy)
   - Activity/action being performed
   - Props or objects in hands
   - Environment interaction

6. **ENVIRONMENTAL CONTEXT**
   - Indoor/outdoor
   - Specific location type (gym, office, home, street, nature)
   - Season/weather indicators
   - Cultural/lifestyle signals

7. **TEXT & MESSAGING** (if present)
   - Headline/body copy
   - Font style and size
   - Text placement and integration
   - Call-to-action strength

8. **UNIQUE DIFFERENTIATORS**
   - What makes this ad DIFFERENT from competitors?
   - Unexpected elements
   - Pattern interrupts

9. **DEEP VARIATION OPPORTUNITIES** - BE BOLD:

   DRAMATIC SHIFTS (not just clothing color):
   - **Subject Transformation**: Different person archetype (athlete→business person, young→mature, solo→group)
   - **Action Changes**: Standing→Running, Sitting→Dancing, Static→Dynamic movement
   - **Perspective Shifts**: Close-up→Wide shot, Eye-level→Bird's eye view, Front→Profile/Back
   - **Environment Overhaul**: Indoor→Outdoor, Urban→Nature, Modern→Vintage setting
   - **Emotional Pivot**: Happy→Intense, Calm→Energetic, Serious→Playful
   - **Style Revolution**: Photorealistic→Artistic, Bright→Moody, Minimal→Maximal
   - **Compositional Remix**: Centered→Off-center, Portrait→Landscape orientation, Single→Multiple subjects
   - **Time/Season Shift**: Day→Night, Summer→Winter, Morning→Evening
   - **Cultural Context**: Change the lifestyle signals, location indicators, or demographic appeal

Be SPECIFIC and AGGRESSIVE with suggestions. Think like a creative director pushing boundaries."""

        response = self.client.models.generate_content(
            model=config.ANALYSIS_MODEL,
            contents=[prompt, image]
        )

        analysis_text = response.text

        # Parse the analysis into structured format
        return {
            "raw_analysis": analysis_text,
            "image_path": image_path,
            "parsed_insights": self._parse_analysis(analysis_text)
        }

    def _parse_analysis(self, analysis_text: str) -> dict:
        """Parse the analysis text into structured insights."""
        # Simple parsing - looks for key sections
        insights = {
            "visual_elements": [],
            "color_scheme": "",
            "composition": "",
            "target_audience": "",
            "effectiveness_factors": [],
            "variation_opportunities": []
        }

        # This is a basic parser - you can make it more sophisticated
        lines = analysis_text.split('\n')
        current_section = None

        for line in lines:
            line = line.strip()
            if 'visual elements' in line.lower():
                current_section = 'visual_elements'
            elif 'color scheme' in line.lower():
                current_section = 'color_scheme'
            elif 'composition' in line.lower():
                current_section = 'composition'
            elif 'target audience' in line.lower():
                current_section = 'target_audience'
            elif 'effectiveness' in line.lower():
                current_section = 'effectiveness_factors'
            elif 'variation' in line.lower():
                current_section = 'variation_opportunities'
            elif line and current_section:
                if current_section in ['visual_elements', 'effectiveness_factors', 'variation_opportunities']:
                    if line.startswith('-') or line.startswith('*'):
                        insights[current_section].append(line.lstrip('-*').strip())
                else:
                    insights[current_section] += line + " "

        return insights


if __name__ == "__main__":
    # Example usage
    analyzer = AdAnalyzer()

    # Test with an image
    result = analyzer.analyze_ad(
        "path/to/your/ad.jpg",
        ad_context="Facebook ad campaign, 2.3% CTR, $0.45 CPC"
    )

    print("Analysis Results:")
    print("=" * 50)
    print(result["raw_analysis"])
