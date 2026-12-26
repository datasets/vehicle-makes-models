More than three in four of the 12,500 vehicle makes in the US government's vehicle database are registered for trailers; fewer than 200 are registered for passenger cars. This dataset has every make in the National Highway Traffic Safety Administration's vPIC database with its vehicle types, and the models vPIC lists for passenger-car, multipurpose (SUV and minivan) and truck makes: a ready-made list for car forms, VIN tools and lookups.

## What stands out

- **Mostly trailers.** About 9,700 of the 12,500 makes are registered for trailers, nearly all of them for nothing else. Motorcycles come next, with about 1,700 makes.
- **Few carmakers.** Just under 200 makes are registered for passenger cars, about 110 for SUVs and minivans (multipurpose passenger vehicles) and about 210 for trucks.

## Data

- `data/makes.csv`: every make in vPIC, with the vehicle types registered for it.
- `data/make-vehicle-types.csv`: one row per make and vehicle type.
- `data/models.csv`: the models vPIC lists for passenger-car, multipurpose-vehicle and truck makes, by vehicle type (a few makes list none).
- `data/vehicle-types.csv`: the number of makes for each vehicle type.

## Caveats

- **Models are as manufacturers name them.** Some list trims or engine versions as separate models (BMW lists more than 140 passenger-car models), so model counts do not compare across makes.
- **Trucks include heavy trucks.** vPIC's Truck type covers pickups as well as tractor units (Freightliner, Peterbilt).
- **Registered, not necessarily active.** vPIC lists makes registered for vehicle identification numbers, including defunct ones (Datsun, DeLorean), one-offs and near-duplicates; about 120 makes have no vehicle type.

## Source and licence

National Highway Traffic Safety Administration, [Product Information Catalog and Vehicle Listing (vPIC) API](https://vpic.nhtsa.dot.gov/api/), retrieved 19 December 2026 and archived in `archive/`. Public domain: a work of the US federal government (17 U.S.C. 105); credit NHTSA.

Changes made here: makes joined to their vehicle types, models combined across makes and sorted, and makes counted by type.

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads the makes and models from the vPIC API on the 8th of each month (about 520 small requests), rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
