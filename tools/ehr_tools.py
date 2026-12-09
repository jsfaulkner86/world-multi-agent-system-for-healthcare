"""ehr_tools.py — Higher-level EHR tools that aggregate FHIR resources."""

from crewai.tools import tool
from loguru import logger
from tools.fhir_tools import get_patient, get_observations


@tool
def get_patient_summary(patient_id: str) -> dict:
    """Retrieve a full patient summary including demographics and recent vitals."""
    logger.info(f"Building patient summary for: {patient_id}")
    patient = get_patient.run(patient_id=patient_id)
    vitals = get_observations.run(patient_id=patient_id, category="vital-signs")
    labs = get_observations.run(patient_id=patient_id, category="laboratory")

    return {
        "patient": patient,
        "vitals": vitals,
        "labs": labs,
    }
