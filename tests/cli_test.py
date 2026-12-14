import asyncio
import io
import uuid
from unittest import mock

import pytest
from werkzeug.datastructures import FileStorage

from src import cli
from src.utils import constants

STUDY_ID = str(uuid.uuid4())


@pytest.mark.parametrize(
    "filename, path",
    [
        # SF-GWAS-TRACTOR's results table is the result.txt each data party downloads
        ("tractor_results.tsv", f"{STUDY_ID}/p1/result.txt"),
        ("manhattan.png", f"{STUDY_ID}/p1/manhattan.png"),
    ],
)
def test_upload_file(app, filename, path):
    study = cli.Study(STUDY_ID, {}, None, "user", "1")
    file = FileStorage(io.BytesIO(b"data"), filename=filename)
    with (
        mock.patch.object(cli, "_get_study", mock.AsyncMock(return_value=study)),
        mock.patch.object(cli, "upload_blob_from_file") as upload,
    ):
        response = asyncio.run(app.test_client().post("/api/upload_file", files={"file": file}))

    assert response.status_code == 200
    assert upload.call_args.args[0] == constants.RESULTS_BUCKET
    assert upload.call_args.args[2] == path
