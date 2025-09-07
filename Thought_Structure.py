# THOUGHT STRUCTURE - HIERARCHICAL LANGUAGE TAXONOMY
# This file contains the complete thought structure for rap generation with syllable rules

# ESSAY STRUCTURE
"""
Essay 1-* Paragraphs -> if many, joined by {transition words of 2 syllable}
Paragraph 1-* sentences -> if many, joined by {transition words of 1 or 2 syllable}
Sentence 1-* clauses -> if many, joined by {simple transition words of 1 syllable}

clause = Main Clause + 1-* subordinate clauses 
Main clause = {subject} + {Action} + {object}
subordinate clause = {conjunction} + {preposition}{object}

Subject/Object = {Adjective}{Noun}
Action = {Adverb}{Verb}
Preposition = ({Space}/{Time}/{Manner})

Space = {Location}/{Direction}/{Position}
Time = {Moment}/{Duration}/{Frequency}
Manner = {How}/{Way}/{Method}
"""

# SYLLABLE COUNTING RULES
SYLLABLE_RULES = {
    "element_syllable_targets": [3, 6, 9],  # Each element must add up to 3, 6, or 9 syllables
    
    "subject_object_patterns": {
        "3_syllable": {
            "2_1": [  # Adjective (2) + Noun (1)
                "pretty girl", "city word", "cookie steam", "funny dream",
                "happy boy", "crazy man", "silly cat", "brave dog",
                "wise owl", "fast car", "big house", "small tree"
            ],
            "1_2": [  # Adjective (1) + Noun (2)
                "hot city", "stop killer", "top dealer", "squat feeler",
                "red flower", "blue water", "green forest", "black night",
                "white snow", "gold sun", "soft pillow", "hard rock"
            ]
        },
        "6_syllable": {
            "3_3": [  # Adjective (3) + Noun (3)
                "wandering carpenter", "dangerous avenger",
                "beautiful warrior", "powerful speaker",
                "wonderful teacher", "fearless fighter"
            ],
            "3_2_1": [  # Adjective (3) + Adjective (2) + Noun (1)
                "beautiful little rose", "wonderful happy time",
                "powerful strong man", "fearless brave heart",
                "wonderful bright day", "beautiful sweet song"
            ]
        },
        "9_syllable": {
            "4_3_2": [  # Adjective (4) + Adjective (3) + Noun (2)
                "extraordinary powerful speaker", "magnificent beautiful warrior",
                "incredible wonderful teacher", "phenomenal fearless fighter"
            ],
            "3_3_3": [  # Adjective (3) + Adjective (3) + Noun (3)
                "wandering dangerous carpenter", "beautiful powerful avenger",
                "wonderful fearless warrior", "powerful beautiful speaker"
            ]
        }
    },
    
    "action_patterns": {
        "3_syllable": {
            "1_2": [  # Adverb (1) + Verb (2)
                "fast running", "hard fighting", "soft speaking",
                "loud singing", "quiet walking", "bright shining"
            ],
            "2_1": [  # Adverb (2) + Verb (1)
                "quickly run", "slowly walk", "gently speak",
                "fiercely fight", "sweetly sing", "brightly shine"
            ]
        },
        "6_syllable": {
            "2_2_2": [  # Adverb (2) + Adverb (2) + Verb (2)
                "quickly fiercely fighting", "gently sweetly speaking",
                "brightly loudly singing", "softly quietly walking"
            ],
            "3_3": [  # Adverb (3) + Verb (3)
                "beautifully wandering", "powerfully speaking",
                "wonderfully teaching", "fearlessly fighting"
            ]
        }
    },
    
    "preposition_patterns": {
        "3_syllable": {
            "space": {
                "location": ["in the city", "on the street", "at the park"],
                "direction": ["to the house", "from the school", "toward the light"],
                "position": ["above the clouds", "below the ground", "beside the tree"]
            },
            "time": {
                "moment": ["at midnight", "in morning", "during night"],
                "duration": ["for hours", "since dawn", "until dusk"],
                "frequency": ["every day", "each week", "once month"]
            },
            "manner": {
                "how": ["with courage", "by force", "through pain"],
                "way": ["like thunder", "as lightning", "than fire"],
                "method": ["using strength", "via wisdom", "through power"]
            }
        },
        "6_syllable": {
            "space": {
                "location": ["in the beautiful city", "on the dangerous street"],
                "direction": ["toward the powerful light", "from the wonderful school"],
                "position": ["above the magnificent clouds", "beside the fearless tree"]
            },
            "time": {
                "moment": ["at the midnight hour", "in the morning light"],
                "duration": ["for countless hours", "since the dawn broke"],
                "frequency": ["every single day", "each passing week"]
            },
            "manner": {
                "how": ["with incredible courage", "by powerful force"],
                "way": ["like thunder crashing", "as lightning striking"],
                "method": ["using ancient wisdom", "via powerful strength"]
            }
        },
        "9_syllable": {
            "space": {
                "location": ["in the extraordinarily beautiful city"],
                "direction": ["toward the magnificently powerful light"],
                "position": ["above the incredibly magnificent clouds"]
            },
            "time": {
                "moment": ["at the phenomenally midnight hour"],
                "duration": ["for the incredibly countless hours"],
                "frequency": ["every single passing day"]
            },
            "manner": {
                "how": ["with the extraordinarily incredible courage"],
                "way": ["like the magnificently thunder crashing"],
                "method": ["using the phenomenally ancient wisdom"]
            }
        }
    }
}

# TRANSITION WORDS BY SYLLABLE COUNT
TRANSITION_WORDS = {
    "1_syllable": [
        "and", "but", "or", "so", "yet", "for", "nor", "if", "as", "when", "where", "why", "how",
        "then", "now", "here", "there", "up", "down", "in", "out", "on", "off", "at", "by", "to", "of"
    ],
    "2_syllable": [
        "because", "although", "unless", "while", "since", "though", "before", "after", "until",
        "whenever", "wherever", "however", "whatever", "whoever", "whichever", "whether",
        "therefore", "moreover", "furthermore", "nevertheless", "consequently", "meanwhile",
        "between", "among", "within", "without", "against", "toward", "towards", "upon",
        "above", "below", "beneath", "behind", "during", "through", "across", "around"
    ]
}

# CLAUSE STRUCTURE TEMPLATES
CLAUSE_STRUCTURE = {
    "main_clause": {
        "pattern": "{subject} + {action} + {object}",
        "syllable_rule": "Each element (subject, action, object) must be 3, 6, or 9 syllables",
        "examples": [
            "pretty girl + fast running + golden crown",  # 3+3+3 = 9 syllables
            "wandering carpenter + beautifully speaking + ancient wisdom",  # 6+6+6 = 18 syllables
            "hot city + quickly run + bright light"  # 3+3+3 = 9 syllables
        ]
    },
    "subordinate_clause": {
        "pattern": "{conjunction} + {preposition}{object}",
        "syllable_rule": "Preposition+object must be 3, 6, or 9 syllables",
        "examples": [
            "because + in the city",  # 2+3 = 5 syllables
            "although + toward the powerful light",  # 2+6 = 8 syllables
            "while + with incredible courage"  # 1+6 = 7 syllables
        ]
    }
}

# COMPLETE SENTENCE EXAMPLES
SENTENCE_EXAMPLES = {
    "3_syllable_elements": [
        "Pretty girl fast running golden crown because in the city",
        "Hot city quickly run bright light while with courage",
        "Brave dog softly walk dark night since at midnight"
    ],
    "6_syllable_elements": [
        "Wandering carpenter beautifully speaking ancient wisdom because toward the powerful light",
        "Dangerous avenger fiercely fighting golden weapon while with incredible courage",
        "Beautiful warrior sweetly singing magic song since in the morning light"
    ],
    "mixed_syllable_elements": [
        "Pretty girl beautifully wandering ancient wisdom because toward the powerful light",
        "Wandering carpenter fast running golden crown while with courage",
        "Hot city powerfully speaking magic song since in the beautiful city"
    ]
}

# RAP WORD REFERENCES FOR "THE LYRICALLY GIFTED"
# This file contains organized word categories and rhetorical devices for constructing meaningful rap verses

# RHETORICAL DEVICES FOR RAP CONSTRUCTION
RHETORICAL_DEVICES = {
    "devices": ["metaphor", "simile", "personification", "hyperbole", "antithesis", "oxymoron", "alliteration", "assonance", "consonance", "onomatopoeia", "allusion", "irony", "understatement", "litotes", "euphemism", "metonymy", "synecdoche", "chiasmus", "anaphora", "epistrophe", "anadiplosis", "climax", "asyndeton", "polysyndeton"],
    
    "templates": {
        # Complex rhetorical devices with proper clause structures
        "metaphor": [
            "{main_clause} {conjunction} {subordinate_clause}",
            "My {abstractNoun} is {concrete_noun} {conjunction} {subordinate_clause}",
            "{pronoun} {action} like {concrete_noun} {conjunction} {subordinate_clause}"
        ],
        "simile": [
            "{main_clause} like {comparison} {conjunction} {subordinate_clause}",
            "{pronoun} {action} as {comparison} {conjunction} {subordinate_clause}",
            "My {object} flows like {comparison} {conjunction} {subordinate_clause}"
        ],
        "personification": [
            "{main_clause} {conjunction} {inanimate_object} {action} {subordinate_clause}",
            "{inanimate_object} {action} {conjunction} {main_clause}",
            "The {inanimate_object} {action} {conjunction} {subordinate_clause}"
        ],
        "hyperbole": [
            "{main_clause} {conjunction} {extreme_exaggeration}",
            "{pronoun} {action} {extreme_adj} {conjunction} {subordinate_clause}",
            "My {object} is {extreme_comparison} {conjunction} {subordinate_clause}"
        ],
        "antithesis": [
            "{main_clause} {conjunction} {opposite_clause}",
            "{positive_clause} {conjunction} {negative_clause}",
            "{first_idea} {conjunction} {contrasting_idea}"
        ],
        "oxymoron": [
            "{main_clause} {conjunction} {oxymoron_combination}",
            "{oxymoron_combination} {conjunction} {subordinate_clause}",
            "My {oxymoron_combination} {conjunction} {subordinate_clause}"
        ],
        "chiasmus": [
            "{main_clause} {conjunction} {inverted_clause}",
            "{first_phrase} {conjunction} {reversed_phrase}",
            "{subject1} {verb1} {object1} {conjunction} {object2} {verb2} {subject2}"
        ],
        "climax": [
            "{weakest_idea} {conjunction} {stronger_idea} {conjunction} {strongest_idea}",
            "{first_action} {conjunction} {second_action} {conjunction} {final_action}",
            "{small_scale} {conjunction} {medium_scale} {conjunction} {large_scale}"
        ],
        "asyndeton": [
            "{action1} {action2} {action3}",
            "{object1} {object2} {object3}",
            "{descriptor1} {descriptor2} {descriptor3}"
        ],
        "polysyndeton": [
            "{action1} and {action2} and {action3}",
            "{object1} and {object2} and {object3}",
            "{descriptor1} and {descriptor2} and {descriptor3}"
        ],
        
        # Simple rhetorical devices for standard sentences
        "alliteration": [
            "{alliterative_phrase}",
            "{consonant_sound} {consonant_sound} {consonant_sound}",
            "My {alliterative_nouns} {action}"
        ],
        "assonance": [
            "{vowel_sound_phrase}",
            "{vowel1} {vowel1} {vowel1}",
            "The {vowel_sound_words} {action}"
        ],
        "consonance": [
            "{consonant_sound_phrase}",
            "{consonant1} {consonant1} {consonant1}",
            "My {consonant_sound_words} {action}"
        ],
        "onomatopoeia": [
            "{sound_word} {action}",
            "The {sound_word} {action}",
            "{sound_word} {sound_word} {action}"
        ],
        "allusion": [
            "Like {famous_reference} {action}",
            "My {famous_character} {action}",
            "{famous_quote_reference} {action}"
        ],
        "irony": [
            "{ironic_statement}",
            "The {unexpected_outcome}",
            "{situational_irony}"
        ],
        "understatement": [
            "{understated_comment}",
            "It's just {minimal_description}",
            "A {small_word} for {big_thing}"
        ],
        "litotes": [
            "Not {negative}",
            "Not un{positive}",
            "Hardly {negative}"
        ],
        "euphemism": [
            "{gentle_phrase}",
            "{soft_expression}",
            "{polite_way_to_say}"
        ],
        "metonymy": [
            "The {associated_thing} {action}",
            "{part_for_whole} {action}",
            "{symbol_for_thing} {action}"
        ],
        "synecdoche": [
            "{part} {action}",
            "All {part} {action}",
            "{whole} in {part}"
        ],
        "anaphora": [
            "{repeated_start} {phrase1}",
            "{repeated_start} {phrase2}",
            "{repeated_start} {phrase3}"
        ],
        "epistrophe": [
            "{phrase1} {repeated_end}",
            "{phrase2} {repeated_end}",
            "{phrase3} {repeated_end}"
        ],
        "anadiplosis": [
            "{phrase1} {phrase1}",
            "{word1} {word1} {word2}",
            "{ending_word} {new_phrase}"
        ]
    },
    
    "abstractNouns": ["wisdom", "courage", "freedom", "justice", "beauty", "honor", "truth", "peace", "hope", "faith", "love", "pride", "grace", "power", "glory", "fame", "wealth", "health", "youth", "age", "life", "death", "soul", "mind", "heart", "spirit", "voice", "rhythm", "style", "flow", "beat"],
    
    "concreteNouns": ["sword", "shield", "crown", "throne", "mountain", "river", "ocean", "fire", "storm", "lightning", "thunder", "rain", "wind", "earth", "stone", "metal", "gold", "silver", "diamond", "crystal", "mirror", "shadow", "light", "darkness", "dawn", "dusk", "sun", "moon", "star", "planet", "galaxy"],
    
    "pronouns": ["I", "You", "He", "She", "We", "They", "It", "My", "Your", "His", "Her", "Our", "Their", "Its"],
    
    "preps": ["of", "in", "on", "at", "by", "with", "to", "for", "up", "out", "off", "down", "over", "under", "near", "far", "high", "low", "deep", "wide", "long", "short", "fast", "slow", "hard", "soft", "loud", "quiet", "bright", "dark"],
    
    "conjunctions": ["if", "so", "but", "when", "cause", "and", "or", "yet", "for", "nor", "while", "since", "though", "as", "where", "how", "why", "what", "which", "who", "whom", "whose", "because", "although", "unless", "therefore", "however", "moreover", "furthermore", "nevertheless", "consequently", "meanwhile"],
    
    "actions": ["speaks", "dances", "flows", "roars", "whispers", "sings", "cries", "laughs", "weeps", "shines", "burns", "glows", "moves", "strikes", "falls", "rises", "breaks", "heals", "lives", "dies", "walks", "runs", "jumps", "flies", "swims", "crawls", "climbs", "drops", "lifts", "pushes", "pulls"],
    
    "extreme_adjectives": ["infinite", "endless", "limitless", "boundless", "timeless", "eternal", "immortal", "unstoppable", "unbreakable", "unbeatable", "incredible", "amazing", "fantastic", "wonderful", "extraordinary", "phenomenal", "spectacular", "magnificent", "brilliant", "genius"],
    
    "extreme_comparisons": ["hurricane", "volcano", "supernova", "black hole", "tsunami", "earthquake", "tornado", "avalanche", "meteor", "galaxy", "universe", "cosmos", "nebula", "pulsar", "quasar", "wormhole", "singularity", "event horizon", "dark matter", "antimatter"],
    
    "propositions": ["of", "in", "on", "at", "by", "with", "through", "between", "among", "within", "without", "against", "toward", "towards", "upon", "above", "below", "beneath", "behind", "before", "after", "during", "since", "until", "while", "when", "where", "why", "how", "what", "which", "who", "whom", "whose", "this", "that", "these", "those"],
    
    "oxymoron_combinations": [
        "deafening silence", "bittersweet truth", "living death", "frozen fire", "dark light",
        "sweet pain", "gentle storm", "quiet thunder", "soft steel", "warm ice",
        "peaceful war", "beautiful chaos", "wise fool", "poor rich", "strong weak",
        "fast slow", "loud quiet", "bright dark", "hot cold", "old young"
    ],
    
    # New categories for enhanced rhetorical devices
    "alliterative_phrases": [
        "flow freely", "break barriers", "shatter silence", "dance dangerously", "fight fiercely",
        "move mountains", "crush concrete", "build bridges", "tear through", "rise rapidly",
        "fall fast", "jump joyfully", "walk wisely", "run recklessly", "speak softly",
        "shout strongly", "whisper wildly", "laugh loudly", "cry quietly", "sing sweetly"
    ],
    
    "vowel_sound_phrases": [
        "flow slow", "high sky", "deep sleep", "wide ride", "bright light",
        "dark heart", "cold gold", "old soul", "new view", "true blue",
        "sweet beat", "deep keep", "wide pride", "high fly", "low flow"
    ],
    
    "consonant_sound_phrases": [
        "break back", "crash cash", "dance down", "fight fire", "move more",
        "push past", "run right", "speak strong", "walk way", "work world",
        "build back", "tear through", "shatter shield", "crush crown", "blast back"
    ],
    
    "sound_words": [
        "boom", "crash", "bang", "clap", "snap", "crack", "pop", "whisper", "roar", "thunder",
        "lightning", "rain", "wind", "storm", "fire", "ice", "metal", "stone", "glass", "wood"
    ],
    
    "famous_references": [
        "Shakespeare", "Homer", "Moses", "David", "Solomon", "Hercules", "Achilles", "Odysseus",
        "King Arthur", "Robin Hood", "Sherlock Holmes", "Don Quixote", "Hamlet", "Macbeth",
        "Romeo", "Juliet", "Othello", "King Lear", "Caesar", "Napoleon"
    ],
    
    "famous_characters": [
        "warrior", "king", "queen", "prophet", "sage", "hero", "legend", "myth", "titan", "giant",
        "dragon", "phoenix", "eagle", "lion", "wolf", "bear", "snake", "hawk", "falcon", "raven"
    ],
    
    "ironic_statements": [
        "the fire station burned down", "the police station got robbed", "the bank went broke",
        "the doctor got sick", "the teacher failed the test", "the chef burned the food",
        "the pilot was afraid of heights", "the swimmer drowned", "the runner got lost",
        "the speaker lost their voice"
    ],
    
    "understated_comments": [
        "it's just a scratch", "it's only a flesh wound", "it's nothing serious",
        "it's just a little problem", "it's only temporary", "it's not that bad",
        "it's just a minor setback", "it's only a small issue", "it's nothing major",
        "it's just a tiny obstacle"
    ],
    
    "euphemisms": [
        "passed away", "let go", "moved on", "no longer with us", "resting in peace",
        "between jobs", "taking a break", "stepping down", "moving on", "changing direction",
        "economically disadvantaged", "differently abled", "senior citizen", "vertically challenged",
        "temporarily displaced"
    ],
    
    "metonymy_phrases": [
        "the crown", "the throne", "the sword", "the pen", "the bench", "the press",
        "the stage", "the screen", "the track", "the field", "the court", "the ring",
        "the mic", "the street", "the hood", "the block", "the city", "the world"
    ],
    
    "synecdoche_phrases": [
        "all hands on deck", "lend me your ears", "give me a hand", "keep your head up",
        "put your back into it", "use your brain", "follow your heart", "trust your gut",
        "keep your eyes open", "use your voice"
    ]
}

# PROPER CONJUNCTIONS FOR CLAUSE CONSTRUCTION
CONJUNCTIONS = {
    "coordinating": ["and", "but", "or", "so", "yet", "for", "nor"],
    "subordinating": ["because", "although", "unless", "while", "since", "when", "where", "if", "though", "as", "before", "after", "until", "whenever", "wherever", "however", "whatever", "whoever", "whichever", "whether", "provided", "assuming", "supposing", "given", "considering"],
    "correlative": [("either", "or"), ("neither", "nor"), ("both", "and"), ("not only", "but also"), ("whether", "or"), ("as", "as"), ("such", "as"), ("no sooner", "than"), ("hardly", "when"), ("scarcely", "when")]
}

# CLAUSE STRUCTURE TEMPLATES WITH VARIABLES BY SYLLABLE COUNT
CLAUSE_TEMPLATES = {
    "main_clause": {
        "1_syllable_subject": "{1s_pronoun} {action}",
        "2_syllable_subject": "{2s_pronoun} {action}",
        "3_syllable_subject": "{3s_pronoun} {action}",
        "subject_object_pattern": "{subject} {action} {object}"
    },
    
    "subordinate_clause": {
        "1_syllable_conjunction": "{1s_conjunction} {preposition_object}",
        "2_syllable_conjunction": "{2s_conjunction} {preposition_object}"
    },
    
    "opposite_clause": {
        "1_syllable_conjunction": "{1s_conjunction} {subject} {opposite_action}",
        "2_syllable_conjunction": "{2s_conjunction} {subject} {opposite_action}"
    },
    
    "positive_clause": {
        "1_syllable_subject": "{1s_pronoun} {positive_action}",
        "2_syllable_subject": "{2s_pronoun} {positive_action}",
        "3_syllable_subject": "{3s_pronoun} {positive_action}"
    },
    
    "negative_clause": {
        "1_syllable_conjunction": "{1s_conjunction} {subject} {negative_action}",
        "2_syllable_conjunction": "{2s_conjunction} {subject} {negative_action}"
    }
}

# VARIABLE DEFINITIONS BY SYLLABLE COUNT
CLAUSE_VARIABLES = {
    "pronouns": {
        "1_syllable": ["I", "You", "We", "They", "It"],
        "2_syllable": ["My", "Your", "His", "Her", "Our", "Their", "Its"],
        "3_syllable": ["This", "That", "These", "Those"]
    },
    
    "conjunctions": {
        "1_syllable": ["if", "as", "when", "where", "why", "how", "but", "or", "so", "yet", "for", "nor"],
        "2_syllable": ["because", "although", "unless", "while", "since", "though", "before", "after", "until", "whenever", "wherever", "however", "whatever", "whoever", "whichever", "whether", "therefore", "moreover", "furthermore", "nevertheless", "consequently", "meanwhile"]
    },
    
    "actions": {
        "positive": ["rise", "shine", "win", "succeed", "flow", "grow", "build", "show"],
        "negative": ["fall", "fade", "lose", "fail", "flow", "grow", "build", "show"],
        "opposite": ["fall", "fade", "lose", "fail", "come", "flow", "grow", "build"]
    },
    
    "preposition_objects": {
        "reason": ["{reason}"],
        "time": ["{time}"],
        "location": ["{location}"],
        "condition": ["{condition}"],
        "contrast": ["{contrast}"],
        "simultaneous": ["{simultaneous}"],
        "cause": ["{cause}"],
        "manner": ["{manner}"],
        "exception": ["{exception}"],
        "concession": ["{concession}"]
    }
}

# TRANSITIONAL PHRASES FOR FLOW
TRANSITIONS = {
    "addition": ["furthermore", "moreover", "in addition", "besides", "also", "likewise"],
    "contrast": ["however", "nevertheless", "on the other hand", "in contrast", "conversely", "yet"],
    "cause_effect": ["therefore", "thus", "consequently", "as a result", "hence", "so"],
    "sequence": ["first", "second", "finally", "meanwhile", "subsequently", "then"]
}

# RAP-SPECIFIC WORD CATEGORIES
RAP_WORDS = {
    "actions": {
        "movement": ["flow", "move", "dance", "step", "walk", "run", "jump", "leap", "fly", "float"],
        "speech": ["speak", "talk", "rap", "spit", "flow", "rhyme", "verse", "word", "line", "bar"],
        "creation": ["create", "build", "make", "craft", "forge", "shape", "mold", "form", "design", "construct"],
        "destruction": ["break", "destroy", "shatter", "crush", "smash", "tear", "rip", "burn", "explode", "blast"]
    },
    "emotions": {
        "positive": ["love", "joy", "pride", "confidence", "strength", "power", "freedom", "hope", "dream", "victory"],
        "negative": ["hate", "anger", "fear", "pain", "sorrow", "loss", "defeat", "weakness", "doubt", "despair"],
        "intense": ["passion", "rage", "ecstasy", "agony", "fury", "bliss", "torment", "euphoria", "anguish", "triumph"]
    },
    "objects": {
        "weapons": ["sword", "knife", "gun", "blade", "hammer", "axe", "spear", "bow", "arrow", "shield"],
        "nature": ["mountain", "river", "ocean", "forest", "storm", "wind", "fire", "earth", "sky", "star"],
        "urban": ["street", "city", "building", "wall", "road", "bridge", "tower", "light", "shadow", "concrete"],
        "abstract": ["truth", "lie", "justice", "freedom", "power", "knowledge", "wisdom", "faith", "hope", "love"]
    },
    "descriptors": {
        "intensity": ["intense", "powerful", "strong", "weak", "fierce", "gentle", "harsh", "soft", "loud", "quiet"],
        "speed": ["fast", "slow", "quick", "rapid", "swift", "sluggish", "speedy", "leisurely", "hasty", "gradual"],
        "size": ["big", "small", "huge", "tiny", "massive", "minute", "enormous", "microscopic", "gigantic", "petite"],
        "quality": ["good", "bad", "excellent", "terrible", "amazing", "awful", "wonderful", "horrible", "fantastic", "dreadful"]
    }
}

# RHYME SCHEME PATTERNS
RHYME_PATTERNS = {
    "AABB": ["line1", "line2", "line3", "line4"],
    "ABAB": ["line1", "line2", "line3", "line4"],
    "ABBA": ["line1", "line2", "line3", "line4"],
    "AAAA": ["line1", "line2", "line3", "line4"],
    "FREE": ["line1", "line2", "line3", "line4"]
}

# THEMATIC ELEMENTS
THEMES = {
    "struggle": ["fight", "battle", "war", "struggle", "conflict", "challenge", "obstacle", "enemy", "opponent"],
    "victory": ["win", "triumph", "success", "victory", "conquest", "achievement", "accomplishment", "mastery"],
    "identity": ["self", "soul", "spirit", "heart", "mind", "being", "essence", "core", "nature", "character"],
    "society": ["world", "society", "system", "order", "chaos", "justice", "injustice", "freedom", "oppression"],
    "transformation": ["change", "evolve", "grow", "transform", "become", "rise", "fall", "ascend", "descend"]
}

# LANGUAGE TAXONOMY WITH SYLLABLE RULES
LANGUAGE_TAXONOMY = {
    "paragraph": {
        "structure": "multiple sentences",
        "syllable_rule": "variable",
        "components": ["sentence"],
        "examples": []
    },
    
    "sentence": {
        "structure": "clause + conjunction + clause",
        "syllable_rule": "8-12 syllables total",
        "components": ["main_clause", "conjunction", "subordinate_clause"],
        "examples": []
    },
    
    "clause": {
        "main_clause": {
            "structure": "subject + verb + object",
            "syllable_rule": "3-5 syllables",
            "components": ["subject", "verb", "object"],
            "examples": []
        },
        "subordinate_clause": {
            "structure": "conjunction + subject + verb + object",
            "syllable_rule": "3-5 syllables",
            "components": ["conjunction", "subject", "verb", "object"],
            "examples": []
        }
    },
    
    "word_categories": {
        "1_syllable": {
            "pronouns": {
                "personal": ["I", "You", "He", "She", "We", "They", "It"],
                "possessive": ["My", "Your", "His", "Her", "Our", "Their", "Its"],
                "demonstrative": ["This", "That", "These", "Those"],
                "reflexive": ["Myself", "Yourself", "Himself", "Herself", "Itself", "Ourselves", "Yourselves", "Themselves"],
                "indefinite": ["All", "Some", "Any", "None", "Each", "Every", "Many", "Few", "Much", "Little"]
            },
            "nouns": {
                "concrete": ["beat", "heat", "seat", "meat", "feet", "street", "sheet", "suite", "wall", "ball", "call", "fall", "hall", "mall", "tall", "small", "all", "brawl", "crawl", "drawl", "prawl", "scrawl", "sprawl", "trawl", "wall", "ball", "call", "fall", "hall", "mall", "tall", "small", "all"],
                "abstract": ["truth", "lie", "hope", "fear", "love", "hate", "pain", "joy", "pride", "shame", "faith", "doubt", "trust", "faith", "grace", "pace", "race", "face", "place", "space", "trace", "ace", "base", "case", "chase", "grace", "lace", "pace", "race", "space", "trace"],
                "body_parts": ["head", "hand", "eye", "ear", "nose", "mouth", "foot", "arm", "leg", "hair", "skin", "bone", "heart", "soul", "mind", "brain", "chest", "back", "neck", "throat"],
                "nature": ["sun", "moon", "star", "sky", "sea", "land", "wind", "rain", "snow", "ice", "fire", "earth", "tree", "rock", "sand", "grass", "flower", "bird", "fish", "beast"],
                "urban": ["street", "road", "path", "way", "door", "wall", "floor", "roof", "room", "house", "shop", "store", "bank", "park", "yard", "gate", "bridge", "tower", "light", "sign"],
                "time": ["day", "night", "week", "month", "year", "hour", "minute", "second", "morning", "evening", "noon", "midnight", "dawn", "dusk", "spring", "summer", "fall", "winter", "today", "tonight"]
            },
            "verbs": {
                "action": ["flow", "rap", "spit", "hit", "run", "jump", "walk", "talk", "sing", "ring", "bring", "swing", "sting", "cling", "fling", "wing", "king", "thing", "sing", "wing"],
                "movement": ["go", "come", "move", "dance", "step", "leap", "fly", "float", "swim", "crawl", "climb", "drop", "lift", "push", "pull", "carry", "throw", "catch", "hold", "grab"],
                "speech": ["speak", "talk", "say", "tell", "ask", "call", "shout", "whisper", "scream", "laugh", "cry", "sing", "rap", "spit", "flow", "rhyme", "verse", "word", "line", "bar"],
                "creation": ["make", "build", "create", "craft", "forge", "shape", "mold", "form", "design", "construct", "write", "draw", "paint", "carve", "cut", "sew", "knit", "weave", "spin", "cast"],
                "destruction": ["break", "destroy", "shatter", "crush", "smash", "tear", "rip", "burn", "explode", "blast", "cut", "slash", "stab", "punch", "kick", "hit", "strike", "beat", "whip", "chop"],
                "mental": ["think", "know", "feel", "see", "hear", "smell", "taste", "touch", "learn", "teach", "study", "read", "write", "remember", "forget", "dream", "wish", "hope", "fear", "love"],
                "being": ["am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "do", "does", "did", "will", "would", "could", "should", "may", "might"]
            },
            "adjectives": {
                "size": ["big", "small", "tall", "short", "long", "wide", "deep", "high", "low", "huge", "tiny", "massive", "minute", "enormous", "microscopic", "gigantic", "petite", "large", "little", "medium"],
                "speed": ["fast", "slow", "quick", "rapid", "swift", "sluggish", "speedy", "leisurely", "hasty", "gradual", "sudden", "instant", "immediate", "delayed", "prompt", "late", "early", "on_time", "overdue", "premature"],
                "intensity": ["hard", "soft", "loud", "quiet", "bright", "dark", "hot", "cold", "warm", "cool", "strong", "weak", "fierce", "gentle", "harsh", "smooth", "rough", "sharp", "dull", "intense"],
                "quality": ["good", "bad", "new", "old", "young", "fresh", "clean", "dirty", "smooth", "rough", "sharp", "dull", "rich", "poor", "happy", "sad", "angry", "calm", "wild", "tame"],
                "color": ["red", "blue", "green", "yellow", "black", "white", "gray", "brown", "pink", "purple", "orange", "gold", "silver", "bronze", "copper", "navy", "crimson", "emerald", "amber", "ivory"],
                "emotion": ["happy", "sad", "angry", "calm", "wild", "tame", "brave", "scared", "proud", "shamed", "loved", "hated", "wanted", "needed", "missed", "found", "lost", "won", "lost", "gained"]
            },
            "adverbs": {
                "manner": ["well", "badly", "fast", "slow", "hard", "soft", "loud", "quiet", "bright", "dark", "hot", "cold", "warm", "cool", "high", "low", "deep", "wide", "long", "short"],
                "time": ["now", "then", "soon", "late", "early", "today", "tonight", "yesterday", "tomorrow", "always", "never", "often", "rarely", "sometimes", "usually", "seldom", "frequently", "occasionally", "constantly", "periodically"],
                "place": ["here", "there", "where", "near", "far", "up", "down", "in", "out", "on", "off", "over", "under", "above", "below", "inside", "outside", "around", "through", "across"],
                "degree": ["very", "much", "more", "most", "less", "least", "quite", "rather", "too", "so", "as", "just", "only", "even", "still", "yet", "already", "almost", "nearly", "about"]
            },
            "prepositions": {
                "location": ["in", "on", "at", "by", "near", "far", "up", "down", "over", "under", "above", "below", "inside", "outside", "around", "through", "across", "between", "among", "within"],
                "direction": ["to", "from", "toward", "away", "into", "out", "off", "onto", "off", "past", "beyond", "behind", "before", "after", "beside", "along", "across", "through", "around", "against"],
                "time": ["at", "on", "in", "before", "after", "during", "since", "until", "while", "when", "since", "for", "from", "to", "by", "within", "throughout", "during", "pending", "following"]
            },
            "conjunctions": {
                "coordinating": ["and", "but", "or", "so", "yet", "for", "nor"],
                "subordinating": ["if", "as", "when", "where", "why", "how", "what", "which", "who", "whom", "whose", "that", "whether", "unless", "until", "while", "since", "because", "although", "though"],
                "correlative": ["both", "either", "neither", "not", "only", "but", "also", "whether", "or", "as", "so", "such", "that", "no", "sooner", "than", "hardly", "when", "scarcely", "before"]
            },
            "interjections": {
                "emotion": ["wow", "ouch", "oops", "yay", "boo", "hooray", "alas", "aha", "oh", "ah", "eh", "uh", "um", "er", "hmm", "psst", "shh", "hush", "hey", "hi"],
                "attention": ["hey", "hi", "hello", "goodbye", "bye", "thanks", "please", "sorry", "excuse", "pardon", "yes", "no", "maybe", "okay", "sure", "right", "wrong", "true", "false", "maybe"]
            },
            "articles": {
                "definite": ["the"],
                "indefinite": ["a", "an"]
            },
            "numbers": {
                "cardinal": ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "zero", "hundred", "thousand", "million", "billion"],
                "ordinal": ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "last", "next", "previous", "final", "initial"]
            }
        },
        "2_syllable": {
            "subjects": ["Poet", "Rapper", "Singer", "Dancer", "Fighter", "Warrior", "Leader", "Teacher", "Preacher", "Speaker", "Writer", "Rider", "Driver", "Runner", "Walker", "Talker", "Thinker", "Dreamer", "Believer", "Achiever"],
            "verbs": ["speaking", "flowing", "growing", "showing", "knowing", "going", "doing", "being", "seeing", "feeling", "healing", "dealing", "stealing", "revealing", "concealing", "appealing", "dealing", "healing", "feeling", "stealing"],
            "objects": ["rhythm", "wisdom", "freedom", "kingdom", "system", "problem", "bottom", "custom", "moment", "payment", "statement", "placement", "basement", "amendment", "achievement", "agreement", "arrangement", "commitment", "development", "enjoyment"],
            "conjunctions": ["because", "although", "unless", "while", "since", "when", "where", "though", "before", "after", "until", "whenever", "wherever", "however", "whatever", "whoever", "whichever", "whether", "provided", "assuming", "supposing", "given", "considering"],
            "descriptors": ["powerful", "beautiful", "wonderful", "fearless", "endless", "limitless", "timeless", "boundless", "restless", "hopeless", "helpless", "careless", "reckless", "speechless", "breathless", "motionless", "colorless", "flavorless", "odorless", "tasteless"]
        }
    }
}

# Function to get rhyme group index for a word
def get_rhyme_group_index(word):
    """Get the rhyme group index for a given word"""
    return RHYME_GROUP_MAPPING.get(word.lower(), 0)

# Function to get all words in a rhyme group
def get_words_in_rhyme_group(group_index):
    """Get all words that belong to a specific rhyme group"""
    return [word for word, index in RHYME_GROUP_MAPPING.items() if index == group_index]

# Function to find rhyming words for a given word
def find_rhyming_words(word):
    """Find all words that rhyme with the given word"""
    group_index = get_rhyme_group_index(word)
    return get_words_in_rhyme_group(group_index)

# Function to get rhyme pattern for a word
def get_rhyme_pattern(word):
    """Get the rhyme pattern for a given word"""
    group_index = get_rhyme_group_index(word)
    try:
        df = pd.read_csv("1_syllable_rhymes.csv")
        if group_index < len(df):
            return df.iloc[group_index]['Pattern']
        else:
            return "unknown"
    except:
        return "unknown"
