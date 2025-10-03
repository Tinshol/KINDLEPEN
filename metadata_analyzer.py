"""
Metadata Analyzer
Analyzes book metadata to determine appropriate content strategy
"""

import re
from typing import Dict, List, Tuple

class MetadataAnalyzer:
    def __init__(self):
        self.category_keywords = {
            "fiction": [
                "novel", "story", "tale", "fiction", "fantasy", "romance", 
                "mystery", "thriller", "science fiction", "sci-fi", "horror",
                "adventure", "young adult", "ya", "children's", "picture book"
            ],
            "non-fiction": [
                "guide", "manual", "how to", "self-help", "business", "education",
                "cookbook", "recipe", "health", "fitness", "diet", "finance",
                "investment", "history", "biography", "memoir", "academic",
                "textbook", "reference", "non-fiction"
            ],
            "children": [
                "children", "kids", "child", "picture book", "bedtime story",
                "educational", "learning", "toddler", "preschool", "elementary"
            ]
        }
        
        self.niche_keywords = {
            "fantasy": ["fantasy", "magic", "dragon", "wizard", "kingdom", "quest"],
            "romance": ["romance", "love", "relationship", "heart", "passion"],
            "mystery": ["mystery", "crime", "detective", "suspense", "thriller"],
            "self-help": ["self-help", "motivation", "improvement", "success", "happiness"],
            "educational": ["education", "learn", "teaching", "study", "academic"],
            "cookbook": ["cookbook", "recipe", "cooking", "food", "cuisine"],
            "business": ["business", "management", "leadership", "strategy", "entrepreneur"],
            "picture_books": ["picture book", "children's book", "illustrated", "bedtime"],
            "educational_children": ["educational", "learning", "abc", "numbers", "colors"]
        }

    def analyze_metadata(self, title: str, description: str, category: str = "") -> Dict:
        """
        Analyze book metadata to determine appropriate category and niche
        """
        text = f"{title} {description}".lower()
        
        # Determine category if not provided
        if not category:
            category = self._determine_category(text)
        
        # Determine niche
        niche = self._determine_niche(text, category)
        
        # Extract key themes
        themes = self._extract_themes(text)
        
        # Determine target audience
        audience = self._determine_audience(text)
        
        # Determine writing tone
        tone = self._determine_tone(text, category, niche)
        
        return {
            "category": category,
            "niche": niche,
            "themes": themes,
            "target_audience": audience,
            "suggested_tone": tone,
            "keywords": self._extract_keywords(text)
        }

    def _determine_category(self, text: str) -> str:
        """Determine the most likely category based on keywords"""
        scores = {}
        
        for category, keywords in self.category_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text)
            scores[category] = score
        
        # Return category with highest score, default to non-fiction
        return max(scores.items(), key=lambda x: x[1])[0] if scores else "non-fiction"

    def _determine_niche(self, text: str, category: str) -> str:
        """Determine the niche within a category"""
        if category not in self.niche_keywords:
            return "general"
        
        scores = {}
        for niche, keywords in self.niche_keywords.items():
            if niche.startswith(category + "_") or category in ["fiction", "non-fiction", "children"]:
                score = sum(1 for keyword in keywords if keyword in text)
                scores[niche] = score
        
        # Return niche with highest score, default to general
        return max(scores.items(), key=lambda x: x[1])[0] if scores else "general"

    def _extract_themes(self, text: str) -> List[str]:
        """Extract key themes from text"""
        # Common theme words (simplified approach)
        theme_words = [
            "love", "adventure", "mystery", "success", "health", "wealth",
            "happiness", "friendship", "family", "business", "education",
            "cooking", "travel", "technology", "science", "history"
        ]
        
        return [word for word in theme_words if word in text]

    def _determine_audience(self, text: str) -> str:
        """Determine target audience"""
        if any(word in text for word in ["children", "kids", "child", "toddler", "preschool"]):
            return "children"
        elif any(word in text for word in ["young adult", "ya", "teen", "teenager"]):
            return "young_adult"
        elif any(word in text for word in ["adult", "professional", "business"]):
            return "adult"
        else:
            return "general"

    def _determine_tone(self, text: str, category: str, niche: str) -> str:
        """Determine appropriate writing tone"""
        tone_map = {
            "fiction": {
                "fantasy": "imaginative, descriptive",
                "romance": "emotional, passionate", 
                "mystery": "suspenseful, intriguing",
                "general": "engaging, descriptive"
            },
            "non-fiction": {
                "self-help": "motivational, practical",
                "educational": "informative, clear",
                "cookbook": "practical, descriptive",
                "business": "professional, analytical",
                "general": "informative, professional"
            },
            "children": {
                "picture_books": "playful, educational",
                "educational_children": "engaging, fun",
                "general": "educational, fun"
            }
        }
        
        return tone_map.get(category, {}).get(niche, "professional, informative")

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract important keywords from text"""
        # Simple keyword extraction (can be enhanced with NLP)
        words = re.findall(r'\b[a-z]{4,}\b', text.lower())
        word_freq = {}
        
        for word in words:
            if word not in self._get_stopwords():
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # Return top 10 keywords
        return sorted(word_freq, key=word_freq.get, reverse=True)[:10]

    def _get_stopwords(self) -> set:
        """Get common stopwords to filter out"""
        return {
            "the", "and", "or", "but", "in", "on", "at", "to", "for", "of",
            "with", "by", "as", "is", "are", "was", "were", "be", "been",
            "being", "have", "has", "had", "do", "does", "did", "will",
            "would", "could", "should", "may", "might", "must", "can"
        }

# Singleton instance
metadata_analyzer = MetadataAnalyzer()
