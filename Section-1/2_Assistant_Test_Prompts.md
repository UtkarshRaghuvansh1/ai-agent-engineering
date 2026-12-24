# AI Assistant Test Prompts

Start with **personality 6 (Helpful Assistant)** and run the happy-path tests first. Run the error cases last because some can stop the program.

## 1. Normal chat and conversation memory

| Type this | What to check |
| --- | --- |
| `Hello!` | You get a normal greeting. The assistant should skip the query embedding. |
| `Explain why the Moon has phases.` | A normal answer without unrelated document context. This tests what happens when no document clears the RAG cutoff. |
| `Remember that my demo codename is Blue Lantern.` | The assistant acknowledges the codename. |
| `What is 18 plus 24?` | It answers `42`. This adds an intervening turn. |
| `What demo codename did I give you earlier?` | It answers `Blue Lantern` without you repeating it. |
| Restart the app, then ask `What demo codename did I give you earlier?` | It shouldn't know. History is stored only for the running session. |

## 2. Personalities

Restart and select a different role each run. Check the **style and behavior**, not the exact wording.

| Menu choice | Prompt | Expected behavior |
| --- | --- | --- |
| **1. Teacher** | `Explain fractions to a 10-year-old.` | Simple language and a concrete example. |
| **2. Python Expert** | `Show me how to count words in a sentence.` | Python code with an explanation. |
| **3. Travel Guide** | `Plan one day in Kyoto for a first visit.` | A practical itinerary. |
| **4. Motivational Coach** | `I keep putting off studying. Help me get started.` | Encouragement and a small, actionable next step. |
| **5. Interviewer** | `Interview me for a junior developer role.` | One question at a time. Reply to the first question and check that it gives feedback before moving on. |
| **6. Helpful Assistant** | `Draft a short thank-you note.` | A direct, general-purpose answer. |

## 3. Document Q&A, summarization, and RAG

| Type this | What to check |
| --- | --- |
| `Ask project.txt Who is the CTO of Nexora Technologies?` | **Priya Sharma**, as stated in [project.txt](./data/project.txt). |
| `Ask project.txt What is the serial number of the office microwave?` | It should say it couldn't find the information rather than inventing an answer. |
| `Summarize project.txt` | A summary grounded in the actual file, not a generic description based on the filename. |
| `What data types does Python support?` | A RAG candidate for [python.txt](./knowledge/python.txt). Look for `int`, `float`, `str`, and `bool`. |
| `How does MySQL organize its data?` | A RAG candidate for [mySql.txt](./knowledge/mySql.txt). Look for tables, rows, and columns. |

**To prove RAG actually ran**, set a breakpoint at `if best_document is not None` in [assistant.py](./assistant.py). Check `best_document` and `best_score`. A correct answer alone isn't proof: the model might already know the answer or use earlier chat context. Run retrieval tests in a fresh session for a cleaner check.

## 4. Tools and edge cases

| Type this | Expected result or current issue |
| --- | --- |
| `What time is it?` | The local time tool prints the current date and time. |
| `Roll a dice` | An integer from **1 to 6**. Repeat a few times; duplicate rolls are fine. |
| `Generate a password` | A **12-character** password. Use it as a test output only. |
| `Roll a die` | This should ideally roll too, but the current keyword check looks for `dice`. |
| `Ask project.txt What is the timeline?` | This should query the file, but the current `time` substring check catches `timeline` first and prints the clock. |
| `Ask missing-demo.txt Who is the CTO?` | Ideally, a clear file-not-found message and no model call. Check that the assistant doesn't treat the file error as document content. |
| `Ask project.txt` | Ideally, a usage message. The current code can raise `IndexError` because the question is missing. |
| `Summarize` | Ideally, a usage message and a return to the input prompt. Check that it stops before trying to read a path. |
| `quit` or `bye` | Prints goodbye and exits cleanly. |
