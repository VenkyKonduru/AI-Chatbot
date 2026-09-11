# EasyBot - EasyBuy Customer Support Chatbot

EasyBot is a Flask-based customer support chatbot for the EasyBuy e-commerce store. It uses the Groq API and Llama 3.3 70B to answer shopping-related questions through a web chat interface.

## Features

- Order tracking and status support
- Returns, refunds, and exchanges
- Shipping information
- Payment and COD questions
- Account and login help
- Discounts, offers, and cancellations
- Quick-action buttons for common questions
- New chat/reset support
- Responsive desktop and mobile interface

## Requirements

- Python 3.9 or newer
- A Groq API key

## Installation

1. Clone or download this project and open a terminal in its root directory.
2. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

3. Activate the environment on Windows:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Environment Configuration

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get an API key from [Groq Console](https://console.groq.com/keys). Do not commit `.env` or expose your API key publicly.

## Running the Application

Start the Flask development server:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

For a production-style server, use Gunicorn where supported:

```bash
gunicorn app:app
```

## API Endpoints

### `GET /`

Loads the EasyBot chat interface.

### `POST /chat`

Sends a message to the chatbot.

Request body:

```json
{
  "message": "How do I return a product?"
}
```

Response:

```json
{
  "reply": "..."
}
```

### `POST /reset`

Clears the current chat session and starts a new conversation.

## EasyBuy Policies

- Free shipping on orders above Rs.499
- Standard shipping: 5-7 days
- Express shipping: 2-3 days
- Returns and exchanges accepted within 7 days for unused items
- Refunds processed within 5-7 business days
- COD available for orders below Rs.5000
- Orders can be cancelled within 24 hours

## Project Structure

```text
CHATBOT/
|-- app.py
|-- requirements.txt
|-- README.md
|-- templates/
|   `-- index.html
`-- .env                 # Local secrets; do not commit
```

## Notes

- Conversation history is stored in memory, so it is lost when the server restarts.
- Sessions are not shared between multiple server processes.
- The default application runs with Flask debug mode enabled. Disable debug mode before production deployment.
- The chatbot is configured to answer EasyBuy shopping-related questions only.
