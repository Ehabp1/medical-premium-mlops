from pydantic import BaseModel, Field

class PatientData(BaseModel):
    Age: int = Field(ge=0, le=120, examples=[45])
    Diabetes: int = Field(ge=0, le=1, examples=[0])
    BloodPressureProblems: int = Field(ge=0, le=1, examples=[0])
    AnyTransplants: int = Field(ge=0, le=1, examples=[0])
    AnyChronicDiseases: int = Field(ge=0, le=1, examples=[0])
    Height: int = Field(gt=0, examples=[170], description="cm")
    Weight: int = Field(gt=0, examples=[70], description="kg")
    KnownAllergies: int = Field(ge=0, le=1, examples=[0])
    HistoryOfCancerInFamily: int = Field(ge=0, le=1, examples=[0])
    NumberOfMajorSurgeries: int = Field(ge=0, examples=[0])