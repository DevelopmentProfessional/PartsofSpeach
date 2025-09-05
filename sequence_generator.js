// Parts of Speech Sequence Generator
// Uses CSV data to generate sequences according to flow requirements

class SequenceGenerator {
    constructor(csvData) {
        this.partsOfSpeech = this.parseCSV(csvData);
        this.transitionalVerbs = this.initializeTransitionalVerbs();
        this.verbContexts = this.initializeVerbContexts();
    }

    // Define verbs that require additional nouns/objects
    initializeTransitionalVerbs() {
        return {
            'transitive': ['bought', 'gave', 'took', 'made', 'found', 'saw', 'heard', 'felt', 'touched', 'moved', 'carried', 'brought', 'sent', 'received', 'created', 'built', 'destroyed', 'opened', 'closed', 'started', 'finished', 'helped', 'taught', 'learned', 'showed', 'told', 'asked', 'answered', 'called', 'named', 'chose', 'picked', 'selected', 'used', 'needed', 'wanted', 'loved', 'hated', 'liked', 'preferred'],
            'linking': ['be', 'am', 'is', 'are', 'was', 'were', 'been', 'being', 'seem', 'appear', 'become', 'grow', 'turn', 'remain', 'stay', 'look', 'sound', 'feel', 'taste', 'smell'],
            'intransitive': ['run', 'walk', 'sleep', 'sit', 'stand', 'lie', 'fall', 'rise', 'go', 'come', 'arrive', 'leave', 'depart', 'travel', 'move', 'jump', 'dance', 'sing', 'laugh', 'cry', 'smile', 'frown', 'think', 'dream', 'wake', 'rest', 'relax', 'work', 'play', 'study', 'read', 'write', 'speak', 'listen', 'watch', 'look', 'see', 'hear', 'smell', 'taste', 'feel']
        };
    }

    // Define verb contexts and their requirements
    initializeVerbContexts() {
        return {
            'transitive': {
                requiresObject: true,
                objectTypes: ['Noun', 'Pronoun'],
                description: 'requires a direct object'
            },
            'linking': {
                requiresObject: false,
                requiresComplement: true,
                complementTypes: ['Adjective', 'Noun'],
                description: 'requires a subject complement'
            },
            'intransitive': {
                requiresObject: false,
                description: 'does not require an object'
            }
        };
    }

    parseCSV(csvText) {
        const lines = csvText.trim().split('\n');
        const headers = lines[0].split(',');
        const data = {};

        for (let i = 1; i < lines.length; i++) {
            const row = lines[i].split(',');
            const partOfSpeech = row[0];
            const segment = row[1];
            const syllable = row[2];
            const examples = row[3].replace(/"/g, '');

            if (!data[partOfSpeech]) {
                data[partOfSpeech] = {};
            }
            if (!data[partOfSpeech][segment]) {
                data[partOfSpeech][segment] = [];
            }
            
            data[partOfSpeech][segment].push({
                syllable: parseInt(syllable),
                examples: examples.split(', ').map(ex => ex.trim())
            });
        }
        return data;
    }

    // Generate random number 0-100, over 50 means generate
    shouldGenerate(condition) {
        if (condition === '0*') {
            return Math.random() * 100 > 50;
        }
        return true;
    }

    // Get random example from part of speech and segment
    getRandomExample(partOfSpeech, segment) {
        if (!this.partsOfSpeech[partOfSpeech] || !this.partsOfSpeech[partOfSpeech][segment]) {
            return null;
        }
        
        const options = this.partsOfSpeech[partOfSpeech][segment];
        const randomOption = options[Math.floor(Math.random() * options.length)];
        const randomExample = randomOption.examples[Math.floor(Math.random() * randomOption.examples.length)];
        
        return randomExample;
    }

    // Determine if a verb is transitive, linking, or intransitive
    getVerbType(verb) {
        for (const [type, verbs] of Object.entries(this.transitionalVerbs)) {
            if (verbs.includes(verb.toLowerCase())) {
                return type;
            }
        }
        // Default to intransitive if not found
        return 'intransitive';
    }

    // Generate appropriate object or complement based on verb type
    generateVerbComplement(verb) {
        const verbType = this.getVerbType(verb);
        const context = this.verbContexts[verbType];
        
        if (context.requiresObject) {
            // Generate direct object (noun or pronoun)
            if (Math.random() > 0.5) {
                // Use pronoun
                const pronounTypes = ['Personal (Object)', 'Demonstrative Pronoun'];
                const randomPronounType = pronounTypes[Math.floor(Math.random() * pronounTypes.length)];
                return this.getRandomExample('Pronoun', randomPronounType);
            } else {
                // Use noun phrase
                return this.generatePhrasalNoun();
            }
        } else if (context.requiresComplement) {
            // Generate subject complement (adjective or noun)
            if (Math.random() > 0.5) {
                // Use adjective
                const adjectiveTypes = ['Descriptive', 'Quantitative', 'Demonstrative', 'Possessive', 'Interrogative', 'Distributive', 'Proper', 'Compound', 'Comparative/Superlative'];
                const randomAdjType = adjectiveTypes[Math.floor(Math.random() * adjectiveTypes.length)];
                return this.getRandomExample('Adjective', randomAdjType);
            } else {
                // Use noun phrase
                return this.generatePhrasalNoun();
            }
        }
        
        return null; // No complement needed
    }

    // Enhanced verb generation with context awareness
    generateContextualVerb() {
        const verbTypes = ['Action', 'Linking', 'Transitive', 'Intransitive', 'Regular', 'Irregular', 'Phrasal'];
        const randomVerbType = verbTypes[Math.floor(Math.random() * verbTypes.length)];
        const verb = this.getRandomExample('Verb', randomVerbType);
        
        if (!verb) return null;
        
        const verbType = this.getVerbType(verb);
        const complement = this.generateVerbComplement(verb);
        
        return {
            verb: verb,
            type: verbType,
            complement: complement,
            context: this.verbContexts[verbType]
        };
    }

    // Generate Phrasal Noun: (Adjective 0* -> Noun 1)
    generatePhrasalNoun() {
        let result = [];
        
        // Generate adjectives (0*)
        if (this.shouldGenerate('0*')) {
            const adjectiveTypes = ['Descriptive', 'Quantitative', 'Demonstrative', 'Possessive', 'Interrogative', 'Distributive', 'Proper', 'Compound', 'Comparative/Superlative'];
            const randomType = adjectiveTypes[Math.floor(Math.random() * adjectiveTypes.length)];
            const adjective = this.getRandomExample('Adjective', randomType);
            if (adjective) result.push(adjective);
        }
        
        // Generate noun (1)
        const nounTypes = ['Common', 'Proper', 'Concrete', 'Abstract', 'Countable', 'Uncountable', 'Collective', 'Compound'];
        const randomNounType = nounTypes[Math.floor(Math.random() * nounTypes.length)];
        const noun = this.getRandomExample('Noun', randomNounType);
        if (noun) result.push(noun);
        
        return result.join(' ');
    }

    // Generate Phrasal Preposition: (Preposition 1 -> Phrasal Noun 1)
    generatePhrasalPreposition() {
        const prepTypes = ['Time', 'Place', 'Direction', 'Agent', 'Simple', 'Compound', 'Phrasal', 'Positional'];
        const randomPrepType = prepTypes[Math.floor(Math.random() * prepTypes.length)];
        const preposition = this.getRandomExample('Preposition', randomPrepType);
        
        if (!preposition) return '';
        
        const phrasalNoun = this.generatePhrasalNoun();
        return `${preposition} ${phrasalNoun}`;
    }

    // Generate Clause: conjunction !1,01 -> Article 01 -> Phrasal Noun 1 -> adverb 01 -> verb 1 -> Phrasal Prep 0*
    generateClause() {
        let result = [];
        
        // Conjunction (!1,01) - always second position, occurs 0 or 1 time
        if (this.shouldGenerate('01')) {
            const conjTypes = ['Coordinating', 'Subordinating', 'Correlative', 'Transitional'];
            const randomConjType = conjTypes[Math.floor(Math.random() * conjTypes.length)];
            const conjunction = this.getRandomExample('Conjunction', randomConjType);
            if (conjunction) result.push(conjunction);
        }
        
        // Article (01) - occurs 0 or 1 time
        if (this.shouldGenerate('01')) {
            const article = this.getRandomExample('Article', 'Articles');
            if (article) result.push(article);
        }
        
        // Phrasal Noun (1) - exactly one (subject)
        const phrasalNoun = this.generatePhrasalNoun();
        result.push(phrasalNoun);
        
        // Adverb (01) - occurs 0 or 1 time
        if (this.shouldGenerate('01')) {
            const adverbTypes = ['Manner', 'Time', 'Frequency', 'Degree', 'Interrogative', 'Relative'];
            const randomAdverbType = adverbTypes[Math.floor(Math.random() * adverbTypes.length)];
            const adverb = this.getRandomExample('Adverb', randomAdverbType);
            if (adverb) result.push(adverb);
        }
        
        // Contextual Verb (1) - exactly one with appropriate complement
        const contextualVerb = this.generateContextualVerb();
        if (contextualVerb) {
            result.push(contextualVerb.verb);
            
            // Add complement if required by verb type
            if (contextualVerb.complement) {
                result.push(contextualVerb.complement);
            }
        }
        
        // Phrasal Prep (0*) - zero to many
        if (this.shouldGenerate('0*')) {
            const phrasalPrep = this.generatePhrasalPreposition();
            if (phrasalPrep) result.push(phrasalPrep);
        }
        
        return result.join(' ');
    }

    // Generate Sentence: Clause 1*
    generateSentence() {
        let result = [];
        
        // Generate at least one clause
        result.push(this.generateClause());
        
        // Generate additional clauses (1*)
        while (this.shouldGenerate('1*')) {
            result.push(this.generateClause());
        }
        
        return result.join(', ');
    }

    // Generate contextual verb phrase with complement
    generateVerbPhrase() {
        const contextualVerb = this.generateContextualVerb();
        if (!contextualVerb) return '';
        
        let result = contextualVerb.verb;
        
        if (contextualVerb.complement) {
            result += ` ${contextualVerb.complement}`;
        }
        
        return result;
    }

    // Main generation function
    generate(type = 'sentence') {
        switch (type) {
            case 'phrasalNoun':
                return this.generatePhrasalNoun();
            case 'phrasalPreposition':
                return this.generatePhrasalPreposition();
            case 'verbPhrase':
                return this.generateVerbPhrase();
            case 'clause':
                return this.generateClause();
            case 'sentence':
                return this.generateSentence();
            default:
                return this.generateSentence();
        }
    }
}

// Example usage with CSV data
const csvData = `Part of Speech,Segment,Syllable,Examples,
Article,Articles,1,"a, an, the",
Adjective,Descriptive,1,"tall, red",
Adjective,Descriptive,2,"happy, wooden",
Noun,Common,1,"dog, book",
Noun,Common,2,"city, teacher",
Verb,Action,1,"run, write, think, jump",
Adverb,Manner,2,"quickly, slowly",
Preposition,Simple,1,"in, on, at, by, for, with",
Conjunction,Coordinating,1,"and, but, or, nor, for, so, yet"`;

// Create generator instance
const generator = new SequenceGenerator(csvData);

// Generate examples
console.log('Phrasal Noun:', generator.generate('phrasalNoun'));
console.log('Phrasal Preposition:', generator.generate('phrasalPreposition'));
console.log('Clause:', generator.generate('clause'));
console.log('Sentence:', generator.generate('sentence'));

// Export for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = SequenceGenerator;
}
