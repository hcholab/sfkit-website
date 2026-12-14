import pytest
from jsonschema import ValidationError, validate

from src.utils.schemas.parameters import parameters_schema


@pytest.mark.parametrize("value", ["0.01,0.001", "0.5", "0.50", ".05", "0.1", "0.45,0.0001", "0.000025"])
def test_global_max_maf_accepted(value):
    validate(instance={"global_max_maf": value}, schema=parameters_schema)


# secure-rvas accepts thresholds above 0 and at most 0.5
@pytest.mark.parametrize("value", ["", "0", "0.0", "0.51", "0.500001", "1", "1.0", "0.01, 0.001", "0.01,", "1e-3", "rare"])
def test_global_max_maf_rejected(value):
    with pytest.raises(ValidationError):
        validate(instance={"global_max_maf": value}, schema=parameters_schema)


# names are case-sensitive, so EUR,eur are two different names
@pytest.mark.parametrize(
    "value", ["AMR,EUR", "EUR,AFR", "anc_0,anc_1", "0,1", " AMR , EUR ", "AMR,\tEUR", "EUR,EURO", "EURO,EUR", "EUR,eur"]
)
def test_tractor_ancestry_labels_accepted(value):
    validate(instance={"tractor_ancestry_labels": value}, schema=parameters_schema)


# exactly two different names of letters, digits or underscores
@pytest.mark.parametrize(
    "value",
    [
        "",
        "AMR",
        "AMR,EUR,AFR",
        "AMR,",
        ",EUR",
        "AMR,,EUR",
        "AMR,AMR",
        " EUR , EUR ",
        "AMR EUR",
        "AM R,EUR",
        "AMR-1,EUR",
        "AMR;EUR",
        "AMR.1,EUR",
        "ÄMR,EUR",
        5,
    ],
)
def test_tractor_ancestry_labels_rejected(value):
    with pytest.raises(ValidationError):
        validate(instance={"tractor_ancestry_labels": value}, schema=parameters_schema)


@pytest.mark.parametrize("value", [0, 1, 20, 1_000_000_000])
def test_tractor_count_threshold_accepted(value):
    validate(instance={"tractor_count_threshold": value}, schema=parameters_schema)


@pytest.mark.parametrize("value", [-1, 20.5, "20", True, None, 1_000_000_001])
def test_tractor_count_threshold_rejected(value):
    with pytest.raises(ValidationError):
        validate(instance={"tractor_count_threshold": value}, schema=parameters_schema)


@pytest.mark.parametrize("value", [0, 0.0, 1e-6, 1e-12, 1, 1000.5])
def test_tractor_det_tol_accepted(value):
    validate(instance={"tractor_det_tol": value}, schema=parameters_schema)


@pytest.mark.parametrize("value", [-1e-6, -1, "1e-6", True, None])
def test_tractor_det_tol_rejected(value):
    with pytest.raises(ValidationError):
        validate(instance={"tractor_det_tol": value}, schema=parameters_schema)
