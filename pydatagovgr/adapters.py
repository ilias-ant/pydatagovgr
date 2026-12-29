"""HTTP adapters for data.gov.gr requests."""

from requests.adapters import HTTPAdapter


class TimeoutHTTPAdapter(HTTPAdapter):
    """HTTP adapter with a default timeout.

    Inspired by: https://github.com/psf/requests/issues/3070#issuecomment-205070203
    """

    DEFAULT_TIMEOUT = 10

    def __init__(self, *args, **kwargs):
        """Set the default timeout and pass other options to the HTTP adapter."""
        self.timeout = self.DEFAULT_TIMEOUT
        if "timeout" in kwargs:
            self.timeout = kwargs["timeout"]
            del kwargs["timeout"]

        super().__init__(*args, **kwargs)

    def send(self, request, **kwargs):
        """Send a request using the default timeout if none is specified."""
        timeout = kwargs.get("timeout")
        if timeout is None:
            kwargs["timeout"] = self.timeout

        return super().send(request, **kwargs)
