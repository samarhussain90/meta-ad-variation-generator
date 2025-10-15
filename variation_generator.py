"""Generate DRAMATIC variations of ad prompts based on analysis insights."""
import random
from typing import List, Dict


class VariationGenerator:
    """Generates dramatically different variations of ad prompts for image generation."""

    # SUBJECT TRANSFORMATIONS
    SUBJECT_ARCHETYPES = [
        "young professional in their 20s",
        "mature business executive in their 40s",
        "athletic fitness enthusiast",
        "creative artist or designer",
        "confident entrepreneur",
        "happy family of 3-4 people",
        "diverse group of friends",
        "solo adventurer",
        "tech-savvy millennial",
        "sophisticated luxury consumer"
    ]

    # ACTION & POSE VARIATIONS
    ACTIONS = [
        "standing confidently with arms crossed",
        "mid-laugh with genuine joy",
        "running or in motion",
        "dancing energetically",
        "sitting in a relaxed pose",
        "jumping with excitement",
        "looking directly at camera with intensity",
        "profile shot looking away thoughtfully",
        "hands raised in celebration",
        "walking towards camera with purpose"
    ]

    # CAMERA ANGLES & PERSPECTIVES
    CAMERA_ANGLES = [
        "dramatic low angle looking up",
        "cinematic high angle bird's eye view",
        "intimate close-up portrait",
        "dynamic wide-angle environmental shot",
        "artistic dutch angle tilt",
        "eye-level straight-on perspective",
        "over-the-shoulder perspective",
        "extreme close-up on face",
        "full body shot from mid-distance",
        "side profile artistic shot"
    ]

    # ENVIRONMENTAL CONTEXTS
    ENVIRONMENTS = [
        "modern minimalist studio with clean white background",
        "bustling urban city street at golden hour",
        "serene natural outdoor setting with mountains",
        "industrial warehouse with dramatic lighting",
        "luxury penthouse apartment interior",
        "vibrant gym or fitness center",
        "trendy coffee shop or cafe atmosphere",
        "peaceful beach or waterfront scene",
        "energetic nightclub or party environment",
        "cozy home living room setting"
    ]

    # LIGHTING STYLES
    LIGHTING_STYLES = [
        "dramatic high-contrast chiaroscuro lighting",
        "soft diffused natural window light",
        "vibrant colored neon lights",
        "warm golden hour sunset glow",
        "cool blue cinematic tones",
        "harsh direct overhead lighting",
        "moody low-key dark shadows",
        "bright high-key studio lighting",
        "backlit silhouette effect",
        "rim lighting with dark background"
    ]

    # EMOTIONAL TONES
    EMOTIONAL_TONES = [
        "intense and powerful energy",
        "calm and serene tranquility",
        "playful and fun spontaneity",
        "mysterious and intriguing mood",
        "confident and bold attitude",
        "warm and inviting friendliness",
        "edgy and rebellious vibe",
        "sophisticated and elegant refinement",
        "energetic and dynamic excitement",
        "authentic and raw honesty"
    ]

    # PHOTOGRAPHY STYLES
    PHOTOGRAPHY_STYLES = [
        "high-fashion editorial style",
        "documentary photojournalism aesthetic",
        "commercial advertising polish",
        "artistic fine-art photography",
        "vintage film photography look",
        "modern digital cinema quality",
        "gritty urban street photography",
        "dreamy soft-focus romantic",
        "sharp architectural precision",
        "lifestyle candid natural moments"
    ]

    # TIME & SEASON
    TIME_SETTINGS = [
        "early morning sunrise light",
        "midday bright sun",
        "late afternoon golden hour",
        "moody evening blue hour",
        "dramatic nighttime with city lights",
        "overcast cloudy day atmosphere",
        "summer bright and vibrant",
        "autumn warm and cozy",
        "winter crisp and clean",
        "spring fresh and blooming"
    ]

    # COLOR PALETTES
    COLOR_SCHEMES = [
        "bold vibrant saturated colors",
        "muted pastel soft tones",
        "monochromatic single-color focus",
        "high-contrast black and white",
        "warm earth tones and browns",
        "cool blues and teals",
        "energetic reds and oranges",
        "luxury gold and deep purple",
        "fresh greens and natural tones",
        "neon bright electric colors"
    ]

    def __init__(self):
        """Initialize the variation generator."""
        pass

    def generate_variations(
        self,
        base_analysis: dict,
        num_variations: int = 5,
        variation_types: List[str] = None
    ) -> List[Dict[str, str]]:
        """
        Generate DRAMATIC variation prompts based on the analysis.

        Args:
            base_analysis: Analysis results from AdAnalyzer
            num_variations: Number of variations to generate
            variation_types: Types of variations to apply (ignored - we go all out)

        Returns:
            List of variation dictionaries with 'prompt' and 'description' keys
        """
        variations = []
        raw_analysis = base_analysis.get('raw_analysis', '')

        for i in range(num_variations):
            variation = self._create_dramatic_variation(
                raw_analysis,
                i
            )
            variations.append(variation)

        return variations

    def _create_dramatic_variation(
        self,
        base_analysis: str,
        variation_index: int
    ) -> Dict[str, str]:
        """Create a DRAMATICALLY different variation based on the base analysis."""

        # Select random dramatic elements for this variation
        elements = {
            'subject': random.choice(self.SUBJECT_ARCHETYPES),
            'action': random.choice(self.ACTIONS),
            'camera_angle': random.choice(self.CAMERA_ANGLES),
            'environment': random.choice(self.ENVIRONMENTS),
            'lighting': random.choice(self.LIGHTING_STYLES),
            'emotion': random.choice(self.EMOTIONAL_TONES),
            'photography_style': random.choice(self.PHOTOGRAPHY_STYLES),
            'time': random.choice(self.TIME_SETTINGS),
            'color_scheme': random.choice(self.COLOR_SCHEMES)
        }

        # Build the dramatic variation prompt
        prompt = self._build_dramatic_prompt(base_analysis, elements)

        # Create description
        description = (
            f"Variation {variation_index + 1}: "
            f"{elements['subject']} - {elements['action']} - "
            f"{elements['camera_angle']} - {elements['emotion']}"
        )

        return {
            'prompt': prompt,
            'description': description,
            'elements': elements,
            'variation_id': variation_index + 1
        }

    def _build_dramatic_prompt(self, base_analysis: str, elements: dict) -> str:
        """Build a highly detailed, aggressive prompt for dramatic image generation."""

        # Extract key insights from analysis (first 800 chars for context)
        analysis_context = base_analysis[:800] if len(base_analysis) > 800 else base_analysis

        prompt = f"""Create a COMPLETELY REIMAGINED version of this winning ad concept.

ORIGINAL AD INSIGHTS:
{analysis_context}

NEW DRAMATIC VISION:

PRIMARY SUBJECT:
- Show: {elements['subject']}
- Action/Pose: {elements['action']}
- Emotional Expression: {elements['emotion']}

CAMERA & COMPOSITION:
- Camera Angle: {elements['camera_angle']}
- Photography Style: {elements['photography_style']}

ENVIRONMENT & SETTING:
- Location: {elements['environment']}
- Time/Season: {elements['time']}

VISUAL TREATMENT:
- Lighting: {elements['lighting']}
- Color Palette: {elements['color_scheme']}

CRITICAL REQUIREMENTS:
1. Make this VISUALLY STRIKING and scroll-stopping
2. Maintain professional advertising quality
3. Create STRONG emotional impact
4. Ensure the subject is the clear focal point
5. Use BOLD composition - no boring centered shots
6. Sharp focus on subject, beautiful bokeh background if applicable
7. Magazine-quality, professional photography
8. High resolution, photorealistic detail
9. Make people want to CLICK and engage

AVOID:
- Generic stock photo look
- Boring centered composition
- Flat lighting
- Cluttered backgrounds
- Unclear focal point
- Low contrast
- Washed out colors

This should look like a WINNING ad campaign from a top creative agency. Make it MEMORABLE."""

        return prompt

    def generate_custom_variation(
        self,
        base_analysis: str,
        custom_elements: dict
    ) -> Dict[str, str]:
        """
        Generate a custom variation with specific elements.

        Args:
            base_analysis: Analysis text
            custom_elements: Dict with specific elements to change

        Returns:
            Variation dictionary
        """
        # Merge with defaults
        default_elements = {
            'subject': random.choice(self.SUBJECT_ARCHETYPES),
            'action': random.choice(self.ACTIONS),
            'camera_angle': random.choice(self.CAMERA_ANGLES),
            'environment': random.choice(self.ENVIRONMENTS),
            'lighting': random.choice(self.LIGHTING_STYLES),
            'emotion': random.choice(self.EMOTIONAL_TONES),
            'photography_style': random.choice(self.PHOTOGRAPHY_STYLES),
            'time': random.choice(self.TIME_SETTINGS),
            'color_scheme': random.choice(self.COLOR_SCHEMES)
        }

        # Override with custom elements
        elements = {**default_elements, **custom_elements}

        prompt = self._build_dramatic_prompt(base_analysis, elements)

        description = f"Custom: {', '.join(f'{k}: {v}' for k, v in custom_elements.items())}"

        return {
            'prompt': prompt,
            'description': description,
            'elements': elements,
            'variation_id': 'custom'
        }


if __name__ == "__main__":
    # Example usage
    generator = VariationGenerator()

    # Mock analysis
    mock_analysis = {
        'raw_analysis': """This winning ad features a young woman in casual clothing
        photographed outdoors with natural lighting creating an approachable feel.
        The composition is centered with warm tones."""
    }

    # Generate 3 DRAMATIC variations
    variations = generator.generate_variations(mock_analysis, num_variations=3)

    print("DRAMATIC AD VARIATIONS")
    print("=" * 70)
    print()

    for i, var in enumerate(variations, 1):
        print(f"VARIATION {i}")
        print("-" * 70)
        print(f"Description: {var['description']}")
        print()
        print("Elements:")
        for key, value in var['elements'].items():
            print(f"  {key.replace('_', ' ').title()}: {value}")
        print()
        print("Full Prompt (excerpt):")
        print(var['prompt'][:300] + "...")
        print()
