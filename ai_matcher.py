from google import genai  # Use the new import path for 2026
import json

# Initialize the client with your API key
client = genai.Client(api_key="AIzaSyB02vHWUJ4sX0o7AbHMc9kbMBUJ4E_eMoc")


def get_ai_analysis(resume_text, jd_text):
    # Updated prompt to enforce a flat list of strings for JSON compatibility
    # prompt = f"""
    # You are a Senior Technical Recruiter. Compare the Resume against the Job Description.
    #
    # JD: {jd_text}
    # Resume: {resume_text}
    #
    # Return ONLY a valid JSON object. Do not include any conversational text.
    # Structure:
    # {{
    #   "strengths": ["Strength 1 + Evidence", "Strength 2 + Evidence", "Strength 3 + Evidence"],
    #   "weaknesses": ["Gap 1 + Evidence", "Gap 2 + Evidence", "Gap 3 + Evidence"],
    #   "ai_score": 75,
    #   "reasoning": "3-sentence summary."
    # }}
    # """
    prompt = f"""
    You are a Senior Technical Recruiter. Evaluate this candidate using a strict Weighted Rubric.

    ### SCORING RUBRIC ###
    1. Technical Proficiency (40 pts): 
       - Full points for advanced SQL/Python + GenAI (LLMs/RAG).
    2. Execution & Impact (30 pts): 
       - Full points for measurable metrics (e.g., "83% reduction") and product delivery.
    3. Strategic & Startup Fit (30 pts): 
       - Full points for shop-floor to product translation or high-intensity startup experience.

    ### INSTRUCTIONS ###
    Step 1: Analyze Category 1 and assign a score out of 40.
    Step 2: Analyze Category 2 and assign a score out of 30.
    Step 3: Analyze Category 3 and assign a score out of 30.
    Step 4: Sum these for the final 'ai_score'.

    JD: {jd_text}
    Resume: {resume_text}

    Return ONLY JSON:
    {{
      "category_scores": {{ "technical": 0, "impact": 0, "fit": 0 }},
      "strengths": ["..."],
      "weaknesses": ["..."],
      "ai_score": 0,
      "reasoning": "..."
    }}
    """
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite',
            contents=prompt
        )

        # 1. Improved extraction logic to find the JSON content even if there is markdown
        text = response.text
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]

        raw_text = text.strip()

        # 2. Parse the JSON
        return json.loads(raw_text)

    except Exception as e:
        print(f"AI Analysis Error: {e}")
        # Return fallback data if parsing fails
        return {
            "strengths": ["Error parsing AI response"],
            "weaknesses": ["Error parsing AI response"],
            "ai_score": 0,
            "reasoning": f"Parsing error: {str(e)}"
        }
