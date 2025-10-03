# KDP Content Generation System
# This script generates content for KDP books based on different categories and niches

from content_strategy import get_content_strategy, get_chapter_structure
from metadata_analyzer import metadata_analyzer
from prompt_engine import prompt_engine

# Try to import AI service, but handle gracefully if not available
try:
    from ai_service import ai_service
    AI_AVAILABLE = True
except ImportError as e:
    print(f"AI service not available: {e}")
    AI_AVAILABLE = False
    ai_service = None

def generate_content(category, niche, title, description):
    """
    Generate content based on book metadata with hierarchical chapter structure
    """
    from generators.fiction_generator import fiction_generator
    from generators.non_fiction_generator import non_fiction_generator

    # Analyze metadata if category/niche not provided
    if not category or not niche:
        analysis = metadata_analyzer.analyze_metadata(title, description, category)
        category = analysis["category"]
        niche = analysis["niche"]

    # Get content strategy
    strategy = get_content_strategy(category, niche)

    # Get chapter structure from strategy (handles both old and new formats)
    chapter_structure = get_chapter_structure(strategy)

    # Generate content recursively for chapters and subchapters
    content_pieces = []
    for chapter_title, chapter_data in chapter_structure.items():
        chapter_content = generate_chapter_content(
            category, niche, title, description, chapter_title, chapter_data,
            fiction_generator, non_fiction_generator
        )
        content_pieces.append(chapter_content)

    # Combine all chapter contents
    full_content = "\n\n".join(content_pieces)
    return full_content

def generate_chapter_content(category, niche, title, description, chapter_title, chapter_data,
                           fiction_generator, non_fiction_generator):
    """
    Generate content for a chapter and its subchapters recursively
    """
    content_parts = []

    # Generate main chapter content
    if category.lower() == "fiction":
        chapter_content = fiction_generator.generate_chapter_content(title, description, niche, chapter_title)
    else:
        chapter_content = non_fiction_generator.generate_chapter_content(title, description, category, chapter_title)

    content_parts.append(chapter_content)

    # Generate subchapter content if they exist
    subchapters = chapter_data.get("subchapters", {})
    if subchapters:
        subchapter_contents = []
        for subchapter_title in subchapters.keys():
            if category.lower() == "fiction":
                subchapter_content = fiction_generator.generate_subchapter_content(
                    title, description, niche, chapter_title, subchapter_title
                )
            else:
                subchapter_content = non_fiction_generator.generate_subchapter_content(
                    title, description, category, chapter_title, subchapter_title
                )
            subchapter_contents.append(subchapter_content)

        if subchapter_contents:
            content_parts.append("\n".join(subchapter_contents))

    return "\n\n".join(content_parts)

# Example usage
if __name__ == "__main__":
    # Test with different book types
    fiction_book = {
        "category": "Fiction",
        "niche": "Fantasy",
        "title": "Dragons of Eldoria",
        "description": "A magical adventure in a fantasy world"
    }
    
    non_fiction_book = {
        "category": "Non-Fiction", 
        "niche": "Self-Help",
        "title": "7 Habits of Highly Effective People",
        "description": "A guide to personal development"
    }
    
    print("Fiction content:")
    print(generate_content(**fiction_book))
    print("\nNon-Fiction content:")
    print(generate_content(**non_fiction_book))
