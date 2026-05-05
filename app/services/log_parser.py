import re
from typing import List, Dict


DEFAULT_PATTERNS = [
    ("negative_volume", re.compile(r"negative volume|negative jacobian", re.I)),
    ("nonconvergence", re.compile(r"diverg|not converg|no convergence", re.I)),
    ("contact_issue", re.compile(r"contact.*(fail|penetrat|overclosure)", re.I)),
    ("timestep_too_small", re.compile(r"time step.*too small|cutback", re.I)),
    ("mesh_quality", re.compile(r"poor element quality|high aspect ratio", re.I)),
]


def parse_ansys_log(log_text: str, patterns=DEFAULT_PATTERNS) -> List[Dict[str, str]]:
    events = []
    for line in log_text.splitlines():
        for tag, regex in patterns:
            if regex.search(line):
                events.append({"tag": tag, "line": line.strip()})
    return events
