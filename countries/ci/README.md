# Côte d'Ivoire (`ci`)

> **Status:** 🟡 researching
> **Lead:** TBD

Every fact on this page needs a source link. Unsourced lines get the `needs-source` label.

Sources were checked on 2026-12-24. Items marked "not confirmed" or "to verify" still need an issuer or other official source.

## 1. ID types

| ID type | Issuer | Format (length, characters) | Checksum? | Source |
|---|---|---|---|---|
| National ID card (CNI) / Numéro National d'Identification (NNI) | ONECI | Not published by ONECI in the sources checked. [Smile ID docs][smile-ci-id] list 11 digits (`[0-9]{11}`) or 1 letter + 10 digits (`[A-Za-z][0-9]{10}`) for the NNI on new CNIs, or the document number on CNIs issued before late 2020 (provider claim, to verify) | Not confirmed | [ONECI NNI note][oneci-nni], [Smile ID coverage][smile-ci-id] |
| Resident card (Carte de résident) | ONECI | Not published by ONECI in the sources checked. [Smile ID docs][smile-ci-id] list 11 digits or 1 letter + 10 digits for new Resident IDs, or the document number before late 2020 (provider claim, to verify) | Not confirmed | [ONECI][oneci], [Smile ID coverage][smile-ci-id] |
| Voter card (carte d'électeur) | Commission Électorale Indépendante (CEI) | Not confirmed. The CEI site was unreachable when checked | Not confirmed | [CEI][cei] |
| Passport (passeport) | Ministry of Foreign Affairs | Not confirmed | Not confirmed | [Official passport document list][passport-docs] |
| Driver's licence (permis de conduire) | Ministry of Transport / DGTTC | Not confirmed | Not confirmed | [DGTTC][dgttc], [Service Public procedure][service-public-permis] |

**NNI notes**

- The NNI is unique to each individual. ONECI says it is assigned on renewal or first request of a CNI, at birth, or at border crossings, and that its use is mandatory for public acts and documents under decree n°2019-461 of 22 May 2019 ([ONECI NNI note][oneci-nni]).
- ONECI lists the CNI, resident card, CEDEAO resident card and other residence documents among its products ([ONECI][oneci]).
- Smile ID's `NATIONAL_ID_NO_PHOTO` and `RESIDENT_ID_NO_PHOTO` checks use the NNI for cards issued after late 2020 and the document number for earlier cards ([Smile ID coverage][smile-ci-id]).

## 2. Verification providers

| Provider | ID types covered | Sandbox? | Docs |
|---|---|---|---|
| Smile ID | National ID (without photo) and Resident ID (without photo) via Basic or Enhanced KYC; document verification covers Ivorian documents | Provider offers a sandbox; solo-developer eligibility not confirmed in sources checked | [Côte d'Ivoire coverage][smile-ci], [ID-number coverage][smile-ci-id], [Document coverage for Africa][smile-africa-docs] |
| Didit | 6 document types: carte nationale d'identité, passeport, permis de conduire, carte d'assuré (CMU), attestation d'identité and carte d'identité scolaire. No government database check connected (page updated 26 November 2026) | Yes: free sandbox with a daily allowance; page says credit applies to work-email sign-ups | [Didit Côte d'Ivoire][didit-ci] |
| Youverify | Côte d'Ivoire national ID card (new and old formats) and resident card | Not confirmed in sources checked | [Youverify government ID guide][youverify-gov-id] |
| Prembly | Côte d'Ivoire national ID card (CNI) and resident card; API check endpoint for Ivorian national ID (`civ_national_id`) | Not confirmed in sources checked | [Prembly KYC guide][prembly-kyc] |
| Trinsic | Côte d'Ivoire National ID Lookup (NNI against government records), marked Beta | Not confirmed; registration collects business details and reviews use | [Trinsic Côte d'Ivoire lookup][trinsic-ci] |

## 3. Payment rails

Payment providers and rails are research only and not part of the current implementation roadmap.

| Rail (bank transfer, mobile money, card…) | Operator | Cross-border? | Docs |
|---|---|---|---|
| Mobile money / e-money | 4 authorised e-money institutions (28 February 2026): Moov Money Côte d'Ivoire (Moov Money), Orange Money Côte d'Ivoire (Orange Money), MTN Mobile Financial Services Côte d'Ivoire (MTN MoMo) and Djogana Pay (Pe Ya Pay) | To verify | [BCEAO e-money page][bceao-emoney], [BCEAO Côte d'Ivoire list 2026][bceao-ci-list] |
| Mobile wallets / prepaid cards via bank partnerships | 14 bank–telecom/technology partnerships, including Wave, Sama Money, Wizall, Kash Kash, Xikka Money, BGFI-Djamo prepaid cards and Coris Money | To verify | [BCEAO e-money page][bceao-emoney] |
| Instant payments / interoperability (PI-SPI) | BCEAO publishes a PI-SPI participant list; Côte d'Ivoire entries still to review and verify | To verify | [BCEAO PI-SPI participants, 30 September 2026][bceao-pi-spi] |
| Bank transfers and cards | To research | To verify | No official source checked yet |

## 4. Compliance

- **Data protection law:** Law No. 2013-450 of 19 June 2013 on personal data protection ([ARTCI law page][artci-law], [English text][artci-law-en]).
- **Regulator:** ARTCI describes itself as the data protection authority in Côte d'Ivoire under Law No. 2013-450 ([ARTCI missions][artci-missions]). Didit's Côte d'Ivoire page names "CNIL-CI" as the data protection authority; the relationship or name still needs checking against official sources ([Didit][didit-ci]).
- **Consent requirements:** To be summarised from Law No. 2013-450 and ARTCI guidance ([English text][artci-law-en]).
- **Data retention rules:** To be summarised from Law No. 2013-450 and ARTCI guidance ([English text][artci-law-en]).
- **AML/CFT:** Law No. 2016-992 of 14 November 2016; CENTIF-CI is the financial intelligence unit ([CENTIF presentation][centif-presentation], [CENTIF legal framework][centif-legal]).
- **Payments supervision:** BCEAO authorises e-money institutions in UEMOA; mobile-money KYC requirements still to research ([BCEAO e-money page][bceao-emoney]).
- **Sources:** [Law No. 2013-450][artci-law] and [English text][artci-law-en]; [ARTCI missions][artci-missions]; [CENTIF presentation][centif-presentation]; [BCEAO e-money page][bceao-emoney].

## 5. Open questions

- What are the official ONECI rules for NNI/CNI format, length, character set and checksum, and the difference between CNIs issued before and after late 2020?
- Do NNI and resident-card numbers share the same structure? Smile ID documents the same formats for both.
- What are the official formats and checksums for passports, driving licences and CEI voter numbers? The CEI site was unreachable when checked.
- Which providers offer live government-record checks rather than document checks only, and can a solo developer get sandbox access?
- Is the data protection authority ARTCI, "CNIL-CI", or both under different names? Sources disagree.
- What are the ARTCI registration or prior-formality steps, consent rules, retention limits and cross-border transfer rules?
- What are the mobile-money KYC tiers and identification requirements under BCEAO rules?
- Which banks and providers are on the BCEAO PI-SPI list for Côte d'Ivoire, and what are the card and bank-transfer rails?
- Which local verification providers cover Côte d'Ivoire, and where are their official docs?

[oneci]: https://www.oneci.ci/
[oneci-nni]: https://www.oneci.ci/actualites/1666023661
[smile-ci]: https://smile.id/countries/cote-divoire
[smile-ci-id]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/cote-divoire
[smile-africa-docs]: https://docs.usesmileid.com/id-coverage/verify-with-document/africa
[cei]: https://cei.ci/
[passport-docs]: https://passeportsofficiels.diplomatie.gouv.ci/documents/Liste%20des%20PJ%20%C3%A0%20fournir.pdf
[dgttc]: https://www.dgttc.ci/
[service-public-permis]: https://servicepublic.gouv.ci/accueil/detaildemarcheparticulier/3/70/24
[didit-ci]: https://didit.me/solutions/countries/ivory-coast
[youverify-gov-id]: https://doc.youverify.co/fr/guides/onboard-by-government-id
[prembly-kyc]: https://docs.prembly.com/guides/products/verification/kyc
[trinsic-ci]: https://www.trinsic.id/coverage/cote-divoire-nid-lookup-2
[bceao-emoney]: https://www.bceao.int/fr/content/etablissements-de-monnaie-electronique
[bceao-ci-list]: https://downloads.bceao.int/sites/default/files/inline-files/3%20-%20Liste%20C%C3%B4te%20d_Ivoire_2026.pdf
[bceao-pi-spi]: https://downloads.bceao.int/sites/default/files/inline-files/Liste%20des%20participants_PI-SPI_30_sept_2026_0.pdf
[artci-law]: https://artci.ci/loi-n-2013-450-du-19-juin-2013-relative-a-la-protection-des-donnees-a-caractere-personnel/
[artci-law-en]: https://artci.ci/en/law-no-2013-450-of-19-june-2013-relating-to-the-protection-of-personal-data
[artci-missions]: https://artci.ci/missions
[centif-presentation]: https://centif.ci/presentation
[centif-legal]: https://centif.ci/cadre-juridique/legislation-et-reglementation
