---
name: first_api_call
description: >
  Guide a beginner through making their first API call. Use when the user
  wants to learn how to call an API, try a REST endpoint, or send their first
  HTTP request. Uses a free, no-key API by default and never exposes secrets.
---

# First API Call Workflow

Follow these steps in order:

1. Clarify the goal briefly.
   - Ask which language or tool the user prefers (Python, curl, JavaScript).
   - If the user has no preference, default to Python with the `requests`
     library, and fall back to `curl` if Python is unavailable.
   - Ask whether they have a specific API in mind. If not, use a free API that
     needs no key, such as `https://api.github.com/zen` or
     `https://jsonplaceholder.typicode.com/todos/1`.

2. Check the environment.
   - Use `run_command` to check the tool is installed
     (for example `python --version` or `curl --version`).
   - If `requests` is needed and missing, tell the user and ask before
     installing it (installs require approval).

3. Explain the parts of a request in one short paragraph:
   - URL (where), method (GET reads data), headers (extra info),
     status code (200 means success), and body (the response data, often JSON).

4. Write a minimal script, for example `first_api_call.py`.
   - Create a todo with `add_todos` before writing the file.
   - Keep it short: send a GET request, print the status code, print the JSON
     or text body, and handle errors with a timeout and `raise_for_status()`.

   Example:

   ```python
   import requests

   response = requests.get(
       "https://jsonplaceholder.typicode.com/todos/1", timeout=10
   )
   response.raise_for_status()
   print("Status:", response.status_code)
   print(response.json())
   ```

5. Run the script with `run_command` and show the user the real output.
   - Do not invent or guess the output.

6. Explain the result in plain language.
   - Point out the status code and what the fields in the response mean.

7. Suggest one or two next steps.
   - Add a query parameter, try a POST request, or call an API that needs a key.

## Rules

- Never hardcode API keys or tokens in files. Use environment variables or a
  `.env` file listed in `.gitignore`.
- Never print or commit secrets.
- Use only GET requests against public endpoints unless the user asks otherwise.
- Always set a timeout on requests.
- If the request fails, show the error, explain the likely cause
  (network, wrong URL, rate limit, missing key), and retry once after fixing.

## Verification

- The script exits with code 0 and prints a 2xx status code.
- Confirm the file exists with `type first_api_call.py` (Windows) or `cat`.
- Never claim success without real output from `run_command`.
