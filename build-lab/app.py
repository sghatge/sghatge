import streamlit as st
from datetime import date
from pathlib import Path
import base64
import csv
import io
import re

st.set_page_config(page_title="OPSFORGE AI Build Lab", page_icon="⚙️", layout="wide")

st.markdown("""
<style>
:root { --ink:#e8eef9; --muted:#9aa9c2; --panel:#111d31; --line:#243651; --accent:#65d7f2; }
.stApp { background: radial-gradient(ellipse at 15% 0%, #17304d 0%, #0a1220 46%, #080e18 100%); color:var(--ink); }
.block-container { padding-top:2.2rem; max-width:1440px; }
h1,h2,h3 { letter-spacing:-.035em; }
.hero { padding:2rem 2.2rem; border:1px solid #294765; border-radius:22px; background:linear-gradient(120deg,rgba(23,53,82,.94),rgba(14,26,44,.92)); margin-bottom:1.2rem; }
.eyebrow { color:#70d9f2; font-size:.75rem; letter-spacing:.18em; font-weight:800; }
.punch { font-size:clamp(2rem,4vw,3.7rem); line-height:1.03; font-weight:850; margin:.6rem 0; color:#f5f8ff; }
.sub { color:#b5c4d9; font-size:1.05rem; max-width:850px; }
.card { border:1px solid #31516f; border-radius:18px; padding:1.2rem 1.25rem; background:linear-gradient(145deg,rgba(20,39,64,.97),rgba(10,19,34,.98)); min-height:190px; box-shadow:0 10px 28px rgba(0,0,0,.18); }
.card h3 { color:#f5f8ff; font-size:1.35rem; margin:.3rem 0 .65rem; }
.card p { color:#d2deee; line-height:1.55; }
.tag { display:inline-block; padding:.2rem .55rem; border-radius:999px; background:#173b52; color:#83e1f5; font-size:.72rem; font-weight:700; margin-bottom:.6rem; }
.small { color:#9eafc7; font-size:.84rem; }
.project-visual { overflow:hidden; border-radius:14px; margin:0 0 .7rem; border:1px solid #294765; background:#071326; }
.project-card { border:1px solid #294765; border-radius:18px; padding:1.05rem 1.1rem 1rem; background:linear-gradient(145deg,rgba(18,35,58,.98),rgba(8,17,31,.98)); box-shadow:0 12px 28px rgba(0,0,0,.2); position:relative; overflow:hidden; }
.project-card:before { content:""; position:absolute; width:150px; height:150px; right:-65px; top:-75px; border-radius:50%; background:var(--glow); filter:blur(36px); opacity:.18; pointer-events:none; }
.project-card-head { display:flex; align-items:center; gap:.75rem; margin-bottom:.8rem; position:relative; }
.project-icon { width:48px; height:48px; min-width:48px; display:grid; place-items:center; border-radius:14px; font-size:1.45rem; background:var(--icon-bg); border:1px solid var(--icon-border); box-shadow:inset 0 0 18px rgba(255,255,255,.035); }
.project-name { color:#f4f8ff; font-size:1.2rem; font-weight:850; line-height:1.2; letter-spacing:-.025em; }
.project-meta { color:#a9bdd5; font-size:.72rem; font-weight:750; letter-spacing:.035em; text-transform:uppercase; margin-top:.28rem; }
.project-card p { color:#d0dced; line-height:1.48; font-size:.91rem; margin:.55rem 0; position:relative; }
.project-proof { color:#b9cce1 !important; border-left:2px solid var(--accent); padding-left:.65rem; }
.project-punch { color:#85e6f8 !important; font-weight:700; font-size:.88rem !important; }
.project-links { display:flex; gap:1rem; margin:.8rem 0 0; font-size:.83rem; font-weight:750; }
.project-links a { text-decoration:none; border-bottom:1px solid rgba(124,221,244,.35); padding-bottom:2px; }
.concept-card { border:1px solid #31516f; border-radius:16px; padding:.85rem; background:linear-gradient(145deg,rgba(22,43,70,.98),rgba(8,17,31,.98)); min-height:100%; box-shadow:0 9px 22px rgba(0,0,0,.18); }
.concept-title { color:#ffffff; font-size:1.22rem; font-weight:850; margin:.35rem 0 .65rem; letter-spacing:-.02em; }
.concept-copy { color:#d0dced; font-size:.96rem; line-height:1.6; }
.concept-hook { color:#83e8ff; font-weight:800; font-size:1rem; line-height:1.45; margin:.85rem 0 .2rem; }
/* High-contrast bespoke sidebar and multipage navigation */
[data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {
  background:linear-gradient(180deg,#101f34 0%,#0b1423 100%) !important;
  border-right:1px solid #294765 !important;
}
[data-testid="stSidebar"] * { color:#e8f1ff !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color:#b9cbe0 !important; }
[data-testid="stSidebarNav"] a,
[data-testid="stSidebarNav"] span,
[data-testid="stSidebarNav"] p { color:#e5efff !important; opacity:1 !important; }
[data-testid="stSidebarNav"] a[aria-current="page"] {
  background:linear-gradient(90deg,rgba(101,215,242,.2),rgba(101,215,242,.07)) !important;
  border-left:3px solid #65d7f2 !important;
  border-radius:8px !important;
}
[data-testid="stSidebar"] a { color:#7fe5ff !important; }
[data-testid="stSidebar"] hr { border-color:#294765 !important; }
[data-testid="stSidebar"] button { color:#f4f8ff !important; }
.project-visual img { display:block; width:100%; height:auto; max-height:190px; object-fit:contain; border-radius:12px; }
@media (max-width: 760px) {
  .block-container { padding-left:1rem; padding-right:1rem; }
  .project-card { min-height:0; }
}
a { color:#7cddf4 !important; }
.stApp, .stApp p, .stApp label, .stApp span, .stApp li, .stApp small { color:#e5edf8; }
.stTabs [data-baseweb="tab"] { color:#d7e5f5 !important; font-weight:700; }
.stTabs [aria-selected="true"] { color:#ff5578 !important; }
.stMarkdown p, .stCaption, [data-testid="stCaptionContainer"] { color:#c4d2e5 !important; }
div[data-testid="stMetric"] { background:#14233a; border:1px solid #35516f; padding:16px 18px; border-radius:14px; }
div[data-testid="stMetricLabel"] p { color:#b9cbe0 !important; font-size:.95rem !important; }
div[data-testid="stMetricValue"] { color:#f4f8ff !important; font-size:2.3rem !important; }
div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label { color:#eaf2ff !important; font-weight:700; }
.stSelectbox div[data-baseweb="select"] > div { border-radius:12px; }
.stButton button, .stDownloadButton button { border-radius:12px; font-weight:750; }

</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def image_html(filename, alt="OPSFORGE AI concept artwork"):
    """Load a repository-owned SVG safely and return a compact responsive image."""
    asset_path = Path(__file__).parent / "assets" / filename
    try:
        svg = asset_path.read_text(encoding="utf-8")
        encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
        return f'<div class="project-visual"><img src="data:image/svg+xml;base64,{encoded}" alt="{alt}" loading="lazy"></div>'
    except (FileNotFoundError, OSError, UnicodeDecodeError) as exc:
        st.warning(f"Artwork unavailable for {alt}: {filename}")
        return f'<div class="project-visual project-visual-fallback" role="img" aria-label="{alt} artwork unavailable"><span>◇</span><small>{alt}</small></div>'

PROJECTS = [
 {"name":"OPSFORGE","research_ids":["gemini-4-neon","agentic-platform-evaluation","bounded-autonomy-enterprise"],"image":"opsforge-architecture.svg","family":"Governance","stage":"Live platform + Streamlit showcase","problem":"AI agents need bounded tools, human approval and an auditable run history.","proof":"Governed agent workspace, approval and override controls, run ledger, Signal → Execution pipeline and Resilience Command Centre. Friday update: Signal pipeline fixes committed; CI and live runtime verification still pending.","repo":"https://github.com/sghatge/opsforge","demo":"https://sghatge.streamlit.app/","punch":"Autonomy without accountability is just automation with a bigger blast radius."},
 {"name":"Signal → Execution","research_ids":["agentic-platform-evaluation","bounded-autonomy-enterprise"],"image":"signal-to-execution.svg","family":"Governance","stage":"Integrated Streamlit workspace","problem":"Operational teams need a traceable path from external signals to governed decisions.","proof":"RSS intake, relevance scoring, specialist routing, Autonomous / Notify / Approve classification, reviewer decision ledger and SQLite evidence ledger. Friday follow-up fixes committed; CI and live app verification pending. External actions remain disabled.","repo":"https://github.com/sghatge/opsforge","demo":"https://sghatge.streamlit.app/","punch":"Turn signals into decisions—not uncontrolled actions."},
 {"name":"Resilience Command Centre","research_ids":["agentic-platform-evaluation","bounded-autonomy-enterprise"],"image":"resilience-command-centre.svg","family":"Governance","stage":"Integrated OPSFORGE module","problem":"Operational resilience needs a dedicated workspace for structured assessment and response.","proof":"Friday v0.1: standalone module, OPSFORGE integration and six workspaces—Overview, Live Signals, Vendor Risk, Continuity Builder, AI Exposure and Methodology—with scoring tests and a CI workflow. Source checks passed; GitHub Actions and live deployment remain unverified.","repo":"https://github.com/sghatge/opsforge/tree/main/products/resilience-command-centre","demo":"https://sghatge.streamlit.app/","punch":"Resilience is designed before the incident, not during it."},
 {"name":"ACC Agent Gate","research_ids":["agentic-platform-evaluation","bounded-autonomy-enterprise"],"image":"acc-agent-gate.svg","family":"Governance","stage":"Live demo","problem":"An AI agent should not be able to trigger a consequential campaign action without policy checks.","proof":"Policy gate, approval boundary and tamper-evident evidence patterns. Friday v2.1 hardening: 15-second API timeout, HTTP security regression tests, weekly Dependabot and zero-cost deployment guide; draft PR, not merged, CI pending.","repo":"https://github.com/sghatge/acc-agent-gate","demo":"https://sghatge.github.io/acc-agent-gate/","punch":"Put a control plane between the agent and the action."},
 {"name":"AJO Journey Time Machine","research_ids":["agentarch-2026","gemini-4-neon"],"image":"ajo-journey-time-machine.svg","family":"Journey intelligence","stage":"Live Streamlit + MCP","problem":"Journey definitions and event streams need deterministic validation before operational use.","proof":"Synthetic scenario simulation, consent gates, risk heuristics and hash-chained audit evidence.","repo":"https://github.com/sghatge/ajo-journey-time-machine","demo":"https://ajo-journey-time-machine.streamlit.app/","punch":"Replay the journey before the customer lives it."},
 {"name":"CampaignPulse AI","research_ids":[],"image":"campaign-intelligence.svg","family":"Journey intelligence","stage":"Live Streamlit","problem":"Campaign teams need transparent diagnostics from aggregate performance metrics.","proof":"Deterministic KPIs, validation, evidence-labelled findings and exportable reports.","repo":"https://github.com/sghatge/campaignpulse-ai","demo":"https://campaignpulse-ai.streamlit.app/","punch":"From campaign numbers to the next operational decision."},
 {"name":"AI Readiness Calculator","research_ids":["agentic-platform-evaluation"],"image":"ai-readiness-calculator.svg","family":"Transformation","stage":"Live web app","problem":"AI adoption needs measurable capability, governance and change-readiness signals.","proof":"31-question assessment, 10 dimensions, what-if simulator and 30-day action plan.","repo":"https://github.com/sghatge/ai-readiness-calculator","demo":"https://sghatge.github.io/ai-readiness-calculator/","punch":"AI adoption is a capability journey—not a licence purchase."},
 {"name":"Email 2030 Showcase","research_ids":["gemini-4-neon","agentarch-2026"],"image":"ai-readable-email.svg","family":"Autonomous engineering","stage":"Five demos","problem":"Email operations are changing as agents, orchestration and AI-readable content converge.","proof":"Prompt-to-journey, governance, pre-flight, AI-readable email and test-loop concepts.","repo":"https://github.com/sghatge/email-2030-showcase","demo":"https://github.com/sghatge/email-2030-showcase","punch":"The inbox is becoming an interface. Is your email ready?"},
 {"name":"Adobe Campaign v8 Governance","research_ids":["bounded-autonomy-enterprise"],"image":"adobe-campaign-v8-governance.svg","family":"Governance","stage":"Portfolio showcase","problem":"Enterprise campaign operations need repeatable governance and evidence.","proof":"Independent governance blueprint, QA patterns and operational controls.","repo":"https://github.com/sghatge/adobe-campaign-v8-governance","demo":"https://sghatge.github.io/adobe-campaign-v8-governance/","punch":"Campaign quality should be engineered—not inspected at the last minute."},
 {"name":"Customer 360 Intelligence","research_ids":[],"image":"deterministic-crm-qa.svg","family":"Journey intelligence","stage":"Learning lab","problem":"Customer data, identity, consent and activation must work as one governed lifecycle.","proof":"Synthetic-data learning lab for XDM, identity resolution, consent and audiences.","repo":"https://github.com/sghatge/customer-360-intelligence","demo":"https://sghatge.github.io/adobe-campaign-v8-governance/demos/customer-360.html","punch":"A 360° view is only useful when identity and consent are trustworthy."},
 {"name":"Digital Marketing AI Agents","research_ids":["agentarch-2026"],"image":"four-agents-one-campaign.svg","family":"Autonomous engineering","stage":"Live Streamlit","problem":"Marketing workflows can be decomposed into bounded, reviewable agent tasks.","proof":"Interactive strategy, content, campaign QA and performance-analysis workflows.","repo":"https://github.com/sghatge/digital-marketing-ai-agents","demo":"https://sghatge-digital-marketing-ai-agents-app-5uhltb.streamlit.app/","punch":"Don't add AI to the workflow. Redesign the workflow around outcomes."},
 {"name":"Campaign v8 Pre-flight Agent","research_ids":["ready-enterprise-agents"],"image":"preflight-agent.svg","family":"Governance","stage":"Prototype","problem":"Campaign release readiness should be checked before deployment windows.","proof":"Deterministic pre-flight controls and explainable verdicts.","repo":"https://github.com/sghatge/campaign-v8-preflight-agent","demo":"https://github.com/sghatge/campaign-v8-preflight-agent","punch":"The safest campaign is the one that fails fast before send time."},
 {"name":"AJO Journey Orchestration Lab","research_ids":["agentarch-2026"],"image":"prompt-to-journey.svg","family":"Journey intelligence","stage":"Learning lab","problem":"Teams need a practical environment to reason about orchestration patterns.","proof":"Independent AJO-oriented journey learning and design exercises.","repo":"https://github.com/sghatge/ajo-journey-orchestration-lab","demo":"https://github.com/sghatge/ajo-journey-orchestration-lab","punch":"Orchestration is not a canvas. It is a set of operational decisions."},
 {"name":"Salesforce CRM AI Lab","research_ids":[],"image":"salesforce-crm-lifecycle.svg","family":"Transformation","stage":"Learning lab","problem":"CRM intelligence needs structured lifecycle and decision-support patterns.","proof":"Independent CRM AI learning stream.","repo":"https://github.com/sghatge/salesforce-crm-ai-lab","demo":"https://github.com/sghatge/salesforce-crm-ai-lab","punch":"Customer intelligence becomes valuable when it changes the next action."},
 {"name":"PuneStack","research_ids":[],"image":"opsforge-architecture.svg","family":"Product engineering","stage":"Pre-launch preview · Supabase paused","problem":"Indian businesses need a transparent way to discover and compare AI automation providers.","proof":"Marketplace preview with buyer/provider portals, verified-provider directory, three-way comparison, evidence review and documented launch gates. Backend, buyer submissions, payments and lead allocation remain paused.","repo":"https://github.com/sghatge/punestack","demo":"https://punestack.vercel.app/","punch":"Build trust into the marketplace before switching on transactions."},
 {"name":"Local-first Productivity Tools","research_ids":[],"image":"campaign-intelligence.svg","family":"Product engineering","stage":"Live independent previews","problem":"Everyday business tasks should not require unnecessary data uploads or complex setup.","proof":"MinuteBox and FieldNotes tools for meeting notes, voice tasks, expenses, call recaps, field audits and document briefs.","repo":"https://github.com/sghatge/fieldnotes","demo":"https://fieldnotes-henna.vercel.app/app/","punch":"Useful software can be simple, private and immediately accessible."},
 {"name":"OPSFORGE Agent Gate v2","research_ids":["agentic-platform-evaluation","bounded-autonomy-enterprise"],"image":"opsforge-agent-gate-v2.svg","family":"Governance","stage":"Interactive prototype · Friday build","problem":"Agent autonomy needs explicit policy decisions, human override and verifiable evidence before any consequential action.","proof":"574-line Streamlit prototype with eight gated actions, ALLOW / DENY / ESCALATE decisions, human override, SHA-256 evidence and an evidence log. Prototype prepared; production deployment not claimed.","repo":"https://github.com/sghatge/opsforge","demo":"https://sghatge.streamlit.app/","punch":"Make every agent action explainable, reviewable and bounded."}
]


CONCEPTS = [
 {"name":"Email 2030 — Agent Governance","family":"Enterprise AI Governance","image":"agent-governance.svg","problem":"Place explicit policy and human approval between autonomous agents and campaign-impacting actions.","hook":"Your AI agent is only as trustworthy as the controls around it.","repo":"https://github.com/sghatge/email-2030-showcase","demo":"https://github.com/sghatge/acc-agent-gate"},
 {"name":"Campaign Pre-flight Agent","family":"Release Assurance","image":"preflight-agent.svg","problem":"Run deterministic readiness checks before a campaign enters a deployment window.","hook":"The safest campaign is the one that fails fast before send time.","repo":"https://github.com/sghatge/campaign-v8-preflight-agent","demo":"https://github.com/sghatge/campaign-v8-preflight-agent"},
 {"name":"Prompt to Journey","family":"Journey Intelligence","image":"prompt-to-journey.svg","problem":"Translate a marketing brief into a structured, reviewable customer journey blueprint.","hook":"From a sentence to a journey blueprint—with humans still in control.","repo":"https://github.com/sghatge/email-2030-showcase/tree/main/01-prompt-to-journey","demo":"https://github.com/sghatge/email-2030-showcase"},
 {"name":"AI-readable Email","family":"Future of Email","image":"ai-readable-email.svg","problem":"Explore how structured, semantically clear email content can be easier for AI-assisted experiences to interpret.","hook":"The inbox is becoming an interface. Is your email ready for AI?","repo":"https://github.com/sghatge/email-2030-showcase/tree/main/04-ai-readable-email","demo":"https://github.com/sghatge/email-2030-showcase"},
 {"name":"Self-Optimizing Test Loop","family":"Autonomous Engineering","image":"self-optimizing-test-loop.svg","problem":"Demonstrate a closed-loop test workflow that measures, learns and proposes the next experiment.","hook":"Stop guessing what works. Build a loop that learns from evidence.","repo":"https://github.com/sghatge/email-2030-showcase/tree/main/05-test-loop","demo":"https://github.com/sghatge/email-2030-showcase"},
 {"name":"AJO Journey Time Machine","family":"Journey Intelligence","image":"ajo-journey-time-machine.svg","problem":"Replay synthetic journey events, validate consent gates and inspect deterministic risk evidence.","hook":"Replay the journey before the customer lives it.","repo":"https://github.com/sghatge/ajo-journey-time-machine","demo":"https://ajo-journey-time-machine.streamlit.app/"},
 {"name":"OPSFORGE Architecture","family":"Enterprise AI Operating Model","image":"opsforge-architecture.svg","problem":"Coordinate bounded agents, named approvals, run ledgers and auditable operational workflows.","hook":"Autonomy without accountability is just automation with a bigger blast radius.","repo":"https://github.com/sghatge/opsforge","demo":"https://sghatge.github.io/opsforge/"},
 {"name":"Deterministic CRM QA Engine","family":"CRM Governance","image":"deterministic-crm-qa.svg","problem":"Turn operational QA rules into repeatable checks with explainable pass, warning and fail outcomes.","hook":"Campaign quality should be engineered—not inspected at the last minute.","repo":"https://github.com/sghatge/adobe-campaign-v8-governance","demo":"https://sghatge.github.io/adobe-campaign-v8-governance/"},
 {"name":"Four Agents, One Campaign","family":"Multi-Agent Systems","image":"four-agents-one-campaign.svg","problem":"Explore specialist agents collaborating across planning, content, QA and performance analysis.","hook":"One campaign. Four specialist agents. One governed workflow.","repo":"https://github.com/sghatge/digital-marketing-ai-agents","demo":"https://sghatge-digital-marketing-ai-agents-app-5uhltb.streamlit.app/"},
 {"name":"Adobe Campaign v8 Governance","family":"MarTech Architecture","image":"adobe-campaign-v8-governance.svg","problem":"Showcase campaign governance patterns, QA evidence and operational control points.","hook":"Enterprise campaign operations deserve engineering-grade governance.","repo":"https://github.com/sghatge/adobe-campaign-v8-governance","demo":"https://sghatge.github.io/adobe-campaign-v8-governance/"},
 {"name":"Campaign Intelligence Agent","family":"Marketing Analytics","image":"campaign-intelligence.svg","problem":"Convert aggregate campaign metrics into transparent KPIs, diagnostic findings and next checks.","hook":"From campaign numbers to the next operational decision.","repo":"https://github.com/sghatge/campaignpulse-ai","demo":"https://campaignpulse-ai.streamlit.app/"},
 {"name":"AI Readiness Calculator","family":"Enterprise Transformation","image":"ai-readiness-calculator.svg","problem":"Assess adoption capability across skills, governance, use-case fit and organizational readiness.","hook":"AI adoption is a capability journey—not a licence purchase.","repo":"https://github.com/sghatge/ai-readiness-calculator","demo":"https://sghatge.github.io/ai-readiness-calculator/"}
]

RESEARCH = [
 {"id":"gemini-4-neon","title":"Introducing Gemini 4 Neon","date":"18 Nov 2026","source":"Google DeepMind","url":"https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/","idea":"Frontier models are being positioned for complex software engineering and multi-step knowledge work.","build":"AJO Journey Time Machine · OPSFORGE","question":"Which parts of an enterprise workflow should be delegated, and which must remain deterministic?"},
 {"id":"agentarch-2026","title":"AgentArch: A Benchmark for Evaluating Agent Architectures in Enterprise Workflows","date":"Nov 2026","source":"ACL 2026 / ServiceNow AI Research","url":"https://aclanthology.org/2026.aacl-long.44/","idea":"18 agent configurations show that orchestration, agent style, memory and thinking tools interact; there is no universal best architecture.","build":"Four Agents, One Campaign · OPSFORGE","question":"Are we evaluating the architecture—or just the model's demo performance?"},
 {"id":"agentic-platform-evaluation","title":"A Capability Framework for Evaluating Agentic AI Platforms in Regulated Enterprises","date":"18 Nov 2026","source":"arXiv","url":"https://arxiv.org/abs/2611.24039","idea":"Enterprise agent platforms should be evaluated across capability, execution reliability, governance and business value.","build":"OPSFORGE Evaluation Lab · ACC Agent Gate","question":"What evidence would justify moving an agent from prototype to production?"},
 {"id":"bounded-autonomy-enterprise","title":"Governing Agentic AI in Enterprise Workflows","date":"20 Sep 2026","source":"Information journal","url":"https://www.mdpi.com/2078-2489/17/9/923","idea":"Bounded autonomy, delegated authority and controlled execution help separate an agent's proposal from an authorized action.","build":"ACC Agent Gate · Deterministic CRM QA","question":"Can an agent recommend an action without having authority to execute it?"},
 {"id":"ready-enterprise-agents","title":"READY or Not: Reliable Enterprise Agent Deployment","date":"4 Sep 2026","source":"Scale Labs","url":"https://labs.scale.com/papers/reliable-enterprise-agent-deployment","idea":"Deployment qualification should consider reliability targets, human oversight burden and operating cost—not just autonomous accuracy.","build":"Agent Pre-flight · Evaluation Lab","question":"What is the minimum oversight needed to meet a defined reliability target?"}
]

st.markdown("""
<div class="hero">
 <div class="eyebrow">SANGRAM GHATGE · INDEPENDENT ENGINEERING PORTFOLIO</div>
 <div class="punch">Don't just talk about AI.<br>Build it. Test it. Govern it.</div>
 <div class="sub">OPSFORGE AI Build Lab connects working prototypes, enterprise use cases, evaluation methods and current research—so visitors can inspect the evidence, not just the pitch.</div>
</div>
""", unsafe_allow_html=True)

def render_portfolio():
    c1,c2,c3=st.columns(3)
    c1.metric("Showcased builds",len(PROJECTS))
    c2.metric("Research connections",len(RESEARCH))
    c3.metric("Product families",len(set(p["family"] for p in PROJECTS)))
    with st.form("portfolio_filter_form"):
        family=st.selectbox("Filter by product family",["All"]+sorted(set(p["family"] for p in PROJECTS)))
        query=st.text_input("Search builds",placeholder="Try governance, journey, campaign, readiness…")
        apply_filters=st.form_submit_button("Apply filters")
    visible=[p for p in PROJECTS if (family=="All" or p["family"]==family) and (query.lower() in (p["name"]+" "+p["problem"]+" "+p["proof"]).lower())]
    PROJECT_ICON_STYLE = {
        "OPSFORGE": ("⚙️","#53d9f4"),
        "ACC Agent Gate": ("🛡️","#9b8cff"),
        "AJO Journey Time Machine": ("🧭","#42d9c5"),
        "CampaignPulse AI": ("📈","#ffb454"),
        "AI Readiness Calculator": ("🎯","#8ddc86"),
        "Email 2030 Showcase": ("✉️","#63b7ff"),
        "Adobe Campaign v8 Governance": ("🧩","#ff8caa"),
        "Customer 360 Intelligence": ("🌐","#4fd7e8"),
        "Digital Marketing AI Agents": ("🤖","#b18cff"),
        "Campaign v8 Pre-flight Agent": ("🚦","#ffc45e"),
        "AJO Journey Orchestration Lab": ("🕸️","#52d6b5"),
        "Salesforce CRM AI Lab": ("☁️","#72a7ff"),
        "PuneStack": ("🇮🇳","#65a5ff"),
        "Local-first Productivity Tools": ("🧰","#6bd6bb"),
        "Signal → Execution": ("📡","#48d6e8"),
        "Resilience Command Centre": ("🧯","#f472b6"),
        "OPSFORGE Agent Gate v2": ("🛡️","#8b7cff"),
    }
    for start in range(0,len(visible),2):
        cols=st.columns(2, gap="medium")
        for col,p in zip(cols,visible[start:start+2]):
            with col:
                glyph,accent=PROJECT_ICON_STYLE.get(p["name"],("✦","#63d8f2"))
                card_html = f'''
                <div class="project-card" style="--accent:{accent};--glow:{accent};--icon-bg:{accent}18;--icon-border:{accent}66">
                  <div class="project-card-head">
                    <div class="project-icon">{glyph}</div>
                    <div><div class="project-name">{p["name"]}</div><div class="project-meta">{p["family"]} · {p["stage"]}</div></div>
                  </div>
                  <p>{p["problem"]}</p>
                  <p class="project-proof"><b>What you can inspect</b><br>{p["proof"]}</p>
                  <p class="project-punch">“{p["punch"]}”</p>
                  <div class="project-links"><a href="{p["repo"]}" target="_blank" rel="noopener noreferrer">↗ Repository</a><a href="{p["demo"]}" target="_blank" rel="noopener noreferrer">↗ Live demo / project</a></div>
                </div>'''
                st.markdown(image_html(p["image"], p["name"]+" bespoke project artwork"), unsafe_allow_html=True)
                st.markdown(card_html,unsafe_allow_html=True)
    st.caption("Portfolio inventory is curated from public repositories. A repository link is not a claim that every concept has a hosted interactive demo.")


def render_concepts():
    st.markdown("### The 12-concept visual showcase")
    st.write("Each concept has its own original OPSFORGE artwork, a clear enterprise problem, a memorable point of view and a direct path to its repository or demonstration.")
    family_filter = st.selectbox("Filter concepts", ["All"] + sorted({x["family"] for x in CONCEPTS}), key="concept_family")
    selected_concepts = [x for x in CONCEPTS if family_filter == "All" or x["family"] == family_filter]
    for start in range(0, len(selected_concepts), 3):
        cols = st.columns(3)
        for col, item in zip(cols, selected_concepts[start:start+3]):
            with col:
                st.markdown(image_html(item["image"], item["name"]), unsafe_allow_html=True)
                st.markdown(f'<div class="concept-card"><span class="tag">{item["family"]}</span><div class="concept-title">{item["name"]}</div><div class="concept-copy">{item["problem"]}</div><div class="concept-hook">“{item["hook"]}”</div></div>', unsafe_allow_html=True)
                st.markdown(f'[Source ↗]({item["repo"]})　 ·　 [Demo ↗]({item["demo"]})')
    st.caption("Artwork is original, concept-specific vector illustration. Project maturity and demo availability are stated per repository; visual polish does not imply production readiness.")


def render_research():
    st.markdown("### Research-to-build connections")
    st.info("A research headline is useful only when it changes a design decision. Each item below links a published source to a build and a question worth testing.")
    for r in RESEARCH:
        with st.expander(f'{r["title"]} · {r["date"]}'):
            st.caption(f'{r["source"]} · {r["date"]}')
            st.write(r["idea"])
            st.markdown(f'**Related build:** {r["build"]}')
            st.markdown(f'**Audience question:** {r["question"]}')
            st.link_button("Read original source",r["url"])
    st.caption(f"Research snapshot curated {date.today().strftime('%d %B %Y')}. Check original publications for updates, methods and limitations.")


def render_evaluate():
    st.markdown("### Prototype-to-production evaluation")
    st.write("Score a concept using a transparent, editable rubric. This is a discussion aid—not a certification or production approval.")
    dims=["Business value clarity","Functional completeness","Reliability and repeatability","Governance and security","Observability and auditability","User experience","Deployment readiness","Evidence quality"]
    with st.form("evaluation_form"):
        concept=st.selectbox("Concept to evaluate",[p["name"] for p in PROJECTS])
        st.caption("Rate each dimension from 1 (weak / unproven) to 5 (strong evidence).")
        scores={}
        for i,d in enumerate(dims):
            scores[d]=st.slider(d,1,5,3,key=f"score_{i}")
        submitted=st.form_submit_button("Calculate evidence score")
    if submitted:
        total=round(sum(scores.values())/(len(scores)*5)*100)
        st.metric("Evidence maturity score",f"{total}/100")
        st.progress(total/100)
        if total>=80: st.success("Strong prototype evidence. Validate with representative users and operational controls before production claims.")
        elif total>=60: st.warning("Promising. Close the evidence gaps and repeat the evaluation.")
        else: st.error("Early-stage. Prioritise core functionality, test coverage and clear safety boundaries.")
        st.dataframe([{"Dimension":k,"Score":v,"Max":5} for k,v in scores.items()],width="stretch",hide_index=True)
        csv_buffer=io.StringIO()
        writer=csv.writer(csv_buffer,quoting=csv.QUOTE_MINIMAL)
        writer.writerow(["Dimension","Score","Max"])
        writer.writerows([[dimension,score,5] for dimension,score in scores.items()])
        writer.writerow(["Overall",total,100])
        concept_slug=re.sub(r"[^a-z0-9]+","-",concept.lower()).strip("-")
        st.download_button("Download evaluation as CSV",csv_buffer.getvalue(),file_name=f"opsforge-evaluation-{concept_slug}.csv",mime="text/csv")
    st.caption("Scores are user-entered and not independently verified. Do not interpret this score as a security certification or readiness guarantee.")


def render_linkedin_studio():
    st.markdown("### Turn a build into a research-backed LinkedIn post")
    selected=st.selectbox("Choose a build",[p["name"] for p in PROJECTS],key="publish_project")
    p=next(x for x in PROJECTS if x["name"]==selected)
    audience=st.selectbox("Audience",["CRM and MarTech leaders","Enterprise architects","AI engineers","Marketing operations leaders","Business transformation leaders"],key="publish_audience")
    angle=st.selectbox("Post angle",["Build in public","Research to implementation","Architecture deep dive","Business problem and measurable value"],key="publish_angle")

    # Reset editable content only when the selected project changes.
    if st.session_state.get("pub_last") != selected:
        st.session_state["punchline"] = p["punch"]
        st.session_state["pub_last"] = selected
        st.session_state["linkedin_draft"] = ""

    punchline=st.text_input("Opening punch line",key="punchline")
    related=[r for r in RESEARCH if r["id"] in p.get("research_ids",[])]
    research_section=""
    if related:
        research_section="\nResearch connection:\n"+"\n".join(
            f'• {r["title"]} ({r["source"]}, {r["date"]}): {r["idea"]}\n  Source: {r["url"]}'
            for r in related
        )
    elif angle=="Research to implementation":
        research_section="\nResearch note: No directly mapped research source is currently assigned to this build. Add a verified source before publishing a research-led claim.\n"

    draft=f"""The next AI breakthrough isn't another impressive demo. It's a system we can inspect, test and govern.

{punchline}

I built {p["name"]} to explore this enterprise problem:
{p["problem"]}

What the prototype demonstrates:
• {p["proof"]}
• A practical way to evaluate the design, not just describe it.
• A clear boundary between prototype evidence and production claims.

Why it matters to {audience.lower()}:
The conversation needs to move from AI capability to reliable business outcomes.
{research_section}
Build: {p["repo"]}
Demo / project: {p["demo"]}

What would you test before trusting this in a real enterprise workflow?

#EnterpriseAI #AgenticAI #MarTech #CRM #AIGovernance #BuildInPublic"""
    draft_signature=(selected,audience,angle,punchline)
    if st.session_state.get("pub_draft_signature") != draft_signature:
        st.session_state["linkedin_draft"] = draft
        st.session_state["pub_draft_signature"] = draft_signature
    edited_draft=st.text_area("Editable LinkedIn draft",key="linkedin_draft",height=380)
    slug=re.sub(r"[^a-z0-9]+","-",selected.lower()).strip("-")
    st.download_button("Download LinkedIn draft",edited_draft,file_name=f"linkedin-{slug}.txt",mime="text/plain")
    if related:
        st.markdown("**Mapped research sources**")
        for r in related:
            st.markdown(f'- [{r["title"]}]({r["url"]}) · {r["source"]}')
    st.caption("Edit the draft to reflect what you personally tested. Research connections are explicitly mapped per project; no keyword-based matching is used.")



def render_module_demos():
    """Fourteen synthetic-data-first interactive module demonstrations."""
    import pandas as pd
    from datetime import datetime
    st.markdown("## Interactive Module Demo Studio")
    st.caption("14 hands-on module demos · synthetic inputs · no production credentials · no external actions")
    modules = ["OPSFORGE Control Plane","Signal → Execution","Resilience Command Centre","ACC Agent Gate","AJO Journey Time Machine","CampaignPulse AI","AI Readiness Calculator","Email 2030 Showcase","Adobe Campaign v8 Governance","Customer 360 Intelligence","Digital Marketing AI Agents","Campaign v8 Pre-flight Agent","AJO Journey Orchestration Lab","Salesforce CRM AI Lab"]
    choice = st.selectbox("Choose a module", modules, key="module_demo_choice")
    st.divider()
    if choice == modules[0]:
        risk=st.selectbox("Risk tier",["Low","Moderate","High","Critical"]); action=st.selectbox("Action",["Read-only","Internal draft","Internal update","External customer action"]); sensitive=st.checkbox("Sensitive data involved"); approver=st.checkbox("Named approver available",True)
        if st.button("Evaluate policy gate",key="demo_ops"):
            block=risk=="Critical" or (sensitive and action=="External customer action"); hold=block or risk=="High" or action=="External customer action" or not approver
            (st.error if block else st.warning if hold else st.success)("BLOCK" if block else "HOLD FOR APPROVAL" if hold else "ALLOW WITH LOGGING")
            st.json({"risk":risk,"action":action,"sensitive":sensitive,"approver":approver,"evidence_id":"DEMO-"+datetime.utcnow().strftime("%Y%m%d%H%M%S")})
    elif choice == modules[1]:
        signal=st.text_area("Incoming signal","Campaign workflow failure after a platform change"); relevance=st.slider("Relevance",0,100,80); confidence=st.slider("Evidence confidence",0,100,75); impact=st.selectbox("Impact",["Low","Medium","High","Critical"])
        if st.button("Score and route",key="demo_signal"):
            score=round(.45*relevance+.35*confidence+.2*{"Low":20,"Medium":45,"High":75,"Critical":100}[impact]); st.metric("Priority score",f"{score}/100"); st.write("Route:","Incident owner" if impact in ["High","Critical"] else "Operations analyst"); st.info("Human review required" if score>=55 else "Queue for later review"); st.write(signal)
    elif choice == modules[2]:
        service=st.selectbox("Service",["Campaign deployment","Identity service","Journey orchestration","Reporting pipeline"]); scenario=st.selectbox("Scenario",["Region outage","Credential compromise","Data delay","Third-party outage"]); rto=st.number_input("RTO hours",1,168,4); rpo=st.number_input("RPO hours",0,72,1); tested=st.checkbox("Recovery plan tested in last 90 days")
        if st.button("Assess resilience",key="demo_resilience"):
            score=max(0,100-rto*2-rpo*3+(15 if tested else 0)); st.metric("Illustrative readiness",f"{score}/100"); st.write({"service":service,"scenario":scenario,"RTO":rto,"RPO":rpo}); (st.success if tested else st.warning)("Recovery evidence recorded" if tested else "Recovery test gap")
    elif choice == modules[3]:
        campaign=st.text_input("Campaign","Spring retention"); audience=st.number_input("Audience",0,10000000,25000); consent=st.selectbox("Consent",["Passed","Not run","Failed"]); qa=st.selectbox("QA",["Passed","Warnings","Failed"]); approval=st.selectbox("Approval",["Approved","Pending","Rejected"])
        if st.button("Evaluate ACC gate",key="demo_acc"):
            block=consent=="Failed" or qa=="Failed" or approval=="Rejected"; hold=not block and (consent!="Passed" or qa!="Passed" or approval!="Approved" or audience==0); verdict="BLOCK" if block else "HOLD" if hold else "READY FOR HUMAN RELEASE"; (st.error if block else st.warning if hold else st.success)(verdict); st.write({"campaign":campaign,"audience":audience,"verdict":verdict}); st.caption("No send or schedule is executed.")
    elif choice == modules[4]:
        events=st.multiselect("Journey events",["Profile created","Consent granted","Email delivered","Email clicked","Purchase","Consent withdrawn"],["Profile created","Consent granted","Email delivered"]); consent=st.selectbox("Current consent",["Granted","Unknown","Withdrawn"])
        if st.button("Replay journey",key="demo_ajo_time"):
            blocked=consent!="Granted" or "Consent withdrawn" in events; st.dataframe(pd.DataFrame([{"Step":i+1,"Event":e,"Result":"PAUSED" if blocked and e=="Email delivered" else "SIMULATED"} for i,e in enumerate(events)]),hide_index=True); (st.warning if blocked else st.success)("Paused at consent gate" if blocked else "Synthetic replay complete")
    elif choice == modules[5]:
        sent=st.number_input("Sent",0,100000000,100000); delivered=st.number_input("Delivered",0,100000000,97500); opens=st.number_input("Unique opens",0,100000000,32000); clicks=st.number_input("Unique clicks",0,100000000,4200); bounce=st.number_input("Bounces",0,100000000,2500)
        if st.button("Analyse KPIs",key="demo_pulse"):
            if delivered>sent or opens>delivered or clicks>delivered or bounce>sent: st.error("Counts inconsistent; validate source data.")
            else:
                cols=st.columns(4)
                for col,label,value in zip(cols,["Delivery","Open","Click","Bounce"],[delivered/sent if sent else 0,opens/delivered if delivered else 0,clicks/delivered if delivered else 0,bounce/sent if sent else 0]): col.metric(label,f"{value:.2%}")
                st.bar_chart(pd.DataFrame({"Count":{"Delivered":delivered,"Opens":opens,"Clicks":clicks,"Bounces":bounce}}))
    elif choice == modules[6]:
        dims=["Strategy","Data","Technology","Governance","People","Operating model"]; scores={d:st.slider(d,1,5,3,key="read_"+d) for d in dims}; total=round(sum(scores.values())/(5*len(dims))*100); st.metric("Readiness indicator",f"{total}/100"); st.progress(total/100); st.dataframe(pd.DataFrame([{"Capability":k,"Score":v,"Priority":"Focus" if v<=2 else "Develop" if v==3 else "Sustain"} for k,v in scores.items()]),hide_index=True); st.caption("Self-assessment only; not a certification.")
    elif choice == modules[7]:
        subject=st.text_input("Subject","Your account update"); pre=st.text_input("Preheader","A clear summary"); body=st.text_area("Email body","Hello {{first_name}}, your update is ready."); checks={"Subject":bool(subject.strip()),"Preheader":bool(pre.strip()),"Personalisation token":"{{first_name}}" in body,"Alt text":st.checkbox("Images have alt text",True),"Preference link":st.checkbox("Preference link included",True),"Semantic structure":st.checkbox("Semantic headings and descriptive links",True)}; st.metric("Structure checks passed",f"{sum(checks.values())}/{len(checks)}"); st.dataframe(pd.DataFrame([{"Check":k,"Status":"PASS" if v else "REVIEW"} for k,v in checks.items()]),hide_index=True)
    elif choice == modules[8]:
        controls=["Workflow naming","Target mapping","Exclusion logic","Proofing","SPF/DKIM/DMARC alignment","Consent and suppression","Schedule and time zone","Rollback owner"]; results={x:st.selectbox(x,["Not checked","Pass","Review","Fail"],key="adobe_"+x) for x in controls}
        if st.button("Generate governance verdict",key="demo_adobe"):
            fails=sum(v=="Fail" for v in results.values()); gaps=sum(v!="Pass" for v in results.values()); (st.error if fails else st.warning if gaps else st.success)(f"{'BLOCK' if fails else 'HOLD' if gaps else 'READY FOR APPROVAL'} · {fails} failed · {gaps} not passed"); st.dataframe(pd.DataFrame([{"Control":k,"Result":v} for k,v in results.items()]),hide_index=True)
    elif choice == modules[9]:
        df=st.data_editor(pd.DataFrame([{"Record":"A-1001","Email":"alex@example.test","Consent":"Granted"},{"Record":"B-2004","Email":"alex@example.test","Consent":"Unknown"},{"Record":"C-3008","Email":"casey@example.test","Consent":"Withdrawn"}]),num_rows="dynamic",key="demo_c360")
        if st.button("Resolve synthetic identities",key="demo_c360_run"):
            norm=df.Email.fillna("").str.strip().str.lower(); dup=int((norm[norm!=""].value_counts()-1).clip(lower=0).sum()); st.metric("Potential duplicate records",dup); st.warning("Identity match does not imply activation permission. Exclude unknown and withdrawn consent.")
    elif choice == modules[10]:
        brief=st.text_area("Campaign brief","Increase repeat purchase among opted-in customers"); channels=st.multiselect("Channels",["Email","Push","SMS","In-app"],["Email","Push"])
        if st.button("Run specialist workflow",key="demo_agents"):
            st.dataframe(pd.DataFrame([{"Agent":a,"Output":b,"State":"SIMULATED · REVIEW REQUIRED"} for a,b in [("Strategy","Audience, objective and hypothesis"),("Content","Channel message variants"),("QA","Consent, links, exclusions and rendering"),("Analytics","Measurement and holdout plan")]]),hide_index=True); st.write({"brief":brief,"channels":channels}); st.warning("Human review required. Nothing is sent or published.")
    elif choice == modules[11]:
        checks=["Audience reconciled","Consent and suppression","Seed-list proof","Links and tracking","Dynamic content","Deliverability configuration","Schedule and time zone","Rollback owner"]; vals={x:st.checkbox(x,key="pre_"+x) for x in checks}
        if st.button("Run pre-flight",key="demo_preflight"):
            missing=[x for x,v in vals.items() if not v]; status="BLOCK" if len(missing)>=3 else "HOLD" if missing else "READY FOR APPROVAL"; (st.error if status=="BLOCK" else st.warning if status=="HOLD" else st.success)(f"{status} · {len(missing)} incomplete"); st.download_button("Download evidence CSV",pd.DataFrame([{"Control":k,"Passed":v} for k,v in vals.items()]).to_csv(index=False),"preflight-evidence.csv","text/csv")
    elif choice == modules[12]:
        entry=st.selectbox("Entry event",["Profile created","Purchase completed","Cart abandoned","Subscription renewed"]); branch=st.selectbox("Decision",["Consent granted?","Purchased in last 30 days?","VIP segment?","Channel available?"]); yes=st.selectbox("YES path",["Send onboarding","Wait and evaluate","Create service task","Exit journey"]); no=st.selectbox("NO path",["Exit journey","Wait for consent","Suppress"]); delay=st.number_input("Wait hours",0,720,24)
        if st.button("Build journey blueprint",key="demo_orch"):
            st.graphviz_chart(f'digraph G {{rankdir=LR; A[label="{entry}"]; B[shape=diamond,label="{branch}"]; C[label="{yes}"]; D[label="{no}"]; E[label="Wait {delay}h"]; A->B; B->C[label="YES"]; B->D[label="NO"]; C->E;}}'); st.success("Blueprint generated. Review consent, frequency caps and exit criteria.")
    elif choice == modules[13]:
        scenario=st.selectbox("Lead scenario",["Demo request","Content download","Returning visitor","Partner referral"]); fit=st.slider("Profile fit",0,100,72); engagement=st.slider("Engagement",0,100,64); consent=st.selectbox("Marketing consent",["Granted","Unknown","Withdrawn"]); score=round(.55*fit+.45*engagement); stage="MQL" if score>=70 else "Nurture" if score>=45 else "Early stage"; action="Sales follow-up" if score>=70 and consent=="Granted" else "Consent remediation" if consent!="Granted" else "Nurture"; a,b,c=st.columns(3); a.metric("Lead score",score); b.metric("Lifecycle",stage); c.metric("Next action",action); st.caption(f"{scenario} · synthetic scenario only. No Salesforce org is connected.")
    st.divider()
    st.caption("OPSFORGE Build Lab · Synthetic demonstration · No production integrations or external side effects.")



def render_friday_build_log():
    """Dated, evidence-labelled summary of Friday 27 November 2026 work."""
    st.markdown("## Friday Engineering Log")
    st.caption("27 November 2026 · OPSFORGE · CRM governance · Agent safety")
    st.info("This page mirrors the dated delivery record in the GitHub profile README. It distinguishes committed implementation from pending CI, draft reviews and unverified deployments.")
    st.markdown("### Delivery dashboard")
    a,b,c1,d=st.columns(4)
    a.metric("Workstreams", "4")
    b.metric("Resilience workspaces", "6")
    c1.metric("Agent Gate demo actions", "8")
    d.metric("Prototype source", "574 lines")
    st.divider()

    with st.expander("01 · OPSFORGE Signal → Execution v2", expanded=True):
        st.markdown("""
        **Delivered**
        - Public RSS intelligence intake and relevance scoring.
        - Specialist-agent routing with **Autonomous / Notify / Approve** classification.
        - Reviewer decisions, evidence capture, approvals and an auditable run ledger.
        - SQLite-backed execution/evidence ledger, tests, README and deployment guidance.
        - Follow-up fixes committed for tool-registry syntax and CI dependency installation.

        **Verification boundary:** implementation and fixes are committed. CI and Streamlit live-runtime/deployment verification were pending in the Friday update.
        """)
        st.markdown("[Open OPSFORGE repository](https://github.com/sghatge/opsforge) · [Signal pipeline source](https://github.com/sghatge/opsforge/blob/main/signal_pipeline.py)")

    with st.expander("02 · Resilience Command Centre v0.1", expanded=True):
        st.markdown("""
        **Delivered**
        - Standalone module with Streamlit app, README, requirements and Streamlit configuration.
        - Integrated module and navigation in OPSFORGE.
        - Six workspaces: **Overview, Live Signals, Vendor Risk, Continuity Builder, AI Exposure and Methodology**.
        - Resilience scoring tests and a dedicated GitHub Actions quality workflow.
        - Application dependencies updated for Requests, Pandas and Plotly.

        **Verification boundary:** source-level checks passed. GitHub Actions execution and live Streamlit runtime/deployment were not yet verified. Persistence, notifications, PDF reporting and approval/audit workflows remained future enhancements.
        """)
        st.markdown("[Open module source](https://github.com/sghatge/opsforge/tree/main/products/resilience-command-centre)")

    with st.expander("03 · ACC Agent Gate v2.1 hardening", expanded=True):
        st.markdown("""
        **Change set**
        - 15-second API timeout.
        - HTTP security regression tests.
        - Weekly Dependabot configuration.
        - Zero-cost deployment guide and README updates.
        - Five files changed, with 152 lines added.

        **Verification boundary:** submitted as a **draft pull request**. It was not merged or deployed; CI was pending. The previously passing baseline CI run is not evidence that this new draft change set passed.
        """)
        st.markdown("[Open ACC Agent Gate repository](https://github.com/sghatge/acc-agent-gate)")

    with st.expander("04 · OPSFORGE Agent Gate v2 prototype", expanded=True):
        st.markdown("""
        **Prototype capabilities**
        - 574-line runnable Streamlit prototype.
        - Eight gated actions with **ALLOW / DENY / ESCALATE** outcomes.
        - Human override, SHA-256 evidence, evidence log and deployment notes.

        **Verification boundary:** prototype code and documentation were prepared. This is not a claim of production deployment.
        """)
        st.markdown("[Open OPSFORGE repository](https://github.com/sghatge/opsforge)")

    st.divider()
    st.markdown("### Delivery and verification matrix")
    st.dataframe([
        {"Workstream":"Signal → Execution v2","Delivered":"RSS, scoring, routing, governance, evidence ledger","Verification":"CI and live app pending"},
        {"Workstream":"Resilience Command Centre","Delivered":"v0.1, six workspaces, tests and CI workflow","Verification":"Source checks passed; Actions/runtime pending"},
        {"Workstream":"ACC Agent Gate v2.1","Delivered":"Hardening change set and draft PR","Verification":"Not merged; CI pending; not deployed"},
        {"Workstream":"OPSFORGE Agent Gate v2","Delivered":"574-line interactive prototype","Verification":"Prototype prepared; production not claimed"},
    ], hide_index=True, use_container_width=True)
    st.markdown("### Engineering operating principles")
    st.markdown("""
    - **Fail closed:** consequential actions remain behind deterministic policy gates.
    - **Human accountability:** approvals and overrides are explicit and attributable.
    - **Evidence first:** decisions should be inspectable and auditable.
    - **Honest maturity labels:** a commit is not a CI pass; a CI pass is not a deployment; a demo is not production.
    - **Data safety:** public demonstrations use synthetic or sanitized data only.
    """)
    st.caption("Source of truth: Friday Build Log in the profile README and the linked repositories. Dates and verification states describe the Friday snapshot, not a live status check.")


FRIDAY_PROJECT_DETAILS = {
    "OPSFORGE": {
        "delivery": "Signal-to-Execution v2 and governed workspace integration",
        "items": ["RSS intelligence intake and relevance scoring", "Specialist-agent routing with Autonomous / Notify / Approve classification", "Reviewer decisions, approvals and auditable run ledger", "SQLite-backed evidence ledger, tests and deployment guidance"],
        "status": "Implementation and follow-up fixes committed; CI and live runtime verification were pending in the Friday snapshot.",
        "links": ["https://github.com/sghatge/opsforge"]
    },
    "Signal → Execution": {
        "delivery": "Signal pipeline hardening",
        "items": ["RSS intake and relevance scoring", "Specialist routing and governance classification", "Reviewer decision and evidence capture", "SQLite-backed execution/evidence ledger", "Tool-registry syntax and CI dependency fixes committed"],
        "status": "Code fixes committed; CI and Streamlit runtime/deployment verification pending in the Friday snapshot.",
        "links": ["https://github.com/sghatge/opsforge"]
    },
    "Resilience Command Centre": {
        "delivery": "v0.1 integrated module",
        "items": ["Overview", "Live Signals", "Vendor Risk", "Continuity Builder", "AI Exposure", "Methodology", "Scoring tests and GitHub Actions quality workflow"],
        "status": "Source-level checks passed. GitHub Actions execution and live deployment were not yet verified. Persistence, notifications, PDF reporting and approval/audit workflows remain future enhancements.",
        "links": ["https://github.com/sghatge/opsforge/tree/main/products/resilience-command-centre"]
    },
    "ACC Agent Gate": {
        "delivery": "v2.1 hardening change set",
        "items": ["15-second API timeout", "HTTP security regression tests", "Weekly Dependabot configuration", "Zero-cost deployment guide and README updates", "Five files changed; 152 lines added"],
        "status": "Draft pull request; not merged or deployed. CI for the draft change set was pending in the Friday snapshot.",
        "links": ["https://github.com/sghatge/acc-agent-gate"]
    },
    "OPSFORGE Agent Gate v2": {
        "delivery": "574-line interactive Streamlit prototype",
        "items": ["Eight gated actions", "ALLOW / DENY / ESCALATE policy outcomes", "Human override", "SHA-256 evidence and evidence log", "Deployment notes"],
        "status": "Prototype prepared. Production deployment is not claimed.",
        "links": ["https://github.com/sghatge/opsforge"]
    }
}



PROJECT_DEMO_MAP = {
    "OPSFORGE": "OPSFORGE Control Plane",
    "Signal → Execution": "Signal → Execution",
    "Resilience Command Centre": "Resilience Command Centre",
    "ACC Agent Gate": "ACC Agent Gate",
    "AJO Journey Time Machine": "AJO Journey Time Machine",
    "CampaignPulse AI": "CampaignPulse AI",
    "AI Readiness Calculator": "AI Readiness Calculator",
    "Email 2030 Showcase": "Email 2030 Showcase",
    "Adobe Campaign v8 Governance": "Adobe Campaign v8 Governance",
    "Customer 360 Intelligence": "Customer 360 Intelligence",
    "Digital Marketing AI Agents": "Digital Marketing AI Agents",
    "Campaign v8 Pre-flight Agent": "Campaign v8 Pre-flight Agent",
    "AJO Journey Orchestration Lab": "AJO Journey Orchestration Lab",
    "Salesforce CRM AI Lab": "Salesforce CRM AI Lab",
    "OPSFORGE Agent Gate v2": "OPSFORGE Control Plane"
}


def _render_project_interactive_demo(selected):
    """Render the matching local, synthetic-data demo directly on its project page."""
    module = PROJECT_DEMO_MAP.get(selected)
    if not module:
        st.info("This project currently has a repository or external preview link, but no dedicated in-page interactive demo is wired yet.")
        return
    st.markdown("### Try the interactive demo")
    st.caption(f"Embedded Build Lab module: {module} · synthetic inputs only · no production actions")
    if selected in ("OPSFORGE", "OPSFORGE Agent Gate v2"):
        risk = st.selectbox("Risk tier", ["Low", "Moderate", "High", "Critical"], key=f"{selected}_risk")
        action = st.selectbox("Requested action", ["Read-only", "Internal draft", "Internal update", "External customer action"], key=f"{selected}_action")
        sensitive = st.checkbox("Sensitive data involved", key=f"{selected}_sensitive")
        approver = st.checkbox("Named approver available", value=True, key=f"{selected}_approver")
        if st.button("Evaluate governed action", key=f"{selected}_evaluate"):
            blocked = risk == "Critical" or (sensitive and action == "External customer action")
            hold = not blocked and (risk == "High" or action == "External customer action" or not approver)
            verdict = "DENY" if blocked else "ESCALATE" if hold else "ALLOW"
            (st.error if blocked else st.warning if hold else st.success)(verdict)
            st.json({"project": selected, "decision": verdict, "risk": risk, "action": action, "human_approval_required": hold, "external_action_executed": False})
    elif selected == "Signal → Execution":
        signal = st.text_area("Incoming signal", "Campaign workflow failure after a platform change", key="signal_detail_text")
        relevance = st.slider("Relevance", 0, 100, 80, key="signal_detail_relevance")
        confidence = st.slider("Evidence confidence", 0, 100, 75, key="signal_detail_confidence")
        impact = st.selectbox("Impact", ["Low", "Medium", "High", "Critical"], key="signal_detail_impact")
        if st.button("Score and route signal", key="signal_detail_run"):
            score = round(.45 * relevance + .35 * confidence + .2 * {"Low": 20, "Medium": 45, "High": 75, "Critical": 100}[impact])
            st.metric("Priority score", f"{score}/100")
            st.write("Suggested route:", "Incident owner" if impact in ("High", "Critical") else "Operations analyst")
            st.warning("Human review required" if score >= 55 else "Queue for later review")
            st.caption("Simulation only. No ticket or external action is created.")
    elif selected == "Resilience Command Centre":
        service = st.selectbox("Service", ["Campaign deployment", "Identity service", "Journey orchestration", "Reporting pipeline"], key="res_service")
        scenario = st.selectbox("Scenario", ["Region outage", "Credential compromise", "Data delay", "Third-party outage"], key="res_scenario")
        rto = st.number_input("RTO (hours)", 1, 168, 4, key="res_rto")
        rpo = st.number_input("RPO (hours)", 0, 72, 1, key="res_rpo")
        tested = st.checkbox("Recovery plan tested in last 90 days", key="res_tested")
        if st.button("Assess resilience", key="res_run"):
            score = max(0, 100 - rto * 2 - rpo * 3 + (15 if tested else 0))
            st.metric("Illustrative readiness", f"{score}/100")
            st.write({"service": service, "scenario": scenario, "RTO_hours": rto, "RPO_hours": rpo})
            (st.success if tested else st.warning)("Recovery evidence recorded" if tested else "Recovery test gap")
    elif selected == "ACC Agent Gate":
        campaign = st.text_input("Campaign", "Spring retention", key="acc_detail_campaign")
        audience = st.number_input("Audience", 0, 10000000, 25000, key="acc_detail_audience")
        consent = st.selectbox("Consent", ["Passed", "Not run", "Failed"], key="acc_detail_consent")
        qa = st.selectbox("QA", ["Passed", "Warnings", "Failed"], key="acc_detail_qa")
        approval = st.selectbox("Approval", ["Approved", "Pending", "Rejected"], key="acc_detail_approval")
        if st.button("Evaluate campaign gate", key="acc_detail_run"):
            blocked = consent == "Failed" or qa == "Failed" or approval == "Rejected"
            hold = not blocked and (consent != "Passed" or qa != "Passed" or approval != "Approved" or audience == 0)
            verdict = "BLOCK" if blocked else "HOLD FOR HUMAN APPROVAL" if hold else "READY FOR HUMAN RELEASE"
            (st.error if blocked else st.warning if hold else st.success)(verdict)
            st.write({"campaign": campaign, "audience": audience, "verdict": verdict, "send_executed": False})
    elif selected == "OPSFORGE Agent Gate v2":
        st.caption("Eight-action policy-gate prototype is represented here by a focused decision simulation.")
        action = st.selectbox("Agent action", ["Read customer profile", "Draft campaign", "Update internal record", "Export audience", "Schedule campaign", "Send customer message", "Change consent", "Delete customer data"], key="agv2_action")
        risk = st.selectbox("Policy risk", ["Low", "Medium", "High", "Critical"], key="agv2_risk")
        approval = st.selectbox("Human approval", ["Not required", "Pending", "Approved", "Rejected"], key="agv2_approval")
        if st.button("Run Agent Gate decision", key="agv2_run"):
            consequential = action in ["Export audience", "Schedule campaign", "Send customer message", "Change consent", "Delete customer data"]
            denied = risk == "Critical" or approval == "Rejected"
            escalated = not denied and (risk == "High" or (consequential and approval != "Approved"))
            verdict = "DENY" if denied else "ESCALATE" if escalated else "ALLOW"
            (st.error if denied else st.warning if escalated else st.success)(verdict)
            st.json({"action": action, "risk": risk, "approval": approval, "decision": verdict, "executed": False, "evidence": "SIMULATED"})
    else:
        st.info(f"Open the Demo Studio and select **{module}** for the full interactive workflow.")
        if st.button("Open matching module in Demo Studio", key=f"open_demo_{selected}"):
            st.session_state["module_demo_choice"] = module
            st.session_state["project_demo_launch"] = True
            st.rerun()



def _render_project_detail(selected):
    p = next(item for item in PROJECTS if item["name"] == selected)
    st.markdown(f"## {p['name']}")
    st.caption("Project detail · enterprise problem · implementation evidence · delivery maturity")
    st.markdown(image_html(p["image"], p["name"] + " bespoke project artwork"), unsafe_allow_html=True)
    st.markdown(f"**{p['family']}** · {p['stage']}")
    st.markdown("### Enterprise problem")
    st.write(p["problem"])
    st.markdown("### What the build demonstrates")
    st.write(p["proof"])
    friday = FRIDAY_PROJECT_DETAILS.get(selected)
    if friday:
        st.divider()
        st.markdown("### Friday delivery record · 27 November 2026")
        st.markdown(f"**Delivery:** {friday['delivery']}")
        for item in friday["items"]:
            st.markdown(f"- {item}")
        st.warning(friday["status"])
    st.divider()
    _render_project_interactive_demo(selected)
    st.markdown("### Project links")
    st.markdown(f"- [Source repository]({p['repo']})")
    st.markdown(f"- [External demo / project preview]({p['demo']})")
    st.caption("The embedded interaction is a synthetic local simulation. External links open the separately hosted project. A source repository, prototype or preview is not automatically a production deployment.")


def render_project_detail():
    st.markdown("## Project Detail Index")
    st.caption("Choose any build from the portfolio to inspect its individual project profile.")
    selected = st.selectbox("Select a project", [p["name"] for p in PROJECTS], key="detail_project")
    _render_project_detail(selected)


def render_opsforge_project():
    _render_project_detail("OPSFORGE")


def render_signal_project():
    _render_project_detail("Signal → Execution")


def render_resilience_project():
    _render_project_detail("Resilience Command Centre")


def render_acc_gate_project():
    _render_project_detail("ACC Agent Gate")


def render_agent_gate_v2_project():
    _render_project_detail("OPSFORGE Agent Gate v2")




PAGES = [
    st.Page(render_module_demos, title="Interactive Module Demos", icon="🧪"),
    st.Page(render_portfolio, title="Build portfolio", icon="🚀", default=True),
    st.Page(render_project_detail, title="Project detail pages", icon="🗂️"),
    st.Page(render_opsforge_project, title="OPSFORGE", icon="⚙️"),
    st.Page(render_signal_project, title="Signal → Execution", icon="📡"),
    st.Page(render_resilience_project, title="Resilience Command Centre", icon="🧯"),
    st.Page(render_acc_gate_project, title="ACC Agent Gate", icon="🛡️"),
    st.Page(render_agent_gate_v2_project, title="Agent Gate v2", icon="🔐"),
    st.Page(render_concepts, title="Concept gallery", icon="✨"),
    st.Page(render_research, title="Research radar", icon="🧠"),
    st.Page(render_evaluate, title="Evaluate a concept", icon="🧪"),
    st.Page(render_linkedin_studio, title="LinkedIn studio", icon="📣"),
    st.Page(render_friday_build_log, title="Friday Build Log", icon="🗓️"),
]

st.sidebar.markdown("### ⚙️ OPSFORGE")
st.sidebar.caption("AI Build Lab · Engineering, evaluation and governance")
navigation = st.navigation(PAGES)
navigation.run()

st.divider()
st.markdown("**OPSFORGE AI BUILD LAB** · Independent prototypes. Synthetic-data-first demonstrations. Evidence before claims.")
st.markdown("[GitHub profile](https://github.com/sghatge) · [Portfolio](https://github.com/sghatge/sghatge) · [OPSFORGE](https://github.com/sghatge/opsforge)")
