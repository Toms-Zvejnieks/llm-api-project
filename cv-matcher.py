import json
import markdown
from google.generativeai import GenerativeModel, configure

# Configure Gemini Flash 2.5
configure(api_key="YOUR_API_KEY") #nepieciešams ievadīt API key
model = GenerativeModel("gemini-1.5-flash-latest")

def compare_cv_to_jd(cv_text, jd_text):
    prompt = f"""
You are an AI assistant evaluating how well a CV matches a job description.
Use the following criteria:
- Skills match
- Experience relevance
- Education alignment
- Overall suitability

Return a JSON object with:
- skill_match_score (0–100)
- experience_match_score (0–100)
- education_match_score (0–100)
- overall_score (0–100)
- summary (brief text)
- recommendations (list of suggestions)

CV:
{cv_text}

Job Description:
{jd_text}
"""
    response = model.generate_content(prompt, generation_config={"temperature": 0.3})
    return response.text

def save_json_output(output_text, filename="results.json"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(output_text)

def generate_markdown_summary(json_path, md_path="summary.md"):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    md_content = f"""
# CV Evaluation Summary

**Overall Score:** {data['overall_score']} / 100

## Breakdown
- **Skills Match:** {data['skill_match_score']} / 100
- **Experience Match:** {data['experience_match_score']} / 100
- **Education Match:** {data['education_match_score']} / 100

## Summary
{data['summary']}

## Recommendations
"""
    for rec in data["recommendations"]:
        md_content += f"- {rec}\n"

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)

if __name__ == "__main__":
    print("Paste your CV below:")
    cv_input = input()

    print("\nPaste the Job Description below:")
    jd_input = input()

    print("\nProcessing...")
    result_text = compare_cv_to_jd(cv_input, jd_input)
    save_json_output(result_text)
    generate_markdown_summary("results.json")
    print("Done! Results saved to 'results.json' and 'summary.md'.")