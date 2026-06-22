from pathlib import Path

from pydantic import BaseModel, Field


class TestCase(BaseModel):
    test_case_id: str = Field(description="Unique test case identifier")
    category: str = Field(description="Test category within the section")
    endpoint_or_operation: str = Field(description="Endpoint path or named operation under test")
    preconditions: list[str] = Field(default_factory=list, description="Preconditions that must be true before execution")
    test_data: list[str] = Field(default_factory=list, description="Concrete field/value pairs or payload fragments used in the test")
    steps: list[str] = Field(default_factory=list, description="Ordered execution steps")
    expected_result: str = Field(description="Single falsifiable expected outcome")
    specification_traceability: list[str] = Field(default_factory=list, description="Mapped acceptance criteria and API rules")


class TestSuiteOutput(BaseModel):
    positive_cases: list[TestCase] = Field(default_factory=list)
    negative_cases: list[TestCase] = Field(default_factory=list)
    boundary_edge_cases: list[TestCase] = Field(default_factory=list)


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _render_list(items: list[str]) -> str:
    if not items:
        return "- None"
    return "\n".join(f"- {item}" for item in items)


def _render_case(case: TestCase) -> str:
    return "\n".join(
        [
            f"### {case.test_case_id}: {case.category}",
            f"Endpoint or Operation: {case.endpoint_or_operation}",
            "Preconditions:",
            _render_list(case.preconditions),
            "Test Data:",
            _render_list(case.test_data),
            "Steps:",
            _render_list(case.steps),
            f"Expected Result: {case.expected_result}",
            "Specification Traceability:",
            _render_list(case.specification_traceability),
            "",
        ]
    )


def render_test_suite_markdown(title: str, suite: TestSuiteOutput) -> str:
    sections = [
        ("Positive Cases", suite.positive_cases),
        ("Negative Cases", suite.negative_cases),
        ("Boundary Edge Cases", suite.boundary_edge_cases),
    ]
    parts = [f"# {title}", ""]
    for heading, cases in sections:
        parts.append(f"## {heading}")
        parts.append("")
        if not cases:
            parts.append("No test cases generated.")
            parts.append("")
            continue
        for case in cases:
            parts.append(_render_case(case))
    return "\n".join(parts).strip() + "\n"


def _coerce_suite(task_output) -> TestSuiteOutput:
    if getattr(task_output, "pydantic", None) is not None:
        return TestSuiteOutput.model_validate(task_output.pydantic.model_dump())
    if getattr(task_output, "json_dict", None) is not None:
        return TestSuiteOutput.model_validate(task_output.json_dict)
    return TestSuiteOutput.model_validate_json(str(task_output))


def _write_suite(task_output, output_name: str, title: str) -> None:
    suite = _coerce_suite(task_output)
    output_path = _project_root() / output_name
    output_path.write_text(render_test_suite_markdown(title, suite), encoding="utf-8")


def write_test_suite_markdown(task_output) -> None:
    _write_suite(task_output, "test_suite.md", "Test Suite")


def write_revised_test_suite_markdown(task_output) -> None:
    _write_suite(task_output, "revised_test_suite.md", "Revised Test Suite")