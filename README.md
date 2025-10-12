# PythonProject
Custom Python tool for algorithmic analysis and structural similarity scoring across Amharic and Tigrigna using phoneme and word level decomposition.

[![Python Version](https://img.shields.io/badge/Python-3.x-blue?style=flat-square)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Unspecified-lightgray?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)](##-Project-Overview)

---

## 📜 Table of Contents

- [Project Overview](#project-overview)
- [📊 Key Findings](#key-findings)
  - [Phoneme Overlap](#phoneme-overlap)
  - [Word-Level Similarity](#word-level-similarity)
- [🛠️ Technical Implementation](#technical-implementation)
- [⚙️ Requirements and Installation](#requirements-and-installation)
- [💡 Execution](#execution)

---

## 🎯 Project Overview

This project addresses a critical challenge in building language technology (specifically Text-to-Speech systems) for **under-resourced Ethiosemitic languages, Amharic and Tigrigna.**

The primary objective was to **computationally quantify the structural similarity** between the two languages to provide a data-driven justification for the feasibility of resource reuse in application development.

## 📊 Key Findings: Data-Driven Resource Strategy

The Python analysis revealed a highly significant distinction between vocabulary and phonetic structure, validating a sub-word resource-sharing strategy.

### Phoneme Overlap
| Metric | Value |
| :--- | :--- |
| **Overall Phoneme Overlap** | **83.15%** |

* **Impact:** This high degree of shared sound structure strongly supports the strategic decision to reuse phonetic models across both languages, drastically reducing engineering complexity and development time.

### Word-Level Similarity
| Metric | Value |
| :--- | :--- |
| **Word Level Similarity** | **3.62%** |

* **Impact:** Confirms that the two languages maintain distinct vocabularies, meaning shared development efforts must be concentrated at the sub-word (phonetic) level rather than the word level.

## 💻 Technical Implementation

The analysis required the engineering of a specialized, multi-stage Python pipeline due to the lack of standard library support for the Ethiosemitic Ge'ez script.

**Core Technical Challenges Solved:**

1.  **Custom Transliteration Mapping:** A foundational dictionary-based data structure was implemented to accurately map Ge'ez characters to a Latin-based phonetic representation, normalizing the input for algorithmic processing.
2.  **Phoneme Splitting Algorithm:** A unique function was developed using iterative logic based on a predefined list of Ethiosemitic phonemes for correct word decomposition.
3.  **Frequency Analysis:** Custom functions leveraged the `collections.Counter` library to calculate mutual frequencies and determine the final overlap percentages with high accuracy.

## ⚙️ Requirements and Installation

| Component | Detail |
| :--- | :--- |
| **Language** | Python 3 |
| **Required Library** | `collections.Counter` (Standard Library) |

### Clone the Repository:

First, clone the repository to your local machine:

```bash
# Terminal Command
$ git clone [Phonetic-Similarity-Tool]
