import requests

from backend.web_search import search_web

# ==========================
# ASK LOCAL AI
# ==========================

def ask_local_ai(prompt):

    try:

        # ==========================
        # SEARCH WEB
        # ==========================

        web_results = search_web(prompt)

        # ==========================
        # STRICT PROMPT
        # ==========================

        final_prompt = f"""

You are VYRO AI Assistant.

IMPORTANT RULES:

1. Use ONLY the WEB RESULTS below.
2. DO NOT use your old training knowledge.
3. DO NOT mention knowledge cutoff dates.
4. DO NOT say "as of my last update".
5. Answer ONLY from latest web information.
6. Give short and accurate answers.

WEB RESULTS:
{web_results}

USER QUESTION:
{prompt}

FINAL ANSWER:
"""

        # ==========================
        # OLLAMA REQUEST
        # ==========================

        response = requests.post(

            "http://localhost:11434/api/generate",

            json={

                "model": "phi3",

                "prompt": final_prompt,

                "stream": False,

                "options": {

                    "temperature": 0.3,

                    "num_predict": 80,

                    "num_ctx": 2048
                }
            }
        )

        data = response.json()

        return data["response"]

    except Exception as e:

        return f"Local AI Error: {e}"