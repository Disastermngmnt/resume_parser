import pdf_text
import ensemble_scorer


def main():
    # User Inputs
    # resume_path = input("Enter the path to your Resume(s) [File or Folder]: ")
    resume_path = r"C:\Users\prasi\Downloads\Resume_Folder"
    jd_text = """What You’ll Do
Tackle founder-level problems. Dive into ambiguous questions (e.g., “How do we cut customer onboarding time by 40%?”) and deliver a data-backed solution—process, product spec, or growth playbook.

Shadow → Own. Start by shadowing founders and execs across GTM, product, and ops; quickly take the steering wheel for projects worth $1M+ in ARR or cost savings.

Be the connective tissue. Translate hard manufacturing realities from shop-floor SMEs into crisp product requirements; then turn those into value propositions sales can run with.

Scale what works. Systematize every win—dashboards, SOPs, automations—so the next team member can sprint from day 1.

Rinse, learn, repeat. Each quarter you’ll rotate (sales → CS → product → biz ops), compounding domain depth while keeping a 10,000-foot strategic view.

You Might Thrive Here If You…

Love messy problems. You run towards the smoke, disassemble chaos into first-principles, then rebuild in clean layers of logic & data.

Play in spreadsheets & slides with equal joy. Google Sheets in the morning; crisp narrative memo by lunch; client demo at 4 PM.

Have a bias for action. You’d rather ship v0.1 today and iterate than debate v2.0 for weeks.

Communicate like an engineer and a poet. Precision when the stakes are technical; story when hearts & budgets are on the line.

Are hungry—really hungry. Titles don’t impress you; impact does. You measure weeks in learnings shipped.

Bring 1-5 years of high-intensity experience. Early-stage startup, tier-one consulting, I-banking, ops in manufacturing—anything that shows you can out-execute peers.

About Leucine

Leucine is a fast-growing, Series A-funded Enterprise SaaS platform focused on transforming pharmaceutical manufacturing. With over $10 million raised from top-tier global investors, our mission is to make drug manufacturing across the globe more compliant, efficient, and technology-driven."""

    # 1. Load Resumes
    all_resumes = pdf_text.load_resumes(resume_path)

    if not all_resumes:
        print("No resumes to process. Exiting.")
        return

    print(f"\n🚀 Found {len(all_resumes)} resumes. Starting analysis...\n")

    # 2. Process in a Loop
    final_reports = []
    for filename, text in all_resumes.items():
        print(f"🔍 Analyzing: {filename}...")
        report = ensemble_scorer.calculate_final_score(text, jd_text)
        report['filename'] = filename
        final_reports.append(report)

    # 3. Final Summary Output
    print("\n" + "=" * 50)
    print("🏆 BATCH ANALYSIS SUMMARY 🏆")
    print("=" * 50)

    # Sort by score (highest first)
    final_reports.sort(key=lambda x: x['final_score'], reverse=True)

    for r in final_reports:
        print(f"\n📄 FILE: {r['filename']}")
        print(f"⭐ FINAL SCORE: {r['final_score']}% (AI: {r['ai_score']} | NLTK: {r['nltk_score']})")
        print(f"✅ STRENGTHS: {', '.join(r['strengths'])}")
        print(f"⚠️ WEAKNESSES: {', '.join(r['weaknesses'])}")
        print(f"📝 REASONING: {r['reasoning']}")
        print("-" * 30)


if __name__ == "__main__":
    main()