"""Validate the educational audit portfolio using only Python's standard library."""
import json
from pathlib import Path
import re
import zipfile
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
readme = (root / "README.md").read_text(encoding="utf-8")
for section in ("Executive Summary", "System Overview", "Threat Matrix", "Security Controls", "Audit Conclusion", "AI Use Disclosure"):
    assert "## " + section in readme, f"Missing README section: {section}"
disclosure = 'AI-assisted tools were used to support the development of this project. All outputs were reviewed, validated, and edited by the student prior to submission. The student accepts responsibility for the accuracy and completeness of the final deliverables.'
assert disclosure in readme, "Missing exact AI disclosure"
bom = json.loads((root / "ai_bom.json").read_text(encoding="utf-8"))
for field in ("system_name", "model_information", "data_sources", "security_controls", "risk_rating"):
    assert bom.get(field), f"Missing AI-BOM field: {field}"
assert bom["system_name"] == "AI Customer Support Assistant"
assert {x["name"] for x in bom["data_sources"]} == {"Company FAQ Database", "Product Catalog", "Customer Questions"}
assert bom["risk_rating"]["overall"] == "Moderate"
assert {x["name"]: x["risk"] for x in bom["threats"]} == {"Prompt Injection": "High", "Data Disclosure": "Medium", "Data Poisoning": "Medium"}
assert all(x["status"] == "Proposed; not deployed or tested" for x in bom["security_controls"])
assert (root / ".github/workflows/lint.yml").is_file()
for path in root.rglob("*"):
    if ".git" in path.parts or not path.is_file():
        continue
    if path.suffix in (".md", ".json", ".yml", ".yaml", ".py", ".txt"):
        text = path.read_text(encoding="utf-8")
        assert text.endswith("\n"), f"Missing final newline: {path}"
        assert all(line == line.rstrip() for line in text.splitlines()), f"Trailing whitespace: {path}"
pptx = root / "Kenneth_Kouokam_AI_Security_Briefing.pptx"
with zipfile.ZipFile(pptx) as package:
    assert package.testzip() is None, "Corrupt PowerPoint ZIP"
    slides = [n for n in package.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]
    assert len(slides) == 5, f"Expected 5 slides, found {len(slides)}"
    for name in slides:
        ET.fromstring(package.read(name))
print("PASS: README, exact disclosure, JSON, scenario ratings, text hygiene and five-slide PPTX")
