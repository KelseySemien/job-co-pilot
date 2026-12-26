from resume_tailor import generate_cover_letter, tailor_resume


def _reply(client, text):
    client.chat.completions.create.return_value.choices[0].message.content = text


def test_tailor_resume_returns_model_text_and_sends_both_inputs(fake_client):
    _reply(fake_client, "tailored")

    assert tailor_resume("RESUME-TEXT", "JOB-TEXT") == "tailored"

    kwargs = fake_client.chat.completions.create.call_args.kwargs
    prompt = kwargs["messages"][-1]["content"]
    assert "RESUME-TEXT" in prompt and "JOB-TEXT" in prompt
    assert kwargs["temperature"] == 0.3


def test_tailor_resume_with_missing_input_does_not_call_api(fake_client):
    assert tailor_resume("", "job") == "Please provide both resume and job description."
    assert tailor_resume("resume", "") == "Please provide both resume and job description."
    fake_client.chat.completions.create.assert_not_called()


def test_cover_letter_returns_model_text(fake_client):
    _reply(fake_client, "letter")
    assert generate_cover_letter("resume", "job") == "letter"


def test_api_errors_are_returned_as_strings(fake_client):
    fake_client.chat.completions.create.side_effect = RuntimeError("boom")
    assert tailor_resume("resume", "job") == "Error: boom"
    assert generate_cover_letter("resume", "job") == "Error: boom"
