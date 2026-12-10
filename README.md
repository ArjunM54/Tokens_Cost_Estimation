# 🔢 Tokens & Cost Estimation

A beginner-friendly Python project that demonstrates how Large Language Models (LLMs) process text using tokens and how API usage costs can be estimated.

This project was developed as part of my **AI Engineering learning journey – Week 2: LLM Fundamentals + Prompting (Day 1).**

The goal is to understand tokenization, token counting, input/output token pricing, and API cost estimation through practical Python implementation.

## 🚀 Project Overview

LLMs don't process text exactly as humans read it. They convert text into smaller units called **tokens**.

Understanding token usage is important when developing AI applications because API providers commonly calculate usage costs based on input and output tokens.

This project uses Python and the `tiktoken` library to:

- Convert text into tokens.
- Display token IDs.
- Count the total number of tokens.
- Decode tokens back into readable text.
- Estimate input token costs.
- Estimate output token costs.
- Calculate total estimated API costs.

## ✨ Features

- **Text Tokenization:** Converts user-provided text into token IDs.
- **Token Counting:** Calculates the total number of tokens.
- **Token Decoding:** Converts token IDs back into readable text.
- **Input Cost Estimation:** Calculates the estimated cost of input tokens.
- **Output Cost Estimation:** Calculates the estimated cost of expected output tokens.
- **Total Cost Calculation:** Combines input and output costs.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| tiktoken | Tokenization and token counting |
| VS Code | Development environment |

## 📂 Project Structure

```text
Tokens_Cost_Estimation/
│
├── images/
│   └── cost_estimator.png
│
├── Token.py
├── cost_estimator.py
├── requirments.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ArjunM54/Tokens_Cost_Estimation.git
```

### 2. Navigate to the project directory

```bash
cd Tokens_Cost_Estimation
```

### 3. Create a virtual environment (Recommended)

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

The current dependency file is named `requirments.txt`.

```bash
pip install -r requirments.txt
```

### 5. Run the tokenization program

```bash
python Token.py
```

### 6. Run the cost estimator

```bash
python cost_estimator.py
```

## 🧮 Understanding Token Cost Calculation

LLM providers commonly publish API pricing per one million tokens.

This project uses the following formulas.

### Input Cost

```text
Input Cost = (Input Tokens / 1,000,000) × Input Price
```

### Output Cost

```text
Output Cost = (Output Tokens / 1,000,000) × Output Price
```

### Total Cost

```text
Total Cost = Input Cost + Output Cost
```

### Example Calculation

Assume the following values:

| Parameter | Value |
|---|---:|
| Input Tokens | 10,000 |
| Expected Output Tokens | 2,000 |
| Input Price per 1M Tokens | $0.50 |
| Output Price per 1M Tokens | $2.00 |

Calculation:

```text
Input Cost:
(10,000 / 1,000,000) × 0.50
= $0.005

Output Cost:
(2,000 / 1,000,000) × 2.00
= $0.004

Total Estimated Cost:
$0.005 + $0.004
= $0.009
```

## 📸 Project Output

![Token and Cost Estimator Output](images/cost_estimator.png)

## 📚 Key Concepts Learned

Through this project, I explored the following AI Engineering fundamentals:

- What tokens are and how LLMs process text.
- Tokenization and token decoding.
- Understanding the `tiktoken` library.
- Input tokens vs. output tokens.
- Context of API pricing per million tokens.
- Calculating estimated API usage costs.
- Understanding why token optimization matters in AI applications.

## 🔮 Future Improvements

Some improvements I plan to explore:

- Add support for multiple tokenizers.
- Add context window capacity calculations.
- Support multiple user inputs.
- Add API pricing configurations for different providers.
- Implement input validation and error handling.
- Build a more advanced LLM usage analyzer.

## ⚠️ Disclaimer

This project is intended for educational purposes.

The `o200k_base` encoding is used for token counting. It is not a universal tokenizer for all LLM providers.

The cost calculation uses user-provided pricing and expected output token counts. Actual token usage and API billing may differ depending on the selected model, tokenizer, provider, and API request structure.

Always verify current pricing through the official documentation of the relevant AI provider.

## 👨‍💻 Author

**Arjun M**

Aspiring AI Engineer | Building with AI, ML & Code

GitHub: [ArjunM54](https://github.com/ArjunM54)

---

⭐ If you find this project useful, consider giving it a star!
