from typing import Any, ClassVar

from pydantic import BaseModel, ConfigDict, Field
from pydantic.types import NonNegativeFloat


class Constraints(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(validate_assignment=True)
    max_airmass: float = Field(default=1.6, gt=0, le=25.0)
    max_lunar_distance: float = Field(default=30.0, ge=0, le=180.0)
    max_lunar_phase: float = Field(default=1.0, gt=0, le=1.0)
    max_seeing: NonNegativeFloat | None = None
    """Maximum acceptable seeing"""
    min_transparency: float | None = None
    """Minimum acceptable transparency"""
    extra_params: dict[Any, Any] = {}
