# Job Co-pilot

A Streamlit app that tailors a resume and drafts a cover letter for a specific job
posting, using the OpenAI API. Paste in a resume and a job description, and it
returns a rewritten resume, a cover letter, and a keyword match score — then saves
both to an `output/` folder.

![Streamlit](https://img.shields.io/badge/Streamlit-app-red) ![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green)

![Job Co-pilot input screen: resume upload and paste box on the left, job description and Generate button on the right](docs/app-input.png)

*The input screen. Resume on the left, job description in the middle, results appear on the right after "Generate".*

<details>
<summary>In-app instructions panel</summary>

![The "How to use this app" panel, including the reminder to review the AI's work before submitting](docs/app-how-to-use.png)

</details>

## What it does

| Feature | How it works |
|---|---|
| **Resume tailoring** | Sends the resume and job description to the model with explicit instructions to reorder and rephrase bullet points, keep length constant, and never alter dates, employers, or titles |
| **Cover letter** | Generates a 3–4 paragraph letter grounded in the resume's stated skills |
| **Match score** | Counts how many of a fixed technical keyword list appear in *both* the job description and the resume, and reports the percentage |
| **Saved output** | Writes each tailored resume and cover letter to `output/` with a timestamp, so versions are not lost between runs |

## Guarding against fabrication

A resume tool that invents experience is worse than useless — it puts the applicant's
credibility at risk. Two constraints address this:

- The system message and the user prompt both instruct the model never to add
  information that is not in the original resume, and to keep every factual detail
  (dates, companies, titles) unchanged.
- Resume generation runs at `temperature=0.3` to keep output close to the source text.
  The cover letter uses `0.7`, where some variation is wanted.

These reduce fabrication; they do not eliminate it. **Every draft still needs reading
before it is sent.** The app says so in its own instructions panel.

## What the match score is and is not

The score is keyword overlap against a hardcoded list of 15 technical terms
(`python`, `pytorch`, `nlp`, `sql`, `docker`, and so on). It is a rough signal of
whether a resume names the technologies a posting asks for.

It is **not** a semantic match. It cannot tell that "built a CNN" is relevant to a
posting asking for "computer vision experience," and it ignores every requirement
outside the keyword list. If no listed keyword appears in the job description, it
returns a default of 50 rather than failing. Treat it as a prompt to check your
wording, not as an assessment of fit.

## Setup

```bash
git clone https://github.com/KelseySemien/job-co-pilot.git
cd job-co-pilot

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key:

```
OPENAI_API_KEY=sk-...
```

Then run:

```bash
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

```
.
├── app.py              # Streamlit UI: inputs, results, sample data
├── resume_tailor.py    # tailor_resume, generate_cover_letter, calculate_match_score
├── requirements.txt
└── .env.example
```

`resume_tailor.py` can be run directly (`python resume_tailor.py`) as a quick check
that the API key is working.

## Model

Currently `gpt-3.5-turbo`. The two generation functions are isolated in
`resume_tailor.py`, so switching models is a one-line change in each.

## Known limitations

- The keyword list is hardcoded and skewed toward ML/AI roles. It would need editing
  for other fields.
- Output is plain text, so resume formatting is lost; the result is meant to be
  pasted into an existing document.
- Tests cover `calculate_match_score` and mock the OpenAI client for the generation functions (`pytest tests`); nothing exercises the real API or the Streamlit UI. One known match-score bug (keywords match inside longer words, e.g. "git" in "digital") is recorded as two expected-failure tests.
- Errors from the API are returned as strings prefixed with `Error:` and shown in the
  UI rather than raised.

## License

MIT — see [LICENSE](LICENSE).
