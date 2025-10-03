"""
Fiction Content Generator
Generates fiction content with proper storytelling structure
"""

from ai_service import ai_service
from prompt_engine import prompt_engine

class FictionGenerator:
    def __init__(self):
        self.genre_templates = {
            "fantasy": self._generate_fantasy_content,
            "romance": self._generate_romance_content,
            "mystery": self._generate_mystery_content,
            "science_fiction": self._generate_sci_fi_content,
            "horror": self._generate_horror_content,
            "general": self._generate_general_fiction
        }

    def generate_content(self, title: str, description: str, genre: str = "general") -> str:
        """
        Generate fiction content based on genre
        """
        generator = self.genre_templates.get(genre.lower(), self._generate_general_fiction)
        return generator(title, description)

    def generate_chapter_content(self, title: str, description: str, genre: str, chapter_title: str) -> str:
        """
        Generate content for a specific chapter
        """
        # Generate chapter-specific prompt
        overall_context = f"Book: {title} - {description}. Genre: {genre}"
        chapter_prompt = prompt_engine.generate_chapter_prompt(chapter_title, f"Develop the {chapter_title.lower()} section of this {genre} story", overall_context)

        # Try AI service first
        content = ai_service.generate_chapter_content(chapter_prompt)

        # If AI fails, use static template as fallback
        if content.startswith("Error"):
            # Get the appropriate static generator based on genre
            genre_map = {
                "fantasy": self._generate_fantasy_content,
                "romance": self._generate_romance_content,
                "mystery": self._generate_mystery_content,
                "science_fiction": self._generate_sci_fi_content,
                "horror": self._generate_horror_content,
                "general": self._generate_general_fiction
            }
            static_generator = genre_map.get(genre.lower(), self._generate_general_fiction)

            # Generate full static content and extract the specific chapter
            full_content = static_generator(title, description)
            return self._extract_chapter_from_content(full_content, chapter_title, title)

        return content

    def _extract_chapter_from_content(self, full_content: str, chapter_title: str, title: str) -> str:
        """
        Extract a specific chapter from the full static content
        """
        lines = full_content.split('\n')
        chapter_lines = []
        in_chapter = False

        for line in lines:
            if line.startswith('## ') and chapter_title in line:
                in_chapter = True
                chapter_lines.append(line)
            elif line.startswith('## ') and in_chapter and len(chapter_lines) > 0:
                # Stop at the next chapter
                break
            elif in_chapter:
                chapter_lines.append(line)

        if chapter_lines:
            return '\n'.join(chapter_lines)
        else:
            # Fallback if chapter not found
            return f"## {chapter_title}\n\nThis chapter explores {chapter_title.lower()} in the story of {title}.\n\n[Chapter content from static template not found]"

    def generate_subchapter_content(self, title: str, description: str, genre: str, chapter_title: str, subchapter_title: str) -> str:
        """
        Generate content for a specific subchapter
        """
        # Generate subchapter-specific prompt
        overall_context = f"Book: {title} - {description}. Genre: {genre}. Chapter: {chapter_title}"
        subchapter_prompt = prompt_engine.generate_chapter_prompt(subchapter_title, f"Develop the {subchapter_title.lower()} subsection within {chapter_title}", overall_context)

        # Use AI service to generate detailed subchapter content
        return ai_service.generate_subchapter_content(subchapter_prompt)

    def _generate_fantasy_content(self, title: str, description: str) -> str:
        """Generate fantasy fiction content"""
        return f"""
# {title}

## Chapter 1: The Awakening

In the mystical realm of Eldoria, where ancient magic flows through crystal-clear rivers and towering spires pierce the enchanted sky, our story begins with the discovery of a hidden power. {description}

Elara, a young apprentice at the Arcane Academy, stumbles upon an ancient artifact that awakens dormant magical abilities within her. Little does she know that this discovery will thrust her into a world of wonder, danger, and destiny.

### The Ordinary World
Elara's life at the academy follows a predictable routine. She studies ancient spells, practices basic enchantments, and dreams of one day becoming a master mage. Her closest friend, Thorne, a skilled warrior with a mysterious past, notices subtle changes in her behavior.

### The Call to Adventure
During a routine expedition to the Forbidden Archives, Elara discovers a glowing crystal embedded in an ancient tome. As she touches it, visions of a crumbling world and a dark force threatening to consume all magic flood her mind.

### Refusal of the Call
Terrified by the visions and unsure of her newfound powers, Elara tries to ignore the crystal's call. She buries it deep in her chambers, hoping the strange occurrences will cease. But the magic within her grows stronger, causing uncontrolled bursts of energy.

## Chapter 2: The Journey Begins

### Meeting the Mentor
Elara seeks guidance from Master Aldric, the academy's most revered instructor. The wise old mage recognizes the signs of ancient magic and reveals that Elara carries the bloodline of the first mages. He warns her of the growing darkness that threatens their world.

### Crossing the Threshold
With Thorne at her side, Elara embarks on a perilous journey to the Crystal Mountains. Along the way, they encounter mystical creatures, navigate enchanted forests, and learn to harness Elara's emerging powers. The journey tests their friendship and forces Elara to confront her fears.

### Tests and Trials
Their path leads them through the Whispering Woods, where illusions challenge their perceptions, and the Caverns of Echoes, where past mistakes manifest as physical obstacles. Each trial strengthens Elara's magic and reveals more about her destiny.

## Chapter 3: Trials and Tribulations

### Allies and Enemies
In the ancient city of Sylvandor, Elara and Thorne find unexpected allies among the forest elves and the dwarven smiths. But they also attract the attention of dark forces seeking to exploit Elara's power for their own gain.

### The Road of Trials
The companions face increasingly dangerous challenges: battling shadow beasts in the Twilight Marshes, solving riddles in the Temple of Wisdom, and forging alliances with reluctant magical beings. Each victory brings them closer to understanding the true nature of the darkness threatening their world.

### The Innermost Cave
Deep within the Crystal Mountains, Elara confronts her greatest fear in the Chamber of Reflections. Here, she must face manifestations of her doubts and insecurities, represented as monstrous versions of herself and her loved ones.

## Chapter 4: The Climax

### The Supreme Ordeal
At the summit of Mount Celestia, Elara faces the Dark Sorcerer Malachar, who seeks to merge with the ancient crystal's power and become a god-like being. The battle tests not only Elara's magical prowess but also her courage, wisdom, and compassion.

### Reward and Revelation
In the heat of battle, Elara discovers that true power comes not from domination, but from harmony with the natural magical forces of the world. She learns that the crystal chose her not for her strength, but for her pure heart and willingness to protect others.

## Chapter 5: The Return

### The Road Back
With Malachar defeated, Elara and her companions begin the journey home. But the victory comes at a cost - the magical balance of the world has been disrupted, and new threats emerge from the shadows.

### Resurrection
Elara faces her darkest moment when a fragment of Malachar's power possesses Thorne, forcing her to make an impossible choice between saving her friend and protecting the crystal's power.

### Return with the Elixir
Having overcome this final trial, Elara returns to the academy not as a student, but as a guardian of magic. She brings with her the wisdom of balance and harmony, teaching others that true magic flows from the heart, not from conquest.

## Epilogue: A New Era

The realm of Eldoria enters a golden age of magic, where technology and enchantment coexist in harmony. Elara becomes a legendary figure, known as the Crystal Guardian, and her story inspires generations of mages to come.

Throughout the tale, themes of self-discovery, friendship, courage, and the responsible use of power weave together to create a rich tapestry of fantasy adventure. The world of Eldoria comes alive through vivid descriptions of magical landscapes, diverse cultures, and the eternal struggle between light and darkness.
"""

    def _generate_romance_content(self, title: str, description: str) -> str:
        """Generate romance fiction content"""
        return f"""
# {title}

## Chapter 1: First Sparks

In the bustling city of Willow Creek, where coffee shops serve as community hubs and book lovers find solace in cozy reading nooks, our story begins with an unexpected encounter. {description}

Emma Thornton, a dedicated bookstore owner with a passion for classic literature, finds herself at a local coffee shop on a rainy afternoon. She's buried in a stack of inventory orders when a charming stranger accidentally spills his coffee on her favorite scarf.

### The Meet-Cute
James Harrington, a successful architect with a reputation for being all work and no play, immediately offers to replace the ruined scarf. Their conversation flows effortlessly from literature to architecture, revealing shared interests and complementary personalities.

### Initial Attraction
As they talk, Emma notices James's warm smile and the way his eyes light up when discussing Renaissance architecture. James is captivated by Emma's knowledge of classic novels and her infectious enthusiasm for storytelling.

### First Impressions
Despite the promising start, both harbor reservations. Emma has been hurt by past relationships and focuses on her bookstore. James is recovering from a painful divorce and throws himself into his work to avoid emotional entanglements.

## Chapter 2: Growing Closer

### Building Trust
Over the next few weeks, James becomes a regular at Emma's bookstore. He starts with architecture books but gradually explores the fiction section under Emma's recommendations. Their conversations deepen as they share personal stories and dreams.

### Shared Experiences
James invites Emma to a local architecture exhibit, where she discovers his passion for preserving historical buildings. Emma introduces James to a literary salon, where he surprises everyone with his insightful analysis of classic novels.

### Emotional Connection
As they spend more time together, both begin to lower their defenses. Emma shares her fears of vulnerability, while James opens up about his failed marriage. They discover they complement each other perfectly - Emma's creativity balances James's practicality.

## Chapter 3: Challenges Arise

### External Obstacles
James receives a lucrative job offer in another city, threatening to separate them before their relationship can fully develop. Emma faces financial difficulties with her bookstore, making her question whether she can afford to pursue romance.

### Internal Conflicts
Emma struggles with trust issues from her past, causing her to push James away when he gets too close. James battles his fear of commitment, wondering if he's ready for another serious relationship.

### The Breaking Point
A misunderstanding arises when Emma overhears James discussing the job offer with a colleague, making her believe he's planning to leave without considering their relationship. Hurt and angry, Emma confronts him, leading to their first major argument.

## Chapter 4: Resolution

### Confrontation
James explains that he was actually considering turning down the job to stay in Willow Creek. Emma realizes she jumped to conclusions based on her past experiences. They have an honest conversation about their fears and insecurities.

### Reconciliation
Through tears and tender moments, they reaffirm their commitment to each other. James decides to pursue local projects, while Emma agrees to be more open about her feelings.

### Commitment
They plan a future together, with James proposing they combine their passions by renovating Emma's bookstore with architectural elements that reflect literary themes.

## Chapter 5: Happily Ever After

### The Wedding
Their wedding takes place in a beautifully restored garden, surrounded by friends and family. The ceremony incorporates literary readings and architectural symbolism, reflecting both their passions.

### Future Dreams
James and Emma embark on new adventures together - traveling to literary landmarks, collaborating on community projects, and building a life filled with love, creativity, and mutual support.

### Lasting Love
The story concludes with them reflecting on how an accidental coffee spill led to the most meaningful relationship of their lives, proving that sometimes the best love stories begin with the most unexpected encounters.

Throughout the narrative, themes of vulnerability, communication, personal growth, and the healing power of love create a compelling romance that resonates with readers' own experiences and hopes for love.
"""

    def _generate_mystery_content(self, title: str, description: str) -> str:
        """Generate mystery fiction content"""
        return f"""
# {title}

## Chapter 1: The Discovery

In the quiet coastal town of Raven's Cove, where Victorian mansions line the cliffs and fog rolls in from the sea like an unwelcome visitor, a shocking discovery shatters the peaceful morning routine. {description}

Detective Sarah Lawson, a no-nonsense investigator with a reputation for solving impossible cases, receives a call about a body found on the rocky shore below the prestigious Hawthorne Mansion.

### The Crime Scene
Sarah arrives to find the body of Elizabeth Hawthorne, the wealthy widow who owned the mansion, lying at the base of the cliff. At first glance, it appears to be a tragic accident, but Sarah notices subtle clues that suggest foul play.

### Initial Investigation
Interviewing the household staff reveals tensions beneath the surface. The butler speaks in riddles, the maid seems nervous, and Elizabeth's estranged nephew hovers suspiciously. Sarah discovers that Elizabeth was working on a mysterious manuscript before her death.

### Suspect Identification
The list of potential suspects grows: the ambitious nephew who stands to inherit the fortune, the loyal butler with a hidden past, the mysterious gardener who appears and disappears, and even Elizabeth's business partner with whom she had recent disagreements.

## Chapter 2: Gathering Evidence

### Interviewing Witnesses
Sarah conducts thorough interviews, each revealing layers of deception. The butler recounts Elizabeth's strange behavior in recent weeks, while the maid mentions hearing arguments late at night. The nephew provides an alibi that's too perfect to be believable.

### Collecting Clues
In Elizabeth's study, Sarah finds a hidden safe containing cryptic letters and a partially completed manuscript about a long-lost family secret. A torn ticket to a cruise ship suggests Elizabeth was planning to leave town.

### Following Leads
Sarah traces the cruise ticket to a luxury liner that departed the night before Elizabeth's death. Security footage shows her meeting with an unknown man at the dock. Meanwhile, forensic evidence reveals traces of a rare poison in Elizabeth's system.

## Chapter 3: Deepening Mystery

### False Trails
A red herring leads Sarah to investigate a local artist who was seen arguing with Elizabeth about a painting. The artist claims Elizabeth was trying to buy back a family portrait that revealed an embarrassing secret.

### Hidden Motives
Digging deeper into the Hawthorne family history, Sarah uncovers generations of secrets: illegitimate children, disputed inheritances, and a legendary family curse that some believe led to Elizabeth's death.

### Unexpected Twists
A second body is discovered - Elizabeth's business partner, found dead in his office with the same poison. This development suggests a larger conspiracy and raises questions about whether Elizabeth was the intended target.

## Chapter 4: The Breakthrough

### Connecting the Dots
Sarah discovers that both victims were working on a real estate development that would displace half the town's residents. The project promised enormous profits but at great human cost.

### Confronting Suspects
With evidence mounting, Sarah brings suspects in for questioning. The nephew cracks under pressure, revealing that Elizabeth discovered his embezzlement scheme. The butler admits to helping cover up family secrets for years.

### The Revelation
The true culprit emerges as Elizabeth's business partner, who poisoned her to prevent her from backing out of the development deal. His suicide note confesses everything, explaining how greed and desperation drove him to murder.

## Chapter 5: Resolution

### The Final Confrontation
Although the killer is dead, Sarah must still prove the case in court. She presents her evidence methodically, connecting all the clues and motives into a compelling narrative.

### Justice Served
The court case brings closure to the community, exposing corruption and bringing about positive changes in Raven's Cove. The development project is canceled, and funds are redirected to community improvements.

### Loose Ends Tied
Sarah reflects on the case, noting how seemingly unrelated clues formed a complete picture. She learns valuable lessons about human nature and the complexity of truth.

## Epilogue: New Beginnings

The town of Raven's Cove begins to heal, with the Hawthorne Mansion converted into a community center. Sarah continues her work as a detective, knowing that every mystery holds the potential for understanding human nature more deeply.

The story weaves together elements of suspense, character development, and social commentary, creating a mystery that engages readers intellectually while exploring themes of greed, justice, and redemption.
"""

    def _generate_sci_fi_content(self, title: str, description: str) -> str:
        """Generate science fiction content"""
        return f"""
# {title}

## Chapter 1: New Frontiers

In the year 2147, humanity has colonized Mars and established outposts on Europa, but the greatest discovery awaits in the uncharted depths of space. {description}

Dr. Elena Vasquez, a brilliant xenobiologist aboard the research vessel Odyssey, makes a breakthrough that will change the course of human history.

### The Discovery
While exploring an uncharted nebula, the Odyssey encounters an ancient alien artifact - a crystalline structure pulsing with unknown energy. Elena's initial scans reveal that it's not just an object, but a living, intelligent entity.

### First Contact
As Elena studies the artifact, it begins to communicate through patterns of light and energy. The entity reveals itself as a guardian of knowledge from a civilization that existed millions of years ago. It offers humanity access to advanced technology and scientific understanding.

### Ethical Dilemmas
The discovery raises profound questions: Should humanity accept this gift? What responsibilities come with such knowledge? Elena must navigate the competing interests of scientists, military leaders, and politicians.

## Chapter 2: Technological Integration

### Understanding the Technology
The alien artifact provides blueprints for revolutionary technologies: unlimited clean energy, advanced medical treatments, and faster-than-light travel. But each advancement comes with warnings about potential misuse.

### Social Impact
As the technology spreads, society begins to change. Diseases that plagued humanity for centuries become curable, but this leads to overpopulation concerns. Clean energy eliminates resource wars, but creates economic disruption.

### Personal Transformation
Elena's own life changes dramatically. The alien knowledge enhances her cognitive abilities, allowing her to solve complex problems instantly. But she struggles with the isolation of being the only human who can fully communicate with the entity.

## Chapter 3: Challenges and Conflicts

### External Threats
Not all humans welcome the alien technology. A radical group called the Purists believes that humanity should reject the "alien contamination" and return to a simpler way of life. They launch attacks on research facilities.

### Internal Struggles
Elena discovers that the alien entity has its own agenda. It seeks to guide humanity toward a more enlightened path, but its methods sometimes conflict with human free will and cultural values.

### Moral Quandaries
The technology reveals that humanity's current path leads to self-destruction within a century. The entity offers solutions, but they require fundamental changes to human society and individual behavior.

## Chapter 4: Climax and Revelation

### The Ultimate Choice
Elena faces a critical decision: destroy the artifact to preserve human autonomy, or allow it to continue sharing knowledge that could save humanity but fundamentally change what it means to be human.

### Revelation of Truth
The entity reveals its true nature - it's not just a repository of knowledge, but a seed from an advanced civilization that travels the galaxy, planting the seeds of enlightenment on developing worlds.

### Personal Sacrifice
Elena's choice requires her to make a profound personal sacrifice. She must decide between her own humanity and the greater good of her species.

## Chapter 5: New Era

### Integration and Adaptation
Humanity embraces the alien technology while maintaining its cultural identity. Society evolves to incorporate new ethical frameworks and social structures.

### Hope for the Future
The story concludes with humanity on a new path, exploring the stars with wisdom and compassion learned from their alien benefactors.

### Ongoing Questions
Even as humanity advances, new mysteries emerge. The entity hints at greater threats in the galaxy, suggesting that humanity's journey of discovery has only just begun.

The narrative explores themes of technological advancement, ethical responsibility, cultural change, and humanity's place in the universe, creating a thought-provoking science fiction story that combines hard science concepts with philosophical depth.
"""

    def _generate_horror_content(self, title: str, description: str) -> str:
        """Generate horror fiction content"""
        return f"""
# {title}

## Chapter 1: The Uneasy Calm

In the sleepy town of Blackwood Hollow, where Victorian houses line cobblestone streets and autumn leaves whisper secrets to the wind, an ancient evil begins to stir. {description}

Mark and Sarah Whitaker move into their dream home, a charming Victorian mansion with a tragic history. They dismiss the local legends as superstition, unaware that some stories are all too real.

### The House's History
The locals warn the couple about the mansion's dark past - a family murdered in the 1800s, their spirits said to still wander the halls. Mark laughs it off as nonsense, but Sarah feels an inexplicable chill whenever she enters certain rooms.

### First Signs
Strange occurrences begin immediately: doors that open by themselves, whispers in empty rooms, and objects that move when no one is watching. Sarah finds old photographs in the attic showing faces that seem to watch her.

### Growing Dread
The couple experiences increasingly terrifying events. Sarah wakes to find herself sleepwalking in the garden, her nightgown covered in dirt. Mark hears children's laughter coming from the empty nursery upstairs.

## Chapter 2: Escalating Terror

### The Entity Reveals Itself
The hauntings become more aggressive. Sarah sees a woman in Victorian clothing watching her from the mirror. Mark feels icy hands grasping his ankles at night. The temperature in the house drops inexplicably.

### Research and Discovery
Desperate for answers, the couple researches the house's history. They discover that the murdered family included a little girl named Emily, who was particularly cruel to her siblings. Sarah begins to suspect that Emily's spirit is the source of the terror.

### Psychological Strain
The constant fear begins to affect their relationship. Mark becomes irritable and accusatory, while Sarah withdraws into herself. They question their sanity as the line between reality and nightmare blurs.

## Chapter 3: The Heart of Darkness

### Confronting the Past
Sarah discovers Emily's diary in a hidden compartment. The entries reveal a child consumed by jealousy and rage, who made a pact with dark forces to eliminate her siblings. The diary ends abruptly on the night of the murders.

### Supernatural Manifestations
The hauntings escalate to physical violence. Objects fly across rooms, walls bleed, and spectral figures appear in mirrors. The couple realizes they're not just dealing with ghosts, but with something more malevolent.

### Breaking Point
During a particularly violent manifestation, Mark is possessed by Emily's spirit. Sarah must perform an exorcism ritual she found in an ancient book to save him, all while the house itself seems to come alive with malevolent intent.

## Chapter 4: The Final Confrontation

### The Ritual
Sarah gathers the necessary items for the exorcism: salt, holy water, and a silver dagger. As she begins the ritual, the house fights back with everything it has - walls that shift like living flesh, floors that become quicksand.

### Revelation
During the exorcism, Sarah learns the truth: Emily didn't just make a pact with dark forces - she became one. The house feeds on fear and rage, growing stronger with each victim's terror.

### Ultimate Sacrifice
To save Mark and end the curse, Sarah must confront Emily's spirit directly. She enters the entity's realm, facing her own fears and insecurities manifested as monstrous versions of her deepest regrets.

## Chapter 5: Aftermath

### Breaking the Curse
Sarah succeeds in banishing Emily's spirit, but not without cost. The house is forever changed, and both she and Mark carry the psychological scars of their ordeal.

### Lingering Effects
Even after the exorcism, subtle hauntings continue. The couple learns that some evils leave permanent marks on the soul, and that the greatest horrors are often those we carry within ourselves.

### New Understanding
The experience teaches them that some darkness cannot be fully banished, only contained. They leave Blackwood Hollow forever changed, carrying both wisdom and trauma from their encounter with the supernatural.

The story builds tension through psychological horror, supernatural elements, and character-driven terror, exploring themes of guilt, redemption, and the lingering power of past atrocities.
"""

    def _generate_general_fiction(self, title: str, description: str) -> str:
        """Generate general fiction content"""
        return f"""
# {title}

## Chapter 1: The Beginning

In the tapestry of everyday life, where ordinary moments weave together to create extraordinary stories, our narrative begins with a seemingly routine day that holds the seeds of transformation. {description}

Anna Mitchell, a thirty-five-year-old graphic designer living in a bustling city apartment, wakes to find that her carefully constructed life is about to unravel in unexpected ways.

### Ordinary Routine
Anna's days follow a predictable pattern: morning coffee at her favorite café, hours spent creating digital art, evenings with takeout and streaming shows. She's content but not particularly fulfilled, having settled into the comfortable rhythm of adulting.

### The Catalyst
A chance encounter at the café changes everything. She meets David, a mysterious man with kind eyes and a notebook full of handwritten stories. Their conversation flows effortlessly, touching on dreams deferred and paths not taken.

### First Stirrings
That night, Anna can't sleep. She finds herself questioning the choices that led her to this point. Was she truly happy, or just comfortable? The encounter with David awakens something dormant within her.

## Chapter 2: Rising Complications

### New Connections
Anna and David begin meeting regularly at the café. He shares stories from his travels, while she shows him her digital artwork. They discover shared interests in literature, art, and the human experience.

### Internal Conflict
As their friendship deepens, Anna struggles with her growing feelings. She's been hurt before and built walls around her heart. David seems perfect, but she's afraid of vulnerability and potential loss.

### External Pressures
Work becomes more demanding as Anna takes on a major project. Her friends notice her distraction and encourage her to pursue the connection with David. Her mother calls with concerns about Anna's "singleton" status.

## Chapter 3: Deepening Relationships

### Emotional Intimacy
Anna and David open up about their pasts. She shares her fears of abandonment from her parents' divorce, while he reveals his struggle with depression following a career setback. Their vulnerability creates a profound bond.

### Shared Adventures
They explore the city together: visiting art galleries, attending literary readings, and taking spontaneous weekend trips. Each experience reveals new facets of their personalities and strengthens their connection.

### Growing Challenges
David's work requires him to consider a job offer in another city. Anna faces her own career crossroads when offered a promotion that would require relocating. Both must confront whether their connection is worth fighting for.

## Chapter 4: Climax and Resolution

### The Breaking Point
A misunderstanding threatens to end their relationship. Anna overhears a conversation that makes her believe David is planning to leave without her. Hurt and angry, she confronts him, leading to an emotional argument.

### Honest Communication
Through tears and raised voices, they finally communicate openly. David explains that he was considering turning down the job to stay with her. Anna admits her fears and insecurities.

### Reconciliation
They emerge from the confrontation stronger, having faced their demons and chosen each other. The experience teaches them that love requires courage, communication, and the willingness to be vulnerable.

## Chapter 5: New Beginnings

### Future Plans
Anna and David decide to face the future together. She accepts a new position that allows creative freedom, while he finds work that fulfills his passion for writing. They plan a cross-country road trip to celebrate their commitment.

### Personal Growth
Both characters have grown through their journey. Anna learns to embrace vulnerability, while David discovers the healing power of connection. Their relationship becomes a source of strength rather than fear.

### Hopeful Conclusion
The story ends with them looking toward the future with optimism. They've learned that the most meaningful relationships require work, but the rewards are worth the effort.

The narrative explores universal themes of love, personal growth, communication, and the courage to pursue authentic connections in an increasingly disconnected world.
"""

# Singleton instance
fiction_generator = FictionGenerator()