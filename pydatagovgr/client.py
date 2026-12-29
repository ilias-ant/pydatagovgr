"""Client for querying datasets published on data.gov.gr."""

from typing import Any

from .base_client import BaseClient


class DataGovClient(BaseClient):
    """Query the Hellenic Government's open-data API (data.gov.gr).

    The API provides data published by central government, local authorities
    and public bodies.

    Note:
        Attributes and methods prefixed with an underscore are for internal use
        only. They may change or be removed at any time.

    Example:
        >>> from pydatagovgr import DataGovClient
        >>> gov = DataGovClient()
    """

    def query(self, dataset: str, **kwargs: Any) -> list:
        """Query a `dataset`. Additional (optional) parameters can be specified.

        Example:
            >>> # fetch public administration evaluation data
            >>> evaluation_data = gov.query('public-administration-evaluation')
            >>> # fetch the COVID-19 vaccination data
            >>> covid_data = gov.query('mdg_emvolio', date_from='2021-01-01', date_to='2021-12-31')
            >>> # fetch data on Greece's internet traffic
            >>> traffic_data = gov.query('internet_traffic', date_from='2025-06-15', date_to='2025-07-18')
            >>> # fetch a list of the forest fires
            >>> fire_data = gov.query('mcp_forest_fires', date_from='2017-01-01', date_to='2018-12-31')

        Args:
            dataset: The name of the dataset.
            **kwargs: Arbitrary keyword arguments.

        Returns:
            The dataset.

        Raises:
            DataGovResponseError: Error raised when data.gov.gr does not send the expected response.
        """
        url = self._build_url(f"query/{dataset}")

        return self.session.get(url, params=kwargs)
