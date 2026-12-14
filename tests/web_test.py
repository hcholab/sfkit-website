import asyncio
import io
import json
import uuid
import zipfile
from unittest import mock

import pytest

from src import auth
from src.utils import constants
from src.web import web

STUDY_ID = str(uuid.uuid4())
RESULT = f"{STUDY_ID}/p1/result.txt"
PLOT = f"{STUDY_ID}/p1/manhattan.png"


def send(app, study_type: str, blobs: dict, path: str, **kwargs):
    """Sends a request as the first data party of a study whose results bucket holds blobs"""
    study = {"study_type": study_type, "participants": ["Broad", "user"]}

    async def open_path():
        response = await app.test_client().open(path, **kwargs)
        return response.status_code, await response.get_data()

    with (
        mock.patch.object(auth, "get_user_id", mock.AsyncMock(return_value="user")),
        mock.patch.object(web, "fetch_study", mock.AsyncMock(return_value=(None, None, study))),
        mock.patch.object(web, "download_blob_to_bytes", side_effect=lambda _, name: blobs.get(name)) as download,
    ):
        status, data = asyncio.run(open_path())
    return status, data, [call.args for call in download.call_args_list]


@pytest.mark.parametrize(
    "study_type, blobs, files, downloads",
    [
        # SF-GWAS-TRACTOR sends only its results table, so no plot is looked for
        ("SF-GWAS-TRACTOR", {RESULT: b"results"}, {"result.txt": b"results"}, [RESULT]),
        ("SF-GWAS-TRACTOR", {}, {"result.txt": b"Failed to get results"}, [RESULT]),
        ("SF-GWAS", {RESULT: b"results", PLOT: b"plot"}, {"result.txt": b"results", "manhattan.png": b"plot"}, [RESULT, PLOT]),
        ("SF-GWAS", {RESULT: b"results"}, {"result.txt": b"results"}, [RESULT, PLOT]),
    ],
)
def test_download_results_file(app, study_type, blobs, files, downloads):
    status, data, download_args = send(app, study_type, blobs, f"/api/download_results_file?study_id={STUDY_ID}")

    assert status == 200
    with zipfile.ZipFile(io.BytesIO(data)) as zip_file:
        assert {name: zip_file.read(name) for name in zip_file.namelist()} == files
    assert download_args == [(constants.RESULTS_BUCKET, blob) for blob in downloads]


def test_fetch_plot_file_without_plot(app):
    # an SF-GWAS-TRACTOR study has no plot to show
    status, data, _ = send(
        app, "SF-GWAS-TRACTOR", {RESULT: b"results"}, "/api/fetch_plot_file", method="POST", json={"study_id": STUDY_ID}
    )

    assert status == 400
    assert json.loads(data) == {"error": "Failed to fetch plot"}
