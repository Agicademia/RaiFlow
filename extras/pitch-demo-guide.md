# RaiFlow Live Demo Guide: The "Zero-to-Compliant" Pitch

During your pitch, investors want to see the "magic" happen live. You have about **3 minutes** to prove that RaiFlow takes a completely ignorant, unregulated AI application and forces it through an EU AI Act compliance gate.

Follow this exact script for maximum impact.

---

### Step 1: The Setup (Before the meeting starts)
*   Make sure you have your terminal open and internet connected.
*   Make sure Ollama is running in the background if you plan to do the semantic LLM checks (`ollama serve`).

### Step 2: The Pitch Dialog & Execution

**You:** *"Investors, right now, if a developer builds an AI application and wants to deploy it, they have no idea if they are about to incur a €35 million fine under the EU AI Act. Let me show you how RaiFlow solves this in 60 seconds."*

**Action (In Terminal):** Clone a random, popular AI repo from GitHub. (We will use a simple Langchain template).
```bash
# Clone a standard RAG template
git clone https://github.com/langchain-ai/rag-chroma.git my-pitch-demo
cd my-pitch-demo
```

**You:** *"This is a standard AI application fresh off the internet. It has zero compliance scaffolding. The developer is about to push this to production. But their company has mandated RaiFlow."*

**Action (In Terminal):** Install RaiFlow.
```bash
pip install raiflow
```

### Step 3: The "Magic" Initialization

**You:** *"Instead of spending 4 weeks bringing in legal consultants, the developer just types one command."*

**Action (In Terminal):** Run the init command.
```bash
raiflow init
```
*(Point out what happens on the screen)*: 
*"RaiFlow just scanned their entire Python codebase. It detected LangChain. It inferred this is a High-Risk system. And most importantly, it automatically generated the compliance manifest and the GitHub Actions CI/CD blocker."*

**Action (In Terminal):** Show the generated file briefly.
```bash
cat raiflow.yaml
```
**You:** *"This YAML file is the bridge. It translates abstract EU Law into developer variables."*

### Step 4: The Immediate Failure (The "Catch")

**You:** *"The developer tries to push their code. Watch what the RaiFlow CI/CD gate does."*

**Action (In Terminal):** Run the static check.
```bash
raiflow check --stage ci --no-dashboard
```

**The Result:** The terminal will light up with red `[FAIL]` markers.
**You:** *"RaiFlow caught it. The deployment is blocked. Why? Because Article 9 requires a Risk Assessment document, and Article 14 requires human override endpoints in the code. This app has neither. We just saved the company from a massive liability."*

### Step 5: The Fix & The Real-Time Dashboard

**You:** *"Instead of guessing what to do, RaiFlow tells the developer exactly how to fix it via 'Remediation Hints'. For this demo, let's open the live dashboard to see the compliance health of this repository."*

**Action (In Terminal):** Run the dashboard command.
```bash
raiflow check --stage ci 
```
*(This will automatically open the browser to `localhost:8000`)*.

**You:** *(Sharing your browser screen)* *"Here is the live Governance Dashboard. Legal leaders can see that this repository is currently at 'High Risk'. If we had configured our semantic LLM checks, RaiFlow would have actually read their internal documentation and graded it against the EU statutory text in real-time."*

### Step 6: The "Drop the Mic" Closing

**You:** *"This is what Compliance-as-Code looks like. We aren't selling a pretty spreadsheet for lawyers to look at next year. We are selling a cryptographic, deterministic gate that prevents illegal AI models from ever touching a production server. That is RaiFlow."*

---

### Tips for this Demo
1.  **Rehearse this twice.** You want to type the commands seamlessly without looking at your notes. 
2.  **Keep it moving.** Don't wait for things to load silently; keep talking over the installation bars.
3.  **If something breaks:** If the internet drops or `pip` is slow, immediately pivot to: *"And this is exactly why we built RaiFlow to run completely locally if needed—no API dependencies required."*
