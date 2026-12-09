"""test_agents.py — Unit tests for all agents."""

import pytest
from unittest.mock import MagicMock, patch
from crewai import LLM, BaseLLM
from crewai.tools import BaseTool
from agents.triage_agent import TriageAgent
from agents.clinical_agent import ClinicalAgent
from agents.compliance_agent import ComplianceAgent
from memory.shared_memory import SharedMemory
from tools.analytics_tools import analyze_patient_risk


@pytest.fixture
def mock_llm():
    # CrewAI 1.x accepts only its own LLM type (or a model name). Building it makes no network call.
    return LLM(model="gpt-4o", api_key="placeholder-not-a-real-key")


def test_triage_agent_initializes(mock_llm):
    agent = TriageAgent(llm=mock_llm)
    assert agent.agent is not None
    assert agent.agent.role == "Clinical Triage Specialist"


def test_clinical_agent_initializes(mock_llm):
    agent = ClinicalAgent(llm=mock_llm)
    assert agent.agent is not None
    assert agent.agent.role == "Clinical Decision Support Specialist"


def test_compliance_agent_initializes(mock_llm):
    agent = ComplianceAgent(llm=mock_llm)
    assert agent.agent is not None
    assert agent.agent.role == "Healthcare Compliance Officer"


def test_shared_memory_store_retrieve():
    mem = SharedMemory()
    mem.store("PATIENT-001", {"result": "test"})
    result = mem.retrieve("PATIENT-001")
    assert result == {"result": "test"}


def test_shared_memory_delete():
    mem = SharedMemory()
    mem.store("KEY", "value")
    mem.delete("KEY")
    assert mem.retrieve("KEY") is None


def test_analyze_patient_risk_high():
    data = {"age": 67, "chief_complaint": "chest pain with shortness of breath"}
    result = analyze_patient_risk.run(patient_data=data)
    assert result["risk_level"] == "HIGH"
    assert result["risk_score"] >= 5


def test_analyze_patient_risk_low():
    data = {"age": 25, "chief_complaint": "mild headache"}
    result = analyze_patient_risk.run(patient_data=data)
    assert result["risk_level"] == "LOW"


def test_coordinator_builds_all_agents():
    """Regression: the coordinator handed a LangChain model to CrewAI 1.x, which crashed at start-up."""
    from agents.coordinator_agent import CoordinatorAgent

    coordinator = CoordinatorAgent()
    assert isinstance(coordinator.llm, BaseLLM)  # LLM(...) returns a provider-specific BaseLLM
    assert coordinator.ehr.agent.role


def test_ehr_agent_gets_crewai_tools(mock_llm):
    """Regression: CrewAI 1.x rejects LangChain tools on an Agent."""
    from agents.ehr_agent import EHRAgent

    agent = EHRAgent(llm=mock_llm)
    assert agent.agent.tools
    assert all(isinstance(t, BaseTool) for t in agent.agent.tools)


def test_patient_summary_combines_patient_vitals_and_labs():
    """Regression: the summary tool called the FHIR tools as plain functions, which tools don't allow."""
    from tools.ehr_tools import get_patient_summary

    response = MagicMock()
    response.json.side_effect = [{"resourceType": "Patient"}, {"vitals": True}, {"labs": True}]
    with patch("tools.fhir_tools._get_auth_headers", return_value={}), \
         patch("tools.fhir_tools.httpx.get", return_value=response) as get:
        summary = get_patient_summary.run(patient_id="P-001")
    assert summary == {"patient": {"resourceType": "Patient"}, "vitals": {"vitals": True}, "labs": {"labs": True}}
    assert get.call_count == 3
