"""
Generate CONVERSION-FOCUSED ad variations that maintain vertical relevance.

This module analyzes the original ad's vertical, value propositions, and conversion
elements, then creates variations that test creative angles while maintaining what
drives performance.
"""
import random
import re
from typing import List, Dict


class VariationGenerator:
    """
    Performance marketing-focused variation generator.

    Maintains:
    - Vertical/niche relevance
    - Value propositions
    - Target audience alignment
    - Conversion elements

    Tests:
    - Creative angles
    - Visual styles
    - Emotional triggers
    - Demographics
    """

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
        Generate conversion-focused variations based on deep analysis.

        Args:
            base_analysis: Analysis results from AdAnalyzer
            num_variations: Number of variations to generate
            variation_types: Types of variations (unused - we analyze and decide)

        Returns:
            List of variation dictionaries with detailed prompts
        """
        variations = []
        raw_analysis = base_analysis.get('raw_analysis', '')

        # Extract critical elements from analysis
        vertical_info = self._extract_vertical_info(raw_analysis)
        conversion_elements = self._extract_conversion_elements(raw_analysis)

        for i in range(num_variations):
            variation = self._create_performance_variation(
                raw_analysis,
                vertical_info,
                conversion_elements,
                i
            )
            variations.append(variation)

        return variations

    def _extract_vertical_info(self, analysis: str) -> dict:
        """
        Extract the vertical/niche and core product/service information.

        Returns:
            dict with vertical, target_audience, product_type, setting_type
        """
        analysis_lower = analysis.lower()

        # Detect vertical/niche
        vertical = "general"
        if any(kw in analysis_lower for kw in ['fitness', 'gym', 'workout', 'athletic', 'exercise', 'health']):
            vertical = "fitness"
        elif any(kw in analysis_lower for kw in ['software', 'saas', 'tech', 'app', 'digital', 'platform']):
            vertical = "saas"
        elif any(kw in analysis_lower for kw in ['fashion', 'clothing', 'apparel', 'style', 'wear']):
            vertical = "fashion"
        elif any(kw in analysis_lower for kw in ['food', 'meal', 'recipe', 'cooking', 'restaurant']):
            vertical = "food"
        elif any(kw in analysis_lower for kw in ['real estate', 'property', 'home', 'house', 'apartment']):
            vertical = "real_estate"
        elif any(kw in analysis_lower for kw in ['finance', 'investment', 'money', 'banking', 'credit']):
            vertical = "finance"
        elif any(kw in analysis_lower for kw in ['education', 'learning', 'course', 'training', 'teach']):
            vertical = "education"
        elif any(kw in analysis_lower for kw in ['ecommerce', 'shop', 'store', 'product', 'buy']):
            vertical = "ecommerce"

        # Extract target audience hints
        audience = "general consumers"
        if any(kw in analysis_lower for kw in ['young', 'millennial', '20s', '30s']):
            audience = "young adults 25-35"
        elif any(kw in analysis_lower for kw in ['professional', 'executive', 'business']):
            audience = "professionals and executives"
        elif any(kw in analysis_lower for kw in ['parent', 'family', 'mom', 'dad']):
            audience = "parents and families"
        elif any(kw in analysis_lower for kw in ['senior', 'mature', 'older']):
            audience = "mature adults 50+"

        return {
            'vertical': vertical,
            'target_audience': audience,
            'analysis_excerpt': analysis[:500]
        }

    def _extract_conversion_elements(self, analysis: str) -> dict:
        """
        Extract elements that drive conversions from the analysis.

        Returns:
            dict with value_props, pain_points, emotional_triggers, visual_hooks
        """
        elements = {
            'value_props': [],
            'pain_points': [],
            'emotional_triggers': [],
            'visual_hooks': []
        }

        analysis_lower = analysis.lower()

        # Common value propositions
        if 'save time' in analysis_lower or 'quick' in analysis_lower or 'fast' in analysis_lower:
            elements['value_props'].append('speed and time-saving')
        if 'affordable' in analysis_lower or 'cheap' in analysis_lower or 'price' in analysis_lower:
            elements['value_props'].append('affordability and value')
        if 'quality' in analysis_lower or 'premium' in analysis_lower or 'luxury' in analysis_lower:
            elements['value_props'].append('premium quality')
        if 'easy' in analysis_lower or 'simple' in analysis_lower or 'convenient' in analysis_lower:
            elements['value_props'].append('ease of use')

        # Emotional triggers
        if 'confidence' in analysis_lower or 'empowerment' in analysis_lower:
            elements['emotional_triggers'].append('confidence and empowerment')
        if 'joy' in analysis_lower or 'happy' in analysis_lower or 'fun' in analysis_lower:
            elements['emotional_triggers'].append('joy and happiness')
        if 'fear' in analysis_lower or 'worry' in analysis_lower or 'concern' in analysis_lower:
            elements['emotional_triggers'].append('addressing fears')
        if 'aspiration' in analysis_lower or 'success' in analysis_lower or 'achievement' in analysis_lower:
            elements['emotional_triggers'].append('aspiration and success')

        return elements

    def _create_performance_variation(
        self,
        base_analysis: str,
        vertical_info: dict,
        conversion_elements: dict,
        variation_index: int
    ) -> Dict[str, str]:
        """Create a conversion-focused variation maintaining vertical relevance."""

        # Get vertical-specific creative angles
        creative_angle = self._get_vertical_creative_angle(vertical_info['vertical'], variation_index)

        # Build detailed, conversion-focused prompt (300+ characters minimum)
        prompt = self._build_conversion_prompt(
            base_analysis,
            vertical_info,
            conversion_elements,
            creative_angle,
            variation_index
        )

        # Create detailed description
        description = (
            f"Variation {variation_index + 1} - {vertical_info['vertical'].upper()}: "
            f"{creative_angle['angle_description']}"
        )

        return {
            'prompt': prompt,
            'description': description,
            'elements': creative_angle,
            'variation_id': variation_index + 1,
            'vertical': vertical_info['vertical']
        }

    def _get_vertical_creative_angle(self, vertical: str, index: int) -> dict:
        """
        Get creative angles specific to the vertical that maintain relevance.

        Each vertical has proven creative angles that drive conversions.
        """

        # Vertical-specific creative angles that work
        angles_by_vertical = {
            'fitness': [
                {
                    'angle_description': 'Before/After Transformation Moment',
                    'subject': 'fit person mid-workout showing determination',
                    'setting': 'modern gym with equipment',
                    'emotion': 'empowered and strong',
                    'visual_style': 'high-energy, motivational'
                },
                {
                    'angle_description': 'Aspirational Fitness Lifestyle',
                    'subject': 'athletic person in peak performance',
                    'setting': 'outdoor training environment',
                    'emotion': 'confident and accomplished',
                    'visual_style': 'inspiring, achievement-focused'
                },
                {
                    'angle_description': 'Relatable Fitness Journey',
                    'subject': 'everyday person starting their fitness journey',
                    'setting': 'accessible home or park workout space',
                    'emotion': 'determined yet approachable',
                    'visual_style': 'authentic, encouraging'
                }
            ],
            'saas': [
                {
                    'angle_description': 'Professional Success Story',
                    'subject': 'confident business professional working efficiently',
                    'setting': 'modern office or remote workspace',
                    'emotion': 'productive and successful',
                    'visual_style': 'clean, professional, results-oriented'
                },
                {
                    'angle_description': 'Problem-Solution Moment',
                    'subject': 'professional experiencing relief/success with solution',
                    'setting': 'collaborative workspace showing teamwork',
                    'emotion': 'relieved, empowered, efficient',
                    'visual_style': 'modern, solution-focused'
                },
                {
                    'angle_description': 'Innovation and Growth',
                    'subject': 'forward-thinking professional embracing technology',
                    'setting': 'cutting-edge tech environment',
                    'emotion': 'innovative and progressive',
                    'visual_style': 'futuristic, growth-minded'
                }
            ],
            'fashion': [
                {
                    'angle_description': 'Style Confidence Expression',
                    'subject': 'stylish person wearing the fashion confidently',
                    'setting': 'urban trendy location or upscale venue',
                    'emotion': 'confident and fashionable',
                    'visual_style': 'editorial, high-fashion'
                },
                {
                    'angle_description': 'Lifestyle Integration',
                    'subject': 'person living their best life in the fashion',
                    'setting': 'aspirational lifestyle environment',
                    'emotion': 'effortlessly stylish',
                    'visual_style': 'lifestyle, aspirational'
                },
                {
                    'angle_description': 'Authentic Personal Style',
                    'subject': 'real person showcasing their unique style',
                    'setting': 'authentic personal environment',
                    'emotion': 'genuine and self-expressed',
                    'visual_style': 'authentic, relatable'
                }
            ],
            'ecommerce': [
                {
                    'angle_description': 'Product in Real Life',
                    'subject': 'satisfied customer using/enjoying the product',
                    'setting': 'realistic home or lifestyle environment',
                    'emotion': 'happy and satisfied',
                    'visual_style': 'lifestyle, user-focused'
                },
                {
                    'angle_description': 'Unboxing Excitement',
                    'subject': 'person experiencing joy of receiving product',
                    'setting': 'home delivery/unboxing moment',
                    'emotion': 'excited and delighted',
                    'visual_style': 'genuine excitement, authentic'
                },
                {
                    'angle_description': 'Product Benefit Showcase',
                    'subject': 'person demonstrating product benefits',
                    'setting': 'relevant use-case environment',
                    'emotion': 'impressed and convinced',
                    'visual_style': 'benefit-driven, clear value'
                }
            ]
        }

        # Default general angles if vertical not found
        default_angles = [
            {
                'angle_description': 'Aspirational Lifestyle',
                'subject': 'confident person embodying success',
                'setting': 'modern, aspirational environment',
                'emotion': 'successful and happy',
                'visual_style': 'lifestyle, aspirational'
            },
            {
                'angle_description': 'Problem Solution Moment',
                'subject': 'person experiencing relief/solution',
                'setting': 'relevant contextual environment',
                'emotion': 'satisfied and empowered',
                'visual_style': 'solution-focused, clear'
            },
            {
                'angle_description': 'Authentic User Experience',
                'subject': 'real person genuinely using/enjoying offer',
                'setting': 'authentic, relatable environment',
                'emotion': 'genuine satisfaction',
                'visual_style': 'authentic, trustworthy'
            }
        ]

        angles = angles_by_vertical.get(vertical, default_angles)
        return angles[index % len(angles)]

    def _build_conversion_prompt(
        self,
        base_analysis: str,
        vertical_info: dict,
        conversion_elements: dict,
        creative_angle: dict,
        variation_index: int
    ) -> str:
        """
        Build a DETAILED, conversion-focused prompt (minimum 300 characters).

        Maintains vertical relevance and conversion elements while testing creative.
        """

        # Extract key context from original analysis (first 400 chars)
        original_context = base_analysis[:400]

        # Build value props section
        value_props_text = ""
        if conversion_elements['value_props']:
            value_props_text = f"\n- Communicate these value propositions: {', '.join(conversion_elements['value_props'])}"

        # Build emotional triggers section
        emotional_text = ""
        if conversion_elements['emotional_triggers']:
            emotional_text = f"\n- Evoke these emotions: {', '.join(conversion_elements['emotional_triggers'])}"

        prompt = f"""Create a SCROLL-STOPPING, conversion-focused advertisement image for {vertical_info['vertical'].upper()} vertical.

ORIGINAL AD CONTEXT & INSIGHTS:
{original_context}

TARGET AUDIENCE: {vertical_info['target_audience']}

CREATIVE ANGLE FOR THIS VARIATION: {creative_angle['angle_description']}

DETAILED SPECIFICATIONS:

PRIMARY SUBJECT:
- Show: {creative_angle['subject']}
- Setting/Environment: {creative_angle['setting']}
- Emotional Expression: {creative_angle['emotion']}
- Visual Style: {creative_angle['visual_style']}

CONVERSION REQUIREMENTS (MAINTAIN THESE):
- Vertical/Niche: {vertical_info['vertical'].upper()} industry standard aesthetics
- Target Audience: {vertical_info['target_audience']}{value_props_text}{emotional_text}

TECHNICAL EXECUTION:
- Photography: Professional advertising quality, magazine-worthy
- Composition: Bold, scroll-stopping, NOT generic or centered
- Lighting: Dramatic and intentional, creates mood and depth
- Color: Strategic color palette that drives emotion and action
- Focus: Crystal clear subject, beautiful depth of field
- Resolution: Ultra-high quality, photorealistic detail
- Atmosphere: {creative_angle['visual_style']} aesthetic that commands attention

CRITICAL SUCCESS FACTORS:
1. This MUST look like it belongs in the {vertical_info['vertical']} vertical
2. Instantly recognizable as a professional ad campaign
3. Makes viewers STOP scrolling immediately
4. Evokes emotional response that drives clicks
5. Maintains conversion elements from winning original
6. Tests creative angle while keeping what works

PERFORMANCE MARKETING MINDSET:
- Think: "Would this make ME click?"
- Ensure: Visual hierarchy guides eye to key elements
- Create: Emotional connection in 0.5 seconds
- Maintain: Authenticity and trust signals
- Drive: Clear interest in learning more

DO NOT CREATE:
- Generic stock photography
- Off-brand aesthetics for the vertical
- Confusing or cluttered composition
- Low-contrast, flat imagery
- Anything that doesn't fit {vertical_info['vertical']} niche

This should perform as well or better than the original winning ad. Make it CONVERT."""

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
        vertical_info = self._extract_vertical_info(base_analysis)
        conversion_elements = self._extract_conversion_elements(base_analysis)

        creative_angle = {
            'angle_description': custom_elements.get('angle_description', 'Custom variation'),
            'subject': custom_elements.get('subject', 'person relevant to the product'),
            'setting': custom_elements.get('setting', 'appropriate environment'),
            'emotion': custom_elements.get('emotion', 'positive and engaging'),
            'visual_style': custom_elements.get('visual_style', 'professional advertising')
        }

        prompt = self._build_conversion_prompt(
            base_analysis,
            vertical_info,
            conversion_elements,
            creative_angle,
            0
        )

        description = f"Custom: {creative_angle['angle_description']}"

        return {
            'prompt': prompt,
            'description': description,
            'elements': creative_angle,
            'variation_id': 'custom',
            'vertical': vertical_info['vertical']
        }


if __name__ == "__main__":
    # Example usage
    generator = VariationGenerator()

    # Mock analysis for fitness vertical
    mock_analysis = {
        'raw_analysis': """This winning fitness ad features a young athletic woman in workout
        attire performing an exercise in a modern gym. The lighting is energetic and bright,
        creating a motivational atmosphere. She shows determination and confidence in her
        expression. The composition emphasizes her strength and capability. The ad communicates
        empowerment and fitness transformation, targeting young professionals who want to
        get fit and build confidence."""
    }

    # Generate variations
    variations = generator.generate_variations(mock_analysis, num_variations=3)

    print("CONVERSION-FOCUSED AD VARIATIONS")
    print("=" * 80)
    print()

    for i, var in enumerate(variations, 1):
        print(f"VARIATION {i} - {var['vertical'].upper()}")
        print("-" * 80)
        print(f"Description: {var['description']}")
        print()
        print(f"Prompt Length: {len(var['prompt'])} characters")
        print()
        print("Full Prompt:")
        print(var['prompt'])
        print()
        print("=" * 80)
        print()
