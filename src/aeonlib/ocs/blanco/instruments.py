# ruff: noqa: F401
# This file is generated automatically and should not be edited by hand.

from typing import Any, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.types import NonNegativeInt, PositiveInt

from aeonlib.models import TARGET_TYPES
from aeonlib.ocs.target_models import Constraints
from aeonlib.ocs.config_models import Roi


class BlancoDecamConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    detector_centering: Literal['central_gap', 'N4', 'S4'] = Field(
        default='central_gap',
        description='Which detector to center target on',
    )


class BlancoDecamOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    filter: Literal["r", "g", "i", "z", "u"]


class BlancoDecamGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoDecamAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["OFF"] = "OFF"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoDecamConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["default"] = "default"
    rois: list[Roi] | None = None
    optical_elements: BlancoDecamOpticalElements


class BlancoDecam(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["EXPOSE"]
    instrument_type: Literal["BLANCO_DECAM"] = "BLANCO_DECAM"
    repeat_duration: NonNegativeInt | None = None
    extra_params: BlancoDecamConfigExtraParams = Field(default_factory=BlancoDecamConfigExtraParams)
    instrument_configs: list[BlancoDecamConfig] = []
    acquisition_config: BlancoDecamAcquisitionConfig
    guiding_config: BlancoDecamGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = BlancoDecamConfig
    guiding_config_class: ClassVar = BlancoDecamGuidingConfig
    acquisition_config_class: ClassVar = BlancoDecamAcquisitionConfig
    optical_elements_class: ClassVar = BlancoDecamOpticalElements


class BlancoDecamTooConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    detector_centering: Literal['central_gap', 'N4', 'S4'] = Field(
        default='central_gap',
        description='Which detector to center target on',
    )


class BlancoDecamTooOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    filter: Literal["r", "g", "i", "z", "u"]


class BlancoDecamTooGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoDecamTooAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["OFF"] = "OFF"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoDecamTooConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["default"] = "default"
    rois: list[Roi] | None = None
    optical_elements: BlancoDecamTooOpticalElements


class BlancoDecamToo(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["EXPOSE"]
    instrument_type: Literal["BLANCO_DECAM_TOO"] = "BLANCO_DECAM_TOO"
    repeat_duration: NonNegativeInt | None = None
    extra_params: BlancoDecamTooConfigExtraParams = Field(default_factory=BlancoDecamTooConfigExtraParams)
    instrument_configs: list[BlancoDecamTooConfig] = []
    acquisition_config: BlancoDecamTooAcquisitionConfig
    guiding_config: BlancoDecamTooGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = BlancoDecamTooConfig
    guiding_config_class: ClassVar = BlancoDecamTooGuidingConfig
    acquisition_config_class: ClassVar = BlancoDecamTooAcquisitionConfig
    optical_elements_class: ClassVar = BlancoDecamTooOpticalElements


class BlancoNewfirmConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    dither_value: int = Field(
        default=80,
        ge=0,
        le=1600,
        description='The amount in arc seconds between dither points',
    )
    dither_sequence: Literal['2x2', '3x3', '4x4', '5-point'] = Field(
        default='2x2',
        description='The pattern to execute your dither points with',
    )
    detector_centering: Literal['none', 'det_1', 'det_2', 'det_3', 'det_4'] = Field(
        default='det_1',
        description='Place my target in the center of this detector',
    )
    dither_sequence_random_offset: bool = Field(
        default=True,
        description='Implements a random offset between dither patterns if repeating the dither pattern, i.e. when sequence repeats > 1',
    )


class BlancoNewfirmInstrumentConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    coadds: int = Field(
        default=1,
        ge=1,
        le=100,
        description='This reduces data volume with short integration times necessary for broadband H and Ks observations. Coadding is digital summation of the images to avoid long integrations that could cause saturation of the detector.',
    )
    sequence_repeats: int = Field(
        default=1,
        ge=1,
        le=500,
        description='The number of times to repeat the dither sequence',
    )


class BlancoNewfirmOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    filter: Literal["JX", "HX", "KXs"]


class BlancoNewfirmGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoNewfirmAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["MANUAL"] = "MANUAL"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class BlancoNewfirmConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["fowler1", "fowler2"] = "fowler1"
    rois: list[Roi] | None = None
    extra_params: BlancoNewfirmInstrumentConfigExtraParams = Field(default_factory=BlancoNewfirmInstrumentConfigExtraParams)
    optical_elements: BlancoNewfirmOpticalElements


class BlancoNewfirm(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["EXPOSE", "SKY_FLAT", "STANDARD", "SKY", "DARK"]
    instrument_type: Literal["BLANCO_NEWFIRM"] = "BLANCO_NEWFIRM"
    repeat_duration: NonNegativeInt | None = None
    extra_params: BlancoNewfirmConfigExtraParams = Field(default_factory=BlancoNewfirmConfigExtraParams)
    instrument_configs: list[BlancoNewfirmConfig] = []
    acquisition_config: BlancoNewfirmAcquisitionConfig
    guiding_config: BlancoNewfirmGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = BlancoNewfirmConfig
    guiding_config_class: ClassVar = BlancoNewfirmGuidingConfig
    acquisition_config_class: ClassVar = BlancoNewfirmAcquisitionConfig
    optical_elements_class: ClassVar = BlancoNewfirmOpticalElements


# Export a type that encompasses all instruments
BLANCO_INSTRUMENTS = BlancoDecam | BlancoDecamToo | BlancoNewfirm