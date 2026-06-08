import webbrowser

# ==========================
# JOB SEARCH FUNCTION
# ==========================

def search_jobs(role):

    role = role.replace(" ", "+")

    # LINKEDIN
    linkedin_url = (
        f"https://www.linkedin.com/jobs/search/?keywords={role}"
    )

    # INDEED
    indeed_url = (
        f"https://in.indeed.com/jobs?q={role}"
    )

    # NAUKRI
    naukri_url = (
        f"https://www.naukri.com/{role}-jobs"
    )

    # WELLFOUND
    wellfound_url = (
        f"https://wellfound.com/jobs"
    )

    # OPEN TABS
    webbrowser.open(linkedin_url)

    webbrowser.open(indeed_url)

    webbrowser.open(naukri_url)

    webbrowser.open(wellfound_url)

    return f"Searching jobs for {role}"