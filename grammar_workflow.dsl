// Grammar Workflow DSL - Custom Domain-Specific Language
// Based on the original sequence definitions provided

// =============================================================================
// SYNTAX DEFINITIONS
// =============================================================================

// Cardinality Operators:
// 0* = zero to many repeating
// 1* = one to many repeating  
// 1 = only one
// !1 = always second
// 01 = occurs no times or 1 time
// () = group with conditions applied

// =============================================================================
// UNIQUE SEGMENTS IN EXPECTED SEQUENCE ORDER
// =============================================================================

SEGMENTS article {
    Articles
}

SEGMENTS adjective {
    Descriptive
    Quantitative
    Demonstrative
    Possessive
    Interrogative
    Distributive
    Proper
    Compound
    Comparative/Superlative
}

SEGMENTS noun {
    Common
    Proper
    Concrete
    Abstract
    Countable
    Uncountable
    Collective
    Compound
}

SEGMENTS pronoun {
    Personal (Subject)
    Personal (Object)
    Possessive Pronoun (subject)
    Possessive Pronoun (object)
    Possessive Determiner
    Reflexive/Intensive
    Demonstrative Pronoun
    Relative
    Interrogative
}

SEGMENTS adverb {
    Manner
    Time
    Frequency
    Degree
    Interrogative
    Relative
}

SEGMENTS verb {
    Action
    Linking
    Helping (Auxiliary)
    Main
    Transitive
    Intransitive
    Regular
    Irregular
    Phrasal
}

SEGMENTS preposition {
    Time
    Place
    Direction
    Agent
    Simple
    Compound
    Phrasal
    Positional
}

SEGMENTS conjunction {
    Coordinating
    Subordinating
    Temporal
    Correlative
    Transitional
}

// =============================================================================
// SEQUENCE DEFINITIONS
// =============================================================================

SEQUENCE phrasal_noun {
    // Pattern: (Adjective 0* -> Noun 1)
    // Zero to many adjectives followed by exactly one noun
    adjective* -> noun
}

SEQUENCE phrasal_preposition {
    // Pattern: (Preposition 1 -> Phrasal Noun 1)
    // Exactly one preposition followed by exactly one phrasal noun
    preposition -> phrasal_noun
}

SEQUENCE clause {
    // Pattern: conjunction !1,01 -> Article 01 -> Phrasal Noun 1 -> adverb 01 -> verb 1 -> Phrasal Prep 0*
    // Conjunction always second, optional article, required phrasal noun, optional adverb, required verb, zero to many phrasal prepositions
    conjunction! -> article? -> phrasal_noun -> adverb? -> verb -> phrasal_prep*
}

SEQUENCE sentence {
    // Pattern: Clause 1*
    // One to many clauses
    clause+
}

// =============================================================================
// ROW-BY-ROW WORKFLOW DEFINITIONS
// =============================================================================

WORKFLOW row_generation {
    // Step 1: Determine sequence type
    step_1: select_sequence_type {
        options: ["phrasal_noun", "phrasal_preposition", "clause", "sentence"]
        probability: uniform
    }
    
    // Step 2: Parse sequence pattern
    step_2: parse_pattern {
        input: selected_sequence
        output: element_list
    }
    
    // Step 3: Generate each element row by row
    step_3: generate_elements {
        for each element in element_list:
            - check_cardinality(element)
            - apply_generation_rule(element)
            - validate_context(element)
            - select_from_csv(element)
    }
    
    // Step 4: Apply transitions between elements
    step_4: apply_transitions {
        for each pair of consecutive elements:
            - check_transition_validity
            - apply_context_rules
            - ensure_grammatical_flow
    }
    
    // Step 5: Final validation and output
    step_5: finalize_output {
        - validate_complete_sequence
        - format_output
        - return_result
    }
}

// =============================================================================
// ELEMENT GENERATION RULES (Row-by-Row)
// =============================================================================

ELEMENT_RULE article {
    // Row 1: Check if article is needed (01 = zero or one)
    condition: random(0, 100) > 50
    if_condition_met: {
        // Row 2: Select from Article category
        category: "Article"
        subcategory: "Articles"
        syllable_limit: 1
        selection_method: random
    }
    if_condition_not_met: skip_element
}

ELEMENT_RULE adjective {
    // Row 1: Check cardinality (0* = zero to many)
    cardinality: "0*"
    generation_rule: random(0, 100) > 50 ? random(1, 3) : 0
    
    // Row 2: For each adjective to generate
    for_each_adjective: {
        // Row 3: Select adjective type
        type_selection: random(["Descriptive", "Quantitative", "Demonstrative", "Possessive"])
        
        // Row 4: Apply syllable constraint
        syllable_constraint: max_3_syllables
        
        // Row 5: Select specific adjective
        selection: random_from_category
    }
}

ELEMENT_RULE noun {
    // Row 1: Noun is required (1 = exactly one)
    cardinality: "1"
    required: true
    
    // Row 2: Select noun type
    type_selection: random(["Common", "Proper", "Concrete", "Abstract", "Countable", "Uncountable", "Collective", "Compound"])
    
    // Row 3: Apply syllable constraint
    syllable_constraint: max_3_syllables
    
    // Row 4: Select specific noun
    selection: random_from_category
}

ELEMENT_RULE pronoun {
    // Row 1: Check if pronoun is needed (context-dependent)
    condition: context_requires_pronoun
    
    // Row 2: Select pronoun type
    type_selection: random(["Personal (Subject)", "Personal (Object)", "Possessive Pronoun (subject)", "Possessive Pronoun (object)", "Possessive Determiner", "Reflexive/Intensive", "Demonstrative Pronoun", "Relative", "Interrogative"])
    
    // Row 3: Apply syllable constraint
    syllable_constraint: max_3_syllables
    
    // Row 4: Select specific pronoun
    selection: random_from_category
}

ELEMENT_RULE adverb {
    // Row 1: Check if adverb is needed (01 = zero or one)
    condition: random(0, 100) > 50
    
    if_condition_met: {
        // Row 2: Select adverb type (Time adverbs moved to Conjunction,Temporal)
        type_selection: random(["Manner", "Frequency", "Degree", "Interrogative", "Relative"])
        
        // Row 3: Apply syllable constraint
        syllable_constraint: max_3_syllables
        
        // Row 4: Check verb compatibility
        compatibility_check: adverb_verb_agreement
        
        // Row 5: Select specific adverb
        selection: random_from_compatible_category
    }
}

ELEMENT_RULE verb {
    // Row 1: Verb is required (1 = exactly one)
    cardinality: "1"
    required: true
    
    // Row 2: Select verb type
    type_selection: random(["Action", "Linking", "Helping (Auxiliary)", "Main", "Transitive", "Intransitive", "Regular", "Irregular", "Phrasal"])
    
    // Row 3: Apply syllable constraint
    syllable_constraint: max_3_syllables
    
    // Row 4: Select specific verb
    selection: random_from_category
    
    // Row 5: Determine verb context for complement generation
    context_analysis: determine_verb_type
}

ELEMENT_RULE preposition {
    // Row 1: Check cardinality (0* = zero to many)
    cardinality: "0*"
    generation_rule: random(0, 100) > 50 ? random(0, 2) : 0
    
    // Row 2: For each preposition to generate
    for_each_preposition: {
        // Row 3: Select preposition type
        type_selection: random(["Time", "Place", "Direction", "Agent", "Simple", "Compound", "Phrasal", "Positional"])
        
        // Row 4: Apply syllable constraint
        syllable_constraint: max_3_syllables
        
        // Row 5: Select specific preposition
        selection: random_from_category
    }
}

ELEMENT_RULE conjunction {
    // Row 1: Conjunction position (!1 = always second)
    position: 2
    required: true
    
    // Row 2: Select conjunction type (Time adverbs now included as Temporal conjunctions)
    type_selection: random(["Coordinating", "Subordinating", "Temporal", "Correlative", "Transitional"])
    
    // Row 3: Apply syllable constraint
    syllable_constraint: max_3_syllables
    
    // Row 4: Select specific conjunction
    selection: random_from_category
    
    // Row 5: Special handling for Temporal conjunctions (time transitions)
    if_temporal: {
        // These transition to a specific time period
        examples: ["today", "tonight", "yesterday", "tomorrow"]
        function: "time_transition"
        position: "after_main_clause"
    }
}

// =============================================================================
// TRANSITION RULES
// =============================================================================

TRANSITION phrasal_noun_to_preposition {
    // Phrasal noun can be followed by phrasal preposition
    phrasal_noun -> phrasal_preposition
}

TRANSITION clause_to_clause {
    // Clauses can be chained with conjunctions
    clause -> conjunction -> clause
}

TRANSITION verb_to_complement {
    // Verbs can be followed by appropriate complements
    verb -> {
        transitive: phrasal_noun
        linking: adjective
        intransitive: adverb
    }
}

// =============================================================================
// GENERATION RULES
// =============================================================================

RULE generate_phrasal_noun {
    // Generate adjectives with 50% probability (0-100, over 50 means generate)
    adjective_count: random(0, 100) > 50 ? random(1, 3) : 0
    noun: required
}

RULE generate_clause {
    // Conjunction always second position
    conjunction: position = 2
    // Article optional (01 = occurs no times or 1 time)
    article: probability = 0.5
    // Phrasal noun required
    phrasal_noun: required
    // Adverb optional
    adverb: probability = 0.5
    // Verb required
    verb: required
    // Phrasal prepositions zero to many
    phrasal_prep_count: random(0, 100) > 50 ? random(0, 2) : 0
}

RULE generate_sentence {
    // Generate multiple clauses with 50% probability for each additional clause
    clause_count: 1
    while (random(0, 100) > 50) {
        clause_count++
    }
}

// =============================================================================
// CONTEXT RULES
// =============================================================================

CONTEXT verb_agreement {
    // Transitive verbs require objects
    transitive_verb -> phrasal_noun
    
    // Linking verbs require complements
    linking_verb -> adjective
    
    // Intransitive verbs can have adverbs
    intransitive_verb -> adverb?
}

CONTEXT adverb_verb_compatibility {
    // Manner adverbs with action verbs
    manner_adverb -> action_verb
    
    // Frequency adverbs with any verb
    frequency_adverb -> any_verb
    
    // Degree adverbs with descriptive verbs
    degree_adverb -> descriptive_verb
    
    // Note: Time adverbs moved to Conjunction,Temporal for time transitions
}

// =============================================================================
// MISSING CONTEXT RULES (Row-by-Row)
// =============================================================================

CONTEXT article_noun_agreement {
    // Row 1: Check if article is needed before noun
    condition: noun_requires_article
    
    // Row 2: Apply article rules
    rules: {
        "a": before_consonant_sound
        "an": before_vowel_sound
        "the": before_specific_noun
    }
    
    // Row 3: Skip article for proper nouns
    exception: proper_nouns_skip_article
}

CONTEXT adjective_noun_agreement {
    // Row 1: Check adjective order
    order: opinion -> size -> age -> shape -> color -> origin -> material -> purpose -> noun
    
    // Row 2: Apply syllable constraints
    syllable_rule: max_3_syllables_per_adjective
    
    // Row 3: Check compatibility
    compatibility: adjective_matches_noun_type
}

CONTEXT pronoun_antecedent_agreement {
    // Row 1: Check if pronoun is needed
    condition: avoid_repetition
    
    // Row 2: Match pronoun to antecedent
    agreement: {
        number: singular_pronoun_for_singular_noun
        gender: appropriate_gender_pronoun
        case: subject_object_pronoun_agreement
    }
}

CONTEXT preposition_object_agreement {
    // Row 1: Check preposition type
    preposition_type: ["Time", "Place", "Direction", "Agent", "Simple", "Compound", "Phrasal", "Positional"]
    
    // Row 2: Select appropriate object
    object_selection: preposition_requires_noun_object
    
    // Row 3: Apply syllable constraints
    syllable_rule: max_3_syllables
}

CONTEXT conjunction_clause_agreement {
    // Row 1: Check conjunction type
    conjunction_type: ["Coordinating", "Subordinating", "Temporal", "Correlative", "Transitional"]
    
    // Row 2: Apply clause rules
    rules: {
        coordinating: joins_equal_clauses
        subordinating: creates_dependent_clause
        temporal: indicates_time_relationship
        correlative: pairs_with_another_conjunction
        transitional: connects_ideas_logically
    }
}

CONTEXT temporal_conjunction_transition {
    // Row 1: Temporal conjunctions transition to specific time periods
    temporal_conjunctions: ["today", "tonight", "yesterday", "tomorrow"]
    
    // Row 2: These function as time transitions, not verb modifiers
    function: "time_transition"
    
    // Row 3: Position after main clause
    position: "after_main_clause"
    
    // Row 4: Create time-based clause relationships
    relationship: "temporal_sequence"
    
    // Row 5: Examples of usage
    examples: {
        "today": "I will work today"
        "tonight": "We meet tonight"
        "yesterday": "She called yesterday"
        "tomorrow": "They arrive tomorrow"
    }
}

// =============================================================================
// ROW-BY-ROW VALIDATION RULES
// =============================================================================

VALIDATE row_by_row_flow {
    // Row 1: Validate sequence selection
    sequence_selection: valid_sequence_type
    
    // Row 2: Validate pattern parsing
    pattern_parsing: correct_element_order
    
    // Row 3: Validate each element generation
    element_generation: {
        for each element:
            - cardinality_respected
            - syllable_constraint_met
            - context_rule_applied
            - csv_selection_valid
    }
    
    // Row 4: Validate transitions
    transitions: {
        for each consecutive_pair:
            - grammatical_flow_maintained
            - context_agreement_met
            - transition_validity_confirmed
    }
    
    // Row 5: Validate final output
    final_output: {
        - complete_sequence
        - proper_grammar
        - all_constraints_met
    }
}

VALIDATE csv_integration {
    // Row 1: Check CSV data availability
    csv_availability: parts_of_speech_json_loaded
    
    // Row 2: Validate category selection
    category_selection: valid_part_of_speech_category
    
    // Row 3: Validate subcategory selection
    subcategory_selection: valid_subcategory_for_category
    
    // Row 4: Validate syllable constraints
    syllable_validation: selected_word_meets_syllable_limit
    
    // Row 5: Validate example selection
    example_selection: random_selection_from_available_examples
}

VALIDATE dynamic_array_length {
    // Row 1: Get current array length
    array_length: parts_of_speech[category][subcategory].length
    
    // Row 2: Generate random index
    random_index: Math.floor(Math.random() * array_length)
    
    // Row 3: Validate index bounds
    index_validation: random_index >= 0 && random_index < array_length
    
    // Row 4: Select element
    element_selection: parts_of_speech[category][subcategory][random_index]
    
    // Row 5: Validate selection
    selection_validation: element_has_required_properties
}

// =============================================================================
// VALIDATION RULES
// =============================================================================

VALIDATE sequence_flow {
    // Ensure proper sequence order
    phrasal_noun: adjective* -> noun
    phrasal_preposition: preposition -> phrasal_noun
    clause: conjunction! -> article? -> phrasal_noun -> adverb? -> verb -> phrasal_prep*
    sentence: clause+
}

VALIDATE cardinality {
    // Ensure cardinality rules are followed
    0*: zero_to_many
    1*: one_to_many
    1: exactly_one
    !1: always_second
    01: zero_or_one
}

// =============================================================================
// EXECUTION RULES
// =============================================================================

EXECUTE generate_sequence {
    // Start with sentence generation
    sentence -> clause+ -> phrasal_noun -> verb -> complement
    
    // Apply context rules
    apply: verb_agreement
    apply: adverb_verb_compatibility
    
    // Validate output
    validate: sequence_flow
    validate: cardinality
}

// =============================================================================
// END OF DSL
// =============================================================================
