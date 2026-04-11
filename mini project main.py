import argparse
import string
from collections import Counter

# Load and clean text files
def clean(file_name, punctuations):
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
    # Remove punctuation and numbers
    translator = str.maketrans('', '', punctuations + string.digits)
    return content.translate(translator)

amharic_punctuations = '፡።፣፤?!""፦' + string.punctuation


# Count word frequencies
def count(text):
    return Counter(text.split())


# Transliteration dictionary
sera_dict = {
    # 1. ሀ (Ha)
    'ሀ': 'he', 'ሁ': 'hu', 'ሂ': 'hi', 'ሃ': 'ha', 'ሄ': 'hE', 'ህ': 'h', 'ሆ': 'ho',

    # 2. ለ (Le)
    'ለ': 'le', 'ሉ': 'lu', 'ሊ': 'li', 'ላ': 'la', 'ሌ': 'lE', 'ል': 'l', 'ሎ': 'lo', 'ሏ': 'lWa',

    # 3. ሐ (Ha)
    'ሐ': 'He', 'ሑ': 'Hu', 'ሒ': 'Hi', 'ሓ': 'Ha', 'ሔ': 'HE', 'ሕ': 'H', 'ሖ': 'Ho', 'ሗ': 'HWa',

    # 4. መ (Me)
    'መ': 'me', 'ሙ': 'mu', 'ሚ': 'mi', 'ማ': 'ma', 'ሜ': 'mE', 'ም': 'm', 'ሞ': 'mo', 'ሟ': 'mWa',

    # 5. ሠ (`Se)
    'ሠ': '`se', 'ሡ': '`su', 'ሢ': '`si', 'ሣ': '`sa', 'ሤ': '`sE', 'ሥ': '`s', 'ሦ': '`so', 'ሧ': '`sWa',

    # 6. ረ (Re)
    'ረ': 're', 'ሩ': 'ru', 'ሪ': 'ri', 'ራ': 'ra', 'ሬ': 'rE', 'ር': 'r', 'ሮ': 'ro', 'ሯ': 'rWa',

    # 7. ሰ (Se)
    'ሰ': 'se', 'ሱ': 'su', 'ሲ': 'si', 'ሳ': 'sa', 'ሴ': 'sE', 'ስ': 's', 'ሶ': 'so', 'ሷ': 'sWa',

    # 8. ሸ (Xe)
    'ሸ': 'xe', 'ሹ': 'xu', 'ሺ': 'xi', 'ሻ': 'xa', 'ሼ': 'xE', 'ሽ': 'x', 'ሾ': 'xo', 'ሿ': 'xWa',

    # 9. ቀ (Qe)
    'ቀ': 'qe', 'ቁ': 'qu', 'ቂ': 'qi', 'ቃ': 'qa', 'ቄ': 'qE', 'ቅ': 'q', 'ቆ': 'qo',
    'ቈ': 'qWe', 'ቊ': 'qWu', 'ቋ': 'qWa', 'ቌ': 'qWE',

    # 10. ቐ (`Qe)
    'ቐ': '`qe', 'ቑ': '`qu', 'ቒ': '`qi', 'ቓ': '`qa', 'ቔ': '`qE', 'ቕ': '`q', 'ቖ': '`qo',

    # 11. ቘ (Qe)
    'ቘ': 'Qe', '቙': 'Qu', 'ቚ': 'Qi', 'ቛ': 'Qa', 'ቜ': 'QE', 'ቝ': 'Q', '቞': 'Qo',

    # 12. በ (Be)
    'በ': 'be', 'ቡ': 'bu', 'ቢ': 'bi', 'ባ': 'ba', 'ቤ': 'bE', 'ብ': 'b', 'ቦ': 'bo', 'ቧ': 'bWa',

    # 13. ቨ (Ve)
    'ቨ': 've', 'ቩ': 'vu', 'ቪ': 'vi', 'ቫ': 'va', 'ቬ': 'vE', 'ቭ': 'v', 'ቮ': 'vo', 'ቯ': 'vWa',

    # 14. ተ (Te)
    'ተ': 'te', 'ቱ': 'tu', 'ቲ': 'ti', 'ታ': 'ta', 'ቴ': 'tE', 'ት': 't', 'ቶ': 'to', 'ቷ': 'tWa',

    # 15. ቸ (Ce)
    'ቸ': 'ce', 'ቹ': 'cu', 'ቺ': 'ci', 'ቻ': 'ca', 'ቼ': 'cE', 'ች': 'c', 'ቾ': 'co', 'ቿ': 'cWa',

    # 16. ኀ (`He)
    'ኀ': '`he', 'ኁ': '`hu', 'ኂ': '`hi', 'ኃ': '`ha', 'ኄ': '`hE', 'ኅ': '`h', 'ኆ': '`ho',
    'ኈ': 'hWe', 'ኊ': 'hWi', 'ኋ': 'hWa', 'ኌ': 'hWE', 'ኍ': 'hWu',

    # 17. ነ (Ne)
    'ነ': 'ne', 'ኑ': 'nu', 'ኒ': 'ni', 'ና': 'na', 'ኔ': 'nE', 'ን': 'n', 'ኖ': 'no', 'ኗ': 'nWa',

    # 18. ኘ (Ne)
    'ኘ': 'Ne', 'ኙ': 'Nu', 'ኚ': 'Ni', 'ኛ': 'Na', 'ኜ': 'NE', 'ኝ': 'N', 'ኞ': 'No', 'ኟ': 'NWa',

    # 19. አ (E/A)
    'አ': 'a', 'ኡ': 'u', 'ኢ': 'i', 'ኣ': 'a', 'ኤ': 'E', 'እ': 'I', 'ኦ': 'o', 'ኧ': 'ea',

    # 20. ከ (Ke)
    'ከ': 'ke', 'ኩ': 'ku', 'ኪ': 'ki', 'ካ': 'ka', 'ኬ': 'kE', 'ክ': 'k', 'ኮ': 'ko',
    'ኰ': 'kWe', 'ኲ': 'kWu', 'ኳ': 'kWa', 'ኴ': 'kWi', 'ኵ': 'kWE',

    # 21. ኸ (`Ke)
    'ኸ': '`ke', 'ኹ': '`ku', 'ኺ': '`ki', 'ኻ': '`ka', 'ኼ': '`kE', 'ኽ': '`k', 'ኾ': '`ko',

    # 22. ዀ (Ke)
    'ዀ': 'Ke', '዁': 'KWu', 'ዂ': 'KWi', 'ዃ': 'KWa', 'ዄ': 'KWE',

    # 23. ወ (We)
    'ወ': 'we', 'ዉ': 'wu', 'ዊ': 'wi', 'ዋ': 'wa', 'ዌ': 'wE', 'ው': 'w', 'ዎ': 'wo',

    # 24. ዐ (`E)
    'ዐ': '`e', 'ዑ': '`u', 'ዒ': '`i', 'ዓ': '`a', 'ዔ': '`E', 'ዕ': '`I', 'ዖ': '`o',

    # 25. ዘ (Ze)
    'ዘ': 'ze', 'ዙ': 'zu', 'ዚ': 'zi', 'ዛ': 'za', 'ዜ': 'zE', 'ዝ': 'z', 'ዞ': 'zo', 'ዟ': 'zWa',

    # 26. ዠ (Ze)
    'ዠ': 'Ze', 'ዡ': 'Zu', 'ዢ': 'Zi', 'ዣ': 'Za', 'ዤ': 'ZE', 'ዥ': 'Z', 'ዦ': 'Zo', 'ዧ': 'ZWa',

    # 27. የ (Ye)
    'የ': 'ye', 'ዩ': 'yu', 'ዪ': 'yi', 'ያ': 'ya', 'ዬ': 'yE', 'ይ': 'y', 'ዮ': 'yo',

    # 28. ደ (De)
    'ደ': 'de', 'ዱ': 'du', 'ዲ': 'di', 'ዳ': 'da', 'ዴ': 'dE', 'ድ': 'd', 'ዶ': 'do', 'ዷ': 'dWa',

    # 29. ጀ (Je)
    'ጀ': 'je', 'ጁ': 'ju', 'ጂ': 'ji', 'ጃ': 'ja', 'ጄ': 'jE', 'ጅ': 'j', 'ጆ': 'jo', 'ጇ': 'jWa',

    # 30. ገ (Ge)
    'ገ': 'ge', 'ጉ': 'gu', 'ጊ': 'gi', 'ጋ': 'ga', 'ጌ': 'gE', 'ግ': 'g', 'ጎ': 'go',
    'ጐ': 'gWe', 'ጒ': 'gWu', 'ጓ': 'gWa', 'ጔ': 'gWE',

    # 31. ጘ (`Ge)
    'ጘ': '`ge', 'ጙ': '`gu', 'ጚ': '`gi', 'ጛ': '`ga', 'ጜ': '`gE', 'ጝ': '`g', 'ጞ': '`go',

    # 32. ጠ (Te)
    'ጠ': 'Te', 'ጡ': 'Tu', 'ጢ': 'Ti', 'ጣ': 'Ta', 'ጤ': 'TE', 'ጥ': 'T', 'ጦ': 'To', 'ጧ': 'TWa',

    # 33. ጨ (Ce)
    'ጨ': 'Ce', 'ጩ': 'Cu', 'ጪ': 'Ci', 'ጫ': 'Ca', 'ጬ': 'CE', 'ጭ': 'C', 'ጮ': 'Co', 'ጯ': 'CWa',

    # 34. ጰ (Pe)
    'ጰ': 'Pe', 'ጱ': 'Pu', 'ጲ': 'Pi', 'ጳ': 'Pa', 'ጴ': 'PE', 'ጵ': 'P', 'ጶ': 'Po', 'ጷ': 'PWa',

    # 35. ጸ (Se)
    'ጸ': 'Se', 'ጹ': 'Su', 'ጺ': 'Si', 'ጻ': 'Sa', 'ጼ': 'SE', 'ጽ': 'S', 'ጾ': 'So', 'ጿ': 'SWa',

    # 36. ፀ (`Se)
    'ፀ': '`Se', 'ፁ': '`Su', 'ፂ': '`Si', 'ፃ': '`Sa', 'ፄ': '`SE', 'ፅ': '`S', 'ፆ': '`So',

    # 37. ፈ (Fe)
    'ፈ': 'fe', 'ፉ': 'fu', 'ፊ': 'fi', 'ፋ': 'fa', 'ፌ': 'fE', 'ፍ': 'f', 'ፎ': 'fo', 'ፏ': 'fWa',

    # 38. ፐ (Pe)
    'ፐ': 'pe', 'ፑ': 'pu', 'ፒ': 'pi', 'ፓ': 'pa', 'ፔ': 'pE', 'ፕ': 'p', 'ፖ': 'po', 'ፗ': 'pWa',
}


# Translate text
def mapping(text, translit_dict):
    return ''.join(translit_dict.get(char, char) for char in text)


# Phoneme list and phoneme splitting function
phonemes = [
    # Special consonant + vowel combinations
    "hWa", "lWa", "HWa", "mWa", "`sWa", "rWa", "sWa", "xWa", "qWe", "qWu", "qWi", "qWa", "qWE",
    "bWa", "vWa", "tWa", "cWa", "hWu", "hWe", "nWa", "NWa", "KWa", "KWe", "KWu", "KWi", "KWE",
    "XWa", "xWe", "xWu", "xWi", "xWE", "zWa", "ZWa", "yWa", "dWa", "DWa", "jWa", "gWa", "gWe", "gWu",
    "gWi", "gWE", "TWa", "CWa", "PWa", "SWa", "`SWa", "fWa", "pWa",

    # Common consonant + vowel combinations
    "he", "hu", "hi", "ha", "hE", "ho",
    "le", "lu", "li", "la", "lE", "lo",
    "He", "Hu", "Hi", "Ha", "HE", "Ho",
    "me", "mu", "mi", "ma", "mE", "mo",
    "`se", "`su", "`si", "`sa", "`sE", "`so",
    "re", "ru", "ri", "ra", "rE", "ro",
    "se", "su", "si", "sa", "sE", "so",
    "xe", "xu", "xi", "xa", "xE", "xo",
    "qe", "qu", "qi", "qa", "qE", "qo",
    "`qe", "`qu", "`qi", "`qa", "`qE", "`qo",
    "Qe", "Qu", "Qi", "Qa", "QE", "Qo",
    "be", "bu", "bi", "ba", "bE", "bo",
    "ve", "vu", "vi", "va", "vE", "vo",
    "te", "tu", "ti", "ta", "tE", "to",
    "ce", "cu", "ci", "ca", "cE", "co",
    "`he", "`hu", "`hi", "`ha", "`hE", "`ho",
    "ne", "nu", "ni", "na", "nE", "no",
    "Ne", "Nu", "Ni", "Na", "NE", "No",
    "e", "a", "u", "i", "E", "I", "o", "ea",
    "ke", "ku", "ki", "ka", "kE", "ko",
    "`ke", "`ku", "`ki", "`ka", "`kE", "`ko",
    "Ke", "Ku", "Ki", "Ka", "KE", "Ko",
    "Xe", "Xu", "Xi", "Xa", "XE", "Xo",
    "we", "wu", "wi", "wa", "wE", "wo",
    "`e", "`u", "`i", "`a", "`E", "`I", "`o",
    "ze", "zu", "zi", "za", "zE", "zo",
    "Ze", "Zu", "Zi", "Za", "ZE", "Zo",
    "ye", "yu", "yi", "ya", "yE", "yo",
    "de", "du", "di", "da", "dE", "do",
    "De", "Du", "Di", "Da", "DE", "Do",
    "je", "ju", "ji", "ja", "jE", "jo",
    "ge", "gu", "gi", "ga", "gE", "go",
    "`ge", "`gu", "`gi", "`ga", "`gE", "`go",
    "Ge", "Gu", "Gi", "Ga", "GE", "Go",
    "Te", "Tu", "Ti", "Ta", "TE", "To",
    "Ce", "Cu", "Ci", "Ca", "CE", "Co",
    "Pe", "Pu", "Pi", "Pa", "PE", "Po",
    "Se", "Su", "Si", "Sa", "SE", "So",
    "`Se", "`Su", "`Si", "`Sa", "`SE", "`So",
    "fe", "fu", "fi", "fa", "fE", "fo",
    "pe", "pu", "pi", "pa", "pE", "po",

    # Basic consonants
    "h", "l", "H", "m", "`s", "r", "s", "x", "q",
    "`q", "Q", "b", "v", "t", "c", "`h", "n", "N",
    "k", "`k", "K", "X", "w", "z", "Z", "y", "d",
    "D", "j", "g", "`g", "G", "T", "C", "P", "S", "`S",
    "f", "p",
]


def split_into_phonemes(text, phoneme_list):
    phonemes_in_text = []
    while text:
        for phoneme in phoneme_list:
            if text.startswith(phoneme):
                phonemes_in_text.append(phoneme)
                text = text[len(phoneme):]
                break
        else:
            text = text[1:]
    return phonemes_in_text


# Calculate phoneme frequencies and overlaps
def calculate_phoneme_overlap(text1, text2, phoneme_list):
    freq1 = Counter(split_into_phonemes(text1, phoneme_list))
    freq2 = Counter(split_into_phonemes(text2, phoneme_list))
    overlap_phonemes = set(freq1.keys()) & set(freq2.keys())

    # Combine frequencies
    combined_freq1_freq2 = freq1.copy()
    for phoneme, count in freq2.items():
        combined_freq1_freq2[phoneme] += count

    # Total phonemes in both texts combined
    total_phonemes_combined = sum(combined_freq1_freq2.values())
    overlap_count_combined = sum(combined_freq1_freq2[ph] for ph in overlap_phonemes)

    return total_phonemes_combined, overlap_count_combined


def main():
    parser = argparse.ArgumentParser(description='Phonetic similarity tool for Amharic and Tigrigna')
    parser.add_argument('amharic_file', nargs='?', default='Amharic.txt',
                        help='Path to the Amharic text file (default: Amharic.txt)')
    parser.add_argument('tigrigna_file', nargs='?', default='Tigrigna.txt',
                        help='Path to the Tigrigna text file (default: Tigrigna.txt)')
    args = parser.parse_args()

    amharic_text = clean(args.amharic_file, amharic_punctuations)
    tigrina_text = clean(args.tigrigna_file, amharic_punctuations)

    # Count word frequencies
    amharic_freq = count(amharic_text)
    amharic_words = set(amharic_freq.keys())
    total_words_amharic = len(amharic_words)

    tigrina_freq = count(tigrina_text)
    tigrina_words = set(tigrina_freq.keys())
    total_words_tigrina = len(tigrina_words)

    # Find overlapping word frequencies
    overlap = {word: (amharic_freq[word], tigrina_freq[word]) for word in amharic_freq if word in tigrina_freq}
    common_words = amharic_words.intersection(tigrina_words)
    similarity_percentage = (len(common_words) / (total_words_amharic + total_words_tigrina - len(common_words))) * 100

    print("unique words in amharic and their frequencies:")
    print(amharic_freq)
    print("Total unique words in Amharic text:", total_words_amharic)
    print("\nunique words in tigrina and their frequencies:")
    print(tigrina_freq)
    print("Total unique words in Tigrigna text:", total_words_tigrina)
    print("\nOverlap and frequencies of words:")
    for word, freqs in overlap.items():
        print(f"{word}: Amharic={freqs[0]}, Tigrina={freqs[1]}")
    print("Number of common words:", len(common_words))
    print("Similarity percentage at word level:", similarity_percentage)
    print("\n")

    amharic_english = mapping(amharic_text, sera_dict)
    tigrina_english = mapping(tigrina_text, sera_dict)

    print(f"After mapping the Amharic text to the dict:\n{amharic_english}")
    print("\n")
    print(f"After mapping the tigrina text to the dict:\n{tigrina_english}")
    print("\n")

    # Perform the calculation
    total_phonemes_combined, overlap_count_combined = calculate_phoneme_overlap(
        amharic_english, tigrina_english, phonemes
    )

    # Calculate overall overlap percentage
    percent_overlap_combined = (overlap_count_combined / total_phonemes_combined) * 100

    print(f"Total phonemes combined: {total_phonemes_combined}")
    print(f"Overlap phonemes combined: {overlap_count_combined}")
    print(f"Overall phoneme overlap between Amharic and Tigrinya: {percent_overlap_combined:.2f}%")


if __name__ == '__main__':
    main()
