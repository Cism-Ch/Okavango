# Côte d'Ivoire (`ci`)

Côte d'Ivoire KYC and payment provider research. Sources were checked on 2026-12-24 unless stated. A listing is not a recommendation. "Not confirmed" means the source reviewed did not establish the point.

## Côte d'Ivoire KYC / ID verification providers

| Provider | Côte d'Ivoire IDs and kind of check | Sandbox? | Can a solo developer test? | Live access needs | Docs |
| --- | --- | --- | --- | --- | --- |
| CheckID | Regional provider; claims Côte d'Ivoire CNI and West African passports (vendor claim; check kind not confirmed) | Not confirmed; API docs were unreachable on 2026-12-24 | Not confirmed | Not checked | [CheckID docs][checkid] |
| Didit | **Document:** CNI, passport, driving licence, CMU card, attestation d'identité and school ID card. **No registry check:** the page says no government database check is connected | Yes: free sandbox with a daily allowance | Not confirmed; the page says credit applies to work-email sign-ups | Not checked | [Côte d'Ivoire page][didit-ci] |
| ONECI Connect (ONECI, built by Synelia) | **Registry:** NNI lookup against the RNPP, with face or fingerprint capture and consent; yes/no result. Covers people registered in the RNPP; non-nationals and residence titles are not covered yet | Mentioned; sandbox access and per-verification pricing | Not confirmed; access requires an ONECI convention and pilot scoping | ONECI convention and pilot scoping. In production with notaries and banks SGCI, UBA and BGFI; CNPS pilot | [ONECI Connect][oneci-connect] |
| Prembly (IdentityPass) | Côte d'Ivoire CNI and resident card; endpoint `civ_national_id`; the page reviewed does not state whether this is a registry or document check | Not confirmed | Not confirmed | Not checked | [Prembly KYC guide][prembly-kyc] |
| Smile ID | **Registry:** National ID (`NATIONAL_ID_NO_PHOTO`) and Resident ID (`RESIDENT_ID_NO_PHOTO`) via Basic or Enhanced KYC, using the NNI for cards issued after late 2020 or the document number for earlier cards. **Document:** Ivorian documents | Provider offers a sandbox | Not confirmed in sources checked | Not checked | [Smile ID Côte d'Ivoire][smile-ci], [ID coverage][smile-ci-id], [Document coverage][smile-africa-docs] |
| Trinsic | **Registry:** Côte d'Ivoire National ID Lookup (Beta), NNI against government records | Test environment documented; publishes the fake NNI `00000000000` | Not confirmed; permission or registration is required before activation | Registration and permission; contact for pricing; hosted UI supported | [Trinsic coverage][trinsic-ci], [Trinsic integration docs][trinsic-docs] |
| Verita | Local/WAEMU provider; claims biometric CNI, passport, driving licence, residence card, CNAM card and address evidence; business checks include RCCM, CEPICI IDU and taxpayer number; human review | Not documented publicly | Not confirmed; access via scoping or pilot and contact | Not documented publicly | [Verita Côte d'Ivoire][verita] |
| Youverify | Côte d'Ivoire national ID card (new and old formats) and resident card; the guide reviewed does not state whether this is a registry or document check | Not confirmed | Not confirmed | Not checked | [Youverify government ID guide][youverify-gov-id] |

**KYC notes**

- **ONECI Connect** is the closest thing found to an official government-record channel. It is an ONECI product implemented by Synelia; the RNPP remains with ONECI and Synelia says it stores no personal or biometric data. It covers people registered in the RNPP, and extension to residence titles is on ONECI's roadmap ([ONECI Connect][oneci-connect]).
- **ONECI** lists the CNI, resident card, CEDEAO resident card, provisional residence title, temporary resident card and residence certificate among its products ([ONECI][oneci]).
- **Trinsic** documentation lists a test-environment flow and requires permission before activation; pricing is on contact ([Trinsic integration docs][trinsic-docs]).
- **Dojah**'s public country-coverage page checked on 2026-12-24 does not list Côte d'Ivoire ([Dojah coverage][dojah-coverage]). QoreID and global document-only vendors (for example Sumsub, Veriff, Onfido/Entrust, Regula) were not reviewed for Côte d'Ivoire coverage.
- **CheckID**'s site and API docs failed to load during checks; its Côte d'Ivoire coverage remains unverified ([CheckID docs][checkid]).

## Côte d'Ivoire Payment / payout providers

Research only; no transactions were made. Payments are not part of the first-release implementation roadmap.

| Provider | Côte d'Ivoire rails and coverage | Sandbox? | Can a solo developer test? | Live access needs | Docs |
| --- | --- | --- | --- | --- | --- |
| CinetPay | Mobile-money aggregation and API Direct; licensed payment institution in the 29 June 2026 BCEAO list | Yes: sandbox at `api.cinetpay.net`, production at `api.cinetpay.co`, test and live keys | Not confirmed | Merchant onboarding not checked | [CinetPay API][cinetpay], [BCEAO list][bceao-ci-list] |
| Djamo | Licensed payment institution and PI-SPI participant; wallet/payment services. A public developer API was not documented in the sources checked | Not confirmed | Not confirmed | Not checked | [BCEAO list][bceao-ci-list], [BCEAO PI-SPI][bceao-pi-spi] |
| FeexPay | Lists Côte d'Ivoire among covered countries; test and live keys; licensed payment institution in the 29 June 2026 BCEAO list | Test keys documented | Not confirmed | Not checked | [FeexPay][feexpay], [BCEAO list][bceao-ci-list] |
| Hub2 | Separate Pay-in and Pay-out APIs | Yes: sandbox test MSISDNs and separate sandbox/live accounts | Not confirmed | Not checked | [Hub2 API][hub2-api], [Hub2 sandbox][hub2-sandbox] |
| Julaya | Licensed payment institution and PI-SPI participant; a public developer API was not documented in the sources checked | Not confirmed | Not confirmed | Not checked | [BCEAO list][bceao-ci-list], [BCEAO PI-SPI][bceao-pi-spi] |
| Moneroo | Aggregator exposing Côte d'Ivoire methods for Wave, Orange Money, MTN MoMo, Moov Money and Djamo; gateways include Hub2, pawaPay, PayDunya, CinetPay and FeexPay | Methods list is public; CI sandbox not confirmed | Not confirmed | Not checked | [Moneroo methods][moneroo-methods] |
| Moov Money Côte d'Ivoire | E-money issuer in the 29 June 2026 BCEAO list | Public developer API to verify | Not confirmed | Not checked | [BCEAO list][bceao-ci-list] |
| MTN Mobile Financial Services Côte d'Ivoire (MTN MoMo) | E-money issuer in the 29 June 2026 BCEAO list | Developer portal exists; CI sandbox availability to confirm | Not confirmed | Not checked | [BCEAO list][bceao-ci-list], [MTN MoMo API][mtn-momo] |
| Orange Money Côte d'Ivoire | E-money issuer in the 29 June 2026 BCEAO list; Orange Money Web Payment / M Payment is available in Côte d'Ivoire | Not checked | Not confirmed | Merchants subscribe to the offer and submit local business documents before going live | [BCEAO list][bceao-ci-list], [Orange Money Web Payment][orange-webpay] |
| pawaPay | Côte d'Ivoire coverage with `MTN_MOMO_CIV` and `ORANGE_CIV` in XOF | Yes: sandbox test numbers documented | Not confirmed | Not checked | [pawaPay API][pawapay-api], [pawaPay sandbox][pawapay-sandbox] |
| PayDunya (Dunya Digital Payment CI) | Licensed payment institution; test-mode operators include Orange Money CI, Wave CI, MTN CI, Moov CI and Djamo CI | Test mode documented | Not confirmed | Not checked | [PayDunya][paydunya], [BCEAO list][bceao-ci-list] |
| Qosic (QOSPAY) | Lists Côte d'Ivoire coverage; card, MTN and Moov rails per its pricing page | Yes: sandbox | Not confirmed | Not checked | [Qosic pricing][qosic] |
| Wave Côte d'Ivoire | Wave wallet; PI-SPI participant; Wave Business API covers checkout, payout, balance/reconciliation and webhooks | Not confirmed | Not confirmed | A Wave Business account is required | [Wave Business API][wave-api], [BCEAO PI-SPI][bceao-pi-spi] |

**Payment notes**

- The [BCEAO Côte d'Ivoire list][bceao-ci-list] updated 29 June 2026 records **4 authorised e-money institutions**: Djogana Pay (Pe Ya Pay), Moov Money Côte d'Ivoire, MTN Mobile Financial Services Côte d'Ivoire and Orange Money Côte d'Ivoire. It also records **10 payment institutions**: CinetPay Africa, Djamo Côte d'Ivoire, Dunya Digital Payment CI (PayDunya), FeexPay Côte d'Ivoire, Firstcom Global Payments, Julaya Côte d'Ivoire, Paymetrust, Syca, Touchpoint Financial Services and NITA (branch).
- BCEAO's e-money page (28 February 2026) lists 14 bank–telecom/technology partnerships in Côte d'Ivoire, including Wave, Sama Money, Wizall, Kash Kash, Xikka Money, BGFI-Djamo prepaid cards and Coris Money; the full dated list remains to verify ([BCEAO e-money page][bceao-emoney]).
- The [BCEAO PI-SPI participant list][bceao-pi-spi] dated 30 September 2026 has 38 Côte d'Ivoire participants: 25 banks, 3 SFDs (Baobab, Cofina, Finelle) and 10 non-bank providers (Connekt4, Djamo, Julaya, Moov Money, MTN Money, Orange Money, Paymetrust, Sycapay, Wave Côte d'Ivoire and Touchpoint Financial Services).
- **Bizao** (developer docs) and **InTouch** (API) were unreachable or unconfirmed for Côte d'Ivoire coverage on 2026-12-24; to verify ([Bizao][bizao], [InTouch][intouch]).
- BCEAO also publishes a list of PI-SPI business APIs approved in November 2026; not yet reviewed ([BCEAO approved API list][bceao-api-business]).
- A 2026 BCEAO instruction amends the e-money rules to cap stored value at 4 million FCFA and monthly top-ups at 15 million FCFA per client per issuer, subject to exceptions; entry-into-force date to verify ([BCEAO e-money ceilings][bceao-limits]).

## Côte d'Ivoire Notes

- **Where a solo developer can start today:** no Côte d'Ivoire provider clearly documents solo-developer sandbox access in the sources checked. Didit documents a free sandbox, while CinetPay, FeexPay, Hub2, pawaPay and Qosic document sandbox or test credentials without stating solo eligibility.
- **Government source:** ONECI Connect is the only government-record channel found, and access is through an ONECI convention and pilot scoping rather than self-service.
- **Payments are research only.** Do not implement payment execution or cross-border payment integration in the first release.
- **Safe fake test data:** Trinsic publishes the fake NNI `00000000000`. Do not use real identity numbers, phone numbers or personal data.

## Côte d'Ivoire Open questions

- Which providers offer live government-record checks in Côte d'Ivoire rather than document-only checks, and can a solo developer obtain sandbox access?
- Does CheckID publish working API docs for Côte d'Ivoire? Do Bizao, InTouch and global document-only vendors cover Côte d'Ivoire, and with what evidence?
- What are ONECI Connect's live-access terms, pricing and sandbox process for a private company?
- What are the exact sandbox and production requirements for Smile ID, Prembly and Youverify in Côte d'Ivoire?
- Which banks, fintechs and APIs appear on the current PI-SPI approved business-API list, and what are the card (GIM-UEMOA) and bank-transfer rails?
- What is the full, dated list of bank–telecom/technology partnerships, and which cross-border payment or remittance rails are available to Ivorian users?

[oneci]: https://www.oneci.ci/
[oneci-connect]: https://synelia.tech/fr/plateformes/oneci-connect
[smile-ci]: https://smile.id/countries/cote-divoire
[smile-ci-id]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/cote-divoire
[smile-africa-docs]: https://docs.usesmileid.com/id-coverage/verify-with-document/africa
[didit-ci]: https://didit.me/solutions/countries/ivory-coast
[verita]: https://veritakyc.com/en/countries/cote-divoire
[checkid]: https://checkid.africa/docs
[dojah-coverage]: https://docs.dojah.io/get-started/country-coverage
[youverify-gov-id]: https://doc.youverify.co/fr/guides/onboard-by-government-id
[prembly-kyc]: https://docs.prembly.com/guides/products/verification/kyc
[trinsic-ci]: https://www.trinsic.id/coverage/cote-divoire-nid-lookup-2
[trinsic-docs]: https://docs.trinsic.id/docs/cote-divoire-nid-lookup-2
[bceao-emoney]: https://www.bceao.int/fr/content/etablissements-de-monnaie-electronique
[bceao-ci-list]: https://downloads.bceao.int/sites/default/files/inline-files/3%20-%20Liste%20C%C3%B4te%20d_Ivoire_2026.pdf
[bceao-pi-spi]: https://downloads.bceao.int/sites/default/files/inline-files/Liste%20des%20participants_PI-SPI_30_sept_2026_0.pdf
[bceao-api-business]: https://downloads.bceao.int/sites/default/files/2026-11/liste_des_api-business_pi-spi_homologuees_Nov%202026-11-09.pdf
[bceao-limits]: https://www.bceao.int/sites/default/files/2026-10/Instruction_plafonds_EME.pdf
[cinetpay]: https://cinetpay.com/products/api-direct
[hub2-api]: https://docs.hub2.io/integration/fr/getting_started/api_operation
[hub2-sandbox]: https://docs.hub2.io/integration/fr/payments/payments_sandbox_msisdn
[paydunya]: https://developers.paydunya.com/doc/FR/introduction
[feexpay]: https://feexpay.me/en
[pawapay-api]: https://docs.pawapay.io/using_the_api.md
[pawapay-sandbox]: https://docs.pawapay.io/v2/docs/test_numbers
[qosic]: https://qosic.com/pricing
[moneroo-methods]: https://api.moneroo.io/utils/payment/methods
[bizao]: https://dev.bizao.com
[intouch]: https://www.intouchgroup.net/en/solutions/api-intouch
[orange-webpay]: https://developer.orange.com/apis/om-webpay
[wave-api]: https://docs.wave.com/business
[mtn-momo]: https://momodeveloper.mtn.com/api-documentation
