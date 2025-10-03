
# GLOBAL GUARD: For non-fiction strategies, templates must avoid fictional narratives.
# When generating non-fiction, DO NOT include fictional characters, made-up stories, or narrative vignettes.

"""
Content Strategy System
Defines templates and strategies for different book categories and niches
"""

CONTENT_STRATEGIES = {
    "fiction": {
        "fantasy": {
            "template": "Create an engaging fantasy story with {title}. Include magical elements, world-building, and character development.",
            "structure": {
                "Chapter 1: The Awakening": {
                    "subchapters": {
                        "The Ordinary World": {},
                        "The Call to Adventure": {},
                        "Refusal of the Call": {}
                    }
                },
                "Chapter 2: The Journey Begins": {
                    "subchapters": {
                        "Meeting the Mentor": {},
                        "Crossing the Threshold": {},
                        "Tests and Trials": {}
                    }
                },
                "Chapter 3: Trials and Tribulations": {
                    "subchapters": {
                        "Allies and Enemies": {},
                        "The Road of Trials": {},
                        "The Innermost Cave": {}
                    }
                },
                "Chapter 4: The Climax": {
                    "subchapters": {
                        "The Supreme Ordeal": {},
                        "Reward and Revelation": {}
                    }
                },
                "Chapter 5: The Return": {
                    "subchapters": {
                        "The Road Back": {},
                        "Resurrection": {},
                        "Return with the Elixir": {}
                    }
                }
            },
            "tone": "imaginative, descriptive, engaging"
        },
        "romance": {
            "template": "Write a romantic story titled {title}. Focus on emotional connections, relationship development, and heartfelt moments.",
            "structure": {
                "Chapter 1: First Sparks": {
                    "subchapters": {
                        "The Meet-Cute": {},
                        "Initial Attraction": {},
                        "First Impressions": {}
                    }
                },
                "Chapter 2: Growing Closer": {
                    "subchapters": {
                        "Building Trust": {},
                        "Shared Experiences": {},
                        "Emotional Connection": {}
                    }
                },
                "Chapter 3: Challenges Arise": {
                    "subchapters": {
                        "External Obstacles": {},
                        "Internal Conflicts": {},
                        "The Breaking Point": {}
                    }
                },
                "Chapter 4: Resolution": {
                    "subchapters": {
                        "Confrontation": {},
                        "Reconciliation": {},
                        "Commitment": {}
                    }
                },
                "Chapter 5: Happily Ever After": {
                    "subchapters": {
                        "The Proposal": {},
                        "Wedding Plans": {},
                        "Future Dreams": {}
                    }
                }
            },
            "tone": "emotional, passionate, heartfelt"
        },
        "mystery": {
            "template": "Craft a mystery story for {title}. Include clues, suspense, and a satisfying reveal.",
            "structure": {
                "Chapter 1: The Crime": {
                    "subchapters": {
                        "Discovery of the Crime": {},
                        "Initial Investigation": {},
                        "Suspect Identification": {}
                    }
                },
                "Chapter 2: Gathering Evidence": {
                    "subchapters": {
                        "Interviewing Witnesses": {},
                        "Collecting Clues": {},
                        "Following Leads": {}
                    }
                },
                "Chapter 3: Deepening Mystery": {
                    "subchapters": {
                        "False Trails": {},
                        "Hidden Motives": {},
                        "Unexpected Twists": {}
                    }
                },
                "Chapter 4: The Breakthrough": {
                    "subchapters": {
                        "Connecting the Dots": {},
                        "Confronting Suspects": {},
                        "The Revelation": {}
                    }
                },
                "Chapter 5: Resolution": {
                    "subchapters": {
                        "The Final Confrontation": {},
                        "Justice Served": {},
                        "Loose Ends Tied": {}
                    }
                }
            },
            "tone": "suspenseful, mysterious, intriguing"
        }
    },
    "non-fiction": {
            # Non-fiction guard: templates under this key must NOT include fictional content.

        "self_help": {
            "template": "Create a practical self-help guide for {title}. Provide actionable advice, exercises, and real-world examples.",
            "structure": {
                "Chapter 1: Understanding Your Challenge": {
                    "subchapters": {
                        "Identifying the Problem": {},
                        "Common Symptoms": {},
                        "Root Causes": {}
                    }
                },
                "Chapter 2: Building Foundations": {
                    "subchapters": {
                        "Core Principles": {},
                        "Essential Mindset": {},
                        "Basic Tools": {}
                    }
                },
                "Chapter 3: Practical Implementation": {
                    "subchapters": {
                        "Daily Practices": {},
                        "Weekly Routines": {},
                        "Tracking Progress": {}
                    }
                },
                "Chapter 4: Real-World Application": {
                    "subchapters": {
                        "Case Studies": {},
                        "Success Stories": {},
                        "Common Pitfalls": {}
                    }
                },
                "Chapter 5: Long-Term Success": {
                    "subchapters": {
                        "Maintenance Strategies": {},
                        "Advanced Techniques": {},
                        "Building Support": {}
                    }
                }
            },
            "tone": "motivational, practical, supportive"
        },
        "educational": {
            "template": "Develop an educational book about {title}. Present information clearly with examples, diagrams, and learning activities.",
            "structure": {
                "Chapter 1: Introduction to the Subject": {
                    "subchapters": {
                        "Overview and Context": {},
                        "Learning Objectives": {},
                        "Prerequisites": {}
                    }
                },
                "Chapter 2: Fundamental Concepts": {
                    "subchapters": {
                        "Core Principles": {},
                        "Key Terminology": {},
                        "Basic Applications": {}
                    }
                },
                "Chapter 3: Advanced Topics": {
                    "subchapters": {
                        "Complex Theories": {},
                        "Detailed Analysis": {},
                        "Critical Thinking": {}
                    }
                },
                "Chapter 4: Practical Applications": {
                    "subchapters": {
                        "Real-World Examples": {},
                        "Case Studies": {},
                        "Hands-on Exercises": {}
                    }
                },
                "Chapter 5: Assessment and Review": {
                    "subchapters": {
                        "Knowledge Check": {},
                        "Comprehensive Review": {},
                        "Further Reading": {}
                    }
                }
            },
            "tone": "informative, clear, educational"
        },
        "cookbook": {
            "template": "Create cookbook content for {title}. Include recipes, cooking tips, ingredient information, and serving suggestions.",
            "structure": {
                "Chapter 1: Culinary Foundations": {
                    "subchapters": {
                        "Kitchen Essentials": {},
                        "Basic Techniques": {},
                        "Safety Guidelines": {}
                    }
                },
                "Chapter 2: Ingredient Mastery": {
                    "subchapters": {
                        "Fresh Produce": {},
                        "Proteins and Dairy": {},
                        "Pantry Staples": {}
                    }
                },
                "Chapter 3: Recipe Collection": {
                    "subchapters": {
                        "Appetizers": {},
                        "Main Courses": {},
                        "Desserts": {}
                    }
                },
                "Chapter 4: Advanced Techniques": {
                    "subchapters": {
                        "Specialty Cooking": {},
                        "Presentation": {},
                        "Dietary Adaptations": {}
                    }
                },
                "Chapter 5: Meal Planning": {
                    "subchapters": {
                        "Weekly Menus": {},
                        "Special Occasions": {},
                        "Budget Cooking": {}
                    }
                }
            },
            "tone": "practical, descriptive, helpful"
        },
        "business": {
            "template": "Write business content for {title}. Focus on strategies, case studies, and practical implementation guides.",
            "structure": {
                "Chapter 1: Business Fundamentals": {
                    "subchapters": {
                        "Industry Overview": {},
                        "Market Analysis": {},
                        "Competitive Landscape": {}
                    }
                },
                "Chapter 2: Strategic Planning": {
                    "subchapters": {
                        "Vision and Mission": {},
                        "Goal Setting": {},
                        "SWOT Analysis": {}
                    }
                },
                "Chapter 3: Operational Excellence": {
                    "subchapters": {
                        "Process Optimization": {},
                        "Quality Management": {},
                        "Performance Metrics": {}
                    }
                },
                "Chapter 4: Leadership and Management": {
                    "subchapters": {
                        "Team Development": {},
                        "Communication Strategies": {},
                        "Decision Making": {}
                    }
                },
                "Chapter 5: Growth and Innovation": {
                    "subchapters": {
                        "Scaling Strategies": {},
                        "Innovation Management": {},
                        "Future Planning": {}
                    }
                }
            },
            "tone": "professional, analytical, strategic"
        }
    },
    "children": {
        "picture_books": {
            "template": "Create a children's picture book titled {title}. Use simple language, rhyming patterns, and educational themes.",
            "structure": {
                "Chapter 1: The Beginning": {
                    "subchapters": {
                        "Meet the Characters": {},
                        "The Setting": {},
                        "The Problem": {}
                    }
                },
                "Chapter 2: The Adventure": {
                    "subchapters": {
                        "First Challenge": {},
                        "Making Friends": {},
                        "Learning Something New": {}
                    }
                },
                "Chapter 3: The Climax": {
                    "subchapters": {
                        "The Big Challenge": {},
                        "Using What They Learned": {},
                        "Teamwork": {}
                    }
                },
                "Chapter 4: The Resolution": {
                    "subchapters": {
                        "Solving the Problem": {},
                        "Celebrating Success": {},
                        "The Lesson Learned": {}
                    }
                }
            },
            "tone": "playful, educational, rhyming"
        },
        "educational": {
            "template": "Develop educational content for children about {title}. Make it engaging with activities, questions, and interactive elements.",
            "structure": {
                "Chapter 1: Getting Started": {
                    "subchapters": {
                        "What We'll Learn": {},
                        "Fun Facts": {},
                        "Getting Excited": {}
                    }
                },
                "Chapter 2: Learning the Basics": {
                    "subchapters": {
                        "Key Concepts": {},
                        "Simple Examples": {},
                        "Practice Activities": {}
                    }
                },
                "Chapter 3: Going Deeper": {
                    "subchapters": {
                        "Advanced Ideas": {},
                        "Real-World Connections": {},
                        "Creative Projects": {}
                    }
                },
                "Chapter 4: Review and Fun": {
                    "subchapters": {
                        "What We Learned": {},
                        "Fun Review Games": {},
                        "Celebrating Learning": {}
                    }
                }
            },
            "tone": "engaging, educational, fun"
        }
    }
}

def get_content_strategy(category, niche):
    """
    Get content strategy for a specific category and niche
    """
    category = category.lower()
    niche = niche.lower().replace(" ", "_")

    # Find matching strategy
    if category in CONTENT_STRATEGIES:
        if niche in CONTENT_STRATEGIES[category]:
            return CONTENT_STRATEGIES[category][niche]
        # Return default for category if niche not found
        return get_default_strategy(category)

    # Return general non-fiction as default
    return get_default_strategy("non-fiction")

def get_default_strategy(category):
    """
    Get default strategy for a category
    """
    defaults = {
        "fiction": {
            "template": "Write a compelling story titled {title}. Develop characters, plot, and setting.",
            "structure": ["Introduction", "Development", "Climax", "Resolution"],
            "tone": "engaging, descriptive"
        },
        "non-fiction": {
            # Non-fiction guard: templates under this key must NOT include fictional content.

            "template": "Create informative content about {title}. Provide valuable information and practical insights.",
            "structure": ["Introduction", "Main Content", "Examples", "Conclusion"],
            "tone": "informative, professional"
        },
        "children": {
            "template": "Create engaging content for children about {title}. Use simple language and educational themes.",
            "structure": ["Introduction", "Learning", "Activity", "Conclusion"],
            "tone": "educational, fun"
        }
    }

    return defaults.get(category.lower(), defaults["non-fiction"])

def generate_prompt_from_strategy(strategy, title, description):
    """
    Generate a dynamic prompt from strategy
    """
    base_prompt = strategy["template"].format(title=title)

    prompt_parts = [
        base_prompt,
        f"Book description: {description}",
        f"Writing tone: {strategy['tone']}",
    ]

    # Handle both old list format and new nested dict format
    structure = strategy.get("structure", [])
    if isinstance(structure, dict):
        # New nested format
        chapters = list(structure.keys())
        prompt_parts.append(f"Suggested chapter structure: {', '.join(chapters)}")
        prompt_parts.append("Each chapter should include relevant subchapters with detailed content.")
    else:
        # Old list format
        prompt_parts.append(f"Suggested structure: {', '.join(structure)}")

    prompt_parts.extend([
        "Include practical examples and actionable content where appropriate.",
        "Ensure the content is original, engaging, and provides value to readers."
    ])

    return "\n".join(prompt_parts)

def get_chapter_structure(strategy):
    """
    Extract chapter structure from strategy, handling both formats
    """
    structure = strategy.get("structure", [])
    if isinstance(structure, dict):
        return structure
    else:
        # Convert old list format to dict format for consistency
        return {chapter: {"subchapters": {}} for chapter in structure}
