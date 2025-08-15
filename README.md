# Text-to-SQL LLM Application with Google Gemini

This project is a Text-to-SQL application powered by Google Gemini (Generative AI) and Streamlit. Users can input natural language questions, which are converted to SQL queries and executed on a sample student database, with results displayed instantly.

---

## Features

- **Natural Language to SQL:** Converts English questions into SQL queries using Google Gemini.
- **Database Querying:** Executes generated SQL queries on a sample SQLite database (`students.db`).
- **Streamlit Web App:** Simple, interactive web interface for seamless user experience.
- **Prompt Engineering:** Custom prompt ensures accurate SQL generation for the specific database schema.

---

## How It Works

1. **User Input:** Enter a question about the student database (e.g., "How many students are in Data Science class?").
2. **LLM Conversion:** Google Gemini converts the question into a valid SQL query.
3. **Query Execution:** The app runs the SQL query on the `students.db` SQLite database.
4. **Result Display:** Results are shown in the web interface.

---

## Project Structure

- `app.py` — Main Streamlit app, handles UI, LLM calls, and database querying.
- `sqlite.py` — (Optional) Helper functions for SQLite operations.
- `students.db` — Sample SQLite database with student records.
- `requirements.txt` — Python dependencies.

---

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone git@github.com:45Harry/Text_to_SQL_LLM_Application.git
   cd Text_to_SQL_LLM_Application
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Google Gemini API Key:**
   - Create a `.env` file in the project root with your API key:
     ```
     GOOGLE_API_KEY=your_google_api_key
     ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```
   - Access the app at the local URL provided by Streamlit.

---

## Example Usage

- Input: `How many students are in Data Science class?`
- Output: The app generates and executes the SQL query, displaying the result.

---

## License

This project is licensed under the MIT License.
