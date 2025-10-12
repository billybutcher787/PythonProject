# PythonProject
Custom Python tool for algorithmic analysis and structural similarity scoring across Amharic and Tigrigna using phoneme and word level decomposition.

## 📜 Table of Contents
- [Project Goal](#project-goal)
- [Key Findings: Data-Driven Resource Strategy](#key-findings-data-driven-resource-strategy)
  - [Overall Phoneme Overlap](#overall-phoneme-overlap)
  - [Word Level Similarity](#word-level-similarity)
- [Technical Solution: Custom Python Pipeline](#technical-solution-custom-python-pipeline)
- [Technology Stack](#technology-stack)
- [Getting Started](#getting-started)
- [Execution](#execution)

---

## Project Goal
Quantifying Word Level and Phoneme Level Overlap for Language Technology

This project addresses the challenge of building language technology (specifically Text-to-Speech systems) for under-resourced languages, Amharic and Tigrigna. The primary objective was to computationally quantify the structural similarity between the two languages to determine the feasibility of resource reuse in application development.

The analysis provides a data-driven justification for sharing fundamental acoustic models.

## Key Findings: Data-Driven Resource Strategy
The Python analysis revealed a significant distinction between vocabulary and phonetic structure:

### Overall Phoneme Overlap
**83.15%**

**Impact:** This high degree of shared sound structure strongly supports the strategic decision to reuse phonetic models across both languages, drastically reducing engineering complexity and development time.

### Word Level Similarity
**3.62%**

**Impact:** Confirms that the two languages maintain distinct vocabularies, meaning shared development is concentrated at the sub-word (phonetic) level.

## Technical Solution: Custom Python Pipeline
The analysis required the engineering of a specialized, multi-stage Python pipeline due to the lack of standard library support for the Ethiosemitic Ge'ez script.

**Core Technical Challenges Solved:**

1.  **Custom Transliteration Mapping:** A foundational dictionary-based data structure was implemented to accurately map Ge'ez characters to a Latin-based phonetic representation, normalizing the input for algorithmic processing.
2.  **Phoneme Splitting Algorithm:** A unique function was developed using iterative logic based on a predefined list of Ethiosemitic phonemes. This was essential for correctly decomposing words into their component sounds for accurate frequency counting.
3.  **Frequency Analysis:** Custom functions were used alongside `collections.Counter` to calculate mutual frequencies and determine the final overlap percentages.

## ⚙️ Technology Stack
| Component | Details |
| :--- | :--- |
| **Language** | Python 3 |
| **Libraries** | `collections.Counter` |

## 🚀 Getting Started

### Clone the Repository:
```bash
git clone [Phonetic-Similarity-Tool]
python mini_project_main.py
