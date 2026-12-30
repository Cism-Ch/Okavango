# Côte d'Ivoire (`ci`)

> **Status:** 🔴 not started · 🟡 researching · 🟢 **spec done** · 🔵 implementing · ✅ validators + adapters shipped
> **Lead:** TBD

Every fact on this page needs a source link. Unsourced or unverified details must be marked `needs-source` and treated as open questions, not confirmed facts.

Before proposing a status change, use the [country status definitions and Spec done acceptance checklist](../../MAINTAINERS.md#country-status-and-specification-completion) and record the completed checklist and evidence in the PR.

Sources were first checked on 2026-12-24, and some were checked again on 2026-12-30. Unverified details are marked "not confirmed" or "to verify" and listed in [Open questions](#5-open-questions).

## 1. ID types

| ID type | Issuer | Format (length, characters) | Checksum? | Source |
|---|---|---|---|---|
| Numéro National d'Identification (NNI) / new biometric Carte Nationale d'Identité (CNI) | ONECI | ONECI describes the NNI as an 11-character alphanumeric code printed on the back of the new CNI. ONECI gives no character set or format specification in the sources checked. [Smile ID docs][smile-ci-id] list two provider-observed patterns: 11 digits (`[0-9]{11}`) or 1 letter + 10 digits (`[A-Za-z][0-9]{10}`) (provider claim, to verify) | Not published | [ONECI NNI note][oneci-nni], [ONECI NNI note 2023][oneci-nni-2023], [Smile ID coverage][smile-ci-id] |
| Old-format CNI | ONECI | Superseded by the new CNI. The [CEI form guide][cei-guide] (2023) gives an illustrative old-format number of `C` followed by 10 digits; it is an example, not a specification. Old-card validity and accepted formats to verify | Not published | [CEI form guide][cei-guide] |
| Carte de résident (resident card) | ONECI | Not published by ONECI in the sources checked. [Smile ID docs][smile-ci-id] list 11 digits or 1 letter + 10 digits for new Resident IDs, or the document number before late 2020 (provider claim, to verify) | Not confirmed | [ONECI][oneci], [Smile ID coverage][smile-ci-id] |
| Voter card (carte d'électeur) | Commission Électorale Indépendante (CEI) | Not published as a specification. The [CEI form guide][cei-guide] gives the illustrative voter-number example `V 0000 0001 01`. CEI published a 2025 card-distribution notice, but direct page checks failed earlier; re-verify | Not confirmed | [CEI][cei], [CEI form guide][cei-guide], [CEI 2025 notice][cei-2025] |
| Passport (passeport biométrique) | Ministry of Foreign Affairs | Not confirmed from the issuer. CEI refers to the "passeport biométrique" for voters abroad. The official document list gives application requirements, not the number format | Not confirmed | [Official passport document list][passport-docs], [CEI 2025 notice][cei-2025] |
| Driver's licence (permis de conduire) | Ministry of Transport / DGTTC | Not confirmed | Not confirmed | [DGTTC][dgttc], [Service Public procedure][service-public-permis] |
| Attestation d'identité (supporting identity document) | To verify | Not confirmed. Listed by Didit as a supported document and accepted by DGCMU for CMU enrolment | Not confirmed | [Didit Côte d'Ivoire][didit-ci], [DGCMU][dgcmu] |

**NNI and document notes**

- The NNI is unique to each individual. ONECI says it is assigned on renewal or first request of a CNI, at birth, or at border crossings, and that its use is mandatory for public acts and documents under decree n°2019-461 of 22 May 2019 ([ONECI NNI note][oneci-nni]). ONECI also links the NNI to the Registre National des Personnes Physiques (RNPP) ([ONECI NNI note 2023][oneci-nni-2023]).
- [Smile ID coverage][smile-ci-id] documents `NATIONAL_ID_NO_PHOTO` and `RESIDENT_ID_NO_PHOTO` checks using the NNI for cards issued after late 2020 and the document number for earlier cards (provider claim).
- ONECI lists the CNI, resident card, CEDEAO resident card, provisional residence title, temporary resident card and residence certificate among its products ([ONECI][oneci]). Which of these are accepted as identity documents for KYC is still to verify.
- The [CEI form guide][cei-guide] distinguishes old-format CNI numbers from the new 11-digit NNI example. Both are illustrative examples; an official ONECI/CEI format specification was not found.
- DGCMU accepts the CNI, passport, attestation d'identité or driving licence for nationals; consular card or residence title for non-nationals; birth certificate, school card or student card for minors; and a sworn declaration with witnesses where no administrative document exists ([DGCMU][dgcmu]).
- Didit lists 6 document types: carte nationale d'identité, passeport, permis de conduire, carte d'assuré (CMU), attestation d'identité and carte d'identité scolaire. It states that no government database check is connected (page updated 26 November 2026) ([Didit Côte d'Ivoire][didit-ci]). Document-capture coverage is not the same as a primary ID type; the CNAM/CMU card and school card are supporting documents to confirm with the issuer.

## 2. Verification providers

The full KYC and payment provider comparison, including sandbox access, sign-up requirements and open gaps, is in [Côte d'Ivoire provider research](providers.md). Summary in alphabetical order; a listing is not a recommendation.

| Provider | ID types covered | Sandbox? | Docs |
|---|---|---|---|
| CheckID | Regional provider; claims Côte d'Ivoire CNI and West African passports (vendor claim, to verify) | Not confirmed; API docs were unreachable on 2026-12-24 | [CheckID docs][checkid] |
| Didit | 6 document types: CNI, passport, driving licence, CMU card, attestation d'identité, school ID card; no government database check connected | Yes: free sandbox with a daily allowance; page says credit applies to work-email sign-ups | [Didit Côte d'Ivoire][didit-ci] |
| ONECI Connect (ONECI, built by Synelia) | Government-source check: NNI lookup against the RNPP with face or fingerprint capture and consent; yes/no result. Covers people registered in the RNPP; non-nationals and residence titles not covered yet | Sandbox access and per-verification pricing mentioned; access requires an ONECI convention and pilot scoping. In production with notaries and banks SGCI, UBA and BGFI; CNPS pilot | [ONECI Connect][oneci-connect] |
| Prembly (IdentityPass) | Côte d'Ivoire national ID card (CNI) and resident card; API endpoint `civ_national_id` | Not confirmed in sources checked | [Prembly KYC guide][prembly-kyc] |
| Smile ID | National ID (without photo) and Resident ID (without photo) via Basic or Enhanced KYC; document verification covers Ivorian documents | Provider offers a sandbox; solo-developer eligibility not confirmed in sources checked | [Smile ID Côte d'Ivoire][smile-ci], [ID-number coverage][smile-ci-id], [Document coverage for Africa][smile-africa-docs] |
| Trinsic | Côte d'Ivoire National ID Lookup (database check, Beta): NNI against government records | Test environment documented; permission/registration required before activation, cost on contact, hosted UI supported | [Trinsic Côte d'Ivoire lookup][trinsic-ci], [Trinsic integration docs][trinsic-docs] |
| Verita | Local/WAEMU provider; claims biometric CNI, passport, driving licence, residence card, CNAM card and address evidence; business checks include RCCM, CEPICI IDU and taxpayer number; human review | Not documented publicly; access via scoping/pilot and contact | [Verita Côte d'Ivoire][verita] |
| Youverify | Côte d'Ivoire national ID card (new and old formats) and resident card | Not confirmed in sources checked | [Youverify government ID guide][youverify-gov-id] |

**Provider notes**

- **ONECI Connect** is the closest thing found to an official government-record channel. It is a product of ONECI implemented by Synelia; the RNPP remains with ONECI and Synelia says it stores no personal or biometric data. The provider says it covers people registered in the RNPP and that extension to residence titles is on ONECI's roadmap ([ONECI Connect][oneci-connect]).
- **Trinsic** documentation lists a test-environment flow and requires permission before activation; pricing is on contact ([Trinsic integration docs][trinsic-docs]).
- **Dojah**'s public country-coverage page checked on 2026-12-24 does not list Côte d'Ivoire ([Dojah coverage][dojah-coverage]). QoreID and global document-only vendors (for example Sumsub, Veriff, Onfido/Entrust, Regula) were not reviewed for Côte d'Ivoire coverage.
- **CheckID**'s site and API docs failed to load during checks; its Côte d'Ivoire coverage remains unverified ([CheckID docs][checkid]).

## 3. Payment rails

Payment providers and rails are research only and not part of the current implementation roadmap.

| Rail (bank transfer, mobile money, card…) | Operator | Cross-border? | Docs |
|---|---|---|---|
| Mobile money / e-money | 4 authorised e-money institutions in the 29 June 2026 BCEAO list: Djogana Pay (Pe Ya Pay), Moov Money Côte d'Ivoire (Moov Money), MTN Mobile Financial Services Côte d'Ivoire (MTN MoMo), Orange Money Côte d'Ivoire (Orange Money) | To verify | [BCEAO e-money page][bceao-emoney], [BCEAO Côte d'Ivoire list 2026][bceao-ci-list] |
| Licensed payment institutions | 10 establishments in the 29 June 2026 list: CinetPay Africa, Djamo Côte d'Ivoire, Dunya Digital Payment CI (PayDunya), FeexPay Côte d'Ivoire, Firstcom Global Payments, Julaya Côte d'Ivoire, Paymetrust, Syca, Touchpoint Financial Services, NITA (branch) | To verify | [BCEAO Côte d'Ivoire list 2026][bceao-ci-list] |
| Mobile-money aggregation / gateway APIs | CinetPay, Hub2, PayDunya, FeexPay, pawaPay, Qosic, Moneroo; Bizao and InTouch to verify | To verify | [CinetPay API][cinetpay], [Hub2][hub2-api], [PayDunya][paydunya], [FeexPay][feexpay], [pawaPay][pawapay-api], [Qosic][qosic], [Moneroo methods][moneroo-methods] |
| Mobile wallets / prepaid cards via bank–telecom partnerships | BCEAO e-money page (28 February 2026) lists 14 partnerships in Côte d'Ivoire, including Wave, Sama Money, Wizall, Kash Kash, Xikka Money, BGFI-Djamo prepaid cards and Coris Money; full names/dates to verify | To verify | [BCEAO e-money page][bceao-emoney] |
| Direct operator APIs | Orange Money Web Payment / M Payment is available in Côte d'Ivoire; Wave Business API (checkout, payout, balance, webhooks); MTN MoMo developer portal (Côte d'Ivoire availability to confirm); Moov Money public API to verify | To verify | [Orange Money Web Payment][orange-webpay], [Wave Business API][wave-api], [MTN MoMo API][mtn-momo] |
| Instant payments / interoperability (PI-SPI) | BCEAO list of 30 September 2026: 38 Côte d'Ivoire participants — 25 banks, 3 SFDs (Baobab, Cofina, Finelle) and 10 non-bank providers: Connekt4, Djamo, Julaya, Moov Money, MTN Money, Orange Money, Paymetrust, Sycapay, Wave Côte d'Ivoire, Touchpoint Financial Services | Regional UEMOA system; to verify | [BCEAO PI-SPI participants][bceao-pi-spi] |
| Card payments / interbank monetics | GIM-UEMOA (Groupement Interbancaire Monétique de l'UEMOA), created in 2003 by BCEAO and banks; regional card scheme and acceptance network | Regional UEMOA; international cards to verify | [GIM-UEMOA][gim], [BCEAO – monétique interbancaire][bceao-monetique] |
| Bank transfers | To research | To verify | `needs-source` — no official source checked yet |

**Payment notes**

- **CinetPay** documents an API Direct with a sandbox at `api.cinetpay.net`, production at `api.cinetpay.co`, test/live keys, XOF examples and SDKs ([CinetPay API][cinetpay]).
- **Hub2** documents separate Pay-in and Pay-out APIs, sandbox test MSISDNs and separate sandbox/live accounts ([Hub2 API][hub2-api], [Hub2 sandbox][hub2-sandbox]).
- **PayDunya** documents test-mode setup and lists Côte d'Ivoire operators including Orange Money CI, Wave CI, MTN CI, Moov CI and Djamo CI ([PayDunya operators][paydunya]).
- **FeexPay** lists Côte d'Ivoire among covered countries and offers test and live keys ([FeexPay][feexpay]); **Qosic** lists Côte d'Ivoire and a sandbox ([Qosic][qosic]).
- **pawaPay** lists Côte d'Ivoire with `MTN_MOMO_CIV` and `ORANGE_CIV` in XOF and documents sandbox test numbers ([pawaPay API][pawapay-api], [pawaPay sandbox][pawapay-sandbox]).
- **Moneroo**'s public methods list exposes Côte d'Ivoire methods for Wave, Orange Money, MTN MoMo, Moov Money and Djamo, with gateways including Hub2, pawaPay, PayDunya, CinetPay and FeexPay ([Moneroo methods][moneroo-methods]); use this only as an aggregator snapshot and confirm each provider's own docs.
- **Orange Money Web Payment / M Payment** lists Côte d'Ivoire among available countries; merchants subscribe to the offer and submit local business documents before going live ([Orange Money Web Payment][orange-webpay]).
- **Wave Business API** requires a Wave Business account and covers checkout, payout, balance/reconciliation and webhooks ([Wave Business API][wave-api]).
- **Bizao** (developer docs) and **InTouch** (API) were unreachable or unconfirmed for Côte d'Ivoire coverage on 2026-12-24; to verify ([Bizao][bizao], [InTouch][intouch]).
- BCEAO also publishes a list of PI-SPI business APIs approved in November 2026; not yet reviewed ([BCEAO approved API list][bceao-api-business]).
- A 2026 BCEAO instruction amends the e-money rules to cap stored value at 4 million FCFA and monthly top-ups at 15 million FCFA per client per issuer, subject to exceptions; entry-into-force date to verify ([BCEAO e-money ceilings][bceao-limits]).

## 4. Compliance

This is a sourced overview, not legal advice. Summaries marked "to confirm" still need to be checked against the official texts.

### Law and regulators

- **Data protection law:** Law No. 2013-450 of 19 June 2013 on personal data protection is the data protection law listed by ARTCI and by the data protection authority ([ARTCI law page][artci-law], [English text][artci-law-en], [ARTCI laws][artci-laws], [Autorité de protection – Lois][autorite-laws]); ANSSI also lists it among national laws ([ANSSI national laws][anssi-laws]). ARTCI's laws list also carries Law No. 2024-352 of 6 June 2024 on electronic communications. That is a separate text: it replaces the 2012 telecommunications ordinance, does not refer to Law No. 2013-450, and authority decisions of 5 November 2025 cite both laws side by side ([ARTCI Law 2024-352][artci-law-2024-352], [Décision n°2025-1332][apd-2025-1332]). No amending law to Law No. 2013-450 was found on ARTCI's, the authority's or ANSSI's legal-text pages checked on 2026-12-30. The LONDA 2025 report's statement that the law was revised in December 2024 to align with the Malabo Convention remains unconfirmed ([LONDA report][paradigm-londa]). The 2024 data protection text found is Order No. 0099/MTND/CAB of 16 August 2024, which amends Arrêté n°511/MPTIC/CAB of 11 November 2014 on the data protection correspondent and requires breach notification ([ARTCI Order 0099][artci-order-0099]).
- **Data protection regulator:** ARTCI. Its official data protection portal says the missions of the data protection authority are carried out by ARTCI under Article 46 of Law No. 2013-450 ([Autorité de protection – Présentation][autorite-presentation], [ARTCI missions][artci-missions], [ARTCI 2023 activity report][artci-report-2023]). Didit's Côte d'Ivoire page names "CNIL-CI"; no official Ivorian source for that name was found, so treat it as a provider error ([Didit Côte d'Ivoire][didit-ci]).
- **AML/CFT/FP:** Ordonnance n°2023-875 of 23 November 2023 on combating money laundering, terrorism financing and proliferation financing, transposing UEMOA Directive 01/2023/CM/UEMOA ([CENTIF text][centif-ordonnance]); GIABA's follow-up report states that it repeals and replaces Law No. 2016-992 of 14 November 2016 ([GIABA follow-up report][giaba-followup]). Confirm the replacement in the consolidated text. CENTIF-CI is the financial intelligence unit ([CENTIF presentation][centif-presentation], [CENTIF legal framework][centif-legal]).
- **KYC and payments supervision:** BCEAO authorises e-money institutions in UEMOA and issued three instructions on 18 March 2025:
  - Instruction n°003-03-2025 on identification, identity verification and know-your-customer obligations for financial institutions; Article 13 allows remote onboarding under conditions ([BCEAO 003-03-2025][bceao-003]).
  - Instruction n°001-03-2025 on organisation, internal control and compliance with AML/CFT/FP obligations ([BCEAO 001-03-2025][bceao-001]).
  - Instruction n°002-03-2025 fixing the declaration threshold for physical cross-border transport of cash and bearer instruments ([BCEAO 002-03-2025][bceao-002]).
- **FATF context:** Côte d'Ivoire was removed from the FATF grey list (jurisdictions under increased monitoring) on 30 October 2026 following an on-site visit ([FATF October 2026 outcomes][fatf-oct-2026], [DGF Côte d'Ivoire][dgf-removal]). This is context, not a substitute for national law.

### Data protection formalities

- **Prior declaration:** processing of personal data is subject to a prior declaration to the data protection authority, which issues a receipt ([Law No. 2013-450][artci-law]).
- **Prior authorisation:** certain processing needs prior authorisation before implementation, including processing of a national identification number or similar identifier (notably phone numbers), biometric data, genetic or medical data, criminal-record data, processing for public-interest historical, statistical or scientific purposes, and transfers to third countries ([Law No. 2013-450][artci-law], [Autorité de protection notice][autorite-auth-notice]). A transfer request must be filed before transferring data outside CEDEAO ([Autorité de protection transfer notice][autorite-transfer-notice]).
- **Forms and languages:** the data protection authority publishes downloadable French forms for prior authorisation, prior declaration, transfer of data outside CEDEAO, video-surveillance authorisation, biometric-device authorisation, audit-firm approval and training-provider approval, plus explanatory notices V1.2 for the declaration, authorisation and transfer forms ([Autorité de protection – Formulaires][autorite-forms], [notice – autorisation][autorite-auth-notice], [notice – transfert][autorite-transfer-notice], [notice – déclaration][autorite-decl-notice]). No English version of these forms or notices was found; the English ARTCI site links to the same French form page ([ARTCI English – Laws][artci-laws-en]).
- **Fees:** Decision n°2016-0201 of 22 November 2016 sets dossier fees: declaration 100,000 FCFA for legal persons and 50,000 FCFA for natural persons; authorisation 200,000 FCFA for legal persons and 100,000 FCFA for natural persons; 50,000 FCFA per modification. Approval fees are 2,000,000 FCFA for a correspondent acting as a legal person (2 years), 5,000,000 FCFA for training by legal persons or 1,000,000 FCFA by natural persons (3 years), and 10,000,000 FCFA for audit (3 years). Fees are recorded by receipt of the ARTCI Greffe and paid to the ARTCI caisse ([Décision n°2016-0201][apd-2016-0201]). For the natural-person authorisation, the decision writes "deux cent mille" in words but "100.000 FCFA" in figures; confirm the amount with ARTCI before paying. The 2016 decision is still cited in the November 2025 decisions, and no later fee decision was found on the authority's decisions list checked on 2026-12-30 ([Décision n°2025-1332][apd-2025-1332]).
- **Filing, deadlines and online platform:** according to notices V1.2, a declaration or request is addressed to the President of the Conseil de régulation and filed by post at ARTCI, 18 BP 2203 Abidjan 18, or by any means against an acknowledgment of receipt; ARTCI decides within one month, extendable by one month by reasoned decision; processing may start only after the declaration receipt or the authorisation is received ([notice – déclaration][autorite-decl-notice], [notice – autorisation][autorite-auth-notice], [notice – transfert][autorite-transfer-notice]). ARTCI launched the national online platform CERTINUM on 2 July 2026 for authorisation requests and compliance, and on 3 August 2026 invited controllers to use it for all compliance formalities; the platform did not load correctly during checks on 2026-12-30, so its availability remains to verify ([ARTCI CERTINUM notice][artci-certinum]).
- **Compliance and control procedures:** Decision n°2017-0353 of 26 October 2017 lets sworn agents verify in advance the technical infrastructure and information systems described in a declaration or authorisation request ([Décision n°2017-0353][apd-2017-0353]). Decision n°2017-0354 of 26 October 2017 sets the compliance procedure; Decision n°2025-1332 of 5 November 2025 replaces its annex with a simplified six-step process: training and awareness, designation of the correspondent, mapping of processing, analysis against the statutory principles, compliance audit report and review by the authority, with costs borne by the controller ([Décision n°2017-0354][apd-2017-0354], [Décision n°2025-1332][apd-2025-1332]). Decision n°2021-0676 of 4 August 2021 sets the control procedure, with controls coming from the annual programme, complaints, advanced technologies, own initiative or follow-up of sanctions ([Décision n°2021-0676][apd-2021-0676]). Decision n°2025-1312 of 5 November 2025 adopts the control reference framework, Decision n°2025-1333 of the same date adopts the specification for accredited support firms, and Decision n°2020-0581 of 30 July 2020 sets the criteria for correspondents, auditors and trainers ([Décision n°2025-1312][apd-2025-1312], [Décision n°2025-1333][apd-2025-1333], [Décision n°2020-0581][apd-2020-0581]).
- **Data protection correspondent:** Order No. 0099/MTND/CAB of 16 August 2024 requires every organism in Côte d'Ivoire to designate a Correspondant à la protection des données à caractère personnel, unless the authority grants an exemption; a designated correspondent exempts the controller from the declaration formality except for transfers ([ARTCI Order 0099][artci-order-0099], [notice – déclaration][autorite-decl-notice]). ARTCI opened a national register of correspondents in January 2026 with a registration deadline of 31 January 2026 ([ARTCI correspondents notice][artci-correspondents]).
- **Consent and lawful processing:** under Article 14, processing is lawful where the data subject gives express prior consent, defined as an express, unambiguous, free, specific and informed manifestation of will. Consent can be set aside only where the controller is duly authorised and processing is necessary to comply with a legal obligation, carry out a public-interest or public-authority mission, perform a contract or pre-contractual measures, or protect vital interests. Direct marketing by any means requires prior consent (Article 22) ([Law No. 2013-450][artci-law]). [ARTCI guidance][artci-protection] also says companies must explain how data will be used and respect purpose limitation.
- **Transparency and data-subject rights:** at collection the controller must inform the data subject of its identity, purposes, data categories, recipients, the right not to be included, access and rectification rights, retention period and any third-country transfer (Article 28). The law sets rights of access (Article 29), objection (Article 30), rectification, locking and erasure (Article 31), erasure and digital forgetting (Articles 33 to 36), and portability in a structured format (Article 38) ([Law No. 2013-450][artci-law]).
- **Data retention:** data may be kept only for as long as necessary for the purposes for which they were collected; beyond that period they may only be stored for specific historical, statistical or research purposes under legal provisions (Article 16). Article 43 leaves the retention period for each type of processing to ARTCI, and the controller must disclose the retention period (Article 28) and erase data when they are no longer needed, when consent is withdrawn or when the authorised retention period expires (Article 33) ([Law No. 2013-450][artci-law]). No general retention schedule has been published. Decisions of 5 November 2025 adopt simplified norms with maximum periods for five processing types: video surveillance at home and surveillance systems of legal persons, 30 days; badge access systems, 2 years after the employee leaves; entry/exit registers, 6 months, after which they are archived or destroyed; and supplier management, for the duration required by applicable accounting and tax law ([Décision n°2025-1355][apd-2025-1355], [Décision n°2025-1356][apd-2025-1356], [Décision n°2025-1357][apd-2025-1357], [Décision n°2025-1358][apd-2025-1358], [Décision n°2025-1359][apd-2025-1359]). For other processing types, periods are set case by case in individual decisions (for example Decision n°2023-0877); they are not general norms ([Décision n°2023-0877][apd-2023-0877]). Use conservative purpose-based retention until ARTCI publishes a norm for the processing type.
- **Security and breach notification:** Law No. 2013-450 requires confidentiality and security measures against unauthorised access, alteration, loss or destruction (Articles 40 and 41) and an annual report to ARTCI on those measures (Article 42); the articles reviewed set no explicit breach-notification deadline. Order No. 0099/MTND/CAB of 16 August 2024 (Article 14) requires the controller to notify ARTCI of a personal data breach within 72 hours of becoming aware of it, and a processor to notify the controller; where the breach creates a high risk to individuals' rights, affected people must be notified clearly with the listed information. Notification to ARTCI may be optional where the breach is unlikely to create a risk or the data is strongly encrypted ([Law No. 2013-450][artci-law], [ARTCI Order 0099][artci-order-0099]).
- **Guidance on consent, rights and breach notification:** the authority publishes online guidance on controller obligations, data-subject rights and a data protection FAQ, in addition to the notices V1.2 ([Obligations du responsable][autorite-obligations], [Droits des personnes concernées][autorite-rights], [FAQ][autorite-faq]). No additional implementing decree or order on consent or data-subject rights was found; the consent rules remain those of Law No. 2013-450 (Articles 14 to 22), breach notification is set by Order No. 0099 (Article 14, 72 hours), and the 2025 compliance procedure requires staff training, a processing register or mapping and an audit report ([Law No. 2013-450][artci-law], [ARTCI Order 0099][artci-order-0099], [Décision n°2025-1332][apd-2025-1332]).

### KYC / AML and payment rules

- **Remote identity verification:** BCEAO Instruction n°003-03-2025 allows financial institutions, under their responsibility, to identify and verify clients remotely using reliable electronic identification schemes and means, subject to the requirements of Articles 5 to 11 and internal-control rules in Article 14 ([BCEAO 003-03-2025][bceao-003]).
- **KYC levels and documents:** the detailed customer due-diligence levels, accepted identity documents and remote-onboarding conditions under Instruction n°003-03-2025 still need to be summarised from the full text.
- **AML/CFT obligations:** customer due diligence, beneficial ownership, record keeping and suspicious-transaction reporting rules under Ordonnance n°2023-875 and CENTIF guidance still need to be summarised ([CENTIF text][centif-ordonnance], [CENTIF legal framework][centif-legal]).
- **E-money:** BCEAO sets the conditions for e-money issuers; the 2026 ceilings instruction caps stored value at 4 million FCFA and monthly top-ups at 15 million FCFA per client per issuer, subject to exceptions ([BCEAO e-money ceilings][bceao-limits]). Mobile-money KYC tiers and effective date to verify.
- **Card and instant-payment rails:** BCEAO and GIM-UEMOA supervise regional monetics; specific rules for third-party providers using GIM-UEMOA or PI-SPI are still to research ([BCEAO – monétique interbancaire][bceao-monetique], [BCEAO PI-SPI participants][bceao-pi-spi]).

## 5. Open questions

None of these gaps blocks the rest of the page from being used. Each one names the work that has to wait for it. Provider sandbox and coverage questions are consolidated in [#13](https://github.com/okavang0/Okavango/issues/13) and [#95](https://github.com/okavang0/Okavango/issues/95); the country-specific gaps are tracked in focused issues.

| Gap | Spec impact | Tracking issue | Implementation impact |
| --- | --- | --- | --- |
| Official ONECI rules for the NNI character set and checksum, and which old-format CNIs remain valid. ONECI and CEI examples are illustrative and do not settle a checksum | Non-blocking | [#131](https://github.com/okavang0/Okavango/issues/131) | No validator may reject a number on format alone. Do not implement a checksum until ONECI publishes the rule |
| Official formats and checksums for passports, driving licences and CEI voter numbers. CEI page checks failed earlier; re-verify its current documents | Non-blocking | [#131](https://github.com/okavang0/Okavango/issues/131) | No format validators for these IDs |
| KYC acceptance of ONECI residence products (CEDEAO resident card, provisional/temporary residence titles, residence certificate) and the attestation d'identité, and by which issuers | Non-blocking | [#131](https://github.com/okavang0/Okavango/issues/131) | Treat these as supporting documents only until acceptance and issuers are confirmed |
| Live government-record checks and solo-developer sandbox access across providers (ONECI Connect/RNPP, Smile ID Enhanced, Prembly, Youverify, Trinsic, CheckID and unreviewed global vendors) | Non-blocking | [#13](https://github.com/okavang0/Okavango/issues/13), [#95](https://github.com/okavang0/Okavango/issues/95) | Registry adapters wait on provider access and sandbox evidence. Document checks and documented sandboxes can proceed |
| Reported December 2024 revision of Law No. 2013-450 (LONDA 2025): no official amending law or revised text found; confirm only if an official text is published | Non-blocking | [#132](https://github.com/okavang0/Okavango/issues/132) | Compliance map remains based on Law No. 2013-450, Order No. 0099 and the 2025 authority decisions. Do not rely on any 2024 revision |
| CERTINUM online platform availability (launched 2 July 2026) and the fee inconsistency for natural-person authorisation (100,000 FCFA in figures, "deux cent mille" in words) | Non-blocking | [#132](https://github.com/okavang0/Okavango/issues/132) | Use the published French forms and postal filing route. Confirm the fee and online route with ARTCI before paying |
| Retention periods for processing types outside the five 2025 simplified norms (video surveillance, badge access, entry/exit registers, supplier management) | Non-blocking | [#132](https://github.com/okavang0/Okavango/issues/132) | Use conservative purpose-based retention; do not claim fixed periods outside the five norms |
| Customer due-diligence levels, accepted documents and remote-onboarding conditions under BCEAO Instruction n°003-03-2025 | Non-blocking | [#133](https://github.com/okavang0/Okavango/issues/133) | Remote KYC must meet Article 13 conditions; detailed tier mapping deferred |
| AML/CFT reporting thresholds and obligations under Ordonnance n°2023-875 and CENTIF guidance | Non-blocking | [#133](https://github.com/okavang0/Okavango/issues/133) | Compliance notes only; no automated reporting is in scope |
| Mobile-money KYC tiers and the effective date of the 2026 BCEAO e-money ceilings instruction | Non-blocking | [#134](https://github.com/okavang0/Okavango/issues/134) | Payments are research only; no implementation impact for the first release |
| PI-SPI approved business-API list, GIM-UEMOA card rails, bank transfers, bank–telecom partnerships and cross-border/remittance rails | Non-blocking | [#134](https://github.com/okavang0/Okavango/issues/134) | Payments are research only; document rails without implementing payment execution |

[oneci]: https://www.oneci.ci/
[oneci-nni]: https://www.oneci.ci/actualites/1666023661
[oneci-nni-2023]: https://oneci.ci/actualites/1677572836
[oneci-connect]: https://synelia.tech/fr/plateformes/oneci-connect
[smile-ci]: https://smile.id/countries/cote-divoire
[smile-ci-id]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/cote-divoire
[smile-africa-docs]: https://docs.usesmileid.com/id-coverage/verify-with-document/africa
[cei]: https://cei.ci/
[cei-guide]: https://cei.ci/wp-content/uploads/2023/07/Guide_Remplissage_Des_Formulaires.pdf
[cei-2025]: https://cei.ci/communique-relatif-a-la-distribution-des-cartes-delecteur-sur-lensemble-du-territoire-national-et-a-letranger
[passport-docs]: https://passeportsofficiels.diplomatie.gouv.ci/documents/Liste%20des%20PJ%20%C3%A0%20fournir.pdf
[dgttc]: https://www.dgttc.ci/
[service-public-permis]: https://servicepublic.gouv.ci/accueil/detaildemarcheparticulier/3/70/24
[dgcmu]: https://dg-cmu.ci/beneficier-de-la-cmu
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
[gim]: https://www.gim-uemoa.org
[bceao-monetique]: https://www.bceao.int/fr/content/monetique-interbancaire-regionale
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
[artci-law]: https://artci.ci/loi-n-2013-450-du-19-juin-2013-relative-a-la-protection-des-donnees-a-caractere-personnel/
[artci-law-en]: https://artci.ci/en/law-no-2013-450-of-19-june-2013-relating-to-the-protection-of-personal-data
[artci-laws]: https://artci.ci/textes-juridiques/lois
[artci-laws-en]: https://artci.ci/en/legal-texts/laws/
[artci-law-2024-352]: https://www.artci.ci/loi-2024-352/
[artci-order-0099]: https://artci.ci/wp-content/uploads/2025/02/arrete-0099-MTND-Modifiant-arrete-611-MPTIC.pdf
[artci-correspondents]: https://www.autoritedeprotection.ci/mise-en-place-du-fichier-national-des-correspondants-a-la-protection-des-donnees
[artci-certinum]: https://artci.ci/lartci-invite-les-entreprises-a-privilegier-la-plateforme-certinum/
[artci-protection]: https://artci.ci/protection-des-donnees/
[artci-missions]: https://artci.ci/missions
[artci-report-2023]: https://artci.ci/wp-content/uploads/2024/07/rapport_activites_artci_2023.pdf
[anssi-laws]: https://anssi.gouv.ci/reglementations/textes-nationaux/lois
[autorite-presentation]: https://www.autoritedeprotection.ci/presentation/
[autorite-laws]: https://www.autoritedeprotection.ci/lois/
[autorite-forms]: https://www.autoritedeprotection.ci/documents/
[autorite-auth-notice]: https://www.autoritedeprotection.ci/docs/Notice%20explicative%20Comment%20formuler%20une%20demande%20autorisation%20V.1.2.pdf
[autorite-transfer-notice]: https://www.autoritedeprotection.ci/docs/Notice%20explicative%20Comment%20remplir%20la%20demande%20de%20transfert%20de%20donnees%20V.1.2.pdf
[autorite-decl-notice]: https://www.autoritedeprotection.ci/docs/Notice%20explicative%20Comment%20remplir%20ma%20declaration%20V.1.2.pdf
[autorite-obligations]: https://www.autoritedeprotection.ci/obligation-du-responsable-du-traitement/
[autorite-rights]: https://www.autoritedeprotection.ci/droits-des-personnes-concernees/
[autorite-faq]: https://www.autoritedeprotection.ci/faqdcp/
[apd-2016-0201]: https://www.autoritedeprotection.ci/decision-n-2016-0201-frais-de-dossiers-et-dagrement/
[apd-2017-0353]: https://www.autoritedeprotection.ci/decision-n-2017-0353-verification-prealable/
[apd-2017-0354]: https://www.autoritedeprotection.ci/decision-n-2017-0354-procedure-de-mise-en-conformite/
[apd-2020-0581]: https://www.autoritedeprotection.ci/decision-n-2020-0581-exercice-des-activites-de-correspondant-audit-formation/
[apd-2021-0676]: https://www.autoritedeprotection.ci/decision-n-2021-0676-procedure-de-controle/
[apd-2023-0877]: https://www.autoritedeprotection.ci/decision-n2023-0877-societe-ivoirienne-dintelligence-numerique-siin/
[apd-2025-1312]: https://www.autoritedeprotection.ci/decision-n2025-1312/
[apd-2025-1332]: https://www.autoritedeprotection.ci/decision-n2025-1332/
[apd-2025-1333]: https://www.autoritedeprotection.ci/decision-n2025-1333/
[apd-2025-1355]: https://www.autoritedeprotection.ci/decision-n2025-1355/
[apd-2025-1356]: https://www.autoritedeprotection.ci/decision-n2025-1356/
[apd-2025-1357]: https://www.autoritedeprotection.ci/decision-n2025-1357/
[apd-2025-1358]: https://www.autoritedeprotection.ci/decision-n2025-1358/
[apd-2025-1359]: https://www.autoritedeprotection.ci/decision-n2025-1359/
[paradigm-londa]: https://paradigmhq.org/wp-content/uploads/2026/06/Cote-D_Ivoire-LONDA-2025-REPORT-FR.pdf
[centif-presentation]: https://centif.ci/presentation
[centif-legal]: https://centif.ci/cadre-juridique/legislation-et-reglementation
[centif-ordonnance]: https://www.centif.ci/wp-content/uploads/2025/03/ORDONNANCE-N2023-875-DU-23-NOVEMBRE-2023-RELATIVE-A-LA-LUTTE-CONTRE-LES-BLANCHIMENTS-DE-CAPIT.pdf
[giaba-followup]: https://www.fatf-gafi.org/content/dam/fatf-gafi/translations/FSRB-FUR/GIABA-French-Cote-d-Ivoire-1st-FUR.pdf.coredownload.inline.pdf
[bceao-003]: https://www.bceao.int/fr/reglementations/instruction-ndeg003-03-2025-du-18-mars-2025-relative-lidentification-la
[bceao-001]: https://www.bceao.int/sites/default/files/2025-04/Instruction%20n%C2%B0001-03-2025%20du%2018%20mars%2025%20portant%20modalit%C3%A9s%20de%20mise%20en%20oeuvre%20par%20les%20IF%20de%20leurs%20obligations%20en%20mati%C3%A8re%20de%20lutte%20contre%20le%20blanchiment%20de%20capitaux.pdf
[bceao-002]: https://www.bceao.int/sites/default/files/2025-04/Instruction%20n%C2%B0002-03-2025%20du%2018%20mars%202025%20fixant%20le%20seuil%20pour%20la%20d%C3%A9claration%20des%20transports%20physiques%20intracommunautaires%20d%27esp%C3%A8ces%20et%20instruments%20n%C3%A9gociables.pdf
[fatf-oct-2026]: http://www.fatf-gafi.org/en/publications/Fatfgeneral/outcomes-fatf-plenary-october-2026.html
[dgf-removal]: https://dgf.gouv.ci/fr/publications/communiques/retrait-de-la-cote-divoire-de-la-liste-grise-du-gafi
