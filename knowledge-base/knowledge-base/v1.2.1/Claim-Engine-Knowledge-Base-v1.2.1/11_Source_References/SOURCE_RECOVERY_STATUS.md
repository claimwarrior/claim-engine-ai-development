# Source Recovery Status (v1.2.1)

- Source documents inventoried: **509** PDFs across **334** cases
- Total source size: **2.47 GB**
- Cases with NO source document on disk: **25** (listed below; marked SOURCE_UNAVAILABLE in the completion manifest)
- Documents linked to >=1 extracted proposition: **377**

## Storage / resolvability

The source PDFs (~2.5 GB) are intentionally NOT bundled inside the delivery zip to keep it portable.
This manifest makes the corpus **resolvable and reproducible**:

1. Each document carries a `sha256` hash + `bytes` + `local_relative_path` for integrity verification
   against the local source repository (the `package/` case-folder tree).
2. Every document originates from a **public CourtListener/RECAP docket**; the originals can be
   re-acquired from the public record without additional paid API charges where free copies exist.
3. `SOURCE_TO_INTELLIGENCE_MAPPING.jsonl` ties each document to the proposition ids extracted from it,
   so any intelligence record traces back to a specific file + page.

## Cases without a source document on disk

- case379_OPINION_Citizens_Property_Insurance_Corp_v_Demetrescu
- case380_OPINION_Monzo_v_Nationwide_Property__Casualty_Insuranc
- case381_OPINION_MERRICK_PRESERVE_CONDOMINIUM_ASSOCIATION_INC_v
- case382_OPINION_Stamatakis_v_Metropolitan_Property__Casualty_I
- case383_OPINION_Citizens_Property_Insurance_Corp_v_Mallett
- case384_OPINION_in_Re_Allstate_Vehicle_and_Property_Insurance
- case385_OPINION_Boardwalk_Apartments_LC_v_State_Auto_Property
- case386_OPINION_Cullman_Bowling_Center_LLC_v_Tower_Insurance_C
- case387_OPINION_Pottenburgh_v_Dryden_Mutual_Insurance_Co
- case388_OPINION_Quade_v_Secura_Insurance
- case389_OPINION_Cooper_v_Farmers_Insurance_Exchange
- case390_OPINION_Walsh_Securities_Inc_v_Cristo_Property_Managem
- case391_OPINION_Gumwood_HP_Shopping_Partners_LP_v_Simon_Proper
- case392_OPINION_in_Re_Liberty_Insurance_Corporation
- case393_OPINION_Suzanne_Harvey_etc_v_Geico_General_Insurance_C
- case394_OPINION_In_Re_Ace_American_Insurance_Company_Endurance
- case395_OPINION_Heritage_Property__Casualty_Insurance_Company
- case396_OPINION_CHEN_PENG_AND_XINGZHI_CHEN_v_CITIZENS_PROPERTY
- case397_OPINION_Citizens_Property_Insurance_v_Simkar_LLC
- case398_OPINION_Travelers_Property_Casualty_Co_of_America_v_Na
- case399_OPINION_Varlen_Corporation_v_Liberty_Mutual_Insurance
- case400_OPINION_FIREMANS_FUND_INSURANCE_COMPANY_v_HOLDER_CONST
- case401_OPINION_Scottsdale_Insurance_v_Deere__Co
- case402_OPINION_Thoens_v_Safeco_Insurance
- case403_OPINION_Cary_v_Automobile_Insurance