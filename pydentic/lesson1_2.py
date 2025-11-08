from enum import StrEnum
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TestType(StrEnum):
    BLOOD = "blood"
    URINE = "urine"
    XRAY = "xray"
    MRI = "mri"

class LabTestRequest(BaseModel):
    patient_id: int
    test_type: TestType
    test_date: datetime
    notes: Optional[str] = None
