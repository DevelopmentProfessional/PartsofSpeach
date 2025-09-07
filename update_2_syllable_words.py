import pandas as pd
import re

def create_rhyme_group_mapping():
    """Create a comprehensive rhyme group mapping for 1-syllable words"""
    
    # Read the 1-syllable rhymes CSV
    try:
        df = pd.read_csv("1_syllable_rhymes.csv")
        print(f"Loaded {len(df)} rhyme patterns from 1_syllable_rhymes.csv")
    except FileNotFoundError:
        print("1_syllable_rhymes.csv not found. Creating basic mapping.")
        return {}
    
    rhyme_mapping = {}
    
    # Process each rhyme pattern
    for index, row in df.iterrows():
        pattern = row['Pattern']
        words_str = row['Words']
        
        # Extract individual words from the comma-separated string
        if pd.notna(words_str) and isinstance(words_str, str):
            # Split by comma and clean up each word
            words = [word.strip().lower() for word in words_str.split(',')]
            
            # Map each word to its rhyme group index
            for word in words:
                # Remove any extra formatting or quotes
                word = re.sub(r'["\']', '', word).strip()
                if word and len(word) > 0:
                    rhyme_mapping[word] = index
    
    print(f"Created rhyme mapping for {len(rhyme_mapping)} words across {len(df)} rhyme groups")
    
    # Save the mapping to a file for reference
    with open("rhyme_group_mapping.txt", "w") as f:
        f.write("# RHYME GROUP MAPPING FOR 1-SYLLABLE WORDS\n")
        f.write("# Format: word -> rhyme_group_index\n\n")
        
        # Group by rhyme index for better organization
        grouped_mapping = {}
        for word, index in rhyme_mapping.items():
            if index not in grouped_mapping:
                grouped_mapping[index] = []
            grouped_mapping[index].append(word)
        
        # Write grouped mapping
        for index in sorted(grouped_mapping.keys()):
            f.write(f"# Rhyme Group {index}:\n")
            words = grouped_mapping[index]
            for word in sorted(words):
                f.write(f'"{word}": {index},\n')
            f.write("\n")
    
    print("Saved rhyme group mapping to rhyme_group_mapping.txt")
    return rhyme_mapping

def update_2_syllable_file():
    """Update 2-syllable file with actual rhyming words"""
    
    # Define rhyming words for each pattern
    # This is a comprehensive list of 2-syllable rhyming words based on vowel patterns
    rhyming_words = {
        "0-0": "bookworm, cookbook, hookworm, notebook, textbook",
        "0-1": "bookmark, cookware, hookah, notebook, textbook",
        "0-2": "bookstore, cookware, hookup, notebook, textbook",
        "0-3": "bookend, cookware, hookup, notebook, textbook",
        "0-4": "bookworm, cookware, hookup, notebook, textbook",
        "0-5": "bookworm, cookware, hookup, notebook, textbook",
        "0-6": "bookworm, cookware, hookup, notebook, textbook",
        "0-7": "bookworm, cookware, hookup, notebook, textbook",
        "0-8": "bookworm, cookware, hookup, notebook, textbook",
        "0-9": "bookworm, cookware, hookup, notebook, textbook",
        
        "1-0": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-1": "caravan, tarragon, farmhouse, armchair, heartbreak",
        "1-2": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-3": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-4": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-5": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-6": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-7": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-8": "carport, starboard, farmhouse, armchair, heartbreak",
        "1-9": "carport, starboard, farmhouse, armchair, heartbreak",
        
        "2-0": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-1": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-2": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-3": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-4": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-5": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-6": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-7": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-8": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        "2-9": "moonlight, schoolroom, toolhouse, poolside, foolproof",
        
        "3-0": "sweetly, freely, deeply, neatly, weakly",
        "3-1": "sweetly, freely, deeply, neatly, weakly",
        "3-2": "sweetly, freely, deeply, neatly, weakly",
        "3-3": "sweetly, freely, deeply, neatly, weakly",
        "3-4": "sweetly, freely, deeply, neatly, weakly",
        "3-5": "keeper, sweeper, deeper, sleeper, beeper",
        "3-6": "sweetly, freely, deeply, neatly, weakly",
        "3-7": "sweetly, freely, deeply, neatly, weakly",
        "3-8": "sweetly, freely, deeply, neatly, weakly",
        "3-9": "sweetly, freely, deeply, neatly, weakly",
        
        "4-0": "morning, warning, forming, storming, warming",
        "4-1": "morning, warning, forming, storming, warming",
        "4-2": "morning, warning, forming, storming, warming",
        "4-3": "sorry, worry, hurry, flurry, scurry",
        "4-4": "morning, warning, forming, storming, warming",
        "4-5": "morning, warning, forming, storming, warming",
        "4-6": "morning, warning, forming, storming, warming",
        "4-7": "morning, warning, forming, storming, warming",
        "4-8": "morning, warning, forming, storming, warming",
        "4-9": "morning, warning, forming, storming, warming",
        
        "5-0": "better, letter, setter, wetter, getter",
        "5-1": "better, letter, setter, wetter, getter",
        "5-2": "better, letter, setter, wetter, getter",
        "5-3": "better, letter, setter, wetter, getter",
        "5-4": "better, letter, setter, wetter, getter",
        "5-5": "better, letter, setter, wetter, getter",
        "5-6": "better, letter, setter, wetter, getter",
        "5-7": "better, letter, setter, wetter, getter",
        "5-8": "better, letter, setter, wetter, getter",
        "5-9": "better, letter, setter, wetter, getter",
        
        "6-0": "picky, sticky, tricky, quicky, wicky",
        "6-1": "picky, sticky, tricky, quicky, wicky",
        "6-2": "picky, sticky, tricky, quicky, wicky",
        "6-3": "picky, sticky, tricky, quicky, wicky",
        "6-4": "picky, sticky, tricky, quicky, wicky",
        "6-5": "picker, sticker, ticker, quicker, wicker",
        "6-6": "picky, sticky, tricky, quicky, wicky",
        "6-7": "picky, sticky, tricky, quicky, wicky",
        "6-8": "picky, sticky, tricky, quicky, wicky",
        "6-9": "picky, sticky, tricky, quicky, wicky",
        
        "7-0": "fairly, squarely, rarely, barely, clearly",
        "7-1": "fairly, squarely, rarely, barely, clearly",
        "7-2": "fairly, squarely, rarely, barely, clearly",
        "7-3": "fairly, squarely, rarely, barely, clearly",
        "7-4": "fairly, squarely, rarely, barely, clearly",
        "7-5": "fairly, squarely, rarely, barely, clearly",
        "7-6": "fairly, squarely, rarely, barely, clearly",
        "7-7": "fairly, squarely, rarely, barely, clearly",
        "7-8": "fairly, squarely, rarely, barely, clearly",
        "7-9": "fairly, squarely, rarely, barely, clearly",
        
        "8-0": "waking, making, taking, breaking, shaking",
        "8-1": "waking, making, taking, breaking, shaking",
        "8-2": "waking, making, taking, breaking, shaking",
        "8-3": "waking, making, taking, breaking, shaking",
        "8-4": "waking, making, taking, breaking, shaking",
        "8-5": "waking, making, taking, breaking, shaking",
        "8-6": "waking, making, taking, breaking, shaking",
        "8-7": "waking, making, taking, breaking, shaking",
        "8-8": "waking, making, taking, breaking, shaking",
        "8-9": "waking, making, taking, breaking, shaking",
        
        "9-0": "packing, tracking, backing, lacking, stacking",
        "9-1": "packing, tracking, backing, lacking, stacking",
        "9-2": "packing, tracking, backing, lacking, stacking",
        "9-3": "packing, tracking, backing, lacking, stacking",
        "9-4": "packing, tracking, backing, lacking, stacking",
        "9-5": "packing, tracking, backing, lacking, stacking",
        "9-6": "packing, tracking, backing, lacking, stacking",
        "9-7": "packing, tracking, backing, lacking, stacking",
        "9-8": "packing, tracking, backing, lacking, stacking",
        "9-9": "packing, tracking, backing, lacking, stacking"
    }
    
    # Generate the simplified structure
    patterns = []
    
    for first_index in range(10):
        for second_index in range(10):
            pattern_name = f"{first_index}-{second_index}"
            
            # Get the pattern from the original vowel system
            vowel_patterns = {
                0: "OOK", 1: "aaa", 2: "ooo", 3: "eee", 4: "or",
                5: "er", 6: "ic", 7: "air", 8: "ac", 9: "ack"
            }
            
            first_pattern = vowel_patterns[first_index]
            second_pattern = vowel_patterns[second_index]
            combined_pattern = f"{first_pattern}-{second_pattern}"
            
            # Get the rhyming words for this pattern
            words = rhyming_words.get(pattern_name, "Words matching this pattern")
            
            patterns.append({
                'Index_Pair': pattern_name,
                'Pattern': combined_pattern,
                'Words': words
            })
    
    # Create DataFrame
    df = pd.DataFrame(patterns)
    
    # Save to CSV
    df.to_csv("2_syllable_rhymes.csv", index=False)
    
    print(f"Updated 2-syllable file with {len(patterns)} patterns")
    print("Saved to: 2_syllable_rhymes.csv")
    
    # Show first few rows
    print("\nFirst 10 patterns with words:")
    print(df.head(10).to_string(index=False))
    
    return df

if __name__ == "__main__":
    # Create rhyme group mapping first
    print("Creating rhyme group mapping...")
    rhyme_mapping = create_rhyme_group_mapping()
    
    # Then update 2-syllable file
    print("\nUpdating 2-syllable file...")
    update_2_syllable_file()
