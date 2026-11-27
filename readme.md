
# OpenAI Q/A Chatbot

A simple Question & Answer chatbot built with Python and the OpenAI API. It allows users to enter questions and receive AI-generated answers using an OpenAI language model.

## Features

- Question and Answer functionality.
- Integration with the OpenAI API.
- Uses OpenAI's Responses API.
- Secure API key management using environment variables.
- Separate chatbot logic and main application files.
- Basic error handling for API requests.

## Technologies Used

- **Python** – Programming language.
- **OpenAI API** – Generates AI-powered responses.
- **OpenAI Python SDK** – Connects Python with OpenAI models.
- **python-dotenv** – Loads environment variables from `.env`.

## Project Structure

```text
QA_Chatbot/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
└── app/
    ├── __init__.py
    ├── chatbot.py
    └── main.py
```

## Requirements

- Python 3.9 or later.
- An OpenAI API key.
- Internet connection.
- An OpenAI API account with available API usage.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd QA_Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv myvenv
```

Activate the environment on Windows:

```powershell
myvenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Replace `your_openai_api_key_here` with your actual API key.

Get your API key from:

https://platform.openai.com/api-keys

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 5. Run the Application

Make sure you are in the project root directory.

Execute:

```bash
python -m app.main
```

## Example Usage

```text
Enter your question: What is Artificial Intelligence?

OpenAI Answer:

Artificial Intelligence (AI) is a branch of computer science
that focuses on creating systems capable of performing tasks
that normally require human intelligence.
```

## Configuration

You can change the OpenAI model through the `.env` file without modifying the Python source code.

For example:

```env
OPENAI_MODEL=gpt-4.1-mini
```

Use a model ID supported by your OpenAI API account.

## API Integration

The chatbot uses the OpenAI Responses API to generate answers.

Example:

```python
response = client.responses.create(
    model=MODEL_NAME,
    input=question
)

answer = response.output_text
```

## Error Handling

The application includes basic exception handling to manage API-related errors, such as:

- Invalid API key.
- Network connectivity issues.
- Model availability errors.
- API usage or billing limits.

## Future Improvements

- Continuous conversation support.
- Conversation history and context retention.
- Interactive command-line interface.
- Streaming responses.
- Web-based chatbot interface.
- Improved error handling and logging.

## Author

Developed as a Python project to explore OpenAI API integration and AI-powered Question & Answer chatbot development.
