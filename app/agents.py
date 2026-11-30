"""Small, transparent agent team. Agents are deterministic and auditable by default."""
import re
from typing import Any
from .schemes import SCHEMES

FIELDS = {
    "age": "Age",
    "annual_income": "Annual family income",
    "gender": "Applicant gender",
    "farmer": "Farmer status",
    "bpl": "BPL status",
    "rural": "Rural residence",
    "bank_account": "Bank account",
    "girl_child_under_10": "Girl child under 10",
    "pregnant_or_nursing": "Pregnant or nursing",
    "pucca_house": "Pucca house",
    "lpg_connection": "Existing LPG connection",
}

class IntakeAgent:
    name = "Profile Intelligence Agent"
    def run(self, text: str, supplied: dict | None = None) -> dict:
        p = dict(supplied or {})
        t = text.lower()
        age = re.search(r'\b(\d{1,3})\s*(?:years?|yrs?|साल|वर्ष)\b', t)
        if age and "age" not in p: p["age"] = int(age.group(1))
        income = re.search(r'(?:₹|rs\.?\s*)?([\d,]+)\s*(lakh|lac|लाख)', t)
        if income and "annual_income" not in p:
            p["annual_income"] = int(float(income.group(1).replace(",", "")) * 100000)
        if "annual_income" not in p:
            monthly = re.search(r'(?:₹|rs\.?\s*)?([\d,]{4,})\s*(?:per month|monthly|\/month)', t)
            if monthly: p["annual_income"] = int(monthly.group(1).replace(",", "")) * 12
        if "gender" not in p:
            if re.search(r'\b(woman|female|widow|महिला|औरत)\b', t): p["gender"] = "woman"
            elif re.search(r'\b(man|male|पुरुष)\b', t): p["gender"] = "man"
        bool_patterns = {
            "farmer": (r'\b(farmer|farming|किसान|खेती)\b', r'\b(not a farmer|no farmland)\b'),
            "bpl": (r'\b(bpl|below poverty|poor|गरीब|अंत्योदय)\b', r'\b(not bpl|apl|not poor)\b'),
            "rural": (r'\b(village|rural|गाँव|गांव|ग्राम)\b', r'\b(city|urban|शहर)\b'),
            "bank_account": (r'\b(bank account|bank passbook|बैंक खाता)\b', r'\b(no bank account|without a bank account|बैंक खाता नहीं)\b'),
            "girl_child_under_10": (r'\b(daughter under 10|girl child|बेटी)\b', r'\b(no daughter|बेटी नहीं)\b'),
            "pregnant_or_nursing": (r'\b(pregnant|pregnancy|nursing|गर्भवती|दूध पिलाती)\b', r'\b(not pregnant|गर्भवती नहीं)\b'),
            "pucca_house": (r'\b(pucca house|permanent house|पक्का घर)\b', r'\b(kutcha|kachha|no pucca house|कच्चा घर)\b'),
            "lpg_connection": (r'\b(lpg connection|gas connection|गैस कनेक्शन)\b', r'\b(no lpg|no gas connection|चूल्हा)\b')
        }
        for field, (yes, no) in bool_patterns.items():
            if field not in p:
                if re.search(no, t): p[field] = False
                elif re.search(yes, t):
                    # "pucca_house" positive means has a pucca house; other fields positive mean yes.
                    p[field] = True
        return p

class ClarificationAgent:
    name = "Clarification Agent"
    def run(self, profile: dict, matches: list) -> list:
        needed = set()
        for item in matches:
            if item["status"] != "not_matched":
                for c in item["criteria"]:
                    if c["state"] == "unknown": needed.add(c["field"])
        return [{"field": f, "label": FIELDS.get(f, f)} for f in sorted(needed) if f not in profile]

class EligibilityReasoningAgent:
    name = "Eligibility Reasoning Agent"
    def _check(self, p: dict, c: dict) -> str:
        if c["field"] not in p or p[c["field"]] is None: return "unknown"
        v = p[c["field"]]
        if c["op"] == "eq": return "met" if v == c["value"] else "not_met"
        if c["op"] == "min": return "met" if isinstance(v, (int, float)) and v >= c["value"] else "not_met"
        if c["op"] == "range": return "met" if isinstance(v, (int, float)) and c["min"] <= v <= c["max"] else "not_met"
        return "unknown"
    def run(self, profile: dict) -> list:
        results = []
        for scheme in SCHEMES:
            criteria = [{"field": c["field"], "label": c["label"], "state": self._check(profile, c)} for c in scheme["criteria"]]
            states = [c["state"] for c in criteria]
            status = "not_matched" if "not_met" in states else ("potential_match" if "unknown" in states else "criteria_matched")
            results.append({
                "id": scheme["id"], "name": scheme["name"], "benefit": scheme["benefit"],
                "description": scheme["description"], "url": scheme["url"], "documents": scheme["documents"],
                "criteria": criteria, "status": status, "note": scheme["note"]
            })
        return results

class DocumentAgent:
    name = "Document Readiness Agent"
    def run(self, matches: list) -> list:
        docs = []
        for m in matches:
            if m["status"] in ("criteria_matched", "potential_match"):
                for d in m["documents"]:
                    if d not in docs: docs.append(d)
        return docs

class PlannerAgent:
    name = "Action Planning Agent"
    def run(self, matches: list, questions: list, docs: list) -> list:
        plan = []
        eligible = [m for m in matches if m["status"] == "criteria_matched"]
        potential = [m for m in matches if m["status"] == "potential_match"]
        if questions:
            plan.append({"title": "Answer the missing questions", "detail": "Complete the short profile questions before treating any match as confirmed."})
        for m in eligible:
            plan.append({"title": f"Verify {m['name']}", "detail": f"Review official eligibility and application instructions: {m['url']}"})
        for m in potential:
            plan.append({"title": f"Check additional conditions for {m['name']}", "detail": f"Some details are missing. Verify the official rules: {m['url']}"})
        if docs:
            plan.append({"title": "Prepare documents", "detail": "Use the document checklist as a preparation aid; the authority may request other documents."})
        plan.append({"title": "Get local assistance if needed", "detail": "Visit an authorized Common Service Centre (CSC), bank, Gram Panchayat or relevant department."})
        return plan

class VerificationAgent:
    name = "Safety & Verification Agent"
    def run(self, matches: list) -> list:
        return [
            "A profile match is not an official eligibility decision.",
            "Check current rules and beneficiary status on the linked official portal or with the responsible department.",
            "Never share OTPs, passwords, full bank credentials or unnecessary identity-document details with this demo."
        ]

class Orchestrator:
    def __init__(self):
        self.intake = IntakeAgent()
        self.reasoner = EligibilityReasoningAgent()
        self.clarifier = ClarificationAgent()
        self.documents = DocumentAgent()
        self.planner = PlannerAgent()
        self.verifier = VerificationAgent()

    def run(self, text: str, supplied: dict | None = None) -> dict:
        profile = self.intake.run(text, supplied)
        matches = self.reasoner.run(profile)
        questions = self.clarifier.run(profile, matches)
        docs = self.documents.run(matches)
        plan = self.planner.run(matches, questions, docs)
        trace = [
            {"agent": self.intake.name, "result": f"Extracted {len(profile)} profile fields"},
            {"agent": self.reasoner.name, "result": f"Evaluated {len(matches)} scheme rule sets"},
            {"agent": self.clarifier.name, "result": f"Found {len(questions)} missing profile fields"},
            {"agent": self.documents.name, "result": f"Prepared {len(docs)} document checklist items"},
            {"agent": self.planner.name, "result": f"Created {len(plan)} next steps"},
            {"agent": self.verifier.name, "result": "Attached verification and safety guidance"}
        ]
        return {
            "profile": profile, "matches": matches, "questions": questions,
            "documents": docs, "plan": plan, "safety": self.verifier.run(matches),
            "trace": trace, "summary": {
                "criteria_matched": sum(m["status"] == "criteria_matched" for m in matches),
                "potential_matches": sum(m["status"] == "potential_match" for m in matches),
                "not_matched": sum(m["status"] == "not_matched" for m in matches)
            }
        }
