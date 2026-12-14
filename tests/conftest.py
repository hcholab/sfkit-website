from unittest import mock

import pytest

import src


@pytest.fixture
def app():
    # without the Firebase app and the Firestore client, which need GCP credentials
    with mock.patch.object(src, "initialize_firebase_app"), mock.patch.object(src.firestore, "AsyncClient"):
        return src.create_app()
