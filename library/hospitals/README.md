# Studies worldwide

[← The library](../README.md)

**Where clinical AI is being studied.** These are other people's studies. We work with none of these hospitals, and none has checked this list.

**[See the map](https://abrahamnash.github.io/clinical-decision-atlas/map/hospitals.html)**: 1,294 running studies with a known place, in 862 cities.

## The list behind it

AI built a wider list on 31 December 2026: 5,319 entries in 125 countries, mostly from a public study register.

| File | Holds |
| --- | --- |
| [`base_hospitals.csv`](data/base_hospitals.csv) | Every entry: city, country and how many studies we saw |
| [`record_systems.csv`](data/record_systems.csv) | The health record systems used in each country |

## How far to trust it

Nobody has checked this list row by row, so open the source before you rely on one.

- **It leans toward hospitals that run studies.** A country that looks empty may only be missing from the register.
- **Strong:** China, the United States, Japan, India, Russia, Poland, Brazil and Australia.
- **Thin:** central and west Africa, the Caribbean, the Pacific islands and central Asia. 35 countries have fewer than five entries.
- **About one entry in six is a repeat or a department,** so the true number is nearer 4,400.

## Record systems

A tool has to fit the health record a hospital already uses. We found a named patient record system in 54 of the 70 countries we searched.

- **United States:** one 2026 paper puts Epic at 42.3% of acute care hospitals ([source](https://doi.org/10.1371/journal.pdig.0001143)).
- **OpenMRS,** a free open record, is used in 35 of 42 district hospitals in Rwanda, by one 2026 count ([source](https://doi.org/10.1186/s12911-026-03534-w)). A relative of it, Bahmni, runs in 19 government hospitals in Nepal ([source](https://doi.org/10.3389/fdgth.2026.1954611)).
- **DHIS2** adds up health statistics in more than 70 countries. It holds no record for one patient, so a tool can't plug into it ([source](https://doi.org/10.1186/s12913-022-08598-8)).

## What would improve it

The ROR file at `zenodo.org`, which gives research hospitals official IDs and clean names. We could not reach it.

Sources: ClinicalTrials.gov, PubMed, [GeoNames](https://www.geonames.org) (CC BY 4.0) and Natural Earth.
