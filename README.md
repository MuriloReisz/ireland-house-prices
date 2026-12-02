# What Irish homes really sell for

A one-page dashboard of median house prices in Ireland, by month and by county, built from the official Residential Property Price Register (every residential sale declared since 2010).

**Live:** https://muriloreisz.com/ireland-house-prices/

- Plain HTML and SVG, no chart library and no build tools. The data is inlined, so the page is one file.
- Full-market-price sales only. New homes are often listed without 13.5% VAT.
- `./build.sh` re-downloads the register and rebuilds `index.html`.

## Data and licence
Data: Residential Property Price Register © Property Services Regulatory Authority (propertypriceregister.ie), re-used under the PSRA's re-use terms: https://www.psr.ie/re-use-of-public-sector-information/. This project is not affiliated with the PSRA.

Built by Murilo Reis.
