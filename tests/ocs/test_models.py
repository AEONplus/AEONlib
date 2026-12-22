from datetime import UTC, datetime, timedelta

import pytest
from astropy.time import Time
from pydantic import ValidationError

from aeonlib.conf import Settings
from aeonlib.models import (
    AsaMinorPlanetTarget,
    JplMinorPlanetTarget,
    SiderealTarget,
    Window,
)
from aeonlib.ocs import (
    Constraints,
    Location,
    Request,
    RequestGroup,
    SubmittedRequest,
    SubmittedRequestGroup,
)
from aeonlib.ocs.lco.facility import LcoFacility
from aeonlib.ocs.lco.instruments import (
    Lco0M4ScicamQhy600ConfigExtraParams,
    Lco0M4ScicamQhy600InstrumentConfigExtraParams,
    Lco1M0ScicamSinistro,
)


def test_extra_params_descriptions_and_defaults():
    params = Lco0M4ScicamQhy600ConfigExtraParams()
    assert params.sub_expose is False
    assert params.sub_exposure_time is None
    schema = Lco0M4ScicamQhy600ConfigExtraParams.model_json_schema()
    assert schema["properties"]["sub_expose"]["description"]
    with pytest.raises(ValidationError):
        params.sub_exposure_time = 14


def test_optional_defocus_bounds():
    params = Lco0M4ScicamQhy600InstrumentConfigExtraParams()
    assert params.defocus is None
    for value in (-0.5, 0.5, None):
        params.defocus = value
    for value in (-0.6, 0.6):
        with pytest.raises(ValidationError):
            params.defocus = value


@pytest.fixture
def request_group() -> RequestGroup:
    """The simplest possible request group to edit or build from."""
    instrument = Lco1M0ScicamSinistro

    return RequestGroup(
        name="test",
        observation_type="NORMAL",
        operator="SINGLE",
        proposal="test",
        ipp_value=1.0,
        requests=[
            Request(
                location=Location(telescope_class="1m0"),
                configurations=[
                    instrument(
                        type="EXPOSE",
                        target=SiderealTarget(
                            name="M51", type="ICRS", ra=202.469, dec=47.195
                        ),
                        constraints=Constraints(),
                        instrument_configs=[
                            instrument.config_class(
                                exposure_count=1,
                                exposure_time=10,
                                mode="central_2k_2x2",
                                optical_elements=instrument.optical_elements_class(
                                    filter="R"
                                ),
                            )
                        ],
                        acquisition_config=instrument.acquisition_config_class(
                            mode="OFF"
                        ),
                        guiding_config=instrument.guiding_config_class(
                            mode="ON", optional=True
                        ),
                    )
                ],
                windows=[
                    Window(
                        start=datetime.now(UTC),
                        end=datetime.now(UTC) + timedelta(days=30),
                    )
                ],
            )
        ],
    )


class TestSubmittedModels:
    def test_submitted_request_requires_id(self, request_group: RequestGroup):
        data = request_group.requests[0].model_dump()
        with pytest.raises(ValidationError) as exc_info:
            SubmittedRequest.model_validate(data)
        assert exc_info.value.errors()[0]["loc"] == ("id",)
        assert exc_info.value.errors()[0]["type"] == "missing"

        submitted = SubmittedRequest.model_validate({**data, "id": 456})
        assert submitted.id == 456

    def test_response_parsing(self, request_group: RequestGroup):
        data = request_group.model_dump(mode="json")
        data.update(
            id=123,
            state="PENDING",
            submitter="test-user",
            created="2026-09-30T12:00:00Z",
            modified="2026-09-30T12:00:00Z",
        )
        data["requests"][0]["id"] = 456
        submitted = SubmittedRequestGroup.model_validate(data)

        assert submitted.id == 123
        assert isinstance(submitted.requests[0], SubmittedRequest)
        assert submitted.requests[0].id == 456
        assert submitted.state == "PENDING"
        assert submitted.submitter == "test-user"
        assert submitted.modified == submitted.created
        assert submitted.model_dump(mode="json") == data


class TestCommonValidationErrors:
    def test_value_missing(self):
        """
        Test that a ValidationError is raised when a required field (proposal) is missing.
        """
        with pytest.raises(ValidationError) as exc_info:
            _ = RequestGroup(  # ty: ignore[missing-argument]
                name="test",
                observation_type="NORMAL",
                operator="SINGLE",
                ipp_value=1.0,
            )
        assert exc_info.value.errors()[0]["loc"] == ("proposal",)
        assert exc_info.value.errors()[0]["type"] == "missing"

    def test_max_length_string(self, request_group: RequestGroup):
        """
        Test that a ValidationError is raised when the name field on a
        RequestGroup exceeds the maximum length of 50 characters.
        """
        with pytest.raises(ValidationError) as exc_info:
            request_group.name = "A" * 100
        assert exc_info.value.errors()[0]["loc"] == ("name",)
        assert exc_info.value.errors()[0]["type"] == "string_too_long"

    def test_invalid_choice(self, request_group: RequestGroup):
        """
        Test that a ValidationError is raised when the observation_type field on a
        RequestGroup is not one of the allowed values.
        """
        with pytest.raises(ValidationError) as exc_info:
            request_group.observation_type = "INVALID"  # ty: ignore[invalid-assignment]
        assert exc_info.value.errors()[0]["loc"] == ("observation_type",)
        assert exc_info.value.errors()[0]["type"] == "literal_error"

    def test_positive_float(self, request_group: RequestGroup):
        """
        Test that a ValidationError is raised when the ipp_value field on a
        RequestGroup is not a positive float.
        """
        with pytest.raises(ValidationError) as exc_info:
            request_group.ipp_value = -1.0
        assert exc_info.value.errors()[0]["loc"] == ("ipp_value",)
        assert exc_info.value.errors()[0]["type"] == "greater_than_equal"

    @pytest.mark.parametrize(
        "value, error", [(-1, "greater_than_equal"), (101, "less_than_equal")]
    )
    def test_acceptability_threshold_bounds(
        self, request_group: RequestGroup, value, error
    ):
        request = request_group.requests[0]
        with pytest.raises(ValidationError) as exc_info:
            request.acceptability_threshold = value
        assert exc_info.value.errors()[0]["loc"] == ("acceptability_threshold",)
        assert exc_info.value.errors()[0]["type"] == error


@pytest.mark.parametrize(
    "field, invalid",
    [("max_airmass", 0), ("max_lunar_distance", -1), ("max_lunar_phase", 0)],
)
def test_constraint_lower_bounds(field, invalid):
    with pytest.raises(ValidationError):
        Constraints.model_validate({field: invalid})


@pytest.mark.parametrize(
    "model, field, extra",
    [
        (AsaMinorPlanetTarget, "meandist", {"meananom": 0}),
        (JplMinorPlanetTarget, "perihdist", {"epochofperih": 59000}),
    ],
)
def test_orbital_distance_nonnegative(model, field, extra):
    target = model(
        name="mover",
        epochofel=59000,
        orbinc=0,
        longascnode=0,
        argofperih=0,
        eccentricity=0,
        **extra,
        **{field: 0},
    )
    with pytest.raises(ValidationError):
        setattr(target, field, -1)


class TestSerialization:
    def test_time_fields_serialized_as_mjd(self, request_group: RequestGroup):
        """
        Test that certain time fields on a RequestGroup are serialized as MJD.
        This is likely specific to LCO/OCS so only the LCO Facility has this behavior.
        """
        facility = LcoFacility(settings=Settings(lco_token="", lco_api_root=""))
        target = JplMinorPlanetTarget(
            name="mover",
            epochofel=Time("2025-01-01", scale="tt").to_datetime(),
            perihdist=1.0,
            orbinc=0.0,
            longascnode=0.0,
            argofperih=0.0,
            eccentricity=1.0,
            epochofperih=2460676.5,  # Time as JD
        )
        request_group.requests[0].configurations[0].target = target
        result = facility.serialize_request_group(request_group)
        result_target = result["requests"][0]["configurations"][0]["target"]
        # Assert that the resulting serialized values are in MJD
        assert result_target["epochofel"] == 60676.0
        assert result_target["epochofperih"] == 60676.0
