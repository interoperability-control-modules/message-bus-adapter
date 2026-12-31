"""The interoperability service's end-to-end matrix with the Message Bus Adapter carrying the OpenFMB paths.

``presentation_service.testing`` (the service's ``e2e`` extra) runs the matrix in ``bus`` mode: OpenFMB on the VOLTTRON
bus, this adapter relaying between the (mocked) broker and the local bus, the Resource Bridge translating. The service
runs in-process and the Modbus, DNP3 and 2030.5 interfaces run in both roles through real proxies; VOLTTRON's bus is
stubbed. One test per path. Skipped when the service or the driver stack is not installed. About a minute.
"""
import pytest

pytest.importorskip('presentation_service.testing.paths')

from presentation_service.testing.naming import bridge_name              # noqa: E402
from presentation_service.testing.paths import MatrixOptions, matrix_paths  # noqa: E402


@pytest.fixture(scope='module')
def matrix_options():
    return MatrixOptions(writer='resource_bridge', openfmb='bus')


@pytest.mark.parametrize('path', matrix_paths(), ids=str)
def test_path(matrix, path):
    result = matrix.run_path(path)
    assert result.ok, result.line()
    assert result.report_topic == f'resource_bridge/{bridge_name(path.kind, path.src, path.dst)}', \
        f'not carried by a Resource Bridge bridge: {result.line()}'
