"""NIST CSF 2.0 question bank.

Each question maps to a CSF 2.0 Function (GV/ID/PR/DE/RS/RC) and Category
(e.g. GV.OC, ID.AM, PR.AA). Questions are scored on a 4-point implementation
tier scale aligned with the CSF 2.0 implementation tier guidance:

    0 - Not Implemented (Tier 0 / Partial)
    1 - Risk Informed       (Tier 2)
    2 - Repeatable          (Tier 3)
    3 - Adaptive            (Tier 4)

Each item also carries a `weight` reflecting relative impact on overall posture.
"""
from __future__ import annotations

# CSF 2.0 Functions (with Govern added in 2.0)
FUNCTIONS = {
    "GV": "Govern",
    "ID": "Identify",
    "PR": "Protect",
    "DE": "Detect",
    "RS": "Respond",
    "RC": "Recover",
}

# Question schema:
# {
#   "id":       unique short ID
#   "function": function code (GV/ID/PR/DE/RS/RC)
#   "category": CSF category code (e.g. "GV.OC", "ID.AM")
#   "text":     question text
#   "help":     short explanation of why this matters
#   "weight":   1-3 relative weight for scoring
#   "recommendation": text shown if score is low
# }

QUESTIONS = [
    # --- GOVERN (GV) ---
    {
        "id": "GV-OC-1",
        "function": "GV",
        "category": "GV.OC",
        "text": "Does your organization have a documented cybersecurity policy approved by leadership?",
        "help": "A formal policy sets expectations and is the foundation for everything else.",
        "weight": 3,
        "recommendation": "Draft and have leadership approve a cybersecurity policy. Use the SANS or CIS templates as a starting point.",
    },
    {
        "id": "GV-RM-1",
        "function": "GV",
        "category": "GV.RM",
        "text": "Is cybersecurity risk identified, documented, and reviewed at least annually?",
        "help": "You can't manage risks you don't track. A risk register is the standard artifact.",
        "weight": 3,
        "recommendation": "Build a simple risk register (asset, threat, likelihood, impact, treatment) and review quarterly.",
    },
    {
        "id": "GV-RR-1",
        "function": "GV",
        "category": "GV.RR",
        "text": "Are cybersecurity roles and responsibilities clearly assigned (incl. data owners and incident lead)?",
        "help": "Ambiguity during an incident wastes critical hours.",
        "weight": 2,
        "recommendation": "Create a RACI matrix for security responsibilities. Name a primary and backup incident lead.",
    },
    {
        "id": "GV-SC-1",
        "function": "GV",
        "category": "GV.SC",
        "text": "Are third-party / vendor cybersecurity risks assessed before granting access to data or systems?",
        "help": "Most major breaches in the last decade involved a third-party.",
        "weight": 2,
        "recommendation": "Add a security questionnaire to your vendor onboarding process and require evidence of basic controls.",
    },

    # --- IDENTIFY (ID) ---
    {
        "id": "ID-AM-1",
        "function": "ID",
        "category": "ID.AM",
        "text": "Do you maintain a current inventory of hardware assets (servers, workstations, network devices)?",
        "help": "You can't protect what you don't know exists. CIS Control #1.",
        "weight": 3,
        "recommendation": "Use a tool like Lansweeper, Snipe-IT, or even a maintained spreadsheet. Reconcile monthly.",
    },
    {
        "id": "ID-AM-2",
        "function": "ID",
        "category": "ID.AM",
        "text": "Do you maintain a current inventory of software / SaaS applications in use?",
        "help": "Shadow IT and unpatched software are top breach vectors.",
        "weight": 2,
        "recommendation": "Inventory all SaaS apps and licensed software. Tools like Microsoft Defender for Cloud Apps can discover shadow IT.",
    },
    {
        "id": "ID-RA-1",
        "function": "ID",
        "category": "ID.RA",
        "text": "Are vulnerability scans performed at least monthly on internet-facing systems?",
        "help": "Attackers run scans constantly. You should know what they'd find first.",
        "weight": 3,
        "recommendation": "Implement monthly vulnerability scanning (Nessus, OpenVAS, Qualys). Patch criticals within 14 days.",
    },

    # --- PROTECT (PR) ---
    {
        "id": "PR-AA-1",
        "function": "PR",
        "category": "PR.AA",
        "text": "Is multi-factor authentication (MFA) required for all remote access and privileged accounts?",
        "help": "MFA blocks the vast majority of credential-based attacks.",
        "weight": 3,
        "recommendation": "Roll out MFA for VPN, email, and admin accounts immediately. Phishing-resistant (FIDO2) for admins.",
    },
    {
        "id": "PR-AA-2",
        "function": "PR",
        "category": "PR.AA",
        "text": "Are user accounts reviewed and de-provisioned within 24 hours of role changes or terminations?",
        "help": "Stale accounts are one of the easiest persistence mechanisms for attackers.",
        "weight": 2,
        "recommendation": "Tie offboarding to HR systems via SCIM/automation. Review privileged accounts quarterly.",
    },
    {
        "id": "PR-DS-1",
        "function": "PR",
        "category": "PR.DS",
        "text": "Is sensitive data encrypted both at rest and in transit?",
        "help": "Encryption limits the blast radius of a breach and is often legally required.",
        "weight": 3,
        "recommendation": "Enable full disk encryption (BitLocker/FileVault) on all endpoints and TLS 1.2+ for all services.",
    },
    {
        "id": "PR-IP-1",
        "function": "PR",
        "category": "PR.IP",
        "text": "Are security patches applied to critical systems within 30 days of release?",
        "help": "Most ransomware exploits known, patched vulnerabilities.",
        "weight": 3,
        "recommendation": "Establish a documented patch cadence. Auto-patch endpoints, schedule monthly maintenance windows for servers.",
    },
    {
        "id": "PR-AT-1",
        "function": "PR",
        "category": "PR.AT",
        "text": "Do all employees complete cybersecurity awareness training at least annually?",
        "help": "Phishing remains the #1 initial access vector. Training measurably reduces click rates.",
        "weight": 2,
        "recommendation": "Implement annual training plus ongoing simulated phishing (KnowBe4, Hoxhunt, or similar).",
    },

    # --- DETECT (DE) ---
    {
        "id": "DE-CM-1",
        "function": "DE",
        "category": "DE.CM",
        "text": "Are logs from critical systems centrally collected and retained for at least 90 days?",
        "help": "Without logs, you can't detect attacks or investigate breaches.",
        "weight": 3,
        "recommendation": "Deploy a SIEM (Wazuh, Splunk, Sentinel) and forward auth, DNS, EDR, and firewall logs.",
    },
    {
        "id": "DE-CM-2",
        "function": "DE",
        "category": "DE.CM",
        "text": "Is endpoint detection and response (EDR) deployed on all endpoints?",
        "help": "Traditional AV is not sufficient against modern threats.",
        "weight": 3,
        "recommendation": "Deploy EDR (CrowdStrike, SentinelOne, Defender for Endpoint) to all workstations and servers.",
    },
    {
        "id": "DE-AE-1",
        "function": "DE",
        "category": "DE.AE",
        "text": "Are security alerts triaged within a documented SLA (e.g., 1 hour for critical)?",
        "help": "Detection without timely response is meaningless.",
        "weight": 2,
        "recommendation": "Define alert severities and triage SLAs. Even a small team can document on-call rotation.",
    },

    # --- RESPOND (RS) ---
    {
        "id": "RS-MA-1",
        "function": "RS",
        "category": "RS.MA",
        "text": "Do you have a documented incident response (IR) plan?",
        "help": "An IR plan turns chaos into a checklist.",
        "weight": 3,
        "recommendation": "Adopt the NIST SP 800-61 IR lifecycle. Document contacts, communication paths, and decision authority.",
    },
    {
        "id": "RS-MA-2",
        "function": "RS",
        "category": "RS.MA",
        "text": "Is the IR plan exercised at least annually (tabletop or live drill)?",
        "help": "An untested plan is wishful thinking.",
        "weight": 2,
        "recommendation": "Run an annual tabletop exercise. CISA publishes free scenarios.",
    },
    {
        "id": "RS-CO-1",
        "function": "RS",
        "category": "RS.CO",
        "text": "Are external communication procedures (legal, PR, regulators, customers) defined for incidents?",
        "help": "Bad incident communications can do more damage than the breach itself.",
        "weight": 2,
        "recommendation": "Pre-draft templates for breach notifications. Identify legal counsel and PR contacts in advance.",
    },

    # --- RECOVER (RC) ---
    {
        "id": "RC-RP-1",
        "function": "RC",
        "category": "RC.RP",
        "text": "Are backups of critical data performed regularly and stored offline / immutable?",
        "help": "Modern ransomware specifically targets backups. Offline copies are the last line of defense.",
        "weight": 3,
        "recommendation": "Follow 3-2-1 backup rule. Use immutable / air-gapped storage for critical data. Verify backup integrity.",
    },
    {
        "id": "RC-RP-2",
        "function": "RC",
        "category": "RC.RP",
        "text": "Have you tested restoring from backup in the last 12 months?",
        "help": "Many organizations discover their backups don't actually work — only after they need them.",
        "weight": 3,
        "recommendation": "Schedule a quarterly restore test. Document the RTO actually achieved vs. target.",
    },
    {
        "id": "RC-CO-1",
        "function": "RC",
        "category": "RC.CO",
        "text": "Is there a documented business continuity / disaster recovery plan?",
        "help": "BC/DR ensures the organization survives a major incident, not just IT.",
        "weight": 2,
        "recommendation": "Document RTOs and RPOs for critical business processes. Identify alternate sites or work modes.",
    },
]


def by_function() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {fn: [] for fn in FUNCTIONS}
    for q in QUESTIONS:
        out[q["function"]].append(q)
    return out
