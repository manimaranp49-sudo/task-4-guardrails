AI Guardrails Evaluation Assistant

Project Description

This project is an AI assistant built using Python, Streamlit, and Google Gemini API.

It answers questions related to Artificial Intelligence and Technology while blocking unsafe and off-topic requests.

Features

- AI and technology topic filtering.
- Blocks unsafe requests.
- Generates answers using Gemini API.
- Displays input, output, and total token usage.
- Includes an evaluation set to test guardrails.

Evaluation Results

- Total Test Cases: 10
- Passed: 10
- Failed: 0
- Accuracy: 100%

Token Usage

The application measures:

- Input tokens
- Output tokens
- Total tokens

Token usage is displayed after generating an answer.

Technologies Used

- Python
- Streamlit
- Google Gemini API
- python-dotenv

How to Run

1. Install the required packages:
   
   "pip install -r requirements.txt"

2. Create a ".env" file and add your Gemini API key:
   
   "GEMINI_API_KEY=your_api_key"

3. Run the application:
   
   "streamlit run app.py"

4. Open the local URL shown in the terminal.

Conclusion

This project demonstrates an AI assistant with safety guardrails, evaluation testing, and token usage measurement.