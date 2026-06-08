from duckduckgo_search import DDGS

# ==========================
# WEB SEARCH
# ==========================

def search_web(query):

    try:

        results_text = ""

        with DDGS() as ddgs:

            results = ddgs.text(
                query,
                max_results=5
            )

            for result in results:

                title = result.get(
                    "title",
                    ""
                )

                body = result.get(
                    "body",
                    ""
                )

                results_text += (
                    f"Title: {title}\n"
                    f"Info: {body}\n\n"
                )

        return results_text

    except Exception as e:

        return f"Web search error: {e}"