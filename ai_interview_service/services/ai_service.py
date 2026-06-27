from ollama import AsyncClient

client = AsyncClient()


async def generate_questions_intro(
    job_title,
    job_description,
    resume_text
):
    prompt = f"""
    You are a technical interviewer.

    Job Title:
    {job_title}

    Job Description:
    {job_description}

    Resume:
    {resume_text}

    Generate exactly 3 interview questions.
    Return one question per line.
    """

    response = await client.generate(
        model="llama3",
        prompt=prompt
    )

    questions = [
        q.strip("- ").strip()
        for q in response["response"].split("\n")
        if q.strip()
    ]

    if len(questions) < 3:
        questions = [
            "What is FastAPI?",
            "What is REST API?",
            "What is SQL?"
        ]

    return {
        "questions": questions[:3],
        "introText": f"Hi Candidate, welcome to your mock interview for {job_title}.",
        "candidate_name": "Candidate"
    }


async def generate_report(answers=[]):
    prompt = f"""
    Evaluate these interview answers:

    {answers}

    Return:
    - score out of 100
    - strengths
    - improvement areas
    """

    response = await client.generate(
        model="llama3",
        prompt=prompt
    )

    return {
        "report": response["response"]
    }