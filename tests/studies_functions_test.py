import pytest

from src.utils.studies_functions import check_conditions


@pytest.mark.parametrize(
    "study_type, num_inds, asks_num_inds",
    [
        ("SF-GWAS", "", True),
        ("SF-GWAS-TRACTOR", "", True),
        ("SF-GWAS-TRACTOR", 20, False),
        # SF-SKAT takes each cohort's number of individuals from its prepared data
        ("SF-SKAT", "", False),
    ],
)
def test_check_conditions_num_inds(study_type, num_inds, asks_num_inds):
    doc_ref_dict = {
        "study_type": study_type,
        "demo": False,
        "participants": ["Broad", "user", "other"],
        "personal_parameters": {
            "user": {
                "NUM_INDS": {"value": num_inds},
                "GCP_PROJECT": {"value": ""},
                "DATA_PATH": {"value": ""},
                # without a VM created by the website, its GCP project is not checked
                "CREATE_VM": {"value": "No"},
            },
        },
    }
    message = check_conditions(doc_ref_dict, "user")
    if asks_num_inds:
        assert message.startswith("You have not set the number of individuals")
    else:
        assert message == ""
