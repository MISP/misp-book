"""Inspect one page of workshop attributes without printing their values."""
import os

from pymisp import MISPAttribute, PyMISP


def main():
    client = PyMISP(
        os.environ["MISP_URL"].rstrip("/"),
        os.environ["MISP_KEY"],
        ssl=os.environ.get("REQUESTS_CA_BUNDLE") or True,
        timeout=(5, 60),
    )
    result = client.search(
        controller="attributes",
        return_format="json",
        type_attribute="domain",
        value="api-workshop.example",
        published=0,
        to_ids=0,
        limit=1,
        page=1,
        pythonify=True,
    )
    if not isinstance(result, list) or not all(
        isinstance(row, MISPAttribute) for row in result
    ):
        raise SystemExit("Unexpected PyMISP search response.")
    for row in result:
        print(row.uuid, row.type)


if __name__ == "__main__":
    main()
