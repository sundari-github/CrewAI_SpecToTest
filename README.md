# SpecToTestCrew

An AI-powered multi-agent system that automatically converts API specifications and user stories into comprehensive, production-ready test suites using [CrewAI](https://crewai.com).

## 🎯 Project Overview

**SpecToTestCrew** bridges the gap between business requirements and QA automation. Given an API specification (PDF) and a user story brief, a coordinated team of AI agents collaboratively generates:

- **Elaborated User Stories** — Technically grounded requirements with concrete endpoint, field, and validation details
- **Acceptance Criteria** — Detailed Given-When-Then specifications covering happy paths, validation rules, error scenarios, and edge cases
- **Test Suites** — Field-level test cases with preconditions, test data, execution steps, and expected results
- **Audit Reports** — Coverage analysis identifying missing tests and specification gaps

All outputs are **traceable, specific, and implementation-ready** — no vague placeholders or generic templates.

## 🚀 Quick Start

### Prerequisites

- Python 3.10–3.13
- OpenAI API key (GPT-4o or GPT-5.4)
- [UV](https://docs.astral.sh/uv/) package manager (or pip)

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd spec_to_test_crew
   ```

2. **Install dependencies using UV (recommended):**
   ```bash
   uv sync
   ```
   
   Or with pip:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1  # Windows
   source .venv/bin/activate   # macOS/Linux
   pip install -e .
   ```

3. **Configure environment:**
   Create a `.env` file in the project root and add:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Add API Specification:**
   Place your API specification PDF in `knowledge/` folder. The system automatically loads the first PDF found.

### Usage

Run the crew with a user story brief:

```bash
uv run run_crew "As a user, I want to create a new document with metadata so that I can organize my files"
```

The crew will:
1. Load the API spec from `knowledge/`
2. Elaborate the user story with technical endpoint details
3. Generate detailed acceptance criteria
4. Create a comprehensive test suite
5. Review and audit the test suite for gaps
6. Output all artifacts to the terminal and working directory

**Output files:**
- Elaborated user story
- Acceptance criteria
- Initial test suite
- Audit report
- Revised test suite with gap fixes

## 🤖 Agent Architecture

The crew consists of 4 specialized agents working in sequence:

### 1. **Requirements Analyst** (GPT-4o)
**Role:** Senior Requirements Analyst  
**Goal:** Transform rough user stories into technically grounded agile user stories  
**Key Tasks:**
- Extract exact endpoints, methods, and request/response fields from the API spec
- Identify validation rules, dependencies, and failure conditions
- Call out ambiguities instead of making assumptions
- Produce output concrete enough for downstream teams without guessing

**Output:** Elaborated user story with sections for endpoint inventory, payload details, validation rules, and assumptions

---

### 2. **QA Lead** (GPT-4o)
**Role:** Integration QA Lead  
**Goal:** Convert user stories into thorough, non-generic acceptance criteria  
**Key Tasks:**
- Write detailed Given-When-Then (Gherkin) acceptance criteria
- Cover happy paths, validation behavior, error handling, auth failures, and edge cases
- Group criteria by behavior area for test design
- Reference concrete API behaviors (required fields, invalid formats, status codes)

**Output:** Structured markdown acceptance criteria grouped by category (Happy Path, Validation, Error Handling, Authorization, Boundary Cases)

---

### 3. **Test Engineer** (GPT-5.4)
**Goal:** Generate a detailed, implementation-ready test suite  
**Key Tasks:**
- Map each acceptance criterion to concrete test cases
- Create positive cases (happy path), negative cases (validation/error), and edge cases
- Include realistic preconditions, representative test data, and precise expected results
- Use exact field names and values — no generic placeholders like "valid payload"
- Aim for materially complete coverage (typically 12+ test cases per feature)

**Output:** Markdown test suite with test case details: ID, category, endpoint, preconditions, test data, steps, expected result, and traceability

---

### 4. **Test Coverage Reviewer** (GPT-5.4)
**Role:** Test Coverage Reviewer  
**Goal:** Audit the test suite for completeness and specificity  
**Key Tasks:**
- Check whether every requirement, field validation, status code, and edge case is covered
- Identify missing coverage, vague cases, and weak traceability
- Flag generic placeholders and multi-outcome rows
- Audit without rewriting — provide actionable gap report

**Output:** Audit report with sections: Coverage Summary, Missing Coverage, Weak Cases, Traceability Gaps, High-Priority Additions, and Overall Verdict

---

### 5. **Test Engineer (Revision)** (GPT-5.4)
**Goal:** Revise the test suite based on audit findings  
**Key Tasks:**
- Fix gaps identified by the reviewer
- Add missing test cases
- Replace vague rows with exact field names and values
- Strengthen specification traceability
- Stay strictly within scope of the acceptance criteria

**Output:** Revised and complete test suite resolving all high-priority gaps

## 📁 Project Structure

```
spec_to_test_crew/
├── README.md                        # This file
├── AGENTS.md                        # CrewAI reference guide (keep updated)
├── pyproject.toml                   # Project config and dependencies
├── .env                             # Environment variables (not in git)
├── .gitignore                       # Git ignore rules
├── knowledge/                       # API specification documents
│   ├── user_preference.txt          # Custom system prompts (optional)
│   └── *.pdf                        # API specification PDFs
├── src/spec_to_test_crew/
│   ├── main.py                      # Entry point — loads PDF and runs crew
│   ├── crew.py                      # Crew configuration and initialization
│   ├── __init__.py
│   ├── config/
│   │   ├── agents.yaml              # Agent definitions and LLM models
│   │   └── tasks.yaml               # Task descriptions and expected outputs
│   └── tools/
│       ├── custom_tool.py           # Custom tools for agents
│       └── __init__.py
└── tests/                           # Test files (if any)
```

## 🔧 Configuration

### Agents Configuration (`src/spec_to_test_crew/config/agents.yaml`)

Each agent is defined with:
- **role** — Job title/responsibility
- **goal** — High-level objective
- **backstory** — System prompt giving context and style
- **llm** — Model to use (e.g., `openai/gpt-4o`, `openai/gpt-5.4`)

**To use a different LLM model:**
```yaml
requirements_analyst:
  llm: openai/gpt-4-turbo  # or any supported model
```

### Tasks Configuration (`src/spec_to_test_crew/config/tasks.yaml`)

Each task specifies:
- **description** — Detailed instructions for the agent
- **expected_output** — Format and structure of the output
- **agent** — Which agent performs this task

**Variables** available in descriptions:
- `{user_story_brief}` — User input
- `{api_specification}` — Extracted PDF text

## 📝 How to Use the Output

### 1. **User Story**
Use this as your formal requirement document. Share with stakeholders and product managers.

### 2. **Acceptance Criteria**
Input these into your BDD/Gherkin testing framework (Cucumber, SpecFlow, pytest-bdd).

### 3. **Test Suite**
Use the test cases as a basis for:
- **Manual Testing:** Follow preconditions and steps, verify expected results
- **Automated Testing:** Map test cases to Selenium, API testing frameworks (Postman, REST Assured, pytest)
- **Test Planning:** Prioritize high-risk scenarios and boundary cases

### 4. **Audit Report**
If high-priority gaps remain:
- Run the crew again with a refined user story
- Add custom acceptance criteria to fill specific gaps
- Update the API spec if it's incomplete

## 🛠️ Development & Customization

### Add a New Agent

1. Add agent definition to `config/agents.yaml`
2. Add task definition to `config/tasks.yaml`
3. Reference the agent in `crew.py`
4. Add a corresponding method in the `Crew` class

### Add Custom Tools

1. Create a tool in `src/spec_to_test_crew/tools/custom_tool.py`
2. Import and add to agent in `crew.py`
3. Reference in task description if needed

### Modify API Spec Loading

Edit `src/spec_to_test_crew/main.py`:
- Change `knowledge_dir.glob("*.pdf")` to support multiple PDFs or other formats
- Add preprocessing for non-PDF specs (e.g., JSON, YAML)

### Adjust LLM Models

Edit `config/agents.yaml` to use different models or providers:
```yaml
llm: openai/gpt-4o           # OpenAI GPT-4o
llm: openai/gpt-4-turbo      # OpenAI GPT-4 Turbo
llm: anthropic/claude-opus   # Anthropic Claude (if configured)
```

## 📦 Dependencies

- **crewai[tools]==1.14.5** — CrewAI framework with built-in tools
- **PyPDF2** — PDF text extraction
- **python-dotenv** — Environment variable management
- **openai** — OpenAI API client (included with crewai)

See `pyproject.toml` for the complete list.

## 🐛 Troubleshooting

### "No PDF found in knowledge/ folder"
**Solution:** Place your API specification PDF in the `knowledge/` directory.

### "Module 'crewai' not found"
**Solution:** Install dependencies:
```bash
uv sync
# or
pip install -e .
```

### "OPENAI_API_KEY not found"
**Solution:** Add your API key to `.env`:
```
OPENAI_API_KEY=sk-...
```

### "LLM returned incomplete output"
**Solution:** 
- Check OpenAI API account for rate limits
- Try with a simpler user story
- Increase token limits in `config/agents.yaml` if supported

### Too many generic test cases
**Solution:**
- Make the user story more specific
- Ensure the API spec is detailed and includes all field constraints
- Run the crew again and provide feedback on the audit report

## 📚 Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewai)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Gherkin/BDD Guide](https://cucumber.io/docs/gherkin/)

## 📄 License

[Add your license here]

## 👥 Contributing

[Add contribution guidelines here] 
