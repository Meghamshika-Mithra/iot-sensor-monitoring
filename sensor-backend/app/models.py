from pydantic import BaseModel, Field


class SensorReading(BaseModel):
    """Schema for incoming sensor data from ESP32 / simulator."""
    sensor_id:   str   = Field(..., json_schema_extra={"example": "sensor_01"})
    temperature: float = Field(..., json_schema_extra={"example": 25.4})
    humidity:    float = Field(..., json_schema_extra={"example": 60.2})
