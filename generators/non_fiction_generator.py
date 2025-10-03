"""
Non-Fiction Content Generator
Generates structured non-fiction content with practical value
"""
def _strip_fictional_paragraphs(text: str) -> str:
    """Remove or neutralize obvious fictional narrative paragraphs."""
    import re
    # Paragraphs that contain named characters or storytelling cues
    fiction_cues = [
        r'\bAs the sun\b', r'\bAs the .*?\b', r'\bembark(ed|ing) on a journey\b', r'\bdear reader\b',
        r'\bSarah\b', r'\bJohn\b', r'\bhe\s+was\b', r'\bshe\s+was\b', r'\bjourney that\b',
        r'\bchapter in (her|his) life\b', r'\blooked forward\b'
    ]
    paragraphs = re.split(r"\n\n+", text)
    cleaned = []
    for p in paragraphs:
        p_clean = p.strip()
        if not p_clean:
            continue
        found = False
        for cue in fiction_cues:
            if re.search(cue, p_clean, flags=re.IGNORECASE):
                found = True
                break
        if not found:
            cleaned.append(p_clean)
        else:
            # drop narrative-style paragraph entirely to avoid leaving placeholders
            continue

from ai_service import ai_service
from prompt_engine import prompt_engine

class NonFictionGenerator:
    def __init__(self):
        self.category_templates = {
            "self_help": self._generate_self_help_content,
            "educational": self._generate_educational_content,
            "cookbook": self._generate_cookbook_content,
            "business": self._generate_business_content,
            "general": self._generate_general_non_fiction
        }

    def generate_content(self, title: str, description: str, category: str = "general") -> str:
        """
        Generate non-fiction content based on category
        """
        generator = self.category_templates.get(category.lower(), self._generate_general_non_fiction)
        return generator(title, description)

    def generate_chapter_content(self, title: str, description: str, category: str, chapter_title: str) -> str:
        """
        Generate content for a specific chapter
        """
        from ai_service import ai_service
        # Use a more practical, instructional prompt for all non-fiction
        if category.lower() in ["self_help", "educational", "cookbook", "business", "health_fitness", "general", "non_fiction"]:
            chapter_prompt = (
                f"You are a professional non-fiction author with a personable voice. Write a comprehensive, practical chapter titled '{chapter_title}' for a non-fiction book called '{title}'. Description: {description}. "
                "Adopt a warm, human tone and write primarily in cohesive paragraphs with smooth transitions. Include real-world examples, case studies, or anonymized anecdotes to illustrate key points."
                " Use bullet or numbered lists only when they make complex steps clearer, and keep them brief. Avoid fictional stories or invented characters."
            )
            return ai_service.generate_chapter_content(chapter_prompt)

        # Generate chapter-specific prompt
        overall_context = f"Book: {title} - {description}. Category: {category}"
        chapter_prompt = prompt_engine.generate_chapter_prompt(chapter_title, f"Develop the {chapter_title.lower()} section of this {category} book", overall_context)

        # Use AI service to generate detailed chapter content
        return ai_service.generate_chapter_content(chapter_prompt)

    def generate_subchapter_content(self, title: str, description: str, category: str, chapter_title: str, subchapter_title: str) -> str:
        """
        Generate content for a specific subchapter
        """
        from ai_service import ai_service
        # Use a more practical, instructional prompt for all non-fiction
        if category.lower() in ["self_help", "educational", "cookbook", "business", "health_fitness", "general", "non_fiction"]:
            subchapter_prompt = (
                f"You are a professional non-fiction author with a personable voice. Write a detailed, practical subchapter titled '{subchapter_title}' for the chapter '{chapter_title}' in a non-fiction book called '{title}'. Description: {description}. "
                "Maintain a warm, human tone and use cohesive paragraphs with smooth transitions. Include real-world examples, case studies, or anonymized anecdotes to keep the material relatable."
                " Use bullet or numbered lists only when they improve clarity, and keep them concise. Avoid fictional stories or invented characters."
            )
            return ai_service.generate_subchapter_content(subchapter_prompt)

        # Generate subchapter-specific prompt
        overall_context = f"Book: {title} - {description}. Category: {category}. Chapter: {chapter_title}"
        subchapter_prompt = prompt_engine.generate_chapter_prompt(subchapter_title, f"Develop the {subchapter_title.lower()} subsection within {chapter_title}", overall_context)

        # Use AI service to generate detailed subchapter content
        return ai_service.generate_subchapter_content(subchapter_prompt)

    def _generate_self_help_content(self, title: str, description: str) -> str:
        """Generate self-help content"""
        return f"""
# {title}

## Introduction: Your Journey Begins

Welcome to "{title}" - a comprehensive guide designed to help you achieve personal growth and transformation. {description}

This book provides practical strategies, actionable advice, and real-world examples to support your journey toward self-improvement.

## Chapter 1: Understanding Your Challenge

### Identifying the Problem
Personal growth begins with self-awareness. This chapter explores the common challenges that prevent people from reaching their full potential and provides insights into recognizing these obstacles in your own life.

### Common Barriers to Growth
- Limiting beliefs and negative self-talk
- Fear of failure and rejection
- Lack of clarity about goals and direction
- Unhealthy habits and patterns

### The Power of Self-Awareness
Developing self-awareness is the foundation of personal transformation. Learn practical techniques for understanding your thoughts, emotions, and behaviors.

## Chapter 2: Building Core Skills

### Emotional Intelligence
Emotional intelligence is crucial for personal and professional success. This chapter covers:
- Recognizing and managing your emotions
- Developing empathy and social awareness
- Improving communication skills
- Building resilience and coping strategies

### Practical Exercises
- Daily emotion tracking exercises
- Active listening practice techniques
- Stress management strategies
- Conflict resolution skills

## Chapter 3: Creating Lasting Change

### Habit Formation
Learn the science behind habit formation and how to create sustainable positive changes in your life.

### Goal Setting and Achievement
- SMART goal setting techniques
- Breaking down big goals into manageable steps
- Tracking progress and celebrating wins
- Adjusting strategies when needed

### Overcoming Resistance
Every change involves some level of resistance. This section provides strategies for:
- Identifying sources of resistance
- Developing motivation and commitment
- Building support systems
- Maintaining momentum through challenges

## Chapter 4: Real-World Application

### Case Studies
Real-life examples of individuals who successfully implemented these strategies, including:
- Sarah's journey from self-doubt to confidence
- Michael's transformation from procrastination to productivity
- Lisa's experience building meaningful relationships

### Success Stories
Detailed accounts of transformation journeys, highlighting the challenges overcome and lessons learned.

## Chapter 5: Long-Term Success

### Maintenance Strategies
Once you've achieved your goals, how do you maintain your progress?

### Continuous Growth
Personal development is a lifelong journey. Learn how to:
- Set new challenges and goals
- Continue learning and skill development
- Adapt to changing circumstances
- Inspire others on their journey

### Building a Support Network
The importance of community and accountability in sustaining long-term change.

## Conclusion: Your Ongoing Journey

Personal growth is not a destination but a continuous process. This book provides the foundation, but your commitment to ongoing practice and learning will determine your long-term success.
"""

    def _generate_educational_content(self, title: str, description: str) -> str:
        """Generate educational content"""
        return f"""
# {title}

## Introduction to the Subject

"{title}" offers a comprehensive exploration of its subject matter, designed for learners at various levels. {description}

This educational resource combines theoretical knowledge with practical applications to ensure deep understanding and retention.

## Chapter 1: Foundational Concepts

### Core Principles
- Basic terminology and definitions
- Historical context and development
- Fundamental theories and models
- Key contributors to the field

### Learning Objectives
By the end of this chapter, readers will be able to:
- Define essential terms and concepts
- Understand the historical significance
- Recognize basic patterns and relationships
- Apply foundational knowledge to simple scenarios

## Chapter 2: Intermediate Concepts

### Advanced Theories
- Complex models and frameworks
- Interdisciplinary connections
- Current research and developments
- Practical applications and case studies

### Interactive Learning
- **Discussion Questions**: Stimulate critical thinking
- **Problem-Solving Exercises**: Apply concepts to real situations
- **Research Activities**: Encourage independent exploration
- **Group Projects**: Foster collaborative learning

## Chapter 3: Advanced Applications

### Real-World Implementation
- Industry-specific applications
- Case studies and success stories
- Troubleshooting common challenges
- Innovation and future directions

### Assessment Tools
- **Knowledge Checks**: Quick quizzes to test understanding
- **Practical Assignments**: Hands-on application of concepts
- **Research Papers**: In-depth exploration of specific topics
- **Presentation Projects**: Develop communication skills

## Chapter 4: Comprehensive Review

### Integration of Concepts
- Connecting different aspects of the subject
- Synthesizing knowledge across chapters
- Identifying patterns and relationships
- Developing holistic understanding

### Preparation for Advancement
- Further reading recommendations
- Advanced courses and certifications
- Professional development opportunities
- Career pathways and specializations

## Supplementary Materials

### Appendices
- Glossary of terms
- Reference tables and charts
- Additional resources and websites
- Index for quick reference

### Online Resources
- Companion website with interactive content
- Video tutorials and demonstrations
- Downloadable worksheets and templates
- Community forum for discussion and support
"""

    def _generate_cookbook_content(self, title: str, description: str) -> str:
        """Generate cookbook content"""
        return f"""
# {title}

## Introduction: Culinary Journey

Welcome to "{title}" - your comprehensive guide to creating delicious and memorable meals. {description}

This cookbook combines traditional techniques with modern approaches, offering something for cooks of all skill levels.

## Chapter 1: Kitchen Fundamentals

### Essential Equipment
- Basic tools every kitchen should have
- Specialized equipment for specific techniques
- Maintenance and care instructions
- Budget-friendly alternatives

### Basic Techniques
- Knife skills and safety
- Cooking methods (sautéing, roasting, boiling, etc.)
- Food preparation and organization
- Kitchen safety and sanitation

## Chapter 2: Ingredient Mastery

### Fresh Produce
- Selecting and storing fruits and vegetables
- Seasonal availability and quality indicators
- Preparation techniques for different produce
- Flavor enhancement and cooking methods

### Proteins and Dairy
- Meat selection and quality assessment
- Seafood handling and preparation
- Dairy products and alternatives
- Plant-based protein options

### Pantry Staples
- Herbs, spices, and seasonings
- Oils, vinegars, and condiments
- Grains, legumes, and nuts
- Canned and preserved goods

## Chapter 3: Cooking Techniques

### Basic Methods
- Boiling, steaming, and poaching
- Sautéing, stir-frying, and pan-frying
- Roasting, baking, and broiling
- Grilling and smoking techniques

### Advanced Techniques
- Sous-vide cooking
- Fermentation and pickling
- Molecular gastronomy basics
- International cooking methods

## Chapter 4: Recipe Collection

### Appetizers and Starters
**Recipe: Stuffed Mushrooms**
- Ingredients: 20 large mushrooms, cream cheese, herbs, garlic
- Preparation: Clean mushrooms, prepare filling, stuff and bake
- Tips: Variations for dietary preferences, make-ahead options

### Main Courses
**Recipe: Herb-Crusted Salmon**
- Ingredients: Fresh salmon fillets, herbs, lemon, olive oil
- Cooking method: Oven-baked with herb crust
- Serving suggestions: Side dishes, wine pairings

### Desserts
**Recipe: Classic Tiramisu**
- Ingredients: Mascarpone, coffee, ladyfingers, cocoa
- Assembly: Layering technique, chilling time
- Variations: Dietary adaptations, flavor twists

## Chapter 5: Special Dietary Considerations

### Gluten-Free Cooking
- Identifying gluten in ingredients
- Substitute options for wheat-based products
- Cross-contamination prevention
- Delicious gluten-free recipes

### Vegan and Vegetarian Options
- Plant-based protein sources
- Dairy and egg substitutes
- Flavor development without meat
- Complete meal planning

### Allergy-Friendly Cooking
- Common allergens and substitutions
- Reading labels and ingredient lists
- Safe preparation techniques
- Emergency substitution guides

## Chapter 6: Meal Planning and Nutrition

### Balanced Meal Planning
- Understanding nutritional needs
- Portion control and calorie awareness
- Macronutrient balance
- Micronutrient-rich ingredients

### Seasonal Cooking
- Benefits of seasonal eating
- Local ingredient availability
- Preservation techniques
- Cost-effective meal planning

## Nutritional Information and Dietary Guidelines

### Understanding Nutrition Labels
- Reading and interpreting labels
- Identifying healthy options
- Understanding serving sizes
- Making informed choices

### Health-Conscious Cooking
- Heart-healthy cooking methods
- Diabetes-friendly recipes
- Weight management strategies
- Immune-boosting ingredients

## Appendix

### Measurement Conversions
- Volume conversions (cups to milliliters)
- Weight conversions (ounces to grams)
- Temperature conversions (Fahrenheit to Celsius)
- Common ingredient equivalents

### Emergency Substitutions
- Common ingredient substitutes
- Flavor matching techniques
- Texture considerations
- Dietary adaptation guides

### Seasonal Produce Guide
- Spring vegetables and fruits
- Summer bounty
- Fall harvests
- Winter storage crops

### Cooking Times and Temperatures
- General cooking guidelines
- Food safety temperatures
- Doneness indicators
- Resting and carrying over cooking
"""

    def _generate_business_content(self, title: str, description: str) -> str:
        """Generate business content"""
        return f"""
# {title}

## Executive Summary

"{title}" provides strategic insights and practical guidance for business professionals seeking to enhance their organizational effectiveness. {description}

This comprehensive resource combines theoretical frameworks with real-world applications to drive business success.

## Chapter 1: Strategic Foundation

### Business Fundamentals
- Market analysis and positioning
- Competitive landscape assessment
- Value proposition development
- Business model innovation

### Strategic Planning
- SWOT analysis implementation
- Goal setting and objective development
- Resource allocation strategies
- Risk assessment and mitigation

## Chapter 2: Operational Excellence

### Process Optimization
- Lean management principles
- Quality control systems
- Efficiency improvement techniques
- Technology integration strategies

### Performance Management
- Key performance indicators (KPIs)
- Measurement and reporting systems
- Continuous improvement methodologies
- Benchmarking and best practices

## Chapter 3: Leadership and Management

### Team Development
- Talent acquisition and retention
- Training and development programs
- Performance evaluation systems
- Succession planning

### Organizational Culture
- Values and ethics implementation
- Communication strategies
- Change management techniques
- Diversity and inclusion initiatives

## Chapter 4: Financial Management

### Budgeting and Forecasting
- Financial planning processes
- Cost control strategies
- Revenue optimization techniques
- Investment decision frameworks

### Financial Analysis
- Ratio analysis and interpretation
- Cash flow management
- Profitability enhancement
- Financial risk assessment

## Chapter 5: Market Development

### Marketing Strategies
- Brand development and positioning
- Digital marketing implementation
- Customer acquisition techniques
- Relationship management systems

### Sales Excellence
- Sales process optimization
- Customer relationship management
- Negotiation strategies
- Account management best practices

## Implementation Framework

### Action Planning
- Step-by-step implementation guide
- Timeline development
- Resource requirements
- Success measurement criteria

### Case Studies
Real-world examples of successful implementation, including challenges faced and solutions developed.

## Appendices

### Templates and Tools
- Strategic planning templates
- Financial analysis worksheets
- Performance measurement tools
- Implementation checklists

### Additional Resources
- Recommended reading list
- Professional organizations
- Training programs
- Consulting services
"""

    def _generate_general_non_fiction(self, title: str, description: str) -> str:
        """Generate general non-fiction content"""
        return f"""
# {title}

## Introduction

"{title}" offers readers a comprehensive exploration of its subject matter, providing valuable insights and practical information. {description}

This book is structured to facilitate learning and application, with clear organization and accessible content.

## Chapter 1: Foundational Knowledge

### Core Concepts
- Essential terminology and definitions
- Historical context and background
- Fundamental principles and theories
- Basic applications and examples

### Learning Structure
- Clear chapter objectives
- Progressive difficulty level
- Practical examples and case studies
- Review questions and exercises

## Chapter 2: Intermediate Understanding

### Advanced Concepts
- Complex theories and models
- Interdisciplinary connections
- Current research and developments
- Practical implementation strategies

### Application Focus
- Real-world scenarios
- Problem-solving approaches
- Critical thinking exercises
- Collaborative learning opportunities

## Chapter 3: Comprehensive Analysis

### In-Depth Exploration
- Detailed case studies
- Comparative analysis
- Future trends and predictions
- Ethical considerations

### Skill Development
- Research methodology
- Analytical thinking
- Presentation skills
- Professional communication

## Chapter 4: Practical Implementation

### Actionable Strategies
- Step-by-step guidance
- Best practices and recommendations
- Common challenges and solutions
- Success measurement criteria

### Resource Development
- Templates and worksheets
- Reference materials
- Additional reading suggestions
- Professional development resources

## Conclusion and Next Steps

### Summary of Key Insights
- Main concepts reviewed
- Important takeaways highlighted
- Connections between chapters emphasized

### Continuing Education
- Further learning opportunities
- Professional certifications
- Community engagement
- Ongoing practice recommendations

## Supplementary Materials

### Appendices
- Glossary of terms
- Reference tables
- Additional resources
- Index for quick reference

### Online Support
- Companion website access
- Downloadable materials
- Community forums
- Updated information
"""

# Singleton instance
non_fiction_generator = NonFictionGenerator()
def clean_non_fiction_output(text: str) -> str:
    return _strip_fictional_paragraphs(text)

