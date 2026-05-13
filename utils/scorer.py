def generate_scores(similarity):

    skills = round(similarity * 30, 2)
    experience = round(similarity * 25, 2)
    education = round(similarity * 15, 2)
    projects = round(similarity * 20, 2)
    communication = round(similarity * 10, 2)

    total = (
        skills +
        experience +
        education +
        projects +
        communication
    )

    recommendation = (
        "Hire"
        if total >= 70
        else "No Hire"
    )

    justification = f"""
Skills: Candidate demonstrates relevant technical skills.
Experience: Profile shows alignment with AI/ML requirements.
Education: Educational background meets expectations.
Projects: Resume includes technical project experience.
Communication: Resume is structured and readable.
"""

    return {
        "Skills Match": skills,
        "Experience": experience,
        "Education": education,
        "Projects": projects,
        "Communication": communication,
        "Total Score": round(total, 2),
        "Recommendation": recommendation,
        "Justification": justification
    }