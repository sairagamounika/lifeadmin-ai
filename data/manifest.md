# Corpus Manifest

Development and evaluation corpus for LifeAdmin v1. All documents are
publisher-posted samples downloaded once into local `data/raw/` (gitignored).
They are used for local development and evaluation only and are not
redistributed. Public availability is not a redistribution licence; this
manifest records provenance so the corpus can be rebuilt and verified by
SHA-256 hash.

Splits: `development` (filled leases, primary build/eval), `abstention`
(blank or masked money fields; correct behaviour is "not stated"),
`generalisation` (insurance declarations; MVP 3 evaluation only, no v1
insurance features), `held-out` (sealed; downloaded and hashed only, not
inspected or tuned against until final evaluation).

Template diversity takes priority over document count: no two documents
share a template family, to avoid evaluation leakage.

## Documents

| File | Split | Publisher | Pages | Bytes | Retrieved |
| --- | --- | --- | ---: | ---: | --- |
| sample-lease-pennsylvania.pdf | development | TurboTenant | 19 | 604657 | 2026-12-22 |
| sample-lease-florida.pdf | development | Rental Guys Property Management | 9 | 300450 | 2026-12-22 |
| sample-lease-georgia.pdf | development | Palmer Property Group | 16 | 285565 | 2026-12-24 |
| sample-lease-pennsylvania-brands.pdf | development | Brands Capital | 9 | 511683 | 2026-12-24 |
| blank-lease-colorado-college.pdf | abstention | Colorado Mountain College | 15 | 315656 | 2026-12-24 |
| blank-lease-connecticut-wesleyan.pdf | abstention | Wesleyan University | 8 | 1007528 | 2026-12-24 |
| sample-insurance-homeowners-new-york.pdf | generalisation | New York DFS | 2 | 253399 | 2026-12-24 |
| sample-insurance-homeowners-florida.pdf | generalisation | Florida CFO | 1 | 161555 | 2026-12-24 |
| heldout-lease-pennsylvania.pdf | held-out | Noah's Ark Investments | 10 | 727761 | 2026-12-24 |
| heldout-lease-ohio.pdf | held-out | University Commons (Ohio) | 12 | 146488 | 2026-12-24 |

## Sources and SHA-256

- `sample-lease-pennsylvania.pdf`
  https://www.turbotenant.com/wp-content/uploads/2021/06/Pennsylvania-Sample-Lease-Agreement.pdf
  `91E7BDC4F9188E8FFFF1BC215A31B39789FA0AF1621D396C354A1AA556E9E90D`
- `sample-lease-florida.pdf`
  https://www.rentalguyspropertymanagement.com/wp-content/uploads/2023/08/Sample-Lease.pdf
  `4C809D0C2FA47C7EE11936CF6EFB9916FC70AC99D7BB2A1DD59672FFE5C86D94`
- `sample-lease-georgia.pdf`
  https://static1.squarespace.com/static/620b8cbe2ec75553421fad63/t/62d8283fd3fc1b501f7fd844/1658333248119/2022+Palmer+Property+Group+Residential+Lease+SAMPLE.pdf
  `E151BD067F45FD37550F11A030717CD3327A8D6A47823A673F06A6C66542369D`
- `sample-lease-pennsylvania-brands.pdf`
  https://brandscapital.com/documents/Sample%20Residential%20Lease.pdf
  `0A97682883FA4496C890F70C61484A84F4381E4D90863ED4670E1B67ED0B5B24`
- `blank-lease-colorado-college.pdf`
  https://coloradomtn.edu/download/1018/business-office/194162/cmc-apartment-sample-lease
  `018DBEDC616FF39D092566ADCEDF4BB58B33D2AD4FD3F5BCDEE4CAF4ABC33352`
- `blank-lease-connecticut-wesleyan.pdf`
  https://www.wesleyan.edu/rentalproperties/files/FY22-Sample-Lease.pdf
  `B5408891C80D526CE28AAA08350C178BA785F77F2EF4285A352ACF6668DE99F5`
- `sample-insurance-homeowners-new-york.pdf`
  https://www.dfs.ny.gov/system/files/documents/2026/04/Sample-Homeowners-Declarations-Page.pdf
  `B27BAE81783169C644E947C41DFCCBE7B82E65086C94EF2195E0DFF80C8E8C33`
- `sample-insurance-homeowners-florida.pdf`
  https://myfloridacfo.com/docs-sf/consumer-services-libraries/consumerservices-documents/understanding-coverage/sample-declarations-page.pdf?sfvrsn=7d9437e7_3
  `9511F85B80B12AB1BEE094A4FA50C84D42F25CA2A068B48569ED45BD81C30A64`
- `heldout-lease-pennsylvania.pdf`
  http://noahsarkinvestments.com/samplelease.pdf
  `579A9E45F37C83E16A8560259A6671E143AD8263D6126D50375A2EFCB472B5F1`
- `heldout-lease-ohio.pdf`
  https://oucommons.com/wp-content/uploads/2022/10/OUC-Sample-Lease-Agreement.pdf
  `56887ED082B147FBE5C0DA00E52CBE5E2329DDD9B582BD9B636C7E7E85DCA162`

## Known artefacts and evaluation constraints

- All development leases are publisher-filled samples, not executed
  agreements; values are printed examples with fictional parties.
- Neither Pennsylvania TurboTenant nor Florida Rental Guys states a fixed
  early-termination fee; no evaluation question may expect one.
- Georgia sample carries a SAMPLE watermark that extracts as scattered
  single letters.
- Pittsburgh Brands Capital late-fee ordinal extracts split ("5 / th day").
- Colorado abstention: rent/deposit blank, but fixed fees are printed;
  abstention questions must target blank fields only.
- Wesleyan abstention: rent/deposit masked as $X,XXX; term dates and the
  per-pet deposit are printed and answerable.
- Florida insurance premium components do not reconcile cleanly with the
  stated total; no evaluation question may depend on premium arithmetic.
- Held-out documents: page count and hash recorded only. Contents are not
  inspected, labelled, or tuned against until the evaluation set is frozen.