"""Enforce line coverage independently for the quiz controller and service."""
import os
from pathlib import Path
import xml.etree.ElementTree as ET

minimum = int(os.environ.get("FACTORY_COVERAGE_MIN", "60"))
report = ET.parse("examples/laravel-vue/coverage/clover.xml")
targets = {"QuizController.php", "Quiz.php"}
passed = set()
for file in report.findall(".//file"):
    name = Path(file.attrib["name"]).name
    if name not in targets:
        continue
    metrics = file.find("metrics")
    statements = int(metrics.attrib["statements"])
    covered = int(metrics.attrib["coveredstatements"])
    if statements:
        print(f"{name}: {covered}/{statements} lines, minimum {minimum}%")
        if covered * 100 >= minimum * statements:
            passed.add(name)
raise SystemExit(int(passed != targets))
