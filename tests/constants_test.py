import pytest
from jsonschema import validate

from src.utils import constants
from src.utils.schemas.parameters import parameters_schema

TRACTOR_PARAMETERS = ["tractor_count_threshold", "tractor_det_tol", "tractor_ancestry_labels"]


def values(parameters: dict) -> dict:
    return {name: parameter["value"] for name, parameter in parameters.items() if name != "index"}


def test_sfgwas_tractor_shared_parameters():
    tractor = constants.SHARED_PARAMETERS["SF-GWAS-TRACTOR"]
    sfgwas = constants.SHARED_PARAMETERS["SF-GWAS"]

    # the SF-GWAS parameters, followed by Tractor's
    assert tractor["index"] == sfgwas["index"] + TRACTOR_PARAMETERS
    assert {name: tractor[name] for name in sfgwas["index"]} == {name: sfgwas[name] for name in sfgwas["index"]}
    assert values(tractor) == values(sfgwas) | {
        "tractor_count_threshold": 20,
        "tractor_det_tol": 1e-6,
        "tractor_ancestry_labels": "AMR,EUR",
    }
    # stored as numbers, as the other numeric parameters, and shown as number inputs
    assert type(tractor["tractor_count_threshold"]["value"]) is int
    assert type(tractor["tractor_det_tol"]["value"]) is float
    assert tractor["tractor_count_threshold"].get("type", "number") == "number"
    assert tractor["tractor_det_tol"].get("type", "number") == "number"
    assert tractor["tractor_ancestry_labels"]["type"] == "text"
    assert "tractor_count_threshold" not in sfgwas


def test_sfgwas_tractor_advanced_parameters():
    tractor = constants.ADVANCED_PARAMETERS["SF-GWAS-TRACTOR"]
    sfgwas = constants.ADVANCED_PARAMETERS["SF-GWAS"]

    # SF-GWAS's, with the 60 data bits and 30 fractional bits Tractor was validated with
    assert tractor["index"] == sfgwas["index"]
    assert values(tractor) == values(sfgwas) | {"mpc_data_bits": 60}
    assert tractor["mpc_frac_bits"]["value"] == 30
    assert sfgwas["mpc_data_bits"]["value"] == 90


@pytest.mark.parametrize("parameters", [constants.SHARED_PARAMETERS, constants.ADVANCED_PARAMETERS])
def test_sfgwas_tractor_parameters_index(parameters):
    tractor = parameters["SF-GWAS-TRACTOR"]
    # the UI shows every parameter once
    assert sorted(tractor["index"]) == sorted(tractor.keys() - {"index"})


@pytest.mark.parametrize("parameters", [constants.SHARED_PARAMETERS, constants.ADVANCED_PARAMETERS])
def test_sfgwas_tractor_default_parameters_are_valid(parameters):
    # the Study Parameters can be saved unchanged
    validate(instance=values(parameters["SF-GWAS-TRACTOR"]), schema=parameters_schema)


def test_sfgwas_tractor_user_parameters():
    # the same personal parameters as SF-GWAS
    assert constants.default_user_parameters("SF-GWAS-TRACTOR") == constants.default_user_parameters("SF-GWAS")
    # each data party of the synthetic demo fixture has 20 individuals
    demo = constants.default_user_parameters("SF-GWAS-TRACTOR", demo=True)
    assert demo["NUM_INDS"]["value"] == "20"
    assert demo["GCP_PROJECT"]["value"] == constants.SERVER_GCP_PROJECT
