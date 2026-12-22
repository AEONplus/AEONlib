# ruff: noqa: F401
# This file is generated automatically and should not be edited by hand.

from typing import Any, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.types import NonNegativeInt, PositiveInt

from aeonlib.models import TARGET_TYPES
from aeonlib.ocs.target_models import Constraints
from aeonlib.ocs.config_models import Roi


class SoarGhtsRedcamInstrumentConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    defocus: float | None = Field(
        default=None,
        ge=-5.0,
        le=5.0,
        description='Observations may be defocused to prevent the CCD from saturating on bright targets. This term describes the offset (in mm) of the secondary mirror from its default (focused) position. The limits are ± 5mm.',
    )


class SoarGhtsRedcamOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)


class SoarGhtsRedcamGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class SoarGhtsRedcamAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["MANUAL"] = "MANUAL"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class SoarGhtsRedcamConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["GHTS_R_2100_5000A_1x2_slit1p0", "GHTS_R_400m1_2x2", "GHTS_R_400m2_2x2", "GHTS_R_400m1_2x2_slit1p5"] = "GHTS_R_400m2_2x2"
    rotator_mode: Literal["SKY"] = "SKY"
    rois: list[Roi] | None = None
    extra_params: SoarGhtsRedcamInstrumentConfigExtraParams = Field(default_factory=SoarGhtsRedcamInstrumentConfigExtraParams)
    optical_elements: SoarGhtsRedcamOpticalElements


class SoarGhtsRedcam(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["SPECTRUM", "ENGINEERING", "SCRIPT", "ARC", "LAMP_FLAT"]
    instrument_type: Literal["SOAR_GHTS_REDCAM"] = "SOAR_GHTS_REDCAM"
    repeat_duration: NonNegativeInt | None = None
    instrument_configs: list[SoarGhtsRedcamConfig] = []
    acquisition_config: SoarGhtsRedcamAcquisitionConfig
    guiding_config: SoarGhtsRedcamGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = SoarGhtsRedcamConfig
    guiding_config_class: ClassVar = SoarGhtsRedcamGuidingConfig
    acquisition_config_class: ClassVar = SoarGhtsRedcamAcquisitionConfig
    optical_elements_class: ClassVar = SoarGhtsRedcamOpticalElements


class SoarGhtsRedcamImagerInstrumentConfigExtraParams(BaseModel):
    model_config = ConfigDict(validate_assignment=True, extra='allow')
    defocus: float | None = Field(
        default=None,
        ge=-5.0,
        le=5.0,
        description='Observations may be defocused to prevent the CCD from saturating on bright targets. This term describes the offset (in mm) of the secondary mirror from its default (focused) position. The limits are ± 5mm.',
    )


class SoarGhtsRedcamImagerOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    filter: Literal["g-SDSS", "r-SDSS", "i-SDSS", "z-SDSS"]


class SoarGhtsRedcamImagerGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["OFF", "ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class SoarGhtsRedcamImagerAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["MANUAL"] = "MANUAL"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class SoarGhtsRedcamImagerConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["GHTS_R_Image_2x2"] = "GHTS_R_Image_2x2"
    rotator_mode: Literal["SKY"] = "SKY"
    rois: list[Roi] | None = None
    extra_params: SoarGhtsRedcamImagerInstrumentConfigExtraParams = Field(default_factory=SoarGhtsRedcamImagerInstrumentConfigExtraParams)
    optical_elements: SoarGhtsRedcamImagerOpticalElements


class SoarGhtsRedcamImager(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["EXPOSE"]
    instrument_type: Literal["SOAR_GHTS_REDCAM_IMAGER"] = "SOAR_GHTS_REDCAM_IMAGER"
    repeat_duration: NonNegativeInt | None = None
    instrument_configs: list[SoarGhtsRedcamImagerConfig] = []
    acquisition_config: SoarGhtsRedcamImagerAcquisitionConfig
    guiding_config: SoarGhtsRedcamImagerGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = SoarGhtsRedcamImagerConfig
    guiding_config_class: ClassVar = SoarGhtsRedcamImagerGuidingConfig
    acquisition_config_class: ClassVar = SoarGhtsRedcamImagerAcquisitionConfig
    optical_elements_class: ClassVar = SoarGhtsRedcamImagerOpticalElements


class SoarTriplespecOpticalElements(BaseModel):
    model_config = ConfigDict(validate_assignment=True)


class SoarTriplespecGuidingConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["ON"] = "ON"
    optional: bool
    """Whether the guiding is optional or not"""
    exposure_time: int | None = Field(default=None, le=120, description="Guiding exposure time")
    extra_params: dict[Any, Any] = {}


class SoarTriplespecAcquisitionConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    mode: Literal["MANUAL"] = "MANUAL"
    exposure_time: int | None = Field(default=None, le=60, description="Acquisition exposure time")
    extra_params: dict[Any, Any] = {}


class SoarTriplespecConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    exposure_count: PositiveInt
    """The number of exposures to take. This field must be set to a value greater than 0"""
    exposure_time: NonNegativeInt
    """ Exposure time in seconds"""
    mode: Literal["fowler1_coadds2", "fowler4_coadds1", "fowler8_coadds1", "fowler16_coadds1", "fowler1_coadds1"] = "fowler16_coadds1"
    rotator_mode: Literal["SKY"] = "SKY"
    rois: list[Roi] | None = None
    optical_elements: SoarTriplespecOpticalElements


class SoarTriplespec(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    type: Literal["SPECTRUM", "STANDARD", "ARC", "LAMP_FLAT", "BIAS"]
    instrument_type: Literal["SOAR_TRIPLESPEC"] = "SOAR_TRIPLESPEC"
    repeat_duration: NonNegativeInt | None = None
    instrument_configs: list[SoarTriplespecConfig] = []
    acquisition_config: SoarTriplespecAcquisitionConfig
    guiding_config: SoarTriplespecGuidingConfig
    target: TARGET_TYPES
    constraints: Constraints

    config_class: ClassVar = SoarTriplespecConfig
    guiding_config_class: ClassVar = SoarTriplespecGuidingConfig
    acquisition_config_class: ClassVar = SoarTriplespecAcquisitionConfig
    optical_elements_class: ClassVar = SoarTriplespecOpticalElements


# Export a type that encompasses all instruments
SOAR_INSTRUMENTS = SoarGhtsRedcam | SoarGhtsRedcamImager | SoarTriplespec