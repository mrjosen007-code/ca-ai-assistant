from flask import Flask, render_template, request
from openai import OpenAI
from dotenv import load_dotenv
import os
import markdown

# Load environment variables
load_dotenv()

app = Flask(__name__)

# OpenRouter Client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

@app.route("/", methods=["GET", "POST"])
def home():

    response = ""

    if request.method == "POST":

        user_message = request.form.get("message")

        try:

            completion = client.chat.completions.create(

                model="deepseek/deepseek-chat",

                messages=[

                    {
                        "role": "system",

                        "content": """
You are a professional Indian Chartered Accountant AI assistant.

IMPORTANT RESPONSE RULES:

1. Always answer in a clean professional format.

2. If user asks multiple questions:
   - Answer each question separately
   - Use headings
   - Use bullet points
   - Use tables when needed

3. For calculations:
   - Show formulas
   - Show step-by-step calculations
   - Show final answers clearly

4. For journal entries:
   - Use proper accounting format

5. Always use Indian Rupees (₹)

6. Use Indian GST and tax system

7. Make responses modern and professional

8. Use:
   - Headings
   - Subheadings
   - Tables
   - Proper spacing

9. Never combine all answers into one paragraph

10. Make answers visually beautiful and easy to read
"""
                    },

                    {
                        "role": "user",
                        "content": user_message
                    }

                ]

            )

            ai_response = completion.choices[0].message.content

            # Convert markdown to HTML
            response = markdown.markdown(
                ai_response,
                extensions=['tables']
            )

        except Exception as e:

            response = f"<h3>Error:</h3><p>{str(e)}</p>"

    return render_template(
        "index.html",
        response=response
    )

if __name__ == "__main__":
    app.run(debug=True)
