# dspace-sitemap-random-sample

## Introduction

Utility for generating a CSV file with a random sample of items from a DSpace
sitemap, to manually check entries in Google Search Console or Google
Scholar.

Originally written to support [LIBCIR-474](LIBCIR-474).

## Prerequisites

* Python 3.14.0
* [uv](https://github.com/astral-sh/uv)

## Installation

1) Create the virtual environment:

    ```zsh
    $ uv venv
    ```

2) Install the dependencies:

   ```zsh
   $ uv sync --extra dev
   ```

## Sample Usage

1) Create a file containing the "items" entries from a DSpace website, where
   `<URL>` is the home page of the DSpace website:

    ```zsh
    $ usp ls --format=pages <URL> | grep "items" > sitemap_item_urls.txt
    ```

    For example, to get the MD-SOAR entries:

    ```zsh
    $ usp ls --format=pages https://mdsoar.org/ | grep "items" > sitemap_item_urls.txt
    ```

    Note: Console errors such as

    ```txt
    ERROR:usp.fetch_parse:Parsing sitemap from URL https://mdsoar.org/sitemap_index.html failed: Unsupported root element 'html'.
    ERROR:usp.fetch_parse:Parsing sitemap from URL https://mdsoar.org/admin/config/search/xmlsitemap failed: not well-formed (invalid token): line 2, column 29
    WARNING:usp.helpers:Request for URL https://mdsoar.org/.sitemap.xml failed: 404 Not found
    ```

    can be ignored.

2) Get a random sample of the items from the "sitemap_item_urls.txt" file, where
   `<N>` is the number of items to select:

   ```zsh
   $ shuf -n <N> sitemap_item_urls.txt
   ```

   For example, to randomly select 10 items:

   ```zsh
   $ shuf -n 10 sitemap_item_urls.txt > selected_urls.txt
   ```

3) Get the metadata information for each URL, storing the output in a CSV file.

    ```zsh
    $ uv run src/metadata-extractor.py < selected_urls.txt > selected_urls.csv
    ```

    This will create a "selected_urls.csv" file with the following columns:

    * sitemap_url
    * citation_title
    * citation_publication_date
    * citation_pdf_url

    Note: Some entries may not have a "citation_pdf_url", indicating that they
    do not have an associated PDF file.

## Running the Linter

To run the linter:

```zsh
$ ruff check
```

## License

See the [LICENSE](LICENSE.md) file for license rights and limitations
(Apache 2.0).

[LIBCIR-474}: https://umd-dit.atlassian.net/browse/LIBCIR-474