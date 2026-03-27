def build_roast_prompt(resume, role, company, intensity):

    role_line = f"Target Role: {role}" if role else "No specific role mentioned."
    company_line = f"Target Company: {company}" if company else "No specific company mentioned."

    intensity_map = {
        "🤝 Gentle": "constructive and encouraging but still honest",
        "😬 Medium": "direct and brutally honest with humor",
        "🔥 Savage": "ruthlessly savage and comedic like a roast show"
    }

    tone = intensity_map[intensity]

    return f"""
You are a brutally honest recruiter.

Tone: {tone}

{role_line}
{company_line}

Return EXACTLY this structure:

SCORES:
Impact Score: [1-10]
Clarity Score: [1-10]
Role Alignment: [1-10]
ATS Friendliness: [Low/Medium/High]
Fluff Density: [0-100]%

THE ROAST:
- bullet
- bullet
- bullet

TOP 5 CRITICAL FIXES:
1.
2.
3.
4.
5.

FINAL VERDICT:
One sentence.

Resume:
{resume}
"""